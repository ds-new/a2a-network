"""What the twentieth independent verification found in the repairs of the nineteenth (docs/reports/v0.8-verification-20a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import math

import pytest
from test_hardening import cand, shop_of
from test_prosumer import peer
from test_tried_out_first import HOUR, asks, person
from test_verified_v08a import jackets, on_disk
from test_verified_v08c import away
from test_what_can_be_paid import DAY, run

from agora import clock
from agora.agents.infra import EscrowAgent
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED, NOT_WANTED, sign_instruction, verify_settlement


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


# --------------------------------------------------------------------------- an escrow that goes away twice


@pytest.mark.parametrize("how", ["not running", "cut off"])
def test_who_says_no_is_heard_when_the_escrow_has_been_away_twice(how):
    """She says no in time, to nobody: the escrow and the carrier are away from hour 71 to 73, there for twenty seconds, and away for another hour and five minutes. The hour
    that was given for the first time was over when they were back for good, and the shop had the money."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        w.escrow.quiet_s = 60.0
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        w.carrier.confirm_return = lambda co: False                    # (the parcel takes some days)
        w.carrier.peers[w.escrow.did] = peer(w.escrow)
        await w.up()
        asks(alice)
        t0 = clock.now()
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        eid, said = first["escrowId"], False
        everybody = [w.escrow, w.carrier, *[w.bank, shop, alice] * (how == "cut off")]        # (the line is down: nobody answers it either)
        while (hour := (clock.now() - t0) / HOUR) < 76 and not w.escrow.contracts[eid].get("disputed_at") and w.escrow.contracts[eid]["status"] == "funded":
            gone = 71 <= hour < 73 or 73 + 20 / 3600 <= hour < 73 + 20 / 3600 + 65 / 60
            away(w, *everybody * gone)
            if hour >= 71.2 and not said:
                said = True
                await alice.judge(eid, False, 1, NOT_AS_DESCRIBED)
            if not (gone and how == "not running"):
                await w.escrow.upkeep()
            shop._turns.clear()                                        # (the seller looks every ten seconds, comes first, and claims what it can; she looks once a minute)
            await shop.step()
            if hour < 70.9 or (clock.now() - t0) % 60.0 == 30.0:
                await alice.step()
            clock.get_clock().advance(10.0 if hour > 70.9 else 1800.0)
        assert w.escrow.contracts[eid]["status"] == "funded" and w.escrow.contracts[eid]["disputed_at"]
    run(scenario)


def test_an_escrow_finds_out_whether_it_is_cut_off_or_nobody_has_anything_to_say():
    """Also over a restart: how long it was away is known from when it was last in touch with anybody, and not from when it was last spoken to."""
    async def scenario(w):
        esc, t0 = w.escrow, clock.now()
        esc.quiet_s = 60.0
        await w.up()

        async def goes_round(minutes):
            for _ in range(int(minutes * 2)):
                clock.get_clock().advance(30.0)
                await esc.upkeep()
        await goes_round(120)
        assert not esc._cut and clock.now() - esc._alive <= 60.0 and clock.now() - esc._heard > 1.9 * HOUR
        await goes_round(1)
        since = esc._alive
        away(w, w.bank, w.carrier)
        await goes_round(20)
        assert not esc._cut and esc._alive == since                    # (nobody answers: how long that will have been is known when somebody does)
        away(w)
        await goes_round(1)
        ((gone, back),) = esc._cut
        assert gone == since and 19 * 60.0 <= back - gone <= 22 * 60.0
        assert esc._silent_until(t0, gone + 600.0 - t0) == back + HOUR and esc._silent_until(t0, gone - 600.0 - t0) == gone - 600.0
        again = EscrowAgent("escrow", port=esc.port, bank=esc.bank, carriers=esc.carriers, **w.kw)
        again.quiet_s = 60.0
        st.restore_escrow(again, on_disk(st.snapshot_escrow(esc)))
        assert again._cut == esc._cut and again._alive == esc._alive
        again.peers.update(esc.peers)
        clock.get_clock().advance(HOUR)
        await again.upkeep()
        assert [round(b - a) for a, b in again._cut][1:] == [round(clock.now() - esc._alive)]
    run(scenario)


