"""How much of what sellers bring to a person's door did that person's agent know already?

    python scripts/known_at_the_door.py --agents 100 --seeds 7 8 9

Offers travel through the network by topic, and buyers' agents look around by themselves. A seller that approaches
somebody as well may be bringing news, or something the other agent has had in its store for days. This runs the
simulation as it is and looks into the store at the moment a proposal comes in:

    brought           proposals that reached persons
    known             ... of an offer that was in the store already: the same thing at the same price
    article known     ... of a thing that was (perhaps at another price)
"""

from __future__ import annotations

import argparse
import asyncio
import json
import statistics
from collections import Counter

from agora.agents.consumer import ConsumerAgent
from agora.crypto import jws_decode_unverified
from agora.protocol.schema import article
from agora.sim.world import SimConfig, World


async def count(agents: int, seed: int) -> dict:
    n, persons, take = Counter(), set(), ConsumerAgent.on_proposal

    async def on_proposal(self, ctx, data, handle):
        p = jws_decode_unverified(data["offer"])[1]
        known, what = p["offerId"] in self.store.offers, article(p)
        same = known or (what is not None and what in self.store._article)
        out = await take(self, ctx, data, handle)
        if self.did in persons:
            queued = any(c.offer_id == p["offerId"] for c in self.queue)      # (it got as far as being looked at)
            n.update({"brought": 1, "known": known, "article known": same, "let in": queued, "let in, known": queued and known,
                      "let in, article known": queued and same})
        return out
    ConsumerAgent.on_proposal = on_proposal      # (before the agents are made: they keep a table of what handles what)
    try:
        world = World(SimConfig.scaled(agents, seed=seed))
        await world.setup()
        persons |= {c.did for c in world.consumers}
        for r in range(world.cfg.rounds):
            await world.run_round(r)
        await world.close()
    finally:
        ConsumerAgent.on_proposal = take
    return {"seed": seed, **n}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agents", type=int, default=100)
    ap.add_argument("--seeds", type=int, nargs="+", default=[7])
    args = ap.parse_args()
    runs = []
    for seed in args.seeds:
        runs.append(asyncio.run(count(args.agents, seed)))
        print(json.dumps(runs[-1]), flush=True)
    for what, of in (("known", "brought"), ("article known", "brought"), ("let in, known", "let in"), ("let in, article known", "let in")):
        shares = [r[what] / r[of] for r in runs]
        print(f"{what:>22}: {statistics.fmean(shares):.1%} of those {of}" + (f" (sd {statistics.stdev(shares):.1%})" if len(shares) > 1 else ""))


if __name__ == "__main__":
    main()
