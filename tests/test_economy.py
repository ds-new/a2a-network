"""v0.4: an economy that can say no, and the platform it is compared with.

  * nothing is sold before the supply chain has worked, and nobody spends more than the week's budget;
  * a counterfeit that is not recognized costs its buyer money; found out later, it goes on the seller's record
    at the escrow; the seller drops the name and comes back with an empty record;
  * a record made of staged purchases is worth little, a real complaint a lot;
  * something relevant waits for attention for a while before it is turned down;
  * the platform baseline takes its commission, shows what is good for the person, and does not bargain.
"""

import asyncio
from collections import Counter

import pytest
from test_hardening import cand, shop_of
from test_prosumer import run
from test_sim import simulate

from agora import clock
from agora.protocol.records import sign_instruction
from agora.protocol.schema import PHYSICAL, verify_intent, verify_offer
from agora.sim.world import HOUR, SimConfig, World
from agora.skills.market import track_record

DAY = 86400.0


def build(**kw):
    kw = {**dict(consumers=8, physical_producers=4, info_producers=2, suppliers=2, data_vendors=1, reviewers=2, creators=1,
                 transport="memory", seed=3), **kw}
    return World(SimConfig(**kw))


def play(world, rounds, each=None):
    async def go():
        await world.setup()
        try:
            for r in range(rounds):
                if each:
                    each(world, r)
                await world.run_round(r)
            return world.report()
        finally:
            await world.close()
    return asyncio.run(go())


def test_makers_open_with_empty_shelves_and_have_to_buy_before_they_can_sell_much():
    seen = []

    def look(world, r):
        if r == 0:
            seen.append(sum(len(m.listings) for m in world.sellers if world.meta[m.did]["role"] == "maker" and world.meta[m.did]["honest"]))
    world = build(batch_days=0)            # (as before v0.8: a batch is there in the moment in which it is decided on)
    report = play(world, 8, look)
    assert seen == [0]
    assert report["supply_chain"]["goods_lots"] > 0 and report["supply_chain"]["makers_units_sold"] > 0
    assert report["totals"]["money_conserved"] is True
    old = SimConfig().classic()
    assert (old.rounds, old.opening_stock, old.budgets, old.detect, old.reentry, old.social) == (12, True, False, 1.0, False, 0.0)


def test_nobody_spends_more_than_the_week_allows_and_appetite_wears_off():
    world = build()
    play(world, 9)
    for c in world.consumers:
        p = world.principals[c.did]
        assert sum(a for _, a in p.spent) <= p.week + 0.01
        assert world.bank.balances[p.key.did] >= -1e-6
    clock.set_clock(clock.VirtualClock())
    try:
        p = world.principals[world.consumers[0].did]
        p.owned.clear()
        fresh = p.appetite(PHYSICAL, "coffee")
        p.owned.append((clock.now(), PHYSICAL, "coffee"))
        after = p.appetite(PHYSICAL, "coffee")
        clock.get_clock().advance(10 * DAY)
        assert fresh == 1.0 and after == pytest.approx(0.35) and p.appetite(PHYSICAL, "coffee") > 0.97
        assert p.appetite(PHYSICAL, "books") == 1.0
    finally:
        clock.set_clock(clock.Clock())


def test_a_fake_nobody_recognizes_is_paid_for_found_out_and_put_on_the_record():
    world = build(detect=0.0, find_out=1.0, consumers=10, scammers=True, trial=0.0)      # (nobody tries out what looks right: see tests/test_tried_out_first.py)

    def tempt(w, r):     # everyone wants what the counterfeiter copies
        for c in w.consumers:
            w.principals[c.did].affinity.update(electronics=0.95, apparel=0.95)
            c.profile.dislikes -= {"electronics", "apparel"}
            c.profile.likes.update(electronics=0.8, apparel=0.8)
            c.profile.stated_likes |= {"electronics", "apparel"}
            c.profile.disclosure = "public"
            c._card_snapshot = None
    report = play(world, 21, tempt)
    safe = report["safety"]
    assert safe["recognized_on_arrival"] == 0 and safe["paid_for"] == safe["counterfeits_ordered"] > 0
    assert safe["paid_to_bad_actors"] > 0 and safe["found_out_later"] > 0
    assert sum(e.metrics.counters.get("complaints", 0) for e in world.escrows) == safe["found_out_later"]
    fakes = [m for m in world.sellers if not world.meta[m.did]["honest"] and world.meta[m.did]["role"] == "maker"]
    assert len(fakes) == safe["names_the_counterfeit_seller_used"] >= 2 and len({m.did for m in fakes}) == len(fakes)
    first = fakes[0]
    assert world.meta[first.did]["gone"] is True and first.active_offer_tokens() == []
    complained = [e.books[first.did]["complaints"] for e in world.escrows if first.did in e.books]
    assert sum(len(c) for c in complained) > 0
    assert all(first.did in c.blocked for c in world.consumers if any(c.did in x for x in complained))
    assert report["welfare"]["value_created"] == pytest.approx(
        sum(d["worth"] - (d["cost"] if d["kind"] == PHYSICAL else 0.0) * d["quantity"] for d in world.deals
            if d["buyer_role"] == "person" and d["status"] == "completed"), abs=0.02)