# --------------------------------------------------------------------------- the shelf


def test_an_old_shop_makes_no_more_for_who_sends_everything_back_than_it_sells_in_three_weeks():
    """Hardly anything ever came back there, so what he had counted next to nothing: a shop that sold 25 a week had a hundred and seventy-five made in ten days."""
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=3000)
        await w.up()
        await shop.produce("apparel", at_once=True)
        clock.get_clock().advance(28 * DAY)

        def orders(n, days_ago, **kw):
            for i in range(n):
                eid = f"x{len(shop._orders)}"
                shop._orders[eid] = {"category": "apparel", "sku": None, "qty": 1, "at": clock.now() - days_ago * DAY * (i + 0.5) / n, "fulfil": "paper", **kw}
                if kw.get("open"):
                    shop.unsettled[eid] = 0.0
        orders(100, 28)                                                # twenty-five a week, all paid for
        assert shop.wanted_units("apparel") == 25
        orders(40, 2, open=True)
        assert shop._shelf("apparel") == 45 and shop.wanted_units("apparel") == 3 * 25 - 40        # (it sells better than before, as it seems; but nobody has paid for it yet)
        orders(25, 2, open=True)
        assert shop.wanted_units("apparel") == 3 * 25 - 65
        orders(10, 1, open=True)
        assert shop.wanted_units("apparel") == 0
    run(scenario)


# --------------------------------------------------------------------------- the reason, and what is written down of it


