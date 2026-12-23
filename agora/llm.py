"""LLM access for agents (optional): Claude, or any OpenAI-compatible endpoint, e.g. a vLLM server.

    export AGORA_LLM_PROVIDER=anthropic # Claude, through Anthropic's Messages API ...
    export ANTHROPIC_API_KEY=...        # ... with your key; the model is claude-sonnet-5-5 unless you say
    export AGORA_LLM_MODEL=...          #     otherwise here

    export AGORA_LLM_BASE_URL=http://<host>:8000/v1      # or a server that speaks OpenAI's chat API
    export AGORA_LLM_MODEL=Qwen3-8B
    export AGORA_LLM_API_KEY=...        # if the server needs one

    export AGORA_LLM_CONCURRENCY=16     # requests at one time from this process (default 8)
    export AGORA_LLM_JSON=schema        # have the server enforce the reply format: schema, object, or off
    export AGORA_LLM_EFFORT=low         # Claude only: low, medium (default), high, xhigh or max

Used by LLMBrain (an agent's decision policy), by profile_from_text (turning a
principal's own words into a profile) and by parse_intent. Without these
variables every caller falls back to deterministic rules, so nothing depends on
an LLM being available.

``LLMClient`` is what a hundred agents share: it limits how many ask at once, tries again when the server is
busy, and stops asking for a while when the server is down, so that an outage costs the agents their model
and not their time.
"""

from __future__ import annotations

import asyncio
import json
import os
import random
import re
import time
import weakref
from collections import Counter
from dataclasses import dataclass, replace
from typing import Any, Mapping
from urllib.parse import unquote, urlsplit

try:
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

DEFAULT_KEYWORDS = {
    "coffee": ["coffee", "beans", "espresso", "咖啡"], "books": ["book", "novel", "sci-fi", "科幻", "小说", "书"],
    "electronics": ["earbuds", "keyboard", "ssd", "usb", "耳机", "键盘", "电子"],
    "outdoor": ["tent", "hiking", "trail", "户外", "帐篷", "越野"], "apparel": ["shirt", "jacket", "socks", "衣", "外套"],
    "home": ["mug", "lamp", "pan", "sheets", "家居", "台灯"],
    "ai": ["llm", "gpu", "agent", "模型", "大模型", "算力", "人工智能"],
    "markets": ["rates", "fx", "earnings", "macro", "股", "汇率", "宏观", "金融"],
    "science": ["physics", "biology", "space", "科学", "物理"], "sports": ["football", "nba", "tennis", "sports", "体育", "足球"],
    "cooking": ["recipe", "noodle", "sourdough", "cooking", "菜谱", "做饭", "烹饪"],
    "travel": ["kyoto", "rail", "trek", "travel", "旅行", "旅游"],
}
INFO_CATEGORIES = {"ai", "markets", "science", "sports", "cooking", "travel"}
_DECODER = json.JSONDecoder()
_PRICE = re.compile(r"(?:\$|¥|￥|usd\s*)?\s*(\d+(?:\.\d+)?)\s*(?:元|块|usd|dollars|\$)?", re.I)


CLAUDE = {"base_url": "https://api.anthropic.com", "model": "claude-sonnet-5-5", "key": "ANTHROPIC_API_KEY", "json": "schema",
          "effort": "medium", "timeout_s": 120.0, "max_tokens": 8000}         # (what it thinks counts, too)


def llm_config(env: Mapping[str, str] | None = None) -> dict | None:
    env = (os.environ if env is None else env).get
    base, claude = env("AGORA_LLM_BASE_URL"), env("AGORA_LLM_PROVIDER", "openai") == "anthropic"
    if not base and not claude:
        return None
    return {"provider": "anthropic" if claude else "openai", "base_url": (base or CLAUDE["base_url"]).rstrip("/"),
            "model": env("AGORA_LLM_MODEL") or (CLAUDE["model"] if claude else "default"),
            "api_key": tidy_key(env("AGORA_LLM_API_KEY") or (env(CLAUDE["key"], "") if claude else "")),
            "json": env("AGORA_LLM_JSON") or (CLAUDE["json"] if claude else "off"),
            "effort": env("AGORA_LLM_EFFORT") or CLAUDE["effort"], "concurrency": int(env("AGORA_LLM_CONCURRENCY", "8"))}


