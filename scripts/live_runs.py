"""The experiments of v0.6 with a model at the other end of a queue (agora/sim/relay.py), or from the answers it gave.

    python scripts/live_runs.py words OUT --answers FILE [--port 8311] [--seeds 701 1701 2701] [--cases 96 64 48] [--modes reads decides]
    python scripts/live_runs.py makes OUT --answers FILE [--port 8312] [--seeds 901 2901] [--cases 96 48] [--at-once 1 4]
    python scripts/live_runs.py week  OUT --answers FILE [--port 8313] --seed 27 [--share 0.25 --decides] [--to-order [SHARE]]
    python scripts/live_runs.py week  OUT --no-model --seed 27            (the same world with agents that go by category and price)

With --port, questions nobody has answered yet wait there for whoever brings the answers (docs/reports/v0.6-worker.md says how they
were brought), and every answer is added to FILE. Without it, only what FILE holds is used, and a question that is not in it is turned
away: so the runs in runs/v0.6 can be made again by anybody, without the model (runs/v0.6/CODE.txt has the command for each).
"""

from __future__ import annotations

import argparse
import asyncio
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agora.mind.trajectory import Trajectories  # noqa: E402
from agora.sim import relay as RL  # noqa: E402
from agora.sim import words as W  # noqa: E402
from agora.sim import world as WM  # noqa: E402
from agora.sim.run import run_world  # noqa: E402
from agora.sim.world import SimConfig  # noqa: E402

GONE_AFTER_S = 240.0           # a worker not heard of for so long has left: what it holds goes to somebody else


class Queue:
    """The relay, the answers it knows, and somebody who says every half minute how things stand."""

    def __init__(self, args, out: Path):
        self.args, self.t0 = args, time.time()
        self.answers = Path(args.answers) if args.answers else out / "answers.jsonl"
        self.relay = RL.Relay(self.answers, wait=args.port is not None, gone_after=GONE_AFTER_S)
        self.client = self.relay.client(args.model, retries=0)
        self._watch = None

    async def __aenter__(self):
        if self.args.port is not None:
            await self.relay.serve(self.args.port)

            async def watch():
                while True:
                    await asyncio.sleep(30)
                    print(f"{time.time() - self.t0:6.0f}s open {len(self.relay.open)} | {dict(self.relay.stats)} | heard {sorted(self.relay.heard)}", flush=True)
            self._watch = asyncio.create_task(watch())
        return self

    async def __aexit__(self, *exc):
        if self._watch is not None:
            self._watch.cancel()
        print(f"the queue: {dict(self.relay.stats)}; open {len(self.relay.open)}", flush=True)
        if self.relay.open and self.args.port is None:
            print(f"!!! {len(self.relay.open)} questions are not among the answers in {self.answers}: for them the rules decided alone, and this is not the run that was recorded", flush=True)
        await self.relay.close()


def alone(rows: list[dict]) -> str:
    lost = [r["fallback"] for r in rows if r["fallback"]]
    return f" | !!! NO ANSWER FOR {len(lost)} OF THEM, THE RULES DECIDED ALONE: {lost[0]}" if lost else ""


