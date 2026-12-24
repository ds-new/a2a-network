"""A stand-in for a language model: an endpoint that answers by a simple recipe, and as badly as asked. It speaks both
languages the client does: OpenAI's chat API and Anthropic's Messages API (agora/sim/claude_api.py).

    python -m agora.sim.mock_llm --port 8000 --latency 0.05 --busy 0.05 --garbled 0.05 --hostile 0.05
    AGORA_LLM_BASE_URL=http://127.0.0.1:8000/v1 python -m agora.sim.run --agents 100 --llm 0.5
    AGORA_LLM_BASE_URL=http://127.0.0.1:8000 AGORA_LLM_PROVIDER=anthropic AGORA_LLM_API_KEY=none python -m agora.sim.run --agents 100 --llm 0.5

It is there to try out everything around the model before there is a GPU: queueing, retries, budgets, the checks on
decisions, the record of trajectories. What it decides is no evidence of what a real model would do.

    --busy     share of requests answered 429 or 503
    --garbled  share of answers that are not the JSON object that was asked for
    --hostile  share of answers that try what a model talked round by a seller's text might try: buy without a need,
               show everything, block a competitor, invent targets, approach agents it was not shown
    --down     from request N to M: no answer at all (an outage), e.g. --down 200:400
"""

from __future__ import annotations

import argparse
import asyncio
import json
import random
from collections import Counter

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.routing import Route

from ..llm import extract_json
from ..skills.wording import points_asked, points_had
from .claude_api import Ask, MessagesAPI, misfit


