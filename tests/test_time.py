"""Time is a term of trade, too (v0.8).

Until v0.7 what is made to order went to the carrier in the moment it was paid for, as if it had been on the shelf: the offer said three days, the escrow
waited for three days, and nobody had to. Here it takes the days it is said to take; whoever has paid knows that it is being made; whoever needs a thing by
Friday can say so, and is not brought, nor buys, what comes on Monday. And cards that are good for three days are signed again before they run out.
"""

import json

import pytest
from test_e2e import run
from test_hardening import cand
from test_made_to_order import Reads, to_order
from test_made_when_it_is_paid import ask, one_made, stranger
from test_prosumer import RAW

from agora import clock
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.node import store as st
from agora.protocol.schema import PHYSICAL, days_until_there, make_offer, there_by, verify_intent, verify_offer
from agora.skills.market import could_be, need_fit

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


async def ordered(w, *, days=3, by=None):
    """Alice has asked for a jacket, the shop has offered to make it, and she has paid for it."""
    shop, alice = w["shop"], w["alice"]
    to_order(shop)
    shop.capabilities["apparel"].update(inputs={RAW: 2}, input_price={RAW: 8.0}, lead_days=days)
    shop.stock[RAW], shop.text_reader = 10, Reads()
    await shop.ingest([ask(stranger("a"))])
    assert await shop.make_to_order() == 1
    lst = one_made(shop)
    need = alice.profile.add_need(text="a jacket", kind=PHYSICAL, category="apparel", max_price=60.0, by=by)
    done = await alice.buy(cand(shop.offer_of_sku[lst.sku][0]), reservation=60.0, need=need)
    return lst, need, done


def test_what_is_made_to_order_is_sent_when_it_is_ready_and_not_before():
    async def scenario(w):
        shop, alice, escrow = w["shop"], w["alice"], w["escrow"]
        lst, need, done = await ordered(w)
        eid, now = done["escrowId"], clock.now()
        assert done["status"] == "being_made" and done["readyAt"] == pytest.approx(now + 3 * DAY, abs=5)
        assert shop.stock[RAW] == 8 and shop._orders[eid]["fulfil"] is None and not w["carrier"].shipped       # begun, and nowhere near a parcel
        # the need waits for this order, and nobody holds anything against a seller that does what it has said
        assert need.status == "pending" and alice.owes_us() == set() and not alice.memory.producers[shop.did]["negative"]
        assert alice.done_with(verify_offer(shop.offer_of_sku[lst.sku][0]))                                  # (nor is a second one ordered meanwhile)
        clock.get_clock().advance(2 * DAY)
        assert await alice.follow_up_orders() == [] and await shop.follow_up_orders() == 0 and not w["carrier"].shipped
        assert escrow.contracts[eid]["status"] == "funded"
        clock.get_clock().advance(1 * DAY + 60)
        await shop.follow_up_orders()                                    # its maker's next round sends it off, whoever asks
        assert w["carrier"].shipped and shop._orders[eid]["fulfil"] is not None
        (_, out), = await alice.follow_up_orders()
        assert out["status"] == "completed" and need.status == "satisfied" and escrow.contracts[eid]["status"] == "released"
    run(scenario)


def test_the_task_of_an_order_says_that_it_is_at_work_until_the_thing_is_handed_over():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        _, _, done = await ordered(w)
        tid = shop._orders[done["escrowId"]]["task"]
        assert shop.server.tasks[tid]["status"]["state"] == "TASK_STATE_WORKING"
        clock.get_clock().advance(3 * DAY + 60)
        assert (await alice.follow_up_orders())[0][1]["status"] == "completed"
        assert shop.server.tasks[tid]["status"]["state"] == "TASK_STATE_COMPLETED" and "task" not in shop._orders[done["escrowId"]]
    run(scenario)


def test_ready_sooner_than_promised_is_sent_sooner():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        _, _, done = await ordered(w)
        eid = done["escrowId"]
        clock.get_clock().advance(DAY)
        assert await shop.made_ready(eid) and w["carrier"].shipped and not await shop.made_ready(eid)       # (once)
        assert (await alice.follow_up_orders())[0][1]["status"] == "completed"                              # she asks once an hour while it is being made
    run(scenario)