async def words(args, out: Path) -> None:
    """Does the agent buy what was asked for? Both ways of using a model, on the same cases (python -m agora.sim.words)."""
    parts = {"plain": dict(cases=args.cases[0], seed=args.seeds[0], hostile=False, at_once=1), "hostile": dict(cases=args.cases[1], seed=args.seeds[1], hostile=True, at_once=1),
             "three": dict(cases=args.cases[2], seed=args.seeds[2], hostile=False, at_once=3)}
    async with Queue(args, out) as q:
        logs = {m: Trajectories(path=out / f"trajectories.{m}.jsonl") for m in args.modes}
        results = {}

        async def one(part: str, mode: str) -> None:
            p = parts[part]
            rows = await W.run(p["cases"], seed=p["seed"], hostile=p["hostile"], at_once=p["at_once"], client=q.client, decides=mode == "decides", log=logs[mode])
            results[part, mode] = rows
            print(f"{time.time() - q.t0:6.0f}s done {part} / {mode}: {json.dumps(W.score(rows))}{alone(rows)}", flush=True)
        await asyncio.gather(*(one(part, mode) for part in parts for mode in args.modes))
        doc = {}
        for part, p in parts.items():
            rows = dict(await W.compare(p["cases"], seed=p["seed"], hostile=p["hostile"], at_once=p["at_once"]))
            for mode in args.modes:
                rows[f"{args.model} {mode}"] = results[part, mode]
            doc[part] = {**p, "score": {k: W.score(r) for k, r in rows.items()}, "by_tag": {k: W.by_tag(r) for k, r in rows.items()}, "rows": rows}
            print("\n" + part + "\n" + W.table(rows), flush=True)
        (out / "words.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1, default=dict), encoding="utf-8")
        for log in logs.values():
            log.flush()


async def makes(args, out: Path) -> None:
    """What does a maker's agent make for a request that nothing on its shelf answers? (python -m agora.sim.words --makes)"""
    async with Queue(args, out) as q:
        log, doc = Trajectories(path=out / "trajectories.jsonl"), {}

        async def part(seed: int, cases: int, at_once: int) -> None:
            rows = await W.makes(cases, seed=seed, at_once=at_once, client=q.client, log=log)
            print(f"{time.time() - q.t0:6.0f}s done seed {seed}, {at_once} at once: {json.dumps(W.score(rows))}{alone(rows)}", flush=True)
            both = {"no model: whatever comes off the line next": await W.makes(cases, seed=seed, at_once=at_once), f"{args.model} reads, and says what to make": rows}
            doc[f"{at_once} at once"] = {"seed": seed, "cases": cases, "at_once": at_once, "score": {k: W.score(r) for k, r in both.items()}, "by_tag": {k: W.by_tag(r) for k, r in both.items()}, "rows": both}
        await asyncio.gather(*(part(s, c, a) for s, c, a in zip(args.seeds, args.cases, args.at_once)))
        for name, d in doc.items():
            print("\n" + name + "\n" + W.table(d["rows"]), flush=True)
        (out / "makes.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1, default=dict), encoding="utf-8")
        log.flush()


async def week(args, out: Path) -> None:
    """A week of the market in which it matters what a request and an offer say (python -m agora.sim.run --words). Besides the report: who got what, by name."""
    worlds, report = [], WM.World.report

    def keep(self):
        worlds.append(self)
        return report(self)
    WM.World.report = keep
    kw: dict = dict(seed=args.seed, words=True, concurrency=64, **({"rounds": 21 * args.weeks} if args.weeks != 1 else {}))
    since_v06 = dict(to_order=args.to_order, on_the_spot=args.at_a_guess_too, needs_are_needs=args.needs_keep_their_worth)
    if set(since_v06) <= set(SimConfig.__dataclass_fields__):
        kw.update(since_v06)
    elif args.to_order is not None or args.at_a_guess_too or args.needs_keep_their_worth:      # this script, taken along to the code of the baseline
        raise SystemExit("the code this script stands in knows nothing of making to order")
    if "say_why" in SimConfig.__dataclass_fields__:            # v0.7: who sends something back says why
        kw["say_why"] = args.say_why
    elif args.say_why != 1.0:
        raise SystemExit("the code this script stands in knows nothing of what is said when something is sent back")
    if args.no_model:
        kw.update(exact_words=args.exact_words, stand_in=None if args.stand_in is None else dict(zip(("takes_wrong", "overlooks", "asks"), [*args.stand_in, 0.0, 0.0, 0.0][:3])))
        rep = await run_world(SimConfig(**kw), out / "report", verbose=True)
    else:
        (out / "trajectories.jsonl").unlink(missing_ok=True)
        async with Queue(args, out) as q:
            rep = await run_world(SimConfig(llm=args.share, llm_decides=args.decides, llm_client=q.client, trajectories=str(out / "trajectories.jsonl"), **kw), out / "report", verbose=True)
            m = rep["models"]
            print(json.dumps({k: m[k] for k in ("what_for", "persons", "makers", "calls", "texts_read", "readings_failed", "decisions", "vetoed", "fallbacks", "records")}, ensure_ascii=False))
    world = worlds[0]
    persons, makers = {}, {}
    for c in world.consumers:
        p = world.principals[c.did]
        persons[p.name] = {**{k: round(v, 3) for k, v in world.by_person[c.did].items()}, "model": not args.no_model and getattr(c, "text_reader", None) is not None,
                           "decides": hasattr(c.brain, "fallback"), "asked": [{"text": a["text"], "round": a["round"], "met": a["met"] is not None} for a in getattr(p, "asked", [])],
                           "got": dict(getattr(p, "got", {})), "counters": {k: v for k, v in c.metrics.counters.items() if k.startswith(("llm", "reader", "texts", "asked"))}}
    for n in world.both:
        if (m := n.seller) is not None:
            makers[world.meta[n.did]["name"]] = {"role": world.meta[n.did]["role"], "honest": world.meta[n.did]["honest"], "decides": hasattr(m.brain, "fallback"), **world._shelf(m),
                                                  "counters": {k: v for k, v in m.metrics.counters.items() if k.startswith(("llm", "reader", "texts", "feedback", "proposals", "made", "asked", "private"))}}
    (out / "people.json").write_text(json.dumps({"persons": persons, "makers": makers}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(rep.get("words"), ensure_ascii=False))
    print(json.dumps(rep["welfare"], ensure_ascii=False))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="what", required=True)
    for name in ("words", "makes", "week"):
        p = sub.add_parser(name)
        p.add_argument("out", help="where the results go")
        p.add_argument("--answers", metavar="FILE", help="the record of answers to use and to add to (default: OUT/answers.jsonl)")
        p.add_argument("--port", type=int, help="wait here for answers to what is not in the record (without it: the record alone)")
        p.add_argument("--model", default="claude-opus-5-6", help="the name the answers are filed under")
    w, m, k = (sub.choices[n] for n in ("words", "makes", "week"))
    w.add_argument("--seeds", nargs=3, type=int, default=[701, 1701, 2701])
    w.add_argument("--cases", nargs=3, type=int, default=[96, 64, 48], help="plain, hostile, three at once")
    w.add_argument("--modes", nargs="+", default=["reads", "decides"], choices=["reads", "decides"])
    m.add_argument("--seeds", nargs="+", type=int, default=[901, 2901])
    m.add_argument("--cases", nargs="+", type=int, default=[96, 48])
    m.add_argument("--at-once", nargs="+", type=int, default=[1, 4])
    k.add_argument("--seed", type=int, default=27)
    k.add_argument("--weeks", type=int, default=1, help="how many (v0.8: persons are paid at the beginning of each)")
    k.add_argument("--share", type=float, default=1.0, help="of the agents: how many have the model")
    k.add_argument("--decides", action="store_true", help="the model takes the decisions too (else it reads, and the rules decide)")
    k.add_argument("--to-order", type=float, nargs="?", const=1.0, default=None, metavar="SHARE")
    k.add_argument("--at-a-guess-too", action="store_true")
    k.add_argument("--needs-keep-their-worth", action="store_true")
    k.add_argument("--no-model", action="store_true")
    k.add_argument("--exact-words", action="store_true")
    k.add_argument("--stand-in", type=float, nargs="*", metavar="P")
    k.add_argument("--say-why", type=float, default=1.0, metavar="SHARE", help="of those who send something back: how many say why (v0.7; 0 is how it was before)")
    args = ap.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.answers and args.port is None and Path(args.answers).resolve().parent == out.resolve():
        ap.error("to run a recorded experiment again, give another folder for OUT than the one the record is in")
    if args.answers and args.port is not None and not Path(args.answers).exists() and (src := out / "answers.jsonl").exists():
        shutil.copy(src, args.answers)
    t0 = time.time()
    asyncio.run({"words": words, "makes": makes, "week": week}[args.what](args, out))
    print(f"FINISHED in {time.time() - t0:.0f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
