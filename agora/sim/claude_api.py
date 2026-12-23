"""Anthropic's Messages API as its documentation describes it, on this machine and with somebody else to answer.

What it is for: a request that would be turned down by the real service is turned down here, with the same status, so the
client (agora/llm.py) can be tested against the rules and not against what we believe them to be. It checks what the
documentation of December 2026 says about the requests we make:

  https://platform.claude.com/docs/en/api/messages/create          fields, roles
  https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules     what a schema may contain
  https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models   ... and how it is up to Claude 5.5
  https://platform.claude.com/docs/en/build-with-claude/effort     levels
  https://platform.claude.com/docs/en/api/errors                   statuses, headers

and like the real one it returns nothing that does not have the format asked for. Who answers is up to ``answer``: a script (tests), a
recipe (agora/sim/mock_llm.py) or a real model at the other end of a queue (agora/sim/relay.py).
"""

from __future__ import annotations

import inspect
import json
from dataclasses import dataclass
from typing import Any, Awaitable, Callable

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.routing import Route

VERSIONS = ("2023-06-01", "2026-10-21")
FIELDS = {"model", "max_tokens", "messages", "system", "output_config", "thinking", "metadata", "stop_sequences", "stream", "tools",
          "tool_choice", "service_tier", "cache_control", "temperature", "top_p", "top_k"}
EFFORTS = ("low", "medium", "high", "xhigh", "max")
KEYWORDS = {"type", "properties", "required", "additionalProperties", "items", "enum", "const", "anyOf", "allOf", "$ref", "$defs", "definitions",
            "default", "format", "pattern", "minItems", "title", "description", "minLength", "maxLength"}
MOST_OPTIONAL, MOST_UNIONS = 24, 16        # up to Claude 5.5; later models have no such limits


class Turned(Exception):
    """Down: the request is not one the service takes."""

    def __init__(self, status: int, kind: str, message: str):
        super().__init__(message)
        self.status, self.kind = status, kind


@dataclass
class Ask:
    """A request that was found in order."""
    model: str
    system: str
    messages: list[dict]             # {"role", "content": text}
    schema: dict | None
    effort: str | None
    max_tokens: int


def check_schema(schema: Any, where: str = "output_config.format.schema") -> tuple[int, int]:
    """Raises Turned if the service would not compile it. Returns the number of optional keys and of unions in it."""
    def no(why: str) -> None:
        raise Turned(400, "invalid_request_error", f"{where}: {why}")
    if not isinstance(schema, dict):
        no("expected an object")
    if extra := sorted(set(schema) - KEYWORDS):
        no(f"for '{schema.get('type')}' type, property '{extra[0]}' is not supported")
    optional = unions = 0
    kinds = schema.get("type")
    if isinstance(kinds, list) or "anyOf" in schema:
        unions += 1
        if "anyOf" in schema and (kinds or "properties" in schema):
            no("anyOf does not go together with type or properties")
    if schema.get("minItems", 0) not in (0, 1):
        no("minItems can be 0 or 1")
    if any(isinstance(v, (dict, list)) for v in schema.get("enum", [])):
        no("enum takes strings, numbers, booleans and null")
    if kinds == "object" or "properties" in schema:
        if schema.get("additionalProperties") is not False:
            no("for 'object' type, 'additionalProperties' must be explicitly set to false")
        optional += len(set(schema.get("properties", {})) - set(schema.get("required", [])))
        if missing := sorted(set(schema.get("required", [])) - set(schema.get("properties", {}))):
            no(f"required names {missing[0]}, which is not among the properties")
    inside = [(f"{where}.{k}", v) for k, v in schema.get("properties", {}).items()] + [(f"{where}[]", v) for v in [schema.get("items")] if v is not None]
    for path, part in inside + [(f"{where}/{i}", v) for i, v in enumerate(schema.get("anyOf", []))]:
        a, b = check_schema(part, path)
        optional, unions = optional + a, unions + b
    return optional, unions


