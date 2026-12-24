"""A model at the other end of a queue: a question waits here until somebody who can ask the model brings the answer.

What for: to try a model this program has no key for. All else is as it is with one: the same client, the same requests (held to the
rules of the Messages API by agora/sim/claude_api.py), the same checks on what comes back. Whatever has been answered is written down,
so an experiment can be run again by anybody, without the model: the same questions get the same answers.

    relay = Relay(Path("answers.jsonl"))
    await relay.serve(8111)                 # where the answers are brought to; not needed if all are known
    client = relay.client()                 # an LLMClient, for World(SimConfig(llm_client=...)) or LLMBrain(client=...)

Whoever brings them (a program, a person, or an agent with that model behind it) does so in batches:

    python -m agora.sim.relay --ports 8111 8112 --as w1                          # prints the next questions
    python -m agora.sim.relay --ports 8111 8112 --as w1 --answers answers.json   # hands in {"8111-7": {...}, ...}, prints the next
    python -m agora.sim.relay --ports 8111 8112 --as w1 --answers answers.json --last    # ... and takes no more
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from ..llm import LLMClient, httpx
from .claude_api import Ask, MessagesAPI, misfit

GONE_AFTER_S = 900.0         # a worker not heard of for this long will not come back: his questions go to somebody else


def key_of(ask: Ask) -> str:
    return hashlib.sha256(json.dumps([ask.system, ask.messages, ask.schema], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:32]


@dataclass
class Question:
    n: int
    key: str
    ask: Ask
    text: str | None = None
    by: str | None = None              # who has it, and since when
    since: float = 0.0
    tries: int = 0
    done: asyncio.Future = field(default_factory=lambda: asyncio.get_running_loop().create_future())


class Relay:
    """``wait``: a question nobody has answered yet waits for its answer. Otherwise it is turned away for now, which leaves the agent to
    its rules, and kept in ``open``: ``answered()`` waits until somebody has seen to all of them, and then the same can be run again."""

    def __init__(self, path: Path | None = None, *, wait: bool = True, gone_after: float = GONE_AFTER_S):
        self.path, self.wait, self.gone_after = path, wait, gone_after
        self.known: dict[str, str] = {}
        self.open: dict[int, Question] = {}
        self.queue: list[Question] = []            # asked, and not told the answer yet: in the order of asking
        self.heard: dict[str, float] = {}
        self.stats: Counter = Counter()
        self._n, self._releasing, self._news, self._server = 0, None, asyncio.Event(), None
        self.owner: dict[str, str] = {}            # a conversation goes on with the one it began with
        self._prompts: set[str] = set()            # the system prompts that are in the file already
        if path is not None and path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue      # (the last line of a file that was killed while it was written: what it was to say is asked again)
                if "key" in rec:
                    self.known[rec["key"]] = rec["text"]
                else:
                    self._prompts.add(rec["prompt"])
        self.api = MessagesAPI(self.answer)
        self.app = Starlette(routes=[*self.api.app.routes, Route("/work", self.work, methods=["POST"])])

    def client(self, model: str = "claude-sonnet-5-5", **kw) -> LLMClient:
        cfg = {"provider": "anthropic", "base_url": "http://relay", "model": model, "api_key": "none", "json": "schema", "concurrency": 512}
        return LLMClient(cfg, http=httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app)), timeout=86_400.0, **kw)

    # ------------------------------------------------------------ those who ask
    async def answer(self, ask: Ask):
        key = key_of(ask)
        text = self.known.get(key)
        self.stats["known" if text is not None else "new"] += 1
        if text is None and not self.wait:
            if all(q.key != key for q in self.open.values()):
                self._ask(key, ask)
            return None, "refusal"
        q = self._ask(key, ask, text)
        self.queue.append(q)
        if self._releasing is None or self._releasing.done():
            self._releasing = asyncio.create_task(self._release())
        return await q.done

    def _ask(self, key: str, ask: Ask, text: str | None = None) -> Question:
        self._n += 1
        q = Question(self._n, key, ask, text)
        if text is None:
            self.open[q.n] = q
        return q

    async def _release(self) -> None:
        """Answers go out together, in the order of the questions, when nobody in this process has anything else to do. So who was quick
        makes no difference: with the same answers, a world takes the same course."""
        while self.queue:
            await quiet()
            if all(q.text is not None for q in self.queue):
                batch, self.queue = self.queue, []
                for q in batch:
                    q.done.set_result(q.text)
            else:
                self._news.clear()
                await self._news.wait()

    async def answered(self) -> None:
        while self.open:
            self._news.clear()
            await self._news.wait()

    # ------------------------------------------------------------ those who bring the answers
    async def work(self, request: Request) -> JSONResponse:
        """{"as": name, "model": what it is, "answers": {n: object}, "most": 8, "chars": 18000} -> {"wrong": {n: why}, "questions": [...]}
        ``most`` 0: this is the last that is heard of him. What he holds and has not answered, and the conversations he began, are for the others."""
        d = await request.json()
        who, now = str(d.get("as") or "?"), time.monotonic()
        self.heard[who] = now
        leaves = int(d.get("most", 8)) <= 0
        wrong = {}
        for n, said in (d.get("answers") or {}).items():
            q = self.open.get(int(n))
            if q is None:
                continue
            why = misfit(said, q.ask.schema) if q.ask.schema is not None else None
            if why:
                q.tries += 1
                self.stats["wrong format"] += 1
                if q.tries < 3:
                    wrong[n] = why
                    continue
            self._take(q, json.dumps(said, ensure_ascii=False), who, str(d.get("model") or ""))
        if leaves:
            for q in self.open.values():
                q.by = None if q.by == who else q.by
            self.owner = {talk: w for talk, w in self.owner.items() if w != who}
            del self.heard[who]
            return JSONResponse({"wrong": wrong, "questions": [], "open": len(self.open)})
        given, size = [], 0
        for q in self.open.values():
            talk = key_of(Ask("", q.ask.system, q.ask.messages[:1], None, None, 0))
            other = q.by or self.owner.get(talk)
            if other not in (None, who) and now - self.heard.get(other, 0.0) < self.gone_after:
                continue
            n = sum(len(m["content"]) for m in q.ask.messages)
            if str(q.n) in wrong or len(given) >= int(d.get("most", 8)) or (given and size + n > int(d.get("chars", 18_000))):
                continue       # (what he had already and has not answered comes again: he has overlooked it)
            q.by, q.since, self.owner[talk] = who, now, who
            size += n
            given.append({"n": q.n, "system": q.ask.system, "messages": q.ask.messages, "schema": q.ask.schema})
        return JSONResponse({"wrong": wrong, "questions": given, "open": len(self.open)})

    def _take(self, q: Question, text: str, who: str, model: str) -> None:
        self.known[q.key] = text
        for same in [o for o in self.open.values() if o.key == q.key]:      # (asked twice, answered once)
            del self.open[same.n]
            same.text = text
        self.stats["answered"] += 1
        if self.path is not None:
            name = "S-" + hashlib.sha256(q.ask.system.encode()).hexdigest()[:4]       # (as the worker saw it named)
            with open(self.path, "a", encoding="utf-8") as f:
                if name not in self._prompts:      # what the model was told to be, once: without it nobody can tell what an answer answers
                    self._prompts.add(name)
                    f.write(json.dumps({"prompt": name, "system": q.ask.system}, ensure_ascii=False) + "\n")
                f.write(json.dumps({"key": q.key, "by": who, "model": model, "seconds": round(time.monotonic() - q.since, 1),
                                    "chars": [len(q.ask.system), sum(len(m["content"]) for m in q.ask.messages), len(text)],
                                    "prompt": name, "asked": q.ask.messages, "text": text}, ensure_ascii=False) + "\n")
        self._news.set()

    async def serve(self, port: int) -> None:
        import uvicorn  # noqa: PLC0415
        self._server = uvicorn.Server(uvicorn.Config(self.app, host="127.0.0.1", port=port, log_level="warning", loop="asyncio"))
        self._serving = asyncio.create_task(self._server.serve())
        while not self._server.started:
            await asyncio.sleep(0.05)

    async def close(self) -> None:
        if self._server is not None:
            self._server.should_exit = True
            await self._serving


async def quiet() -> None:
    """Until nobody else on this event loop has anything to do (but wait for something from outside)."""
    loop = asyncio.get_running_loop()
    while True:
        await asyncio.sleep(0)
        if not getattr(loop, "_ready", None):
            return


# ---------------------------------------------------------------- the one who brings the answers


def show(questions: list[tuple[str, dict]], seen: dict[str, str]) -> str:
    """The batch as a text. A system prompt or a format that this worker has had before is only named, and of a conversation that goes on only what
    is new is printed, with the name of the question it goes on from: several of his conversations can look the same at that point."""
    def name(kind: str, text: str) -> tuple[str, bool]:
        h = kind + hashlib.sha256(text.encode()).hexdigest()[:4]
        new = h not in seen
        seen[h] = kind
        return h, new
    out = []
    for qid, q in questions:
        form = json.dumps(q["schema"], ensure_ascii=False) if q["schema"] else "any text"
        (s, s_new), (f, f_new) = name("S-", q["system"]), name("F-", form)
        if s_new:
            out.append(f"##### SYSTEM PROMPT {s}\n{q['system']}")
        if f_new:
            out.append(f"##### JSON SCHEMA {f} (the answer must have this format)\n{form}")
        talk = "talk " + hashlib.sha256((q["system"] + q["messages"][0]["content"]).encode()).hexdigest()[:12]
        had = int(seen.get(talk, 0)) if int(seen.get(talk, 0)) < len(q["messages"]) else 0
        before = seen.get("at " + talk, "what you were asked before") if had else ""
        msgs, seen[talk], seen["at " + talk] = q["messages"][had:], str(len(q["messages"])), f"QUESTION {qid}"
        out.append(f"##### QUESTION {qid} (system prompt {s}, schema {f}{f', goes on from {before}: its conversation, and now' if had else ''})\n"
                   + "\n".join(f"[{m['role']}] {m['content']}" for m in msgs))
    return "\n\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-relay", description="Bring answers to questions that wait for a model, and get the next ones.")
    ap.add_argument("--ports", type=int, nargs="+", required=True)
    ap.add_argument("--as", dest="who", required=True, metavar="NAME")
    ap.add_argument("--model", default="", help="which model answers (for the record)")
    ap.add_argument("--answers", type=Path, metavar="FILE", help='{"<question>": {the answer}, ...}')
    ap.add_argument("--state", type=Path, metavar="FILE", help="where to remember what this worker has seen (default: next to the answers)")
    ap.add_argument("--most", type=int, default=8)
    ap.add_argument("--chars", type=int, default=18_000)
    ap.add_argument("--wait", type=float, default=540.0, help="seconds to wait for questions")
    ap.add_argument("--last", action="store_true", help="hand the answers in and take no more questions (who takes some and leaves keeps the others waiting for them)")
    args = ap.parse_args(argv)
    state = args.state or Path(f"relay-{args.who}.json")
    seen = json.loads(state.read_text()) if state.exists() else {}
    said: dict[str, dict[str, Any]] = {}
    for qid, a in (json.loads(args.answers.read_text(encoding="utf-8")) if args.answers else {}).items():
        port, _, n = qid.partition("-")
        said.setdefault(port, {})[n] = a
    until, alive = time.monotonic() + args.wait, True
    got: list[tuple[str, dict]] = []
    if args.last:
        reached, taken = [], 0
        for port in args.ports:
            try:
                r = httpx.post(f"http://127.0.0.1:{port}/work", timeout=60, trust_env=False, json={"as": args.who, "model": args.model, "answers": said.pop(str(port), {}), "most": 0}).json()
            except httpx.HTTPError:
                continue
            reached.append(port)
            taken += len(said.get(str(port), {}))
            for n, why in r["wrong"].items():
                print(f"!!!!! {port}-{n} was not taken: {why}. It stays open for somebody else.")
        if not reached:
            print(f"NOBODY ANSWERS on {', '.join(map(str, args.ports))}: nothing was handed in. Check the ports; your answers are still in the file.")
            return 1
        if said:      # answers for a port that was not asked, or that nobody listens on: they would be lost without a word
            print(f"!!!!! NOT HANDED IN: answers for port(s) {', '.join(sorted(said))}, which are not among --ports {', '.join(map(str, args.ports))}.")
            return 1
        print("HANDED IN. No more questions for you.")
        return 0
    while alive and not got:
        alive = False
        for port in args.ports:
            size = sum(sum(len(m["content"]) for m in q["messages"]) for _, q in got)
            # "most 0" means "this is the last that is heard of him": with a full batch the others are not asked at all, instead of being
            # told that he leaves (before v0.7 the first port that filled him up had his questions given to others while he worked on them)
            if len(got) >= args.most and not said.get(str(port)):
                continue
            try:
                r = httpx.post(f"http://127.0.0.1:{port}/work", timeout=60, trust_env=False,
                               json={"as": args.who, "model": args.model, "answers": said.pop(str(port), {}), "most": max(1, args.most - len(got)),
                                     "chars": max(1, args.chars - size)}).json()
            except httpx.HTTPError:
                continue
            alive = True
            for n, why in r["wrong"].items():
                print(f"!!!!! {port}-{n} was not taken: {why}. Hand it in again with the next answers.")
            got += [(f"{port}-{q['n']}", q) for q in r["questions"]] if len(got) < args.most else []
        if alive and not got:
            if time.monotonic() > until:
                print("NO QUESTIONS YET. Run the same command again (without --answers).")
                return 0
            time.sleep(1.0)
    if not alive:
        print("FINISHED: nobody asks any more.")
        return 0
    print(show(got, seen))
    print(f"\n##### {len(got)} questions: " + ", ".join(q for q, _ in got))
    state.write_text(json.dumps(seen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
