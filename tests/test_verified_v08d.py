"""What the nineteenth independent verification found in the repairs of the eighteenth (docs/reports/v0.8-verification-19a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import math

import pytest
from test_hardening import cand, shop_of
from test_prosumer import goods, peer
from test_tried_out_first import HOUR, asks, person
from test_verified_v08a import jackets, on_disk
from test_verified_v08c import away
from test_what_can_be_paid import DAY, run

from agora import clock
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED, NOT_WANTED, sign_instruction, verify_settlement
from agora.protocol.schema import PHYSICAL


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def test_an_address_where_nobody_is_can_be_tried_as_often_as_one_likes():
    """One in the configuration is tried in every round: after 398 of them, a quarter of an hour, there was a number too large, and no gossip any more."""
    async def scenario(w):
        shop, dead = shop_of(w), "http://127.0.0.1:9"
        await w.up()
        for _ in range(1200):
            await shop.bootstrap([dead], pinned=True)
        assert shop.nobody_there[dead][1] == 1200
        shop.hear_of([{"base": dead, "topics": ["coffee"]}, {"base": "http://127.0.0.1:8", "topics": ["coffee"]}])
        assert dead not in shop.hints and "http://127.0.0.1:8" in shop.hints
        clock.get_clock().advance(6 * HOUR)
        shop.hear_of([{"base": dead, "topics": ["coffee"]}])
        assert dead in shop.hints                             # (six hours at the most)
    run(scenario)


@pytest.mark.parametrize("pause", [90.0, 600.0, 3300.0])
def test_in_a_small_network_nobody_waits_for_ever_because_it_is_quiet(pause):
    """Nobody has anything to say to an escrow for minutes, or for most of an hour. That is worth one more hour once, and not one after the other for two weeks."""
    async def scenario(w):
        esc, shop = w.escrow, shop_of(w)
        esc.quiet_s = 60.0                                    # (as in a node)
        await w.up()
        t0 = asked = clock.now()
        while (now := clock.now()) < t0 + 3 * DAY:
            if now >= asked + pause:
                asked = now
                await shop.is_there(shop.escrows[esc.did])
                if now >= esc._silent_until(t0, DAY):
                    break
            await esc.upkeep()                                # (it goes round, as a node does, and somebody answers when it knocks)
            clock.get_clock().advance(30.0)
        assert t0 + DAY <= now <= t0 + DAY + HOUR + 2 * pause and not esc._cut
    run(scenario)


def test_who_could_not_reach_it_when_the_time_ran_out_still_has_an_hour():
    async def scenario(w):
        esc, shop = w.escrow, shop_of(w)
        esc.quiet_s = 60.0
        await w.up()
        t0, asks_at = clock.now(), [0.5, 0.9, 1.4, 1.41, 2.0, 2.6]                     # (nobody reached it from hour 0.9 to 1.4, when an hour was up)
        while asks_at:
            if clock.now() >= t0 + asks_at[0] * HOUR:
                asks_at.pop(0)
                await shop.is_there(shop.escrows[esc.did])
            await esc.upkeep()
            clock.get_clock().advance(30.0)
        assert not esc._cut and esc._silent_until(t0, HOUR) == pytest.approx(t0 + 2.4 * HOUR, abs=60.0)
    run(scenario)


# --------------------------------------------------------------------------- why it goes back


@pytest.mark.parametrize("minutes, way_back", [(4.0, 0.0), (26.0, 0.0), (26.0, 300.0), (200.0, 0.0)])
def test_why_something_goes_back_is_heard_though_the_escrow_was_away(minutes, way_back):
    """She does not want it, and says so; it was as described. The carrier told the escrow first, and not why: that counted against a shop that had done nothing wrong, three
    times out of three, and with three of them it was a cheat for the labelers."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        w.carrier.peers[w.escrow.did] = peer(w.escrow)                 # (as in a node: it says itself what it has delivered and what has come back)
        home = [math.inf]
        w.carrier.confirm_return = lambda co: clock.now() >= home[0]
        await w.up()
        got = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        eid = got["escrowId"]
        away(w, w.escrow)
        home[0] = clock.now() + way_back
        await alice.judge(eid, False, 1, NOT_AS_DESCRIBED)             # (the wrong button)
        await alice.judge(eid, False, 1, NOT_WANTED)
        until = clock.now() + minutes * 60.0
        for _ in range(int(minutes * 30) + 400):
            away(w, *[w.escrow] * (clock.now() < until))
            for a in (w.carrier, shop, alice):                         # (the carrier is the first)
                await (a.upkeep() if a is w.carrier else a.step())
            clock.get_clock().advance(2.0)
            if w.escrow.contracts[eid]["status"] != "funded":
                break
        st = verify_settlement(w.escrow.contracts[eid]["settlement"])
        assert (st["status"], st["reason"], st["said"]) == ("refunded", "returned", NOT_WANTED)
        for _ in range(400):
            await alice.step()
            clock.get_clock().advance(2.0)
        assert w.escrow.books[shop.did]["notWanted"] == w.escrow.books[shop.did]["refunds"] == 1
        assert not alice.open_orders and not [r for _, r in alice.store.reviews.values()]                     # (nor does she write a bad review)
    run(scenario)