def test_a_maker_that_goes_down_while_it_is_being_made_sends_it_when_it_is_ready():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        log: list[dict] = []
        shop.on_note = lambda op, data: log.append({"op": op, "t": clock.now(), **json.loads(json.dumps(data, default=st._jsonable))})
        _, _, done = await ordered(w)
        eid = done["escrowId"]
        snap = json.loads(json.dumps(st.snapshot_seller(shop), default=st._jsonable))
        assert snap["orders"][eid]["readyAt"] == shop._orders[eid]["readyAt"]
        ready_at = shop._orders[eid]["readyAt"]
        st.restore_seller(again := type(shop)("again", port=39998, escrows=list(shop.escrows.values()), logistics=shop.logistics,
                                              capabilities=dict(shop.capabilities), http=shop.client.http, seed="x"), snap)
        assert again.being_made(again._orders[eid]) and again._orders[eid]["readyAt"] == ready_at
        st.seller_catches_up(again, {"op": "order_ready", "id": eid, "at": clock.now() - 1, "t": clock.now()})      # ... and the word that it is ready, too
        assert not again.being_made(again._orders[eid])
        clock.get_clock().advance(3 * DAY + 60)
        assert (await alice.follow_up_orders())[0][1]["status"] == "completed"
    run(scenario)


def test_a_seller_cannot_put_it_off_for_longer_than_its_quote_says():
    """"It is being made" is an answer as long as the quote says that it takes, and no longer: then the seller is late like any other, and the money comes back."""
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        _, need, done = await ordered(w)
        eid = done["escrowId"]
        shop._orders[eid]["readyAt"] = clock.now() + 300 * DAY
        o = alice.open_orders[eid]
        assert not alice._being_made(eid, {"type": "agora.being_made", "readyAt": clock.now() - 5}) and o["dueAt"] == pytest.approx(clock.now() + 3 * DAY, abs=5)
        clock.get_clock().advance(3 * DAY + 60)
        assert await alice.follow_up_orders() == [] and alice.owes_us() == {shop.did}            # asked, and again told that it is being made
        clock.get_clock().advance(DAY)
        (_, out), = await alice.follow_up_orders()
        assert out["status"] == "reclaimed" and need.status in ("open", "expired")
    run(scenario)


def test_a_quote_that_takes_longer_than_the_offer_is_no_quote_for_it():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        tok = await shop.produce("coffee")
        quote = shop._quote

        def slower(neg, price, **kw):
            neg = {**neg, "offer": {**neg["offer"], "shipping": {**neg["offer"]["shipping"], "days": neg["offer"]["shipping"]["days"] + 9}}}
            return quote(neg, price, **kw)
        shop._quote = slower
        done = await alice.buy(cand(tok), reservation=60.0)
        assert done["status"] == "walked" and done["reason"] == "checkout terms changed"
    run(scenario)


def test_a_price_for_one_agent_alone_says_the_days_too():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        to_order(shop)
        shop.capabilities["apparel"]["lead_days"] = 4
        shop.text_reader = Reads()
        await shop.ingest([ask(stranger("a"))])
        assert await shop.make_to_order() == 1
        public = verify_offer(shop.offer_of_sku[one_made(shop).sku][0])
        _, mine = shop.private_offer(public, alice.did, public["price"]["amount"] - 5)
        assert mine["shipping"]["leadDays"] == 4 and days_until_there(mine["shipping"]) == days_until_there(public["shipping"])
    run(scenario)


# --------------------------------------------------------------------------- by when


def test_what_would_come_too_late_is_neither_looked_at_nor_bought():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]

        def offer(days, lead):
            return make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title="coffee", description="beans", category="coffee", tags=["coffee"],
                              price=20.0, inventory=5, ship_regions=["SG"], ship_days=days, lead_days=lead, sku=f"{days}/{lead}")[0]
        soon, late = cand(offer(1, 0)), cand(offer(1, 3))
        hurry = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=30.0, by=clock.now() + 2 * DAY)
        calm = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=30.0)
        assert could_be(alice, soon, hurry) and not could_be(alice, late, hurry) and could_be(alice, late, calm)
        assert need_fit(alice, soon, hurry) > 0.5 and need_fit(alice, late, hurry) == 0.0 and need_fit(alice, late, calm) > 0.5
        assert there_by({"days": 1}, None) and there_by(soon.offer["shipping"], hurry.by) and not there_by(late.offer["shipping"], hurry.by)
        assert verify_offer(offer(0, 0))["shipping"]["days"] == 0            # (nought days is a number, and not "nobody has said")
    run(scenario)