def misfit(value: Any, schema: dict, where: str = "answer") -> str | None:
    """Why a value does not have the format a schema asks for, if it does not. (For the schemas that check_schema lets pass.)"""
    if "anyOf" in schema:
        tries = [misfit(value, s, where) for s in schema["anyOf"]]
        return None if None in tries else tries[0]
    kinds = schema.get("type")
    is_ = {"object": lambda v: isinstance(v, dict), "array": lambda v: isinstance(v, list), "string": lambda v: isinstance(v, str), "null": lambda v: v is None,
           "boolean": lambda v: isinstance(v, bool), "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
           "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)}
    if kinds and not any(is_[k](value) for k in ([kinds] if isinstance(kinds, str) else kinds)):
        return f"{where} should be {kinds}, and is {json.dumps(value, ensure_ascii=False)[:60]}"
    if "enum" in schema and value not in schema["enum"] and not (isinstance(value, str) and value.lower() in [str(x).lower() for x in schema["enum"]]):     # (up to 5.5: but for capitals)
        return f"{where} should be one of {', '.join(map(str, schema['enum']))}, and is {json.dumps(value, ensure_ascii=False)[:60]}"
    if isinstance(value, dict):
        props = schema.get("properties", {})
        if missing := [k for k in schema.get("required", []) if k not in value]:
            return f"{where} lacks {missing[0]}"
        if extra := [k for k in value if k not in props]:
            return f"{where} has {extra[0]}, which is not among {', '.join(props) or 'no keys'}"
        return next((w for k, v in value.items() if (w := misfit(v, props[k], f"{where}.{k}"))), None)
    if isinstance(value, list) and "items" in schema:
        return next((w for i, v in enumerate(value) if (w := misfit(v, schema["items"], f"{where}[{i}]"))), None)
    return None


def read(headers, body: Any) -> Ask:
    """The request, if it is one the service takes; raises Turned if not."""
    def no(message: str) -> None:
        raise Turned(400, "invalid_request_error", message)
    if not headers.get("x-api-key") and not headers.get("authorization", "").startswith("Bearer "):
        raise Turned(401, "authentication_error", "x-api-key header is required")
    if headers.get("anthropic-version") not in VERSIONS:
        no("anthropic-version: header is required" if not headers.get("anthropic-version") else "anthropic-version: is not a valid version")
    if not isinstance(body, dict):
        no("the body should be an object")
    if extra := sorted(set(body) - FIELDS):
        no(f"{extra[0]}: Extra inputs are not permitted")
    for k in ("temperature", "top_p", "top_k"):
        if k in body:
            no(f"{k}: is not supported by this model")
    if not isinstance(body.get("model"), str) or not body["model"].startswith("claude-"):
        raise Turned(404, "not_found_error", f"model: {body.get('model')}")
    if not isinstance(body.get("max_tokens"), int) or not 1 <= body["max_tokens"] <= 128_000:
        no("max_tokens: a number from 1 to 128000 is required")

    def text(content: Any, where: str) -> str:
        blocks = [{"type": "text", "text": content}] if isinstance(content, str) else content
        if not isinstance(blocks, list) or not all(isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str) for b in blocks):
            no(f"{where}: expected a text or a list of text blocks")
        if not all(b["text"].strip() for b in blocks):
            no(f"{where}: text content blocks must be non-empty")
        if any(b.get("cache_control", {"type": "ephemeral"}).get("type") != "ephemeral" for b in blocks):
            no(f"{where}: cache_control.type should be ephemeral")
        return "".join(b["text"] for b in blocks)
    msgs = body.get("messages")
    if not isinstance(msgs, list) or not msgs or not all(isinstance(m, dict) and set(m) == {"role", "content"} for m in msgs):
        no("messages: at least one message with a role and a content is required")
    if any(m["role"] not in ("user", "assistant") for m in msgs):
        no('messages: unexpected role. The Messages API takes "system" as a parameter of its own')
    if msgs[0]["role"] != "user" or msgs[-1]["role"] != "user":
        no("messages: the first and the last message should be the user's")       # (an answer cannot be begun for the model any more)
    how = body.get("output_config") or {}
    if set(how) - {"effort", "format"} or how.get("effort", "low") not in EFFORTS:
        no("output_config: expected effort (low, medium, high, xhigh, max) and format")
    schema = None
    if "format" in how:
        if how["format"].get("type") != "json_schema" or set(how["format"]) != {"type", "schema"}:
            no("output_config.format: expected type json_schema and a schema")
        schema = how["format"]["schema"]
        optional, unions = check_schema(schema)
        if optional > MOST_OPTIONAL or unions > MOST_UNIONS:
            no(f"output_config.format.schema: Schema is too complex: {optional} optional keys (at most {MOST_OPTIONAL}), {unions} unions (at most {MOST_UNIONS})")
    return Ask(body["model"], text(body["system"], "system") if body.get("system") else "",
               [{"role": m["role"], "content": text(m["content"], f"messages.{i}.content")} for i, m in enumerate(msgs)], schema, how.get("effort"),
               body["max_tokens"])


class MessagesAPI:
    """``answer``: gets an ``Ask`` and returns the text, or a stop reason and None."""

    def __init__(self, answer: Callable[[Ask], Awaitable[Any] | Any]):
        self.answer, self.asked, self.turned_down = answer, [], []       # type: ignore[var-annotated]
        self.app = Starlette(routes=[Route("/v1/messages", self.messages, methods=["POST"])])

    async def messages(self, request: Request) -> Response:
        try:
            try:
                body = await request.json()
            except ValueError:
                raise Turned(400, "invalid_request_error", "the body is not JSON") from None
            ask = read(request.headers, body)
        except Turned as t:
            self.turned_down.append(str(t))
            return JSONResponse({"type": "error", "error": {"type": t.kind, "message": str(t)}, "request_id": "req_local"}, status_code=t.status)
        self.asked.append(ask)
        got = self.answer(ask)
        got = await got if inspect.isawaitable(got) else got
        if isinstance(got, Response):         # an error of the service itself
            return got
        text, stop = got if isinstance(got, tuple) else (got, "end_turn")
        if ask.schema is not None and stop == "end_turn":
            try:
                wrong = misfit(json.loads(text), ask.schema)
            except ValueError:
                wrong = "not JSON"
            stop = "schema_enforcement_failed" if wrong else stop
        size = sum(len(m["content"]) for m in ask.messages) // 4
        return JSONResponse({"id": "msg_local", "type": "message", "role": "assistant", "model": ask.model, "stop_reason": stop, "stop_sequence": None,
                             "content": [{"type": "thinking", "thinking": "", "signature": "local"}] + ([{"type": "text", "text": text}] if text else []),
                             "usage": {"input_tokens": size, "cache_creation_input_tokens": 0, "cache_read_input_tokens": len(ask.system) // 4,
                                       "output_tokens": len(text or "") // 4}})
