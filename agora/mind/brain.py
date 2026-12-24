"""Brains: the policy that turns what an agent observes into what it does.

``LLMBrain`` runs a JSON ReAct loop against a language model (Claude, or any
OpenAI-compatible one): on each step the model either calls one of the agent's skills,
``{"call": {"skill": "x_rank", "args": {...}}}``, or returns decisions,
``{"decisions": [{"action": "reject", "target": "<id>", "reasons": ["too-expensive"], "reason": "..."}]}``.
Decisions are validated against what the agent actually observed and is allowed
to do. Anything the model leaves undecided, or any failure, goes to the rule
brain, so an LLM outage degrades quality, never safety.

With ``shadow`` the model looks on: it is asked the same and its decisions are checked and recorded in the same way, next to
what the rules did, and the rules are what is carried out. That is how to find out what a model is good for before it is let loose.

What the model is given has a size (``max_items``: the rest goes to the rules), and what it may use has one too
(``max_steps`` calls for one decision, ``calls_per_day`` in all). With ``log`` set, every such conversation is
kept together with what came of it (agora/mind/trajectory.py): that is data to train the next model with.
"""

from __future__ import annotations

import json
import re
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Any, Iterable, Protocol

from .. import clock
from ..llm import LLMClient, LLMUnavailable, extract_json, llm_config, shared_client
from .skills import SkillRegistry


@dataclass
class Decision:
    action: str
    target: str | None = None
    args: dict = field(default_factory=dict)
    reason: str = ""
    by: str = "rule"

    def brief(self) -> dict:
        return {"action": self.action, "target": self.target, "reason": self.reason, "by": self.by,
                **({"args": self.args} if self.args else {})}


class Brain(Protocol):
    async def decide(self, agent, observation: dict) -> list[Decision]: ...


DECISION_SCHEMA = (
    'Reply with ONE JSON object and nothing else. Either call a skill: '
    '{"call": {"skill": "<name>", "args": {...}}} '
    'or finish with decisions: {"decisions": [{"action": "<action>", "target": "<id>", <what else the action takes>, '
    '"reason": "<one short sentence>"}]}.'
)
KINDS = {"items": {"type": "array", "items": {"type": "string"}}, "dids": {"type": "array", "items": {"type": "string"}},
         "k": {"type": "integer"}, "explore": {"type": "boolean"}, "paid": {"type": "boolean"}, "factor": {"type": "number"},
         "price": {"type": "number"}}


def reply_schema(actions: Iterable[str], takes: Iterable[str], skills: SkillRegistry, reasons: Iterable[str] = ()) -> dict:
    """What a reply looks like, for servers that hold a model to it. It is the same for all agents of a kind and at every tick
    (servers work a schema out once and keep it), and uses only what all of them understand: every key by name, what has
    to be there first, no limits on numbers or lengths."""
    def record(keys: dict, required: list[str]) -> dict:
        return {"type": "object", "properties": keys, "required": required, "additionalProperties": False}
    params = sorted({p for s in skills.describe() for p in s["params"]})
    more = {k: KINDS.get(k, {"type": "string"}) for k in takes}
    if reasons:
        more["reasons"] = {"type": "array", "items": {"type": "string", "enum": list(reasons)}}
    call = record({"skill": {"type": "string", "enum": skills.names()}, "args": record({p: KINDS.get(p, {"type": "string"}) for p in params}, [])},
                  ["skill", "args"])
    decision = record({"action": {"type": "string", "enum": list(actions)}, "target": {"type": "string"}, **more, "reason": {"type": "string"}},
                      ["action", "target"])
    return record({**({"call": call} if skills.names() else {}), "decisions": {"type": "array", "items": decision}}, [])