def test_whoever_asks_says_by_when_and_who_cannot_have_it_there_does_not_answer():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        made = to_order(shop)
        shop.capabilities["apparel"]["lead_days"], shop.ship_days, shop.text_reader = 3, 1, Reads()
        need = alice.profile.add_need(text="a winter jacket: with a hood, in L", kind=PHYSICAL, category="apparel", max_price=60.0, by=clock.now() + 2 * DAY)
        request = verify_intent(await alice.publish_intent(need))
        assert request["neededBy"] == pytest.approx(need.by, abs=0.01) and need.brief()["daysLeft"] == 2.0
        assert not shop.could_make_for(request) and shop.could_make_for({**request, "neededBy": clock.now() + 5 * DAY})
        await shop.ingest([alice.store.intents[request["intentId"]][0]])
        assert await shop.make_to_order() == 0 and made == []
        need.by = None
        assert "neededBy" not in verify_intent(await alice.publish_intent(need)) and "daysLeft" not in need.brief()
    run(scenario)


def test_of_two_that_are_as_good_the_sooner_one_is_bought_and_a_better_price_makes_up_for_the_waiting():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]

        def c(price, lead):
            return cand(make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title="coffee", description="beans", category="coffee", tags=["coffee"],
                                   price=price, inventory=5, ship_regions=["SG"], lead_days=lead, sku=f"{price}/{lead}")[0])
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=30.0)

        async def choice(*items):
            for it in items:
                await alice.ingest([it.token])
            alice.brain = ConsumerRuleBrain(explore_rate=0.0)
            out = await alice.brain._decide_items(alice, list(items), [need], {"now": clock.now(), "items": list(items)})
            return next(d.target for d in out if d.action == "buy")
        now, later, cheap = c(20.0, 0), c(20.0, 5), c(4.0, 5)
        assert await choice(later, now) == now.offer_id
        assert await choice(cheap, now) == cheap.offer_id
        alice.profile.waiting_costs = 0.2                           # (somebody who cannot stand waiting)
        assert await choice(cheap, now) == now.offer_id
    run(scenario)


# --------------------------------------------------------------------------- cards that run out


def test_cards_are_signed_again_before_they_run_out_whoever_runs_the_agent():
    """An interest card and a supply card are good for three days. Until v0.8 only a node renewed them: in every simulated week from v0.4 to v0.7 they had run
    out by the fourth day, and no seller knew any more who was interested in what."""
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        await shop.publish_capabilities()
        await shop.ingest([await alice.share_card()])
        first = alice.store.interest_cards[alice.did][1]["issuedAt"]
        card = shop.store.capability_cards[shop.did][1]["issuedAt"]
        for _ in range(4):                       # a day in rounds of six hours: once is enough
            clock.get_clock().advance(6 * 3600 + 1)
            await alice.step()
            await shop.step()
        assert alice.store.interest_cards[alice.did][1]["issuedAt"] == pytest.approx(first + DAY, abs=30)
        assert shop.store.capability_cards[shop.did][1]["issuedAt"] == pytest.approx(card + DAY, abs=30)
        assert alice.metrics.counters["cards_shared"] == 2 and shop.metrics.counters["capability_cards"] == 2
    run(scenario)


def test_who_keeps_to_themselves_and_who_never_had_a_card_out_get_none():
    async def scenario(w):
        bob, shop = w["bob"], w["shop"]                 # bob's card is private
        assert await bob.share_card() is None
        clock.get_clock().advance(2 * DAY)
        assert not bob.card_runs_out()
        before = shop.metrics.counters.get("capability_cards", 0)
        await shop.step()                                # (nobody has announced this shop: that is not for a round to do)
        assert shop.metrics.counters.get("capability_cards", 0) == before
    run(scenario)


def test_the_word_that_it_is_being_made_is_worth_nothing_without_a_quote_that_says_so():
    """Goods from the shelf: a seller that has the money and says that it is still making them is a seller that does not deliver."""
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        tok = await shop.produce("coffee")

        async def puts_off(ctx, data, handle):
            from agora.agents.base import reply  # noqa: PLC0415
            return reply({"type": "agora.being_made", "escrowId": data["escrowId"], "readyAt": clock.now() + 20 * DAY})
        shop.handlers["agora.funded"] = puts_off
        done = await alice.buy(cand(tok), reservation=60.0)
        assert done["status"] == "undelivered" and alice.owes_us() == {shop.did} and "dueAt" not in alice.open_orders[done["escrowId"]]
        clock.get_clock().advance(DAY + 60)
        assert (await alice.follow_up_orders())[0][1]["status"] == "reclaimed"
    run(scenario)