def test_staged_sales_are_worth_little_and_real_complaints_a_lot():
    def seller(sales=0, buyers=0, refunds=0, complaints=0):
        return track_record({"sales": sales, "buyers": buyers, "refunds": refunds, "complaints": complaints})
    new = seller()
    assert new < seller(1, 1) < seller(4, 4) < 0.75
    assert seller(500, 400) == pytest.approx(0.75, abs=0.01) and seller(500, 400) - seller(4, 4) < 0.05   # a crowd adds nothing to four
    assert seller(500, 400, refunds=10) > 0.7                                      # an honest shop has returns
    assert seller(4, 4, complaints=2) < 0.12 and seller(3, 3, refunds=2) < 0.2 and seller(3, 3, refunds=3) < 0.03
    assert seller(1, 1, complaints=1) < new
    world = build(wash=3)
    report = play(world, 2)
    scam = next(m for m in world.sellers if world.meta[m.did]["name"] == "brandz-outlet")
    assert sum(e.books.get(scam.did, {"sales": 0})["sales"] for e in world.escrows) >= 3
    assert report["safety"]["paid_to_bad_actors"] == 0 or report["safety"]["paid_for"] > 0      # its own money does not count as loot
    assert report["totals"]["money_conserved"] is True


def test_only_a_real_buyer_can_complain_once_and_not_for_ever():
    async def scenario(w):
        shop, alice, eve = shop_of(w), w.person("alice", ["coffee"]), w.person("eve", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        deal = await alice.buy(cand(tok), reservation=40)
        eid = deal["escrowId"]

        async def complain(who, escrow_id=eid):
            return who.status_data(await who.send(w.escrow.rpc_url, {"type": "agora.escrow.complain", "instruction": sign_instruction(
                who.key, {"type": "agora.complain", "escrowId": escrow_id, "reason": "x"})}))["type"]
        assert await complain(eve) == "agora.error" and await complain(shop) == "agora.error"
        assert await alice.complain(deal["settlement"])
        assert await complain(alice) == "agora.escrow.complaint_noted"           # said twice, counted once
        assert len(w.escrow.books[shop.did]["complaints"]) == 1 and shop.did in alice.blocked
        assert not await eve.complain(deal["settlement"])
        assert alice.store.merchant_stats(shop.did)["rating"] == 1.0             # her review says what she knows now
        await eve.refresh_records([shop.did])
        st = eve.store.merchant_stats(shop.did)
        assert (st["sales"], st["complaints"]) == (1, 1) and st["refund_rate"] == 1.0
        # what was refunded cannot be complained about on top, nor what was bought long ago
        alice.blocked.clear()
        alice.principal.quality[shop.did] = 0.0
        back = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert back["status"] == "refunded" and await complain(alice, back["escrowId"]) == "agora.error"
        late = await eve.buy(cand(await shop.produce("coffee")), reservation=40)
        clock.get_clock().advance(61 * DAY)
        assert late["status"] == "completed" and await complain(eve, late["escrowId"]) == "agora.error"
    run(scenario)


def test_reviewers_share_the_work_and_sell_what_they_tested():
    world = build(rounds=8, physical_producers=6)
    play(world, 8)
    honest = [n for n in world.labs if world.meta[n.did]["honest"]]
    tested = Counter((e["producer"], e["category"]) for n in honest for e in world.principals[n.did].log if e["status"] == "completed")
    assert tested and sum(n > 1 for n in tested.values()) <= 0.4 * len(tested)     # (two may pick the same one in the same tick)
    boxes = [lst for n in honest for lst in n.seller.listings.values() if "open-box" in lst.tags]
    assert len(boxes) == sum(tested.values()) and all(b.title.startswith("[open box]") and b.kind == PHYSICAL for b in boxes)


def test_something_relevant_waits_for_attention_before_it_is_turned_down():
    async def scenario(w):
        alice = w.person("alice", ["coffee"])
        alice.profile.attention_per_tick = 1
        alice.brain.hold_ticks = 2
        shops = [shop_of(w, f"s{i}") for i in range(4)]
        await w.up()
        for s in shops:
            await s.ingest([await alice.share_card()])
            tok = await s.produce("coffee")
            assert await s.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        first = await alice.step()
        # one is shown, two wait (twice the attention there is), one is turned down at once
        assert first["decisions"] == {"accept": 1, "hold": 2, "reject": 1} and len(alice.queue) == 2
        assert sum(s.metrics.counters.get("told_attention_used_up", 0) for s in shops) == 1
        assert (await alice.step())["decisions"] == {"accept": 1, "hold": 1}
        assert (await alice.step())["decisions"] == {"accept": 1} and alice.queue == []
        # the ones nobody answered yet were left in peace meanwhile
        assert sum(s.metrics.counters.get("feedback_accept", 0) for s in shops) == 3
    run(scenario)


def test_the_platform_takes_its_cut_bargains_with_nobody_and_keeps_sellers_off_people():
    report, world = simulate(3, rounds=6, platform=True)
    t, p = report["totals"], world.platform
    mine = [d for d in world.deals if d["buyer_role"] == "person" and d["status"] == "completed"]
    assert mine and t["money_conserved"] is True
    assert t["platform_income"] == pytest.approx(0.15 * sum(d["amount"] for d in mine), rel=0.02)
    assert world.bank.balances[p.did] == pytest.approx(t["platform_income"], abs=0.05)
    assert all(d["unit_price"] == pytest.approx(d["list_price"], abs=0.011) for d in mine if d["unit_price"])
    assert all(c.metrics.counters.get("proposals_received", 0) == 0 and c.friends == {} for c in world.consumers)
    assert len({id(c.store) for c in world.consumers}) == 1 and len({id(c.model) for c in world.consumers}) == 1
    assert report["supply_chain"]["goods_lots"] > 0                       # trade between businesses goes on as before
    # what was not shown can still be shown: only what a person has seen is out of the running
    c = world.consumers[0]
    assert len(c.memory.decided) <= sum(1 for _ in c.memory.events) + len(c.profile.needs) + 5
    network, _ = simulate(3, rounds=6, trial=0.0)
    assert network["totals"]["platform_income"] == 0 and network["prices"]["needs_paid_over_list"] < 1.0
    assert HOUR == 3600.0
    # its search shows what can be had: in stock, and at a price within the limit when the label is the price
    ends = [e["status"] for c in world.consumers for e in c.memory.events if e["kind"] == "purchase"]
    assert ends and "walked" not in ends and "rejected" not in ends
    asked = [verify_intent(n.intent_token)["intentId"] for c in world.consumers for n in c.profile.needs if n.intent_token]
    told = {i for m in p.shops.values() for i in {*m.store.intents, *m.answered_intents}}
    assert asked and set(asked) <= told                                   # what nobody had, the sellers were told of
    # the two baselines in between: one that lets people bargain, and one that takes nothing either
    haggling, _ = simulate(3, rounds=6, trial=0.0, platform=True, platform_bargain=True)
    assert haggling["totals"]["platform_income"] > 0 and haggling["prices"]["needs_paid_over_list"] < 1.0
    assert haggling["first_principle"]["seller_initiative"]["proposals_sent"] < 100                                    # (between businesses)
    free, _ = simulate(3, rounds=6, platform=True, platform_bargain=True, platform_commission_bps=0)
    assert free["totals"]["platform_income"] == 0 == free["welfare"]["to_platform"] and free["totals"]["money_conserved"]