class ShortNames:
    """Offers, agents and needs have ids of 15 to 71 characters, which a model has to read many times and copy out
    without a mistake. It gets i1, a7 and n2 instead. Both ways are exact; what is not an id stays as it is."""

    LONG = re.compile(r"(did:key:z[1-9A-HJ-NP-Za-km-z]{40,60})|(sha256:[0-9a-f]{64}|[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})"
                      r"|(need-[0-9a-f]{6,40})")

    def __init__(self) -> None:
        self.short: dict[str, str] = {}
        self.long: dict[str, str] = {}
        self._n = [0, 0, 0]

    def shorten(self, x: Any) -> Any:
        if isinstance(x, str):
            return self._name(x)
        if isinstance(x, dict):
            return {self._name(k) if isinstance(k, str) else k: self.shorten(v) for k, v in x.items()}
        return [self.shorten(v) for v in x] if isinstance(x, (list, tuple, set)) else x

    def restore(self, x: Any) -> Any:
        if isinstance(x, str):
            return self.long.get(x, x)
        if isinstance(x, dict):
            return {self.restore(k): self.restore(v) for k, v in x.items()}
        return [self.restore(v) for v in x] if isinstance(x, list) else x

    def _name(self, s: str) -> str:
        if s in self.short:
            return self.short[s]
        m = self.LONG.fullmatch(s)
        if m is None:
            return s
        kind = m.lastindex - 1
        self._n[kind] += 1
        self.short[s] = name = f"{'ain'[kind]}{self._n[kind]}"
        self.long[name] = s
        return name


LOOKING_ON: ContextVar[bool] = ContextVar("looking_on", default=False)       # nothing that is done now may leave a trace in the agent
AGAIN = "That was not one JSON object of the form described. Reply with that JSON object and nothing else."
MAX_DECISIONS = 100


