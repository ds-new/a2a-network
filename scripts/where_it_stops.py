"""What people asked for and did not get: where did it stop?

    python scripts/where_it_stops.py --seed 27 --weeks 4                  # one line for each way in which a request for goods can end
    python scripts/where_it_stops.py --seed 27 --weeks 3 --show 12        # ... and for twelve of them what happened, round by round
    python scripts/where_it_stops.py --seed 27 --weeks 4 --kind information   # the same for what people want to read
    python scripts/where_it_stops.py --seed 27 --weeks 4 --set shelf_days=14 --set 'as_before="all"'

The market of agora.sim in which words matter, with makers that make to order. Of every request for goods that was not met (from the second week on, and leaving
out those of the last two days) it says two things: whether anybody had what was asked for, at a price and in a time that would have done, while it was open; and
what the makers of such things could have done about it. What the simulation knows and no agent does (what an offer really is) is used here to judge, and
nowhere else. This is how the four faults of section 4 of docs/DESIGN-v0.8.md were found.
"""

from __future__ import annotations

import argparse
import asyncio
import gc
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agora import clock  # noqa: E402
from agora.crypto import jws_decode_unverified  # noqa: E402
from agora.protocol.schema import INFORMATION, PHYSICAL, there_by, to_be_had  # noqa: E402
from agora.sim import words  # noqa: E402
from agora.sim.world import HOUR, SimConfig, World  # noqa: E402
from agora.skills.market import NEED_FIT_MIN, need_fit  # noqa: E402

DAY = 24 * HOUR
# what a maker says to a request, the best for whoever asks first
BEST_FIRST = ("made it", "has it", "nothing to make it from", "has not got to it", "too late", "none of its choices", "does not send there", "too dear to make")


