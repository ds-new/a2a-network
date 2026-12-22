"""The simulated economy as a whole, at a size that runs in a few seconds.

  * a run can be repeated exactly: same seed, same report, down to every counter (identifiers that end up in
    signed objects come from a seeded source, like the clock);
  * money only moves, it is never created or lost, and every escrow ends empty-handed or holding open orders;
  * the first principle as a switch: with nobody selling actively and nobody looking actively, nothing is traded.
"""

import asyncio
import json

from agora.sim.world import PHYS_PRODUCERS, SimConfig, World, roster


def simulate(seed: int, rounds: int = 3, **kw) -> tuple[dict, World]:
    async def go():
        cfg = SimConfig(consumers=8, physical_producers=4, info_producers=2, suppliers=2, data_vendors=1, reviewers=1,
                        creators=1, rounds=rounds, transport="memory", seed=seed, **kw)
        world = World(cfg)
        await world.setup()
        try:
            for r in range(cfg.rounds):
                await world.run_round(r)
            return world.report(), world
        finally:
            await world.close()
    return asyncio.run(go())


def test_the_same_seed_gives_the_same_run_and_another_seed_another():
    first, _ = simulate(3)
    again, _ = simulate(3)
    other, _ = simulate(4)
    assert json.dumps(first, sort_keys=True, default=str) == json.dumps(again, sort_keys=True, default=str)
    assert json.dumps(first, sort_keys=True, default=str) != json.dumps(other, sort_keys=True, default=str)
    assert first["first_principle"]["deals"] > 0


def test_money_only_moves():
    report, world = simulate(5, rounds=4)
    assert report["totals"]["money_conserved"] is True
    assert abs(sum(world.bank.balances.values()) - world.initial_money) < 1e-6
    for escrow in world.escrows:   # an escrow's account holds exactly the orders that are funded and not yet settled
        held = sum(c["co"]["total"]["amount"] for c in escrow.contracts.values() if c["status"] == "funded")
        assert abs(world.bank.balances[escrow.did] - held - escrow.metrics.counters.get("fees", 0.0)) < 1e-6


def test_with_nobody_selling_actively_and_nobody_looking_nothing_is_traded():
    both_on, _ = simulate(3)
    both_off, _ = simulate(3, seller_push=False, buyer_pull=False)
    assert both_on["first_principle"]["deals"] > 0
    assert both_off["first_principle"]["deals"] == 0 and both_off["totals"]["gmv"] == 0
    # offers were still published and gossiped: the goods and the information were there, nobody moved
    assert both_off["totals"]["offers_published"] > 0


def test_what_is_not_passed_on_has_to_be_asked_for_or_brought():
    def strangers(world) -> int:       # offers in the hands of agents that did not make them
        return sum(1 for a in world.agents for _, p in a.store.offers.values() if p["producer"] != a.did)

    _, told = simulate(3, seller_push=False, buyer_pull=False)
    _, silent = simulate(3, seller_push=False, buyer_pull=False, publish=False)
    assert strangers(told) > 100 and strangers(silent) == 0             # nobody asks, nobody brings anything
    asked, world = simulate(3, rounds=7, seller_push=False, publish=False)
    brought, _ = simulate(3, rounds=7, buyer_pull=False, publish=False)
    assert asked["first_principle"]["deals"] > 0 and strangers(world) > 0   # those who ask are told ...
    assert brought["first_principle"]["deals"] > 0                          # ... and a seller can still go to them itself


# --------------------------------------------------------------------------- other sizes of the same economy


def test_a_population_of_any_size_keeps_the_mix_of_roles():
    from dataclasses import asdict

    assert asdict(SimConfig.scaled(56)) == asdict(SimConfig())          # 56 agents is the default economy itself
    hundred = SimConfig.scaled(100)
    assert hundred.agents == 100
    assert (hundred.consumers, hundred.creators, hundred.physical_producers, hundred.info_producers,
            hundred.suppliers, hundred.data_vendors, hundred.reviewers) == (46, 6, 19, 10, 8, 4, 4)
    for n in (15, 16, 20, 33, 80, 150, 300, 1000):
        assert SimConfig.scaled(n).agents == n
    names = [name for name, _ in roster(PHYS_PRODUCERS, 211)]            # past the list of names the trades start over
    assert len(set(names)) == 211 and names[20] == "beanery-2" and roster(PHYS_PRODUCERS, 3) == PHYS_PRODUCERS[:3]
    assert SimConfig.scaled(100, seed=9, transport="memory").seed == 9


def test_a_scaled_world_has_that_many_agents_and_keeps_its_books():
    async def go():
        cfg = SimConfig.scaled(100, rounds=1, transport="memory", seed=3)
        world = World(cfg)
        await world.setup()
        try:
            await world.run_round(0)
            return world.report(), world
        finally:
            await world.close()
    report, world = asyncio.run(go())
    assert len(world.agents) == 100 == report["agents"]
    assert len({a.did for a in world.agents}) == 100 and len({a.base_url for a in world.agents}) == 100
    assert report["totals"]["money_conserved"] is True and report["first_principle"]["deals"] > 0
    assert abs(sum(world.bank.balances.values()) - world.initial_money) < 1e-6