class LLMBrain:
    def __init__(self, fallback: Brain, *, cfg: dict | None = None, max_steps: int = 4, timeout: float | None = None,
                 http=None, client: LLMClient | None = None, max_items: int = 24, calls_per_day: int | None = None,
                 log=None, shadow: bool = False):
        self.fallback, self.shadow = fallback, shadow
        self.cfg = cfg or llm_config() or (client.cfg if client is not None else None)
        self.max_steps, self.timeout, self.http = max_steps, timeout, http
        self.max_items, self.calls_per_day, self.log = max_items, calls_per_day, log
        self._client = client
        self._calls = (0, 0)     # (day, calls made)

    @property
    def enabled(self) -> bool:
        return self.cfg is not None

    @property
    def client(self) -> LLMClient:
        if self._client is None:
            self._client = LLMClient(self.cfg, http=self.http) if self.http is not None else shared_client(self.cfg)
        return self._client

    def _may_call(self) -> bool:
        day = int(clock.now() // 86400)
        n = self._calls[1] if self._calls[0] == day else 0
        self._calls = (day, n)
        return self.calls_per_day is None or n < self.calls_per_day

    async def _ask(self, agent, messages: list[dict]) -> str:
        if not self._may_call():
            raise ValueError("today's calls to the model are used up")
        self._calls = (self._calls[0], self._calls[1] + 1)
        agent.metrics.inc("llm_calls")
        try:
            content = await self.client.chat(messages, schema=agent.llm_reply_schema(), timeout=self.timeout)
        except LLMUnavailable as exc:
            self._calls = (self._calls[0], self._calls[1] - exc.free)
            raise
        messages.append({"role": "assistant", "content": content})
        return content

    async def decide(self, agent, obs: dict) -> list[Decision]:
        if not self.enabled or not self._may_call():
            return await self.fallback.decide(agent, obs)
        # the legwork is done by the rules in any case (search for what is needed, count what is in demand): what
        # the model is for is the decision
        early = await self.fallback.gather(agent, obs) if hasattr(self.fallback, "gather") else []
        if hasattr(agent, "llm_prepare"):
            await agent.llm_prepare(obs)       # (what the model is to see and takes a question to somebody else first)
        if not agent.llm_worth_asking(obs):
            return early + await self.fallback.decide(agent, obs)
        if self.shadow:
            looks_at = {k: list(v) if isinstance(v, list) else v for k, v in obs.items()}     # (what it finds is not for the rules)
            done = early + await self.fallback.decide(agent, obs)
            since = LOOKING_ON.set(True)
            try:
                self._keep(agent, looks_at, *await self._consult(agent, looks_at), instead=done)
            finally:
                LOOKING_ON.reset(since)
            return done
        messages, parsed, decisions = await self._consult(agent, obs)
        self._keep(agent, obs, messages, parsed, decisions)
        if decisions is None:
            return early + await self.fallback.decide(agent, obs)
        for d in decisions:
            d.by = "llm"
        agent.metrics.inc("llm_decisions", len(decisions))
        covered = {d.target for d in decisions if d.target} | {d.args["need"] for d in decisions if d.args.get("need")}
        used = sum(d.action == "accept" for d in decisions)
        rest = await self.fallback.decide(agent, {**obs, "exclude": covered, "attention_used": used, "model": True})
        return early + decisions + [d for d in rest if d.target not in covered]

    async def _consult(self, agent, obs: dict) -> tuple[list[dict], list[Decision], list[Decision] | None]:
        """The conversation, what the model decided, and what is left of it after the checks (None: it came to no decision)."""
        names = ShortNames()
        messages = [{"role": "system", "content": agent.llm_system_prompt() + "\n\n" + DECISION_SCHEMA},
                    {"role": "user", "content": json.dumps(names.shorten(agent.llm_observation(obs, self.max_items)),
                                                           ensure_ascii=False)}]
        parsed: list[Decision] = []
        decisions: list[Decision] | None = None
        misread = 0
        try:
            for step in range(self.max_steps):
                try:
                    data = extract_json(await self._ask(agent, messages))
                    if not isinstance(data.get("call"), dict) and not isinstance(data.get("decisions"), list):
                        raise ValueError("model returned neither a call nor decisions")
                except ValueError:
                    misread += 1
                    if misread > 1 or step == self.max_steps - 1:
                        raise
                    messages.append({"role": "user", "content": AGAIN})
                    continue
                if isinstance(data.get("call"), dict):
                    result = await self._skill(agent, names.restore(data["call"]), obs)
                    messages.append({"role": "user", "content": "SKILL_RESULT " + json.dumps(
                        names.shorten(result), ensure_ascii=False, default=str)[:6000]})
                    continue
                parsed = [self._parse(names.restore(d)) for d in data["decisions"][:MAX_DECISIONS] if isinstance(d, dict)]
                decisions = await agent.validate_decisions(parsed, obs)
                break
            else:
                raise ValueError("no decisions within the step budget")
        except Exception as exc:  # noqa: BLE001  whatever went wrong with the model, the agent goes on by its rules
            agent.metrics.inc("llm_fallbacks")
            agent.memory.record("llm_fallback", error=str(exc)[:120])
        return messages, parsed, decisions

    async def _skill(self, agent, call: dict, obs: dict) -> Any:
        """What a skill said. A call that makes no sense gets an answer too: that it made none."""
        args, name = call.get("args"), str(call.get("skill", ""))
        name = name if agent.skills.has(name) else name.lower()
        if self.shadow and agent.skills.asks_others(name):
            return {"error": "you are only looking on: decide by what is known already"}
        try:
            return await agent.llm_skill_call(name, dict(args) if isinstance(args, dict) else {}, obs)
        except Exception as exc:  # noqa: BLE001
            return {"error": f"{type(exc).__name__}: {exc}"[:200]}

    def _keep(self, agent, obs: dict, messages: list[dict], parsed: list[Decision], decisions: list[Decision] | None,
              instead: list[Decision] | None = None) -> None:
        if self.log is not None:
            self.log.add(agent=agent.did, drive=agent.llm_drive, phase=obs.get("phase"), messages=messages, decisions=parsed,
                         kept={id(d) for d in decisions or ()}, calls=sum(m["role"] == "assistant" for m in messages),
                         fallback=decisions is None, instead=instead)

    def outcome(self, agent, action: str, target: str, what: str, value: float, to: str | None = None) -> None:
        """What came of a decision, for the record."""
        if self.log is not None:
            self.log.outcome(agent.did, action, target, what, value, to)

    ARGS = {"need": str, "to": str, "factor": (int, float), "price": (int, float), "paid": bool}     # all that a model has a say in

    @classmethod
    def _parse(cls, d: dict[str, Any]) -> Decision:
        """A decision as the model wrote it, reduced to what a decision consists of. (The code that carries decisions
        out should not have to expect a list where a name belongs, nor settings the model was never offered. Up to Claude 5.5, a name out of
        a list that the server holds the model to can come back with other capitals, says its documentation.)"""
        given = {**d, **d["args"]} if isinstance(d.get("args"), dict) else d
        args = {k: given[k] for k, kind in cls.ARGS.items() if isinstance(given.get(k), kind)}
        reasons = d.get("reasons", given.get("reasons"))
        if isinstance(reasons, (list, tuple)):
            args["reasons"] = [str(r).lower() for r in reasons][:8]
        target = d.get("target")
        return Decision(action=str(d.get("action", "")).lower(), target=target if isinstance(target, str) else None, args=args,
                        reason=str(d.get("reason", ""))[:300])