class Watch:
    def __init__(self, world: World, kind: str = PHYSICAL):
        self.w, self.kind = world, kind
        self.makers = [n.seller for n in world.both if n.seller is not None and world.meta[n.did]["honest"] and n.seller.lines]
        self.said: dict[str, set[str]] = defaultdict(set)        # request -> what the makers of such things could say to it
        self.open, self.poor = Counter(), Counter()              # need -> in how many rounds it was open; and in how many of them there was no money for it
        self.story: dict[str, list] = defaultdict(list)
        for m in self.makers:
            m.make_to_order = self._listen(m, m.make_to_order)   # type: ignore[method-assign]
        for c in world.consumers:
            c._book_purchase = self._bought(c, c._book_purchase)               # type: ignore[method-assign]
            c.brain.decide = self._decided(c.brain.decide)                     # type: ignore[method-assign]

    def _listen(self, m, was):
        async def make_to_order():
            n = await was()
            for r in m.open_requests():
                if r["kind"] == self.kind and m.lines.get(r["category"]):
                    self.said[r["intentId"]].add(self._answer(m, r))
            return n
        return make_to_order

    @staticmethod
    def _answer(m, r: dict) -> str:
        cat, rid = r["category"], r["intentId"]
        if m.made_for.get(rid):
            return "made it"
        if m.answer_to(r) is not None:
            return "has it"
        if m.least_for(cat, alone=True) > r["maxPrice"]:
            return "too dear to make"
        if r["kind"] == INFORMATION:
            return "none of its choices" if rid in m._asked_how else "has not got to it"
        if m.regions and r.get("region") not in m.regions:
            return "does not send there"
        if not there_by({"days": m.ship_days, "leadDays": m.capabilities[cat].get("lead_days", 3)}, r.get("neededBy")):
            return "too late"
        if m.makeable_units(cat, 1) < 1:
            return "nothing to make it from"
        return "none of its choices" if rid in m._asked_how else "has not got to it"

    def _name(self, did: str) -> str:
        return self.w.meta.get(did, {}).get("name", "?")

    def _bought(self, c, was):
        async def booked(it, outcome, need, report, feedback):
            self.story[need.need_id].append((round((clock.now() - need.created_at) / HOUR), f"{outcome['status']} {outcome.get('reason') or ''}".strip(), self._name(it.producer),
                                             it.offer["price"]["amount"], outcome.get("lastQuote")))
            return await was(it, outcome, need, report, feedback)
        return booked

    def _decided(self, was):
        async def decide(agent, obs):
            out = await was(agent, obs)
            done = {d.target: d.action for d in out}
            for n in agent.profile.open_needs():
                good = [it for it in obs["items"] if n.kind == self.kind and need_fit(agent, it, n) >= NEED_FIT_MIN]
                if good:
                    self.story[n.need_id].append((round((clock.now() - n.created_at) / HOUR), "suitable, by its words",
                                                  [(self._name(it.producer), it.offer["price"]["amount"], done.get(it.offer_id, "-")) for it in good]))
            return out
        return decide

    def after_round(self) -> None:
        for c in self.w.consumers:
            for n in c.profile.needs:
                if n.kind == self.kind and n.status == "open":
                    self.open[n.need_id] += 1
                    self.poor[n.need_id] += not c.within_means(n)

    # ------------------------------------------------------------ afterwards
    def _was_there(self, c, a: dict, n) -> str:
        """The best that anybody had on offer while it was open, by what it really is."""
        w = self.w
        here = [(price, o) for at, price, o, spec in w.on_offer if o["kind"] == self.kind and o["category"] == a["category"] and words.misses(a, spec) == 0
                and at <= a["at"] + 2 * DAY and o["expiresAt"] >= a["at"] and (self.kind == INFORMATION or c.profile.region in o["shipping"]["regions"])]
        cheap = [o for price, o in here if price <= 1.15 * a["max_price"]]
        soon = [o for o in cheap if self.kind == INFORMATION or there_by(o["shipping"], n.by)]
        if any(w.truth[o["offerId"]].honest and to_be_had(o) for o in soon):
            return "somebody had it"
        return "only a cheat had it" if soon else "it would have come too late" if cheap else "it cost too much" if here else "nobody had it"

    def summary(self, show: int = 0) -> None:
        w, now = self.w, clock.now()
        began = min(a["at"] for c in w.consumers for a in w.principals[c.did].asked)
        since = began + (7 * DAY if now - began > 8 * DAY else 0)
        ends, makers, told = Counter(), Counter(), 0
        for c in w.consumers:
            needs = {(n.text, round(n.created_at)): n for n in c.profile.needs if n.kind == self.kind}
            for a in w.principals[c.did].asked:
                n = needs.get((a["text"], round(a["at"])))
                if a["kind"] != self.kind or n is None or not since <= a["at"] <= now - 56 * HOUR:
                    continue
                kind = "within two days" if n.by else "can wait"
                if a["met"] is not None:
                    ends[kind, "met"] += 1
                elif n.status == "pending":
                    ends[kind, "on its way"] += 1
                elif n.status == "satisfied":
                    ends[kind, "took something else"] += 1
                elif self.poor[n.need_id] >= 0.7 * max(1, self.open[n.need_id]):
                    ends[kind, "no money for it"] += 1
                else:
                    why = self._was_there(c, a, n)
                    ends[kind, why] += 1
                    said = self.said.get(jws_decode_unverified(n.intent_token)[1]["intentId"], set()) if n.intent_token else None
                    makers[why, "it was not broadcast" if said is None else next((x for x in BEST_FIRST if x in said), "no maker of such things heard of it")] += 1
                    if told < show:
                        told += 1
                        print(f"\n{c.name}, {a['category']} up to {a['max_price']}, in {c.profile.region}, {kind}: {a['text'][:90]}\n  {why}; broadcast: {n.intent_token is not None}")
                        for line in self.story[n.need_id][:14]:
                            print("   ", *line)
        total = sum(ends.values())
        print(f"\n{total} requests for {'goods' if self.kind == PHYSICAL else 'something to read'}; what came of them")
        for (kind, what), k in sorted(ends.items(), key=lambda x: (x[0][0], -x[1])):
            print(f"  {k:4d}  {kind:<16} {what}")
        print("\nof those not met: what the makers of such things could have said to it, at best")
        for (why, what), k in sorted(makers.items(), key=lambda x: -x[1]):
            print(f"  {k:4d}  {why:<28} {what}")


async def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--seed", type=int, default=27)
    ap.add_argument("--weeks", type=int, default=4)
    ap.add_argument("--show", type=int, default=0, metavar="N", help="for so many of them, what happened round by round")
    ap.add_argument("--kind", choices=("goods", "information"), default="goods")
    ap.add_argument("--set", action="append", default=[], metavar="NAME=JSON", help="a setting of the simulation (agora/sim/world.py: SimConfig)")
    args = ap.parse_args()
    gc.set_threshold(100_000, 20, 50)
    cfg = SimConfig(**{"seed": args.seed, "words": True, "stand_in": dict(takes_wrong=0.005, overlooks=0.005, asks=0.024), "to_order": 1.0, "say_why": 1.0,
                       "rounds": 21 * args.weeks, **{k: json.loads(v) for k, v in (x.split("=", 1) for x in args.set)}})
    w = World(cfg)
    await w.setup()
    try:
        watch = Watch(w, PHYSICAL if args.kind == "goods" else INFORMATION)
        for r in range(cfg.rounds):
            await w.run_round(r)
            watch.after_round()
        watch.summary(args.show)
    finally:
        await w.close()


if __name__ == "__main__":
    asyncio.run(main())