MOST_SAID = 200_000          # characters of an answer that are looked at: the last ones (what it thinks comes first)


def extract_json(text: str) -> Any:
    """The first JSON object in a model's answer (it may think aloud first, and may put it in a code block). ValueError if there is none.
    Whatever a server sends, this takes no longer than reading it a few times, and raises nothing else."""
    if not isinstance(text, str):
        raise ValueError("the model's answer is not a text")
    text = text[-MOST_SAID:]
    if (end := text.rfind("</think>")) != -1:
        text = text[end:]
    start, tried = text.find("{"), 0
    while start != -1 and tried < 100:
        try:
            return json.loads(_writable(json.dumps(_DECODER.raw_decode(text, start)[0], ensure_ascii=False)))      # ("\\ud83d" is valid JSON, and half a character)
        except RecursionError:
            break
        except ValueError:
            start, tried = text.find("{", start + 1), tried + 1
    raise ValueError("no JSON object in model output")


def _writable(text: str) -> str:
    """The same text without halves of characters, which can be written nowhere: not into a file, and not into the next question."""
    return text.encode("utf-8", "replace").decode("utf-8")


BEGINNINGS = ("skantapi03", "skantadmin01", "skantoat01", "sksvcacct", "skproj", "skorv1")          # of keys, as ``_bare`` writes them: everybody's begin like that


def _bare(x: str) -> str:
    """Letters and digits only, however else it is written: %2F for /, a dash or a line end after every fourth character."""
    return re.sub(r"[^a-z0-9]", "", unquote(x).casefold())


def tidy_key(key: str) -> str:
    """A key as it is sent: a line end or a space that came along when it was copied out of a file is no part of it. What cannot be sent in a header at all is
    said here, without repeating it, or it would be said (and kept) with every question."""
    key = key.strip()
    if any(not "!" <= c <= "~" for c in key):
        raise ValueError("the API key has characters in it that no key has (a line end, a space, a letter with an accent): was something else copied along?")
    return key


class LLMUnavailable(RuntimeError):
    """The model did not answer (or is not asked for now, because it has not been answering). ``free``: the question has not
    reached it, so it is none of those that one may ask in a day."""

    def __init__(self, why: str, free: bool = False):
        super().__init__(why)
        self.free = free


@dataclass
class Answer:
    """What came back. Without a text: why there is none, whether it makes sense to ask once more, and whether that
    was the model (it cannot or will not answer this) or somebody who does not know what he is asked."""
    text: str | None
    why: str = ""
    again: bool = True
    there: bool = True
    wait: float | None = None        # so long until then, if the server says so
    free: bool = False               # the question has not reached the model


