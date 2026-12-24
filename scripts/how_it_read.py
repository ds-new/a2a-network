"""Was what a model read right? The weeks of the market that a model has read, run again from its recorded answers (no model is asked), and every reading held against
what the simulation knows and no agent does: which points of the request a thing really misses.

    python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2
    python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2 --show          # ... and each reading that was not right, with the words that were read
    python scripts/how_it_read.py runs/v0.8/week-reads --seed 51 --weeks 2 --write         # ... and the numbers into FOLDER/how_it_read.json, for scripts/results_v08.py

FOLDER holds the answers.jsonl that scripts/live_runs.py has written. The other options are those of ``live_runs.py week`` (share of agents with the model, making to order).
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import io
import json
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import live_runs  # noqa: E402

from agora.mind.reading import Reader  # noqa: E402
from agora.protocol.schema import wording  # noqa: E402
from agora.sim import words  # noqa: E402
from agora.sim import world as WM  # noqa: E402

TRUTH = ("meets every point", "misses one point", "misses more", "another kind of thing")


def truth(misses: int) -> str:
    return TRUTH[3] if misses >= 99 else TRUTH[min(misses, 2)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--weeks", type=int, default=1)
    ap.add_argument("--share", type=float, default=1.0)
    ap.add_argument("--to-order", type=float, default=1.0)
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    worlds, seen, tally, off, made = [], set(), Counter(), [], Counter()
    init, read, read_requests, configure = WM.World.__init__, Reader.read, Reader.read_requests, Reader.configure

    def kept(self, *a, **kw):
        init(self, *a, **kw)
        worlds.append(self)

    def note(who: str, key: tuple, ask: dict, offer: dict, said: str | None) -> None:
        if said is None or key in seen:
            return
        seen.add(key)
        lst = worlds[-1].truth.get(offer["offerId"])
        is_ = truth(words.misses(ask, lst.spec if lst is not None else None))
        tally[who, is_, said] += 1
        if (is_ == TRUTH[0]) != (said == "fits"):
            off.append(f"{who}: {is_}, and it said \"{said}\"\n    asked: {ask['text']}\n    offer: {offer['title']} | {offer['description']}")

    def asked(did: str, text: str) -> dict | None:
        return next((a for a in reversed(getattr(worlds[-1].principals.get(did), "asked", ())) if a["text"] == text), None)

    async def _read(self, agent, items, needs=None):
        its = list(items)
        about = list(agent.profile.open_needs() if needs is None else needs)
        await read(self, agent, items, needs)
        for n in about:
            for it in its:
                if it.kind == n.kind and it.offer["category"] == n.category and (ask := asked(agent.did, n.text)) is not None:
                    note("buyers", (n.need_id, wording(it.offer)), ask, it.offer, agent.memory.reading(n.need_id, it.offer))

    async def _read_requests(self, agent, requests, offers):
        await read_requests(self, agent, requests, offers)
        for r in requests:
            for o in offers:
                if (ask := asked(r["consumer"], r["text"])) is not None:
                    note("sellers", (r["intentId"], wording(o)), ask, o, agent.answers.get((r["intentId"], wording(o))))

    async def _configure(self, agent, requests, lines):
        got = await configure(self, agent, requests, lines)
        for r in requests if got is not None else ():
            ask = next((a for p in worlds[-1].principals.values() for a in reversed(getattr(p, "asked", ())) if a["text"] == r["text"]), None)
            if ask is None:
                continue
            can = any(ln["product"] == ask["product"] and all(any(v in ask["asks"][a][0] for v in vs) for a, vs in enumerate(ln["values"]) if a in ask["asks"]) for ln in lines)
            said = got.get(r["id"])
            right = said is not None and words.misses(ask, {"product": lines[said[0]]["product"], "values": [vs[c] for vs, c in zip(lines[said[0]]["values"], said[1])]}) == 0
            made["can be made here" if can else "cannot be made here", "what was asked for" if right else "nothing" if said is None else "something else"] += 1
        return got

    WM.World.__init__, Reader.read, Reader.read_requests, Reader.configure = kept, _read, _read_requests, _configure
    with tempfile.TemporaryDirectory() as tmp:
        a = argparse.Namespace(answers=str(args.folder / "answers.jsonl"), port=None, model="claude-opus-5-6", seed=args.seed, weeks=args.weeks, share=args.share, decides=False, no_model=False,
                               to_order=args.to_order, at_a_guess_too=False, needs_keep_their_worth=False, say_why=1.0, exact_words=False, stand_in=None)
        log = io.StringIO()
        with contextlib.redirect_stdout(log):
            asyncio.run(live_runs.week(a, Path(tmp)))
        again = json.loads((Path(tmp) / "report" / "report.json").read_text(encoding="utf-8"))
        before = args.folder / "report" / "report.json"
        if before.exists():
            was = json.loads(before.read_text(encoding="utf-8"))
            same = all(again.get(k) == was[k] for k in ("welfare", "totals", "safety", "words") if k in was)
            print("the same weeks as were recorded" if same else "!!! NOT the weeks that were recorded: this code is not the code they were run on")
    for line in log.getvalue().splitlines():
        if "!!!" in line:
            print(line)
    print(f"\n{'':34}{'fits':>8}{'open':>8}{'no':>8}")
    for who in ("buyers", "sellers"):
        for is_ in TRUTH:
            n = [tally[who, is_, v] for v in ("fits", "open", "no")]
            if sum(n):
                print(f"{who + ': ' + is_:34}{n[0]:8}{n[1]:8}{n[2]:8}")
    print()
    for (can, said), n in sorted(made.items()):
        print(f"makers asked what to make | {can:20} -> {said:20} {n}")
    if args.show:
        print("\n" + "\n".join(off))
    if args.write:
        doc = {"readings": {who: {is_: {v: tally[who, is_, v] for v in ("fits", "open", "no")} for is_ in TRUTH} for who in ("buyers", "sellers")},
               "makers": [{"what": can, "made": said, "times": n} for (can, said), n in sorted(made.items())], "not_right": off}
        (args.folder / "how_it_read.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