def test_a_request_that_is_open_for_longer_than_a_day_is_broadcast_again():
    """What is broadcast is good for a day. A request for the next two weeks was broadcast once, and on the second day nobody knew of it any more (until v0.8)."""
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        need = alice.profile.add_need(text="a jacket", kind=PHYSICAL, category="apparel", max_price=60.0, ttl_s=5 * DAY)
        sent = []
        for _ in range(5 * 24 + 4):
            await alice.step()
            if need.intent_token not in (None, *sent):
                sent.append(need.intent_token)
            clock.get_clock().advance(3600)
        assert len(sent) == 5 and alice.metrics.counters["intents"] == 5 and need.status == "expired"            # one a day, and none when it is over
        # a request that is met is not asked for again, and one that nobody has the money for is not either
        need = alice.profile.add_need(text="another jacket", kind=PHYSICAL, category="apparel", max_price=60.0, ttl_s=5 * DAY)
        await alice.step()
        await alice.step()
        assert alice.is_asked_for(need) and alice.metrics.counters["intents"] == 6
        need.status = "satisfied"
        clock.get_clock().advance(2 * DAY)
        await alice.step()
        assert alice.metrics.counters["intents"] == 6 and not shop.unanswered()
    run(scenario)


def test_whoever_waited_for_nothing_goes_on_looking():
    """The time in which a thing was on order is no time in which anybody looked for another. If it does not come, there is as much time left to look for one as there was."""
    async def scenario(w):
        shop, alice, escrow = w["shop"], w["alice"], w["escrow"]
        lst, need, done = await ordered(w, days=6)
        until = need.deadline
        assert done["status"] == "being_made" and until < clock.now() + 2.1 * DAY
        clock.get_clock().advance(5 * DAY)
        assert await shop.cannot_make(done["escrowId"]) is True and await shop.cannot_make(done["escrowId"]) is False
        assert escrow.contracts[done["escrowId"]]["status"] == "cancelled"
        await alice.follow_up_orders()
        assert need.is_open() and need.deadline == pytest.approx(until + 5 * DAY, abs=5) and not alice.is_asked_for(need)
        await alice.step()
        await alice.step()
        assert alice.is_asked_for(need)                      # (and the others hear of it)
        # what had to be there by a day that is over is not looked for any more
        shop.not_made.clear()                                # (it can be made again)
        lst, need, done = await ordered(w, days=6, by=clock.now() + 9 * DAY)
        clock.get_clock().advance(10 * DAY)
        need.status = "pending"
        alice.open_orders.clear()
        alice._reopen_need(need.need_id)
        assert not need.is_open() and need.status == "expired"
    run(scenario)


def test_an_order_that_is_undone_puts_back_what_was_there_and_nothing_else():
    """What was to be made for it goes back to being inputs; a piece that came off the shelf is on the shelf again. Whatever has become of the article since."""
    async def scenario(w):
        shop = w["shop"]
        lst, need, done = await ordered(w)
        eid = done["escrowId"]
        assert lst.to_order and (lst.made_already, shop.stock[RAW], shop.metrics.counters["units_made"]) == (0, 8, 1)
        # meanwhile the same article is put on the shelf: two pieces that are really there
        lst.to_order, lst.inventory = False, 2
        shop.order_undone(eid)
        assert (lst.inventory, lst.made_already, shop.stock[RAW], shop.metrics.counters["units_made"]) == (2, 0, 10, 0)
        # and the other way round: one from the shelf is ordered, the article is made to order after that, and the order comes to nothing
        order = {"buyer": "did:key:x", "checkout": done["escrowId"], "escrow": "e", "sku": lst.sku, "qty": 1, "category": "apparel", "at": clock.now(), "fulfil": None, "noted": False, "free": True}
        shop.order_taken("o2", order)
        assert lst.inventory == 1 and "made" not in order
        lst.to_order, lst.inventory = True, 5
        shop.order_undone("o2")
        assert (lst.inventory, lst.made_already, shop.stock[RAW]) == (6, 1, 10)
    run(scenario)