class OpenAIChat:
    """OpenAI's chat API, as vLLM and most others serve it."""

    @staticmethod
    def request(cfg: dict, messages: list[dict], json_mode: str, schema: dict | None, temperature: float, max_tokens: int):
        body: dict[str, Any] = {"model": cfg["model"], "temperature": temperature, "messages": messages, "max_tokens": max_tokens}
        if schema is not None and json_mode == "schema":
            body["response_format"] = {"type": "json_schema", "json_schema": {"name": "reply", "schema": schema}}
        elif schema is not None and json_mode == "object":
            body["response_format"] = {"type": "json_object"}
        return "/chat/completions", {"Authorization": f"Bearer {cfg['api_key']}"} if cfg.get("api_key") else {}, body

    @staticmethod
    def read(d: dict) -> tuple[Answer, dict]:
        text = d["choices"][0]["message"]["content"]
        usage = d.get("usage") if isinstance(d.get("usage"), dict) else {}
        return Answer(text or ""), {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens")}

    @staticmethod
    def minds_the_format(status: int, text: str) -> bool:
        return status == 400


class ClaudeMessages:
    """Anthropic's Messages API (https://platform.claude.com/docs/en/api/messages), without an SDK.

    The format of the answer is enforced by the server (``output_config.format``), and the instructions, which are the
    same for every agent and tick, are kept in its cache. How much the model thinks before it answers is set by ``effort``.
    A temperature is not sent: Claude models from the fifth generation on do not take one."""

    VERSION = "2026-10-21"
    ENDS = {"refusal": ("the model declined to answer", False), "max_tokens": ("the model was still thinking at max_tokens", True),
            "schema_enforcement_failed": ("the answer does not have the format asked for", True),
            "model_context_window_exceeded": ("the question is too long", False)}

    @classmethod
    def request(cls, cfg: dict, messages: list[dict], json_mode: str, schema: dict | None, temperature: float, max_tokens: int):
        system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
        body: dict[str, Any] = {"model": cfg["model"], "max_tokens": max_tokens, "messages": [m for m in messages if m["role"] != "system"]}
        if system:
            body["system"] = [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]
        how: dict[str, Any] = {"effort": cfg["effort"]} if cfg.get("effort") else {}
        if schema is not None and json_mode != "off":
            how["format"] = {"type": "json_schema", "schema": schema}
        if how:
            body["output_config"] = how
        return "/v1/messages", {"x-api-key": cfg.get("api_key") or "", "anthropic-version": cls.VERSION}, body

    @classmethod
    def read(cls, d: dict) -> tuple[Answer, dict]:
        u = d.get("usage") if isinstance(d.get("usage"), dict) else {}
        new, written, read = (int(v) if isinstance(v := u.get(k), (int, float)) and 0 <= v < 1e12 else 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        usage = {"prompt_tokens": new + written + read, "completion_tokens": u.get("output_tokens"), "cache_written_tokens": written,
                 "cache_read_tokens": read}
        if d.get("stop_reason") in cls.ENDS:
            return Answer(None, *cls.ENDS[d["stop_reason"]]), usage
        return Answer([b["text"] for b in d["content"] if b.get("type") == "text"][-1]), usage

    @staticmethod
    def minds_the_format(status: int, text: str) -> bool:      # (a 400 can also mean that the money is used up)
        return status == 400 and any(w in text for w in ("output_config", "schema", "Schema"))


SPEAKS = {"openai": OpenAIChat, "anthropic": ClaudeMessages}


class LLMClient:
    """One endpoint, shared by all agents of a process."""

    def __init__(self, cfg: dict, *, http=None, timeout: float = 60.0, retries: int = 2, max_tokens: int | None = None,
                 trip_after: int = 5, rest_s: float = 60.0, backoff_s: float = 0.5):
        """``trip_after`` failed requests in a row, and nobody asks for ``rest_s`` seconds; then one request finds
        out whether it is back."""
        self.cfg, self.http, self.timeout, self.retries = {**cfg, "api_key": tidy_key(cfg.get("api_key") or "")}, http, timeout, retries
        self.speaks = SPEAKS[cfg.get("provider") or "openai"]
        self.max_tokens = max_tokens or cfg.get("max_tokens") or (CLAUDE["max_tokens"] if self.speaks is ClaudeMessages else 1500)
        self.trip_after, self.rest_s, self.backoff_s = trip_after, rest_s, backoff_s
        self.json_mode = cfg.get("json") or "off"
        self._slots = asyncio.Semaphore(max(1, int(cfg.get("concurrency") or 8)))
        self._alone = asyncio.Lock()
        self._own = None
        self.failures, self.resting_until, self.unsure = 0, 0.0, False       # (unsure: it had stopped answering, and since then nobody has had an answer)
        key = _bare(self.cfg["api_key"])         # what gives it away: eight characters of it with a letter and a digit among them, which no word has; or any twelve
        own = next((key[len(b):] for b in BEGINNINGS if key.startswith(b)), key)
        self._mixed = {p for i in range(len(own) - 7) if re.search("[a-z]", p := own[i:i + 8]) and re.search("[0-9]", p)}
        self._long = {key[i:i + 12] for i in range(len(key) - 11)}
        self.trouble = ""                    # why nobody was there the last time; empty once somebody has answered
        self.stats: Counter = Counter()      # requests, retries, failed, declined, refused_while_down, prompt_tokens, completion_tokens ...
        self.seconds: list[float] = []       # how long the last answers took

    @property
    def down(self) -> bool:
        return time.monotonic() < self.resting_until

    async def chat(self, messages: list[dict], *, temperature: float = 0.2, schema: dict | None = None,
                   timeout: float | None = None) -> str:
        """The text of the model's answer. Raises LLMUnavailable when there is none to be had."""
        self._refuse_while_down()
        async with self._slots:
            limit = timeout or self.timeout
            if not self.unsure:
                return await self._chat(messages, temperature, schema, limit, self.retries)
            since = time.monotonic()
            try:
                async with asyncio.timeout(limit):
                    await self._alone.acquire()         # one finds out, once, and the others wait for what he says
            except TimeoutError:
                raise LLMUnavailable("nobody knows yet whether the model is there again", free=True) from None
            try:
                if self.unsure:
                    return await self._chat(messages, temperature, schema, max(0.001, limit - (time.monotonic() - since)), 0)
            finally:
                self._alone.release()
            return await self._chat(messages, temperature, schema, max(0.001, limit - (time.monotonic() - since)), self.retries)

    def _refuse_while_down(self) -> None:
        if self.down:
            self.stats["refused_while_down"] += 1
            raise LLMUnavailable("the model has not been answering; not asked for now", free=True)

    async def _chat(self, messages: list[dict], temperature: float, schema: dict | None, timeout: float, retries: int) -> str:
        self._refuse_while_down()           # (the others in the queue found out)
        got, free = Answer(None, there=False), True
        try:
            async with asyncio.timeout(timeout):         # (all of it, however often it is tried: a server can keep the line open for as long as it likes)
                for attempt in range(retries + 1):
                    if attempt:
                        self.stats["retries"] += 1
                    t0 = time.monotonic()
                    try:
                        got = await self._once(messages, temperature, schema, timeout)
                    except Exception as exc:  # noqa: BLE001  (the way there, the server, what it says: whatever is broken, there is no answer, and the agent goes on without)
                        got = Answer(None, self._without_key(f"{type(exc).__name__}: {exc}"), there=False, free=isinstance(exc, (httpx.ConnectError, httpx.ConnectTimeout)))
                    free = free and got.free
                    if got.text is not None:
                        self.failures, self.unsure, self.trouble = 0, False, ""
                        self.seconds = [*self.seconds[-999:], time.monotonic() - t0]
                        return got.text
                    if not got.again:
                        break
                    wait = got.wait if got.wait is not None else 0.0 if got.there else self.backoff_s * 2 ** attempt * (0.5 + random.random())
                    if attempt < retries and wait:
                        await asyncio.sleep(wait)
        except TimeoutError:         # (if it has answered before, and only not what was asked, it is there)
            got, free = Answer(None, f"no answer within {timeout:g} s{f' (before that: {got.why})' if got.why else ''}", there=got.there), False
        if got.there:                     # the service is there; it is this question that it has no answer to
            self.failures, self.unsure, self.trouble = 0, False, ""
            self.stats["declined"] += 1
            raise LLMUnavailable(got.why[:250])
        self.failures += 1
        self.stats["failed"] += 1
        self.trouble = got.why[:250]
        if self.failures >= self.trip_after:
            self.resting_until, self.unsure = time.monotonic() + self.rest_s, True
            self.failures = self.trip_after - 1     # after the rest, one more failure is enough
            self.stats["outages"] += 1
        raise LLMUnavailable(got.why[:250], free=free)

    async def _once(self, messages: list[dict], temperature: float, schema: dict | None, timeout: float) -> Answer:
        resp = await self._post(messages, temperature, schema, timeout)
        if resp.status_code < 300:
            return self._read(resp)
        said = self._without_key(resp.content[:100_000].decode("utf-8", "replace"))
        if schema is not None and self.json_mode != "off" and self.speaks.minds_the_format(resp.status_code, said):
            self.json_mode = "off"
            self.stats["json_mode_switched_off"] += 1
            return Answer(None, "the server does not take a response format", there=False, wait=0.0, free=True)
        if (resp.status_code in (408, 409, 425, 429) or resp.status_code >= 500) and resp.headers.get("x-should-retry") != "false":
            after = re.fullmatch(r"[0-9]{1,6}(?:\.[0-9]{1,6})?", resp.headers.get("retry-after", ""))
            return Answer(None, f"HTTP {resp.status_code}", there=False, wait=min(15.0, float(after.group())) if after else None,
                          free=resp.status_code not in (408, 504, 524))         # (these say that somebody in between has waited in vain: the model may well have worked on it)
        return Answer(None, f"HTTP {resp.status_code}: {said}", again=False, there=False, free=True)      # wrong key, wrong model, a prompt that is too long, no money left: asking again does not help

    def _without_key(self, said: str, answer: bool = False) -> str:
        """What a server says, without the key. Some quote it when they do not like it, and some gateways say so in the place of an answer; and what is said here is kept,
        and shown to the model. If a piece of the key is left after it has been taken out (because it is cut off, or written in another way), nothing of it is repeated.
        In an ``answer`` only what cannot be a word counts as a piece: a usual dummy is "sk-no-key-required", and there are locks that need no key, too."""
        key, pieces = self.cfg["api_key"], self._mixed if answer else self._mixed | self._long
        if len(key) >= 4 and (pieces or not answer or len(key) >= 12):
            said = said.replace(key, "[key]")
        bare = _bare(said) if pieces else ""
        return "(it quotes the key)" if any(p in bare for p in pieces) else said

    async def _post(self, messages: list[dict], temperature: float, schema: dict | None, timeout: float):
        path, headers, body = self.speaks.request(self.cfg, messages, self.json_mode, schema, temperature, self.max_tokens)
        content = json.dumps(body, ensure_ascii=False).encode("utf-8", "replace")       # (what cannot be written is no fault of the server's, and no reason not to ask)
        self.stats["requests"] += 1
        if self.http is None and self._own is None:      # (a proxy is for the way out, not for a server on this machine)
            here = (urlsplit(self.cfg["base_url"]).hostname or "").startswith(("127.", "localhost", "::1"))
            self._own = httpx.AsyncClient(trust_env=not here, limits=httpx.Limits(max_connections=int(self.cfg.get("concurrency") or 8) + 4))
        return await (self.http or self._own).post(self.cfg["base_url"] + path, content=content, headers={"content-type": "application/json", **headers}, timeout=timeout)

    async def aclose(self) -> None:
        if self._own is not None:
            await self._own.aclose()
            self._own = None

    def _read(self, resp) -> Answer:
        try:
            got, usage = self.speaks.read(resp.json())
        except (ValueError, KeyError, IndexError, TypeError, AttributeError, RecursionError, OverflowError):
            return Answer(None, "the answer has no message in it", there=False)
        for k, v in usage.items():
            self.stats[k] += int(v) if isinstance(v, (int, float)) and 0 <= v < 1e12 else 0
        if got.text is None:
            return got
        if not isinstance(got.text, str):
            return Answer(None, "the answer is not a text", there=False)
        return replace(got, text=self._without_key(_writable(got.text[-MOST_SAID:]), answer=True))

    def summary(self) -> dict:
        s = sorted(self.seconds)
        return {**{k: int(v) for k, v in self.stats.items()}, "seconds_median": round(s[len(s) // 2], 3) if s else None,
                "seconds_p95": round(s[int(0.95 * (len(s) - 1))], 3) if s else None}


_CLIENTS: "weakref.WeakKeyDictionary[Any, dict]" = weakref.WeakKeyDictionary()   # event loop -> endpoint -> client


def shared_client(cfg: dict) -> LLMClient:
    """The one client this process has for an endpoint (per event loop: that is where its queue lives)."""
    mine = _CLIENTS.setdefault(asyncio.get_running_loop(), {})
    key = tuple(str(cfg.get(k)) for k in ("provider", "base_url", "model", "effort", "json", "api_key"))       # (somebody else's key is somebody else's bill)
    if key not in mine:
        mine[key] = LLMClient(cfg, timeout=CLAUDE["timeout_s"] if cfg.get("provider") == "anthropic" else 60.0)
    return mine[key]


async def why_silent(cfg: dict, timeout: float = 30.0) -> str:
    """Why the model does not answer; "" if it does. One short question, for a program that is about to need it: a wrong key is better heard of now."""
    client = LLMClient(cfg, timeout=timeout)
    try:
        await client.chat([{"role": "user", "content": 'Is somebody there? Say so: {"here": true}'}],
                          schema={"type": "object", "properties": {"here": {"type": "boolean"}}, "required": ["here"], "additionalProperties": False})
        return ""
    except LLMUnavailable as exc:
        return str(exc)
    finally:
        await client.aclose()


async def chat(messages: list[dict], *, cfg: dict | None = None, http=None, timeout: float = 60.0,
               temperature: float = 0.2) -> str:
    cfg = cfg or llm_config()
    if cfg is None:
        raise RuntimeError("no LLM configured")
    client = shared_client(cfg) if http is None else LLMClient(cfg, http=http)
    return await client.chat(messages, temperature=temperature, timeout=timeout)


# ------------------------------------------------------------------ intents


def parse_intent_rules(text: str, keywords: dict[str, list[str]] | None = None) -> dict:
    kw = keywords or DEFAULT_KEYWORDS
    low = text.lower()
    scores = {cat: sum(low.count(w.lower()) for w in words) for cat, words in kw.items()}
    category = max(scores, key=scores.get) if any(scores.values()) else "other"
    prices = [float(m.group(1)) for m in _PRICE.finditer(text) if m.group(1)]
    kind = "information" if category in INFO_CATEGORIES or any(w in low for w in ("report", "报告", "分析", "资讯")) \
        else "physical"
    return {"text": text, "kind": kind, "category": category, "max_price": max(prices) if prices else 50.0}


async def parse_intent(text: str, categories: list[str] | None = None, timeout: float = 20.0) -> dict:
    """LLM-backed parsing with a strict JSON contract; falls back to rules on any failure."""
    cfg = llm_config()
    if cfg is None:
        return parse_intent_rules(text)
    cats = categories or list(DEFAULT_KEYWORDS)
    prompt = ("Extract a purchase or reading intent. Reply with JSON only: "
              '{"kind": "physical"|"information", "category": one of ' + json.dumps(cats) +
              ', "max_price": number in USD}. Request: ' + text)
    try:
        data = extract_json(await chat([{"role": "user", "content": prompt}], cfg=cfg, timeout=timeout,
                                       temperature=0.0))
        if data.get("kind") in ("physical", "information") and data.get("category") in cats:
            return {"text": text, "kind": data["kind"], "category": data["category"],
                    "max_price": float(data.get("max_price") or 50.0)}
    except Exception:  # noqa: BLE001  any failure -> deterministic fallback
        pass
    return parse_intent_rules(text)


# ------------------------------------------------------------------ profiles


async def profile_from_text(text: str, categories: list[str] | None = None, timeout: float = 30.0, **kw):
    """The principal's own words -> UserProfile, via the LLM when configured, else rules."""
    from .mind.profile import UserProfile  # noqa: PLC0415

    cfg = llm_config()
    if cfg is None:
        return UserProfile.from_text(text, **kw)
    cats = categories or list(DEFAULT_KEYWORDS)
    prompt = ("Read what a user says about their tastes and needs. Reply with JSON only: "
              '{"likes": [categories], "dislikes": [categories], "price_max": {category: USD}, '
              '"needs": [{"text": str, "kind": "physical"|"information", "category": str, "max_price": number}]}. '
              f"Categories: {json.dumps(cats)}. Information categories: {json.dumps(sorted(INFO_CATEGORIES))}. "
              f"User: {text}")
    try:
        data = extract_json(await chat([{"role": "user", "content": prompt}], cfg=cfg, timeout=timeout,
                                       temperature=0.0))
        prof = UserProfile(**kw)
        for c in data.get("likes", []):
            if c in cats:
                prof.likes[c] = 0.8
                prof.stated_likes.add(c)
        prof.dislikes = {c for c in data.get("dislikes", []) if c in cats}
        prof.price_max = {c: float(p) for c, p in (data.get("price_max") or {}).items() if c in cats}
        for n in data.get("needs", []):
            if n.get("category") in cats and n.get("kind") in ("physical", "information"):
                prof.add_need(text=n.get("text", text), kind=n["kind"], category=n["category"],
                              max_price=float(n.get("max_price") or prof.price_ceiling(n["kind"], n["category"])))
        return prof
    except Exception:  # noqa: BLE001
        return UserProfile.from_text(text, **kw)
