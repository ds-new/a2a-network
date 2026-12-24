"""What comes from a seller that one has never kept anything of is tried out before its money is paid out (v0.8).

A fake that is recognized the moment it arrives costs its buyer nothing: it goes back. One that looks right was paid for on the spot, and whoever found out a day
later could complain. Over four simulated weeks a third of what cheats took came from there. The escrow has always held the money for three days if nobody
says anything; so an agent whose principal does not know the seller just does not say anything at once.
"""

import json

import pytest
from test_hardening import cand, shop_of
from test_prosumer import Net

from agora import clock
from agora.agents.consumer import ConsumerAgent
from agora.mind.profile import UserProfile
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED, NOT_WANTED
from agora.protocol.schema import PHYSICAL

HOUR = 3600.0
TRIAL = 60 * HOUR


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock(1_790_000_000.0))
    yield
    clock.set_clock(clock.Clock())


def run(scenario):
    import asyncio

    async def go():
        await scenario(Net())
    asyncio.run(go())


def person(w, name="alice", **kw):
    a = w.person(name, ["coffee"], funds=300.0, **kw)
    a.trial_s = TRIAL
    a.principal.had, a.principal.kept, a.principal.gave_back = [], lambda o, x: a.principal.had.append(o["offerId"]), lambda o, x: a.principal.had.remove(o["offerId"])
    return a


def asks(a, **kw):
    return a.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0, **kw)


def test_the_first_purchase_is_paid_out_after_the_trial_and_the_next_at_once():
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        need = asks(alice)
        await alice.ingest([await shop.produce("coffee")])
        report = await alice.step()
        (first,) = report["purchases"]
        eid = first["escrowId"]
        # they have it, and their agent has stopped looking. The seller has been told nothing, and nothing has been paid out
        assert first["status"] == "delivered" and first["looksGood"] and need.status == "satisfied" and report["needs_satisfied"] == [need.need_id]
        assert w.escrow.contracts[eid]["status"] == "funded" and alice.principal.had == [first["offerId"]] and not alice.memory.producers[shop.did]["bought_ok"]
        asked = alice.count("a2a_sent")
        for _ in range(10):                          # (a node looks every few seconds: there is nothing to ask every few seconds)
            clock.get_clock().advance(60)
            await alice.follow_up_orders()
        assert alice.count("a2a_sent") - asked <= 1 and await shop.follow_up_orders() == 0
        clock.get_clock().advance(TRIAL)
        report = await alice.step()
        assert [p["status"] for p in report["purchases"]] == ["completed"] and report["needs_satisfied"] in ([], [need.need_id]) and need.status == "satisfied"
        assert w.escrow.contracts[eid]["status"] == "released" and alice.principal.had == [first["offerId"]] and alice.memory.producers[shop.did]["bought_ok"] == 1
        # from now on they know each other
        again = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert again["status"] == "completed" and w.escrow.contracts[again["escrowId"]]["status"] == "released"
    run(scenario)


def test_what_is_found_out_the_day_after_goes_back():
    async def scenario(w):
        shop, other, alice = shop_of(w), shop_of(w, "other"), person(w)
        await w.up()
        need = asks(alice)
        until = need.deadline
        await alice.ingest([await shop.produce("coffee")])
        (bought,) = (await alice.step())["purchases"]
        clock.get_clock().advance(50 * HOUR)         # (the time for looking would be over by now)
        w.carrier.confirm_return = lambda co: True
        closed = await alice.judge(bought["escrowId"], False, 1, NOT_AS_DESCRIBED)
        assert [o["status"] for _, o in closed] == ["refunded"] and w.bank.balances[alice.principal_did] == 300.0 and alice.principal.had == []
        assert shop.did in alice.blocked and alice.can_pay() == alice.left_at(w.bank.did) and not alice.open_orders
        # they still need one, and it is looked for, for as long as there was time left when it came
        assert need.is_open() and need.satisfied_by is None and need.deadline == pytest.approx(until + 50 * HOUR, abs=5) and until < clock.now()
        await alice.ingest([await other.produce("coffee")])
        report = await alice.step()
        assert need.status == "satisfied" and [p["producer"] for p in report["purchases"]] == [other.did]
        # who has only changed their mind sends it back too, and holds nothing against anybody
        closed = await alice.judge(report["purchases"][0]["escrowId"], False, 1, NOT_WANTED)
        assert [(o["status"], o.get("notWanted")) for _, o in closed] == [("refunded", True)] and other.did not in alice.blocked
    run(scenario)


def test_a_restart_in_the_middle_changes_nothing():
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        asks(alice)
        log = []
        alice.note = lambda op, entry: log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **entry}, default=st._jsonable)))
        before = json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable))
        await alice.ingest([await shop.produce("coffee")])
        (bought,) = (await alice.step())["purchases"]
        assert bought["status"] == "delivered"
        for snapshot, entries in ((before, log), (json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)), [])):      # killed at once; or stopped in order
            again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG")), **{**w._base(), "port": alice.port})
            again.trial_s = TRIAL
            st.restore_buyer(again, snapshot)
            st.catch_up(again, entries)
            (n,) = again.profile.needs
            assert n.status == "satisfied" and n.satisfied_by == bought["offerId"] and again.open_orders[bought["escrowId"]]["looksGood"]
            assert await again.follow_up_orders() == []                          # not bought a second time, not paid out before its time
        w.net.register(again.base_url, again.app)
        clock.get_clock().advance(TRIAL + 60)
        assert [o["status"] for _, o in await again.follow_up_orders()] == ["completed"] and len(alice.principal.had) == 1
    run(scenario)


def test_made_to_order_is_tried_out_from_the_day_it_comes():
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        token = await shop.produce("coffee")
        lst = next(iter(shop.listings.values()))
        lst.to_order, lst.lead_days = True, 4
        token = await shop.publish(lst)
        need = asks(alice)
        done = await alice.buy(cand(token), reservation=40, need=need)
        assert done["status"] == "being_made" and need.status == "pending"
        clock.get_clock().advance(4 * 24 * HOUR + 60)
        await shop.follow_up_orders()
        ((_, here),) = await alice.follow_up_orders()
        assert here["status"] == "delivered" and here["looksGood"] and alice.open_orders[done["escrowId"]]["decideBy"] == pytest.approx(clock.now() + TRIAL, abs=5)
        assert await alice.follow_up_orders() == []                               # (that it has come is news once)
    run(scenario)


def test_who_does_not_try_things_out():
    """A maker knows its raw material when it sees it, whoever tests goods for others does; and nobody waits who does not want to."""
    async def scenario(w):
        shop = shop_of(w)
        alice, maker, lab = person(w), person(w, "maker"), person(w, "lab")
        await w.up()
        maker.profile.trade = True
        assert (await maker.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        sample = asks(lab, purpose="sample")
        assert (await lab.buy(cand(await shop.produce("coffee")), reservation=40, need=sample))["status"] == "completed"
        alice.trial_s = 0.0
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
    run(scenario)
