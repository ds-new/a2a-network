"""What if a proposal that was relevant but crowded out of a person's attention were not held against the seller?

The buyer's agent blocks a seller once at least 6 of its proposals arrived and fewer than 20% were let through.
A proposal rejected with the reason "attention-budget" ("relevant, but attention for this tick is used up")
counts as not let through. This script runs the 100-agent economy with one change, made in memory only: such a
rejection is counted neither for nor against the seller. Nothing in the repository is modified.

    python whatif_blocks.py <seed> <out_dir>
"""

import asyncio
import json
import sys
import time
from pathlib import Path

from agora.agents import consumer as C
from agora.sim.world import SimConfig, World

PROPOSAL_SOURCES = {"cold", "subscribed", "intent"}   # the sources for which the agent counted a proposal
_act = C.ConsumerAgent.act


async def act(self, decisions, obs):
    by_id = {}
    for c in obs["items"]:
        by_id.setdefault(c.offer_id, c)
    seen = set()
    for d in decisions:
        it = by_id.get(d.target) if d.target else None
        if d.action in ("accept", "reject") and it is not None and it.offer_id not in self.memory.decided \
                and it.offer_id not in seen:
            seen.add(it.offer_id)   # the agent acts on the first decision about an offer only
            reasons = [r for r in d.args.get("reasons", []) if r in C.REASONS] or ["off-topic"]
            if d.action == "reject" and reasons == ["attention-budget"] and it.source in PROPOSAL_SOURCES:
                self.memory.producers[it.producer]["proposed"] -= 1
    return await _act(self, decisions, obs)


async def main(seed: int, out: Path) -> None:
    C.ConsumerAgent.act = act
    cfg = SimConfig.scaled(100, rounds=12, transport="memory", seed=seed)
    w = World(cfg)
    t0 = time.time()
    await w.setup()
    try:
        for r in range(cfg.rounds):
            await w.run_round(r)
        rep = w.report()
    finally:
        await w.close()
    rep["wall_seconds"] = round(time.time() - t0, 1)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False, default=str))
    print(f"seed {seed}: deals {rep['totals']['deals_completed']}, blocks {rep['totals']['blocks']}, "
          f"honest acceptance {rep['totals']['honest_acceptance']}")


asyncio.run(main(int(sys.argv[1]), Path(sys.argv[2])))