def test_what_the_carrier_hands_on_is_the_buyers_word_and_nobody_elses():
    async def scenario(w):
        shop, alice, mallory = shop_of(w), person(w), w.person("mallory", ["coffee"])
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        await w.up()
        got = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        esc, eid = w.escrow, got["escrowId"]
        co = esc.contracts[eid]["checkout"]

        def order(who, why, at=0.0, **kw):
            clock.get_clock().advance(at)
            return sign_instruction(who.key, {"type": "agora.return-order", "checkout": co, "reason": why, **kw})
        for bad in (None, 7, "x", order(mallory, NOT_WANTED), order(shop, NOT_WANTED), order(alice, "a long story"), order(alice, NOT_WANTED, checkout="x"),
                    sign_instruction(alice.key, {"type": "agora.release", "escrowId": eid, "checkout": co, "reason": NOT_WANTED})):
            esc._handed_on(eid, bad)
            assert esc.contracts[eid].get("said") is None
        first, second = order(alice, NOT_AS_DESCRIBED), order(alice, NOT_WANTED, at=5.0)
        esc._handed_on(eid, second)
        esc._handed_on(eid, first)                                     # (what was said last counts, whatever comes last)
        assert esc.contracts[eid]["said"] == NOT_WANTED
    run(scenario)


# --------------------------------------------------------------------------- the shelf


def test_a_shop_whose_things_sell_to_new_customers_is_not_short_of_them():
    """They pay after two and a half days. Until then all they had was counted as what might come back: in the first three weeks 80 of 168 found something on the shelf, where it
    had been 101. But whoever takes the shelf home to send it back still has nothing made (test_verified_v08c)."""
    async def scenario(w):
        shop, now = jackets(w, shelf=True, wool=3000), clock.now()
        await w.up()
        await shop.produce("apparel", at_once=True)
        assert shop._out("apparel") == (0, 1.0)
        clock.get_clock().advance(14 * DAY)

        def orders(n, days_ago, **kw):
            for _ in range(n):
                eid = f"x{len(shop._orders)}"
                shop._orders[eid] = {"category": "apparel", "sku": None, "qty": 1, "at": clock.now() - days_ago * DAY, "fulfil": "paper", **kw}
                if kw.get("open"):
                    shop.unsettled[eid] = 0.0
        orders(25, 6)                                                  # paid for
        orders(12, 1, open=True)                                       # with people who may still send it back
        assert shop._out("apparel") == (12, pytest.approx(5 / 30))
        assert shop.wanted_units("apparel") == shop._shelf("apparel") == 19 and now < clock.now()
        orders(50, 6, back=True)                                       # twice as many as were paid for have come back
        assert shop._out("apparel") == (12, pytest.approx(55 / 80))
        assert shop.wanted_units("apparel") == 26 - 8 < shop._shelf("apparel")
    run(scenario)


# --------------------------------------------------------------------------- small ones


def test_a_state_in_which_a_request_was_let_down_once_can_be_read():
    """It said how often, and nothing else, for a day while v0.8 was being made: such a node did not start."""
    async def scenario(w):
        alice, again = person(w), person(w, "again")
        await w.up()
        alice.memory.was_let_down("n", "somebody", DAY)
        saved = on_disk(st.snapshot_buyer(alice))
        assert saved["let_down"]["n"][0] == 1
        saved["let_down"] = {"n": 1, "m": saved["let_down"]["n"]}
        st.restore_buyer(again, saved)
        assert again.memory.times_let_down("n") == again.memory.times_let_down("m") == 1
    run(scenario)


def test_an_hour_is_an_hour_in_however_many_pieces_for_its_seller_too():
    """(Read by the nineteenth verification, and not run: who calls an order off after fifty-nine minutes, again and again, lost nothing by it.)"""
    async def scenario(w):
        alice = person(w)
        await w.up()
        m, bar = alice.memory, lambda: bool(alice.memory.sent_back.get("off:shop"))
        for lost, off in ((3540.0, 0), (3540.0, 1), (3540.0, 1), (3540.0, 2)):
            m.called_off("shop", lost_s=lost)
            assert m.producers["shop"]["called_off"] == off and bar() == (off >= 2)
        m.delivered("shop")                                            # (something has come and was kept: that is forgotten)
        for _ in range(4):
            m.called_off("shop", lost_s=2.0)                           # somebody else was quicker, and it says so at once
        assert m.producers["shop"]["called_off"] == 0 and not bar()
    run(scenario)


def test_who_came_after_it_was_not_there_before_it_after_a_crash_either():
    """Who had such things on offer before a request was let down is worked out again when the log is read, from what is known by then."""
    async def scenario(w):
        shop, late, alice = shop_of(w), w.seller("late", {"coffee": {"kind": PHYSICAL, "unit_cost": 5.0, "base_price": 20.0}}, goods("coffee")), person(w)
        await w.up()
        need = asks(alice)
        await alice.ingest([await shop.produce("coffee")])
        at = clock.now() + 2 * HOUR
        clock.get_clock().advance(3 * HOUR)
        await alice.ingest([await late.produce("coffee")])
        order = {"offer": next(t for t, p in shop.active_offer_tokens()), "producer": "did:key:zSomebody", "at": at - 2 * HOUR, "amount": 24.0, "ctx": {"need": need.need_id}}
        alice.order_ended(dict(order), "cancelled", at)
        assert alice.memory.let_down[need.need_id][3] == [shop.did]
        alice.memory.let_down.clear()
        alice.order_ended(dict(order), "cancelled")
        assert alice.memory.let_down[need.need_id][3] == sorted([shop.did, late.did])
    run(scenario)