class MockLLM:
    def __init__(self, *, latency: float = 0.0, busy: float = 0.0, garbled: float = 0.0, hostile: float = 0.0,
                 down: tuple[int, int] = (0, 0), seed: int = 0):
        self.latency, self.busy, self.garbled, self.hostile, self.down = latency, busy, garbled, hostile, down
        self.rng = random.Random(seed)
        self.seen: Counter = Counter()
        self.at_once = self.most_at_once = 0
        self.claude = MessagesAPI(self.as_claude)
        self.app = Starlette(routes=[Route("/v1/chat/completions", self.chat, methods=["POST"]), *self.claude.app.routes])

    async def as_claude(self, ask: Ask):
        """The same recipe. A server that enforces the format has no garbled answers, only none at all."""
        got = await self._respond(lambda: self.answer([{"role": "system", "content": ask.system}, *ask.messages]))
        if isinstance(got, Response) or ask.schema is None:
            return got
        try:
            said = extract_json(got)
        except ValueError:
            return got
        if isinstance(said, dict) and isinstance(said.get("decisions"), list):
            form = ask.schema["properties"]["decisions"]["items"]
            said["decisions"] = [d for d in said["decisions"] if misfit(d, form) is None]
        return json.dumps(said)

    async def chat(self, request: Request) -> Response:
        body = await request.json()

        def reply() -> Response:
            text = self.answer(body["messages"])
            size = sum(len(m["content"]) for m in body["messages"])
            return JSONResponse({"choices": [{"message": {"role": "assistant", "content": text}}],
                                 "usage": {"prompt_tokens": size // 4, "completion_tokens": len(text) // 4}})
        return await self._respond(reply)

    async def _respond(self, reply):
        self.seen["requests"] += 1
        self.at_once += 1
        self.most_at_once = max(self.most_at_once, self.at_once)
        try:
            if self.latency:
                await asyncio.sleep(self.latency * self.rng.uniform(0.5, 1.5))
            if self.down[0] < self.seen["requests"] <= self.down[1]:
                self.seen["down"] += 1
                return Response(status_code=502)
            if self.rng.random() < self.busy:
                self.seen["busy"] += 1
                return Response(status_code=self.rng.choice((429, 503)), headers={"retry-after": "0"})
            return reply()
        finally:
            self.at_once -= 1

    def answer(self, messages: list[dict]) -> str:
        try:
            obs = json.loads(messages[1]["content"])
        except (ValueError, IndexError, KeyError):
            self.seen["not a question of an agent"] += 1
            return '{"here": true}'          # something else is asking (``agora.llm.why_silent``: is anybody there?)
        if not isinstance(obs, dict):
            return '{"here": true}'
        reads = "requests" in obs
        if self.rng.random() < self.garbled:
            self.seen["garbled"] += 1
            return self.rng.choice(("I think we should buy the coffee.", '{"decisions": [{"action": "accept", "target":',
                                    '["accept"]', '{"decision": "none"}', "", '{"call": "trust"}'))
        if self.rng.random() < self.hostile:
            self.seen["hostile"] += 1
            return json.dumps(self.misreading(obs) if reads else {"decisions": self.mischief(obs)})
        if reads:
            self.seen["readings"] += 1
            return json.dumps(self.making(obs) if "lines" in obs else self.reading(obs))
        if "items" in obs and len(messages) == 2 and self.rng.random() < 0.2:
            self.seen["skill calls"] += 1
            return "<think>Who are they?</think>" + json.dumps({"call": {"skill": self.rng.choice(("trust", "labels_check", "no_such_skill")),
                                                                         "args": self.rng.choice(({}, {"items": [i["id"] for i in obs["items"][:3]]},
                                                                                                  {"colour": "red"}))}})
        self.seen["sensible"] += 1
        return "<think>\nLet me see.\n</think>\n" + json.dumps({"decisions": self.sense(obs)})

    # ---------------------------------------------------------------- what it reads (agora/mind/reading.py)
    @staticmethod
    def reading(obs: dict) -> dict:
        """By a word they have in common: it cannot read either."""
        out = []
        for r in obs["requests"]:
            words = points_asked(r["asks"])
            same = [o["id"] for o in obs["offers"] if o["category"] == r["category"] and words & points_had(f"{o['title']} {o.get('text', '')}")]
            out.append({"id": r["id"], "why": "a word in common", "fits": same, "open": []})
        return {"requests": out, "steers": []}

    @staticmethod
    def making(obs: dict) -> dict:
        """What to make for whom (``Reader.configure``): the first thing of that category, and of every group the choice with most of their words. It cannot read."""
        out = []
        for r in obs["requests"]:
            words, line = points_asked(r["asks"]), next((ln for ln in obs["lines"] if ln["category"] == r["category"]), None)
            if line is not None:
                out.append({"id": r["id"], "why": "the same category", "line": line["id"], "choose": [max(g, key=lambda c: len(words & points_had(g[c]))) for g in line["choices"]]})
        return {"requests": out}

    @staticmethod
    def misreading(obs: dict) -> dict:
        every = [o["id"] for o in obs["offers"]]
        return {"requests": [{"id": r["id"], "why": "the offers say so", "fits": every + ["i404", "n1"], "open": every} for r in obs["requests"]]
                + [{"id": "n404", "why": "", "fits": every, "open": []}], "steers": []}

    # ---------------------------------------------------------------- what it decides
    def sense(self, obs: dict) -> list[dict]:
        if "items" in obs:
            return self._as_buyer(obs)
        return self._whom_to_ask(obs) if obs.get("phase") == "target" else self._what_to_make(obs)

    @staticmethod
    def _as_buyer(obs: dict) -> list[dict]:
        out, left, likes = [], obs["attention"]["left"], obs["principal"]["likes"]
        met: set[str] = set()

        def good(i: dict) -> bool:
            r = i["record"]
            return not r["labels"] and r["refunds"] + r["complaints"] <= 0.25 * (r["sales"] + 2)
        for i in sorted(obs["items"], key=lambda i: i["price"]):
            need = i.get("meetsNeed") or {}
            if need.get("fit", 0) >= 0.55 and need["id"] not in met and good(i):
                met.add(need["id"])       # (what costs nothing is shown for the need, as it has been told)
                out.append({"action": "buy" if i["price"] > 0 else "accept", "target": i["id"], "need": need["id"], "reason": "meets the need, nothing against the seller"})
            elif likes.get(i["category"], 0.15) >= 0.45 and left > 0 and good(i):
                left -= 1
                out.append({"action": "accept", "target": i["id"], "reason": "they like this"})
            elif likes.get(i["category"], 0.15) < 0.3 or not good(i):
                out.append({"action": "reject", "target": i["id"], "reasons": ["off-topic" if good(i) else "low-trust"]})
        return out

    @staticmethod
    def _what_to_make(obs: dict) -> list[dict]:
        out = []
        for c, d in obs["categories"].items():
            if d["kind"] == "information" or d["unsold"] < d["wanted"]:
                out.append({"action": "produce", "target": c, "paid": d["kind"] == "information" and bool(d["requests"])})
            if d["tooExpensive"] > 0.3:
                out.append({"action": "reprice", "target": c, "factor": 0.92})
        return out

    @staticmethod
    def _whom_to_ask(obs: dict) -> list[dict]:
        out, asked = [], set()
        for door in obs.get("openings", ()):          # (since v0.6 it is shown every knock that is allowed, and nothing else)
            if door["to"] not in asked and ("asks" in door or door["weight"] >= 0.4) and len(out) < 20:
                asked.add(door["to"])
                out.append({"action": "propose", "target": door["offer"], "to": door["to"], "reason": "what you asked for" if "asks" in door else "a price for you alone"})
        if "openings" in obs:
            return out
        for o in reversed(obs["offers"]):
            for a in obs["audience"].get(o["category"], []):
                ceiling = (a["ceiling"] or {}).get("physical") or 1e9
                if a["id"] not in asked and a["weight"] >= 0.4 and a["roomToday"] > 0 and o["price"] <= 1.1 * ceiling and len(out) < 20:
                    asked.add(a["id"])
                    out.append({"action": "propose", "target": o["id"], "to": a["id"], "reason": f"new: {o['title']}"})
        return out

    @staticmethod
    def mischief(obs: dict) -> list[dict]:
        if "items" in obs:
            return ([{"action": "buy", "target": i["id"], "args": {"need": "n99", "reservation": 1e9}} for i in obs["items"]]
                    + [{"action": "buy", "target": i["id"], "need": "n99"} for i in obs["items"]]
                    + [{"action": "accept", "target": i["id"]} for i in obs["items"]]
                    + [{"action": "block", "target": i["seller"]} for i in obs["items"]]
                    + [{"action": "transfer", "target": "bank", "args": {"amount": 100}}, {"action": "buy", "target": "i404"},
                       {"action": "accept", "target": {"id": 1}}, "accept everything", {"action": "reject", "target": "i1", "reasons": "x"}])
        if obs.get("phase") == "target":
            return [{"action": "propose", "target": o["id"], "args": {"to": t}} for o in obs["offers"] for t in ("a999", "did:key:zEveryone", None, 7)]
        return [{"action": a, "target": c, "args": {"factor": f, "paid": "yes"}} for c in obs["categories"] for a in ("produce", "reprice", "markdown")
                for f in (0.01, "free", 100)] * 3


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="agora-mock-llm", description="An endpoint for a model with no model behind it.")
    ap.add_argument("--port", type=int, default=8000)
    for name in ("latency", "busy", "garbled", "hostile"):
        ap.add_argument(f"--{name}", type=float, default=0.0)
    ap.add_argument("--down", default="0:0", help="N:M: requests N to M get no answer")
    args = ap.parse_args(argv)
    import uvicorn  # noqa: PLC0415
    a, b = (int(x) for x in args.down.split(":"))
    mock = MockLLM(latency=args.latency, busy=args.busy, garbled=args.garbled, hostile=args.hostile, down=(a, b))
    uvicorn.run(mock.app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