def test_what_was_said_last_counts_though_it_was_said_before():
    """Not wanted; no, not as described (the escrow was away, the carrier heard it); no, not wanted after all: said to the escrow, for which that was nothing new."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        await w.up()
        esc, eid = w.escrow, (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["escrowId"]
        co = esc.contracts[eid]["checkout"]

        async def tells_the_escrow(why):
            clock.get_clock().advance(60.0)
            await alice.ask(alice.escrows[esc.did], {"type": "agora.escrow.dispute", "instruction": sign_instruction(alice.key, {"type": "agora.dispute", "escrowId": eid, "reason": why}), "evidence": None})
        await tells_the_escrow(NOT_WANTED)
        clock.get_clock().advance(60.0)
        carrier_has = sign_instruction(alice.key, {"type": "agora.return-order", "checkout": co, "reason": NOT_AS_DESCRIBED})
        await tells_the_escrow(NOT_WANTED)
        esc._handed_on(eid, carrier_has)
        assert esc.contracts[eid]["said"] == NOT_WANTED
    run(scenario)


def test_the_escrow_is_told_again_if_the_carrier_has_heard_something_else_in_the_meantime():
    """The same by her own agent, with the services away one after the other. It thought that the escrow knew it already."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        home = [math.inf]
        w.carrier.confirm_return = lambda co: clock.now() >= home[0]
        w.carrier.peers[w.escrow.did] = peer(w.escrow)
        await w.up()
        eid = (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["escrowId"]
        for why, gone in ((NOT_WANTED, None), (NOT_AS_DESCRIBED, w.escrow), (NOT_WANTED, w.carrier)):
            clock.get_clock().advance(60.0)
            away(w, *[gone] * (gone is not None))
            await alice.judge(eid, False, 1, why)
        away(w)
        home[0] = clock.now()
        await w.carrier.upkeep()                                       # (it is the first to say that the parcel is there)
        assert verify_settlement(w.escrow.contracts[eid]["settlement"])["said"] == NOT_WANTED
    run(scenario)


def test_the_carrier_writes_down_why_and_nothing_else():
    """A return order with fifty kilobytes of anything in it, two hundred times, each with another reason than the last: eleven megabytes in its log."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        w.carrier.confirm_return = lambda co: False
        await w.up()
        eid = (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["escrowId"]
        co, wrote, note = w.escrow.contracts[eid]["checkout"], [], w.carrier.note
        w.carrier.note = lambda op, data: (wrote.append(len(str(data))), note(op, data))[1]
        for i in range(60):
            clock.get_clock().advance(60.0)
            more = {"junk": "x" * 40_000} if i % 3 == 0 else {}
            order = sign_instruction(alice.key, {"type": "agora.return-order", "checkout": co, "reason": (NOT_WANTED, NOT_AS_DESCRIBED)[i % 2], **more})
            await alice.ask(alice.logistics, {"type": "agora.return", "order": order})
        assert len(wrote) <= 11 and sum(wrote) < 11 * (3 * len(co) + 3_000)
    run(scenario)


@pytest.mark.parametrize("why, stars", [(NOT_WANTED, []), (NOT_AS_DESCRIBED, [1])])
def test_nobody_writes_one_star_for_what_was_as_described(why, stars):
    """She does not want it, and says so, and never brings the parcel to the post: the shop is paid, as it should be. Her agent gave it one star."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        w.carrier.confirm_return = lambda co: False
        await w.up()
        eid = (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["escrowId"]
        await alice.judge(eid, False, 1, why)
        for _ in range(24 * 12):
            clock.get_clock().advance(HOUR)
            await shop.step()
            await alice.step()
        assert w.escrow.contracts[eid]["status"] == "released" and not alice.open_orders
        assert [r["rating"] for _, r in alice.store.reviews.values()] == stars
    run(scenario)


# --------------------------------------------------------------------------- who is known enough


def test_a_shop_with_a_few_customers_is_known_enough_for_what_it_sells():
    """It asks 22 for what she would pay 40 for at most, and three have bought there. Two free names that had such things on offer too, and give the order back after an hour, kept
    it from the order for three days."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        need, offer = asks(alice, ttl_s=9 * DAY), cand(await shop.produce("coffee")).offer
        sold = {"n": 0}
        alice.store.merchant_stats = lambda did: {"buyers": sold["n"], "gmv": 22.0 * sold["n"]}
        for times, enough in ((1, 1), (2, 3), (3, 9)):
            alice.memory.was_let_down(need.need_id, "somebody", HOUR)
            for n in (enough - 1, enough):
                sold["n"] = n
                assert alice.no_use(need, offer) == (n < enough), (times, n)
    run(scenario)


# --------------------------------------------------------------------------- small ones


def test_an_hour_in_pieces_is_not_forgotten_when_the_node_is_started_again():
    async def scenario(w):
        alice, again = person(w), person(w, "again")
        await w.up()
        alice.memory.called_off("shop", lost_s=3540.0)
        st.restore_buyer(again, on_disk(st.snapshot_buyer(alice)))
        assert again.memory.lost_to == {"shop": 3540.0} and again.memory.no_at_once == alice.memory.no_at_once != {}
        again.memory.delivered("shop", goods=False)                    # (nor by a text for a cent)
        again.memory.called_off("shop", lost_s=3540.0)
        assert again.memory.producers["shop"]["called_off"] == 1
        # what is lost waiting for texts is another matter, and a text makes good for that
        again.memory.called_off("shop", lost_s=3540.0, goods=False)
        again.memory.delivered("shop", goods=False)
        again.memory.called_off("shop", lost_s=3540.0, goods=False)
        assert again.memory.producers["shop"]["called_off"] == 0
    run(scenario)


def test_a_request_can_be_let_down_as_often_as_one_likes():
    """After six hundred and forty times (a month of it, once an hour) there was a number too large, and the request was never looked at again."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        need, offer = asks(alice, ttl_s=math.inf), cand(await shop.produce("coffee")).offer
        for _ in range(1500):
            alice.memory.was_let_down(need.need_id, "somebody", HOUR)
        assert alice.no_use(need, offer)
        clock.get_clock().advance(3 ** 9 * DAY)
        assert not alice.no_use(need, offer)
    run(scenario)
