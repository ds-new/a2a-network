"""Several things happen to the same order at the same time.

A hundred real processes showed what one after the other had hidden: while the escrow makes its round, waiting for the bank
with one order, the parties to the next one go on. What the round found out before it began is not true any more when it gets
there."""

import asyncio
import json
import random
from collections import Counter

import httpx
import pytest
from test_hardening import cand, pay_into_escrow, shelf, shop_of
from test_node import IDENT, doc, fake_services
from test_open_network import human
from test_prosumer import RAW, run, supplier
from test_social import person
from test_verified_v04c import DAY, HOUR, days, later, paper_of, tell, text

from agora import clock
from agora.agents.base import reply
from agora.agents.infra import EscrowAgent
from agora.crypto import KeyPair, jws_decode_unverified
from agora.node import store as st
from agora.node.config import parse_config
from agora.node.runtime import Node, build_agent
from agora.protocol.mandates import checkout_mandate
from agora.protocol.records import sign_instruction
from agora.protocol.schema import PHYSICAL, make_intent
from agora.protocol.social import OneTimeKey
from agora.protocol.store import PER_AUTHOR, ObjectStore
from agora.skills import market


async def paid_for(w, buyer, shop):
    """An order whose money is in escrow, and nobody has told the seller."""
    eid, _, _ = await pay_into_escrow(w, buyer, await buyer._negotiate(cand(await shop.produce("coffee")), 40.0), tell=False)
    return eid


def books_balance(w):
    """The escrow holds what it holds for somebody, and its fees; and every order was settled once."""
    held = sum(c["co"]["total"]["amount"] for c in w.escrow.contracts.values() if c["status"] in ("funded", "settling"))
    held += sum(p["amount"] for p in w.escrow._returning.values())
    closed = [c for c in w.escrow.contracts.values() if c["status"] in ("released", "refunded", "cancelled")]
    row = {k: sum(r[k] for r in w.escrow.books.values()) for k in ("sales", "refunds", "cancelled")}
    assert w.bank.balances[w.escrow.did] == pytest.approx(held + w.escrow.metrics.counters.get("fees", 0.0))
    assert sum(row.values()) == len(closed) == len(w.escrow._closed)


def test_an_order_is_not_settled_again_by_a_round_that_began_before_it_was():
    """Two orders that nobody has come back to for a month. While the escrow waits for the bank with the first, the parties to the
    second do come back: the buyer confirms, the seller has its money. Then the round got to the second one, and sent the
    buyer its money as well: somebody else's."""
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"], funds=300.0), w.person("bob", ["coffee"], funds=300.0)
        carol = w.person("carol", ["coffee"], funds=300.0)
        await w.up()
        first, second = await paid_for(w, alice, shop), await paid_for(w, bob, shop)
        await days(w, 30)
        others = await paid_for(w, carol, shop)
        send, said = w.escrow.client.send_message, []

        async def meanwhile(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if msg["parts"][0]["data"]["type"] == "agora.transfer":
                w.escrow.client.send_message = send
                said.append(await tell(bob, w.escrow, "agora.escrow.release", escrowId=second, reason="here I am"))
            return res
        w.escrow.client.send_message = meanwhile
        await days(w, 3)
        assert [d["type"] for d in said] == ["agora.settlement"]
        states = [w.escrow.contracts[e]["status"] for e in (first, second, others)]
        assert states == ["cancelled", "released", "funded"], states
        assert w.bank.balances[bob.principal_did] < 300.0 == w.bank.balances[alice.principal_did]
        books_balance(w)
    run(scenario)


def test_the_round_goes_on_when_an_order_is_settled_by_somebody_else():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        one, two = await paid_for(w, alice, shop), await paid_for(w, alice, shop)
        pay, gate = EscrowAgent._pay, asyncio.Event()

        async def slow_pay(*args):
            await gate.wait()
            await pay(w.escrow, *args)
        w.escrow._pay = slow_pay
        both = [asyncio.create_task(tell(alice, w.escrow, "agora.escrow.release", escrowId=e)) for e in (one, two)]
        await asyncio.sleep(0.01)
        assert {w.escrow.contracts[e]["status"] for e in (one, two)} == {"settling"}
        tidy = asyncio.create_task(w.escrow.upkeep())          # its round begins now: both are being settled
        await asyncio.sleep(0.01)
        gate.set()
        await tidy                                              # (it stopped with an error at the second one, and left the rest undone)
        assert all(d["type"] == "agora.settlement" for d in await asyncio.gather(*both))
        books_balance(w)
    run(scenario)


def test_a_first_no_from_the_bank_is_about_the_only_order_there_was():
    """The bank turns the payout down (its disk is full, say), and the order is open again as it was. That is right only if no second
    payout order was on its way beside the first: the round sent one for everything it found being settled."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        eid = await paid_for(w, alice, shop)
        send, tidy = w.escrow.client.send_message, []

        async def no_then_yes(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] != "agora.transfer":
                return await send(url, msg, *a, **kw)
            w.escrow.client.send_message = send
            tidy.append(asyncio.create_task(w.escrow.upkeep()))         # its round begins while the bank is thinking about it ...
            await asyncio.sleep(0.01)
            return {"message": reply({"type": "agora.error", "error": "No space left on device"})}      # ... and then the bank says no
        w.escrow.client.send_message = no_then_yes
        assert (await tell(alice, w.escrow, "agora.escrow.release", escrowId=eid))["type"] == "agora.error"
        await tidy[0]
        assert w.escrow.contracts[eid]["status"] == "funded"
        books_balance(w)
        assert (await tell(shop, w.escrow, "agora.escrow.cancel", escrowId=eid))["type"] == "agora.settlement"
        assert w.bank.balances[alice.principal_did] == 300.0
        books_balance(w)
    run(scenario)


def test_strangers_that_take_their_time_do_not_take_up_every_connection():
    """A request says where it is to be answered. Forty of them from forty names, and nobody at the address says a word."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        await shop.produce("coffee")
        gate, waiting, send = asyncio.Event(), [], shop.client.send_message

        async def nobody_home(url, msg, *a, **kw):
            if "nowhere" in url:
                waiting.append(url)
                await gate.wait()
            return await send(url, msg, *a, **kw)
        shop.client.send_message = nobody_home
        asks = [make_intent(KeyPair.from_seed(f"mask {i}"), consumer_url=f"http://nowhere.example/{i}", text="coffee beans", kind=PHYSICAL,
                            category="coffee", max_price=50.0, region="SG") for i in range(40)]
        pushes = [asyncio.create_task(alice.send(shop.rpc_url, {"type": "agora.gossip.push", "from": alice.did, "objects": [t]})) for t in asks]
        await asyncio.sleep(0.05)
        assert len(waiting) == shop._answering == 16
        assert len(shop.store.intents) == 40                 # the others are there for the next round
        assert all(p.done() for p in pushes)                 # (who brought them does not wait for what we do about them)
        gate.set()
        await shop.idle()
        assert shop._answering == 0
    run(scenario)


def test_a_delivery_is_in_stock_before_anything_else_is_written_down():
    """What a maker had bought was counted into its stock a moment after the order had been closed. A batch made in between was written
    down with a stock in which the delivery was missing, and when the process died, it was gone: paid for, and nowhere."""
    async def scenario(w):
        farm, roaster = supplier(w), w.maker("roaster", stock=8)
        await w.up()
        await w.gossip()
        await farm.produce(RAW)
        await w.gossip()
        kept = json.loads(json.dumps([st.snapshot_buyer(roaster.buyer), st.snapshot_seller(roaster.seller)], default=st._jsonable))
        log, over = [], roaster.buyer._order_over
        roaster.note = lambda op, data: log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **data}, default=st._jsonable)))

        def and_somebody_asks_for_coffee(eid, status):
            over(eid, status)
            with pytest.raises(StopIteration):                          # (it waits for nobody: it is done in one go)
                roaster.seller.produce("coffee", units=5).send(None)
        roaster.buyer._order_over = and_somebody_asks_for_coffee
        await roaster.step()
        ops = [e["op"] for e in log]
        at = ops.index("published", ops.index("order_over"))
        assert log[at]["listing"]["inventory"] == 5
        again = w.maker("roaster")                                      # its process dies right after that, and starts again
        st.restore_buyer(again.buyer, kept[0])
        st.restore_seller(again.seller, kept[1])
        st.catch_up(again, log[: at + 1])
        made = sum(e["listing"]["inventory"] for e in log[: at + 1] if e["op"] == "published")
        assert again.seller.stock[RAW] == 8 + 40 - made and again.seller.input_cost[RAW] > 0
        assert again.buyer.open_orders == {} and roaster.seller.stock[RAW] == again.seller.stock[RAW]
    run(scenario)


def test_the_log_makes_of_an_order_what_was_made_of_it_at_the_time():
    """What was bought for a need is not bought a second time; what its owner picked out may be. After a restart both were the same."""
    async def scenario(w):
        one, other, alice = shop_of(w, inventory=1), shop_of(w, "other"), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        picked, needed = await one.produce("coffee"), await other.produce("coffee")
        kept, log = json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)), []
        alice.note = lambda op, data: log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **data}, default=st._jsonable)))
        assert (await alice.buy(cand(picked), reservation=40))["status"] == "completed"
        assert not alice.memory.bought
        alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        await alice.ingest([needed])
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["completed"]
        assert list(alice.memory.bought) == [jws_decode_unverified(needed)[1]["offerId"]]
        again = w.person("alice", ["coffee"])
        st.restore_buyer(again, kept)
        for e in log:
            if e["op"] in ("order", "order_over"):
                st.buyer_catches_up(again, e)
        assert [e["op"] for e in log].count("order_over") == 2 and again.open_orders == {}
        assert list(again.memory.bought) == list(alice.memory.bought)
        assert [(n.status, n.satisfied_by) for n in again.profile.needs] == [(n.status, n.satisfied_by) for n in alice.profile.needs]
        assert again.profile.needs[-1].status == "satisfied"
    run(scenario)


@pytest.mark.parametrize("early", [False, True])
def test_a_parcel_that_is_there_and_back_before_its_seller_knows_goes_on_the_shelf(early):
    """The carrier has delivered, the buyer has sent it back, the escrow has refunded, and only then the seller hears that it has shipped at
    all. It found the order closed, forgot about it, and the goods were nowhere. A buyer could empty a shelf that way, for free."""
    async def scenario(w):
        shop, eve = shop_of(w), w.person("eve", ["coffee"], funds=100.0)
        await w.up()
        await shop.produce("coffee")
        neg = await eve._negotiate(cand(shop.current_offers()[-1]), 40.0)
        slip = sign_instruction(eve.key, {"type": "agora.return-order", "checkout": neg["checkout"]})
        send = w.carrier.client.send_message

        async def sends_it_back_at_once(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if early and msg["parts"][0]["data"]["type"] == "agora.escrow.delivered":
                await eve.send(w.carrier.rpc_url, {"type": "agora.return", "order": slip})
            return res
        w.carrier.client.send_message = sends_it_back_at_once
        eid, _, _ = await pay_into_escrow(w, eve, neg)
        w.carrier.client.send_message = send
        if not early:
            await eve.send(w.carrier.rpc_url, {"type": "agora.return", "order": slip})
        for _ in range(2):
            await w.carrier.upkeep()
            await shop.follow_up_orders()
        assert w.escrow.contracts[eid]["status"] == "refunded" and w.bank.balances[eve.principal_did] == 100.0
        assert shop.unsettled == {} and shelf(shop).inventory == 20 and shop.sold_units["coffee"] == 0
    run(scenario)


def test_one_acceptance_at_a_time_and_what_was_bought_is_reported_whatever_happens():
    """His node tells hers that he would like to meet her as well. She takes her time, his next round begins, and tells her again."""
    async def scenario(w):
        ann, ben, shop = person(w, "ann"), person(w, "ben"), shop_of(w)
        await w.up()
        ann.principal.yes.add(ben.did)
        await ann.step()
        (h,) = ben.social.incoming
        accept, times, gate = ann.handlers["agora.friend.accept"], [], asyncio.Event()

        async def slowly(ctx, data, handle):
            times.append(1)
            await gate.wait()
            return await accept(ctx, data, handle)
        ann.handlers["agora.friend.accept"] = slowly
        first = asyncio.create_task(ben.social.answer_request(h, True))
        await asyncio.sleep(0.01)
        tick = asyncio.create_task(ben.step())
        await asyncio.sleep(0.01)
        gate.set()
        await tick                                                      # (this ended with a KeyError, and with it the round)
        assert await first and times == [1]
        assert ben.friends == {ann.did: ann.rpc_url} and ann.friends == {ben.did: ben.rpc_url} and ben.social.granted == {}

        async def fails():
            raise KeyError("something")
        ben.social.step = fails
        tok = await shop.produce("coffee")
        ben.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        await ben.ingest([tok])
        assert [p["status"] for p in (await ben.step())["purchases"]] == ["completed"]
    run(scenario)


# ------------------------------------------------------------------ what every look a second time is good for (each fails without it)


async def notice(who, shop, neg, eid):
    """The buyer tells the seller that the money is in escrow."""
    docs = dict(checkout=neg["checkout"], checkoutMandate=checkout_mandate(who.key, neg["checkout"]), openCheckoutMandate=who.open_checkout)
    return await who.send(shop.rpc_url, {"type": "agora.funded", "escrowId": eid, **docs,
                                         "signed": who.sign_step(shop.did, "agora.funded", None, escrowId=eid)})


@pytest.mark.parametrize("question", ["agora.escrow.status", "agora.escrow.lock"])
@pytest.mark.parametrize("units", [1, 5])
def test_the_same_notice_twice_takes_one_unit_off_the_shelf(question, units):
    """The first one waits for the escrow while the second one goes all the way."""
    async def scenario(w):
        shop, alice = shop_of(w, inventory=units), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        neg = await alice._negotiate(cand(await shop.produce("coffee")), 40.0)
        eid, _, _ = await pay_into_escrow(w, alice, neg, tell=False)
        send, gate, held = shop.client.send_message, asyncio.Event(), []

        async def slow(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if msg["parts"][0]["data"]["type"] == question and not held:
                held.append(1)
                await gate.wait()
            return res
        shop.client.send_message = slow
        first = asyncio.create_task(notice(alice, shop, neg, eid))
        await asyncio.sleep(0.02)
        await notice(alice, shop, neg, eid)
        gate.set()
        await first
        for _ in range(3):
            await shop.follow_up_orders()
        c = w.escrow.contracts[eid]
        assert (c["status"], c["delivered_at"] is not None) == ("funded", True)
        assert shelf(shop).inventory == units - 1 and shop.metrics.counters["orders"] == 1
    run(scenario)


def test_the_last_unit_is_not_sold_out_for_the_one_who_has_it():
    """The buyer tells the seller twice. The second notice has the last unit taken off the shelf, and it is about to be shipped; then the first
    one gets its answer from the escrow, finds the shelf empty, and called the order off."""
    async def scenario(w):
        shop, alice = shop_of(w, inventory=1), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        neg = await alice._negotiate(cand(await shop.produce("coffee")), 40.0)
        eid, _, _ = await pay_into_escrow(w, alice, neg, tell=False)
        send, answered, shipped = shop.client.send_message, asyncio.Event(), asyncio.Event()

        async def slow(url, msg, *a, **kw):
            kind = msg["parts"][0]["data"]["type"]
            if kind == "agora.ship":
                await shipped.wait()
            res = await send(url, msg, *a, **kw)
            if kind == "agora.escrow.status" and not answered.is_set():
                answered.set()
                await asyncio.sleep(0.03)
            return res
        shop.client.send_message = slow
        first = asyncio.create_task(notice(alice, shop, neg, eid))
        await answered.wait()
        second = asyncio.create_task(notice(alice, shop, neg, eid))
        await asyncio.sleep(0.01)
        assert shelf(shop).inventory == 0
        await first
        shipped.set()
        await second
        c = w.escrow.contracts[eid]
        assert (c["status"], c["delivered_at"] is not None, shelf(shop).inventory) == ("funded", True, 0)
    run(scenario)


def test_two_buyers_and_one_unit_both_waiting_for_the_lock():
    async def scenario(w):
        shop = shop_of(w, inventory=1)
        people = [w.person(n, ["coffee"], funds=300.0) for n in ("ann", "ben")]
        await w.up()
        tok, orders = await shop.produce("coffee"), []
        for p in people:
            neg = await p._negotiate(cand(tok), 40.0)
            orders.append((p, neg, (await pay_into_escrow(w, p, neg, tell=False))[0]))
        send = shop.client.send_message

        async def slow(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if msg["parts"][0]["data"]["type"] == "agora.escrow.lock":
                await asyncio.sleep(0.02)
            return res
        shop.client.send_message = slow
        await asyncio.gather(*(notice(p, shop, n, e) for p, n, e in orders))
        assert sorted((w.escrow.contracts[e]["status"], w.escrow.contracts[e]["delivered_at"] is not None) for _, _, e in orders) \
            == [("cancelled", False), ("funded", True)]
        assert shelf(shop).inventory == 0
        books_balance(w)
    run(scenario)


def test_an_order_is_seen_through_once_whoever_gets_to_it():
    """The carrier's answer was lost. The seller's own round and the buyer's second notice see it through at the same time."""
    async def scenario(w):
        shop, alice = shop_of(w, inventory=5), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        neg = await alice._negotiate(cand(await shop.produce("coffee")), 40.0)
        eid, _, _ = await pay_into_escrow(w, alice, neg, tell=False)
        send = shop.client.send_message

        async def lost(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if msg["parts"][0]["data"]["type"] == "agora.ship":
                raise ConnectionError("lost")
            return res

        async def slow(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            await asyncio.sleep(0.01)
            return res
        shop.client.send_message = lost
        await notice(alice, shop, neg, eid)
        shop.client.send_message = slow
        await asyncio.gather(shop._finish_order(eid), shop._finish_order(eid), notice(alice, shop, neg, eid))
        assert (shop.metrics.counters["orders"], shop.sold_units["coffee"], shelf(shop).inventory) == (1, 1, 4)
    run(scenario)


def test_a_seller_claims_and_the_buyer_confirms_while_the_carrier_is_asked():
    async def scenario(w):
        shop, ann, ben = shop_of(w), w.person("ann", ["coffee"], funds=300.0), w.person("ben", ["coffee"], funds=300.0)
        await w.up()
        eid, _, _ = await pay_into_escrow(w, ann, await ann._negotiate(cand(await shop.produce("coffee")), 40.0))
        await days(w, 3.4)
        await paid_for(w, ben, shop)                                    # (somebody else's money is there as well)
        send = w.escrow.client.send_message

        async def meanwhile(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if msg["parts"][0]["data"]["type"] == "agora.track":
                w.escrow.client.send_message = send
                assert (await tell(ann, w.escrow, "agora.escrow.release", escrowId=eid))["type"] == "agora.settlement"
            return res
        w.escrow.client.send_message = meanwhile
        assert (await tell(shop, w.escrow, "agora.escrow.claim", escrowId=eid))["type"] == "agora.error"
        assert w.escrow.books[shop.did]["sales"] == 1
        books_balance(w)
    run(scenario)


def test_a_carrier_that_does_not_answer_keeps_one_order_waiting_and_not_all():
    """The seller asks for the money of two orders. For the first the escrow asks the carrier whether the parcel came back, and hears nothing. The
    seller lost patience first, and never got to the second one."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        paper = shop
        await w.up()
        goods, _, _ = await pay_into_escrow(w, alice, await alice._negotiate(cand(await shop.produce("coffee")), 40.0))
        news, _, _ = await pay_into_escrow(w, alice, await alice._negotiate(cand(await paper.publish(text("r", price=5.0, content="news"))), 40.0))
        await days(w, 3.4)
        w.escrow.patience_s = 0.05
        ask, send = w.escrow.client.send_message, shop.client.send_message

        async def nothing(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] == "agora.track":
                await asyncio.sleep(30)
            return await ask(url, msg, *a, **kw)

        async def with_a_little_patience(url, msg, *a, **kw):
            try:
                return await asyncio.wait_for(send(url, msg, *a, **kw), 0.5)
            except TimeoutError:
                raise httpx.ReadTimeout("no answer") from None
        w.escrow.client.send_message, shop.client.send_message = nothing, with_a_little_patience
        assert await shop.follow_up_orders() == 1
        assert (w.escrow.contracts[goods]["status"], w.escrow.contracts[news]["status"]) == ("funded", "released")
        w.escrow.patience_s = 30.0                                      # (and if the escrow has more patience than the seller, it is the same)
        third, _, _ = await pay_into_escrow(w, alice, await alice._negotiate(cand(await paper.publish(text("s", price=5.0, content="more", title="more"))), 40.0))
        await days(w, 3.4)
        assert await shop.follow_up_orders() == 1 and w.escrow.contracts[third]["status"] == "released"
    run(scenario)


# ------------------------------------------------------------------ when the end of an order is written down, and when it is true


def test_a_need_is_met_in_the_same_stroke_that_closes_its_order():
    """She keeps the first of two parcels. While her agent asks about the second, the node is stopped, and writes its last snapshot: no order
    in it, and the need still open. After the start it bought the same thing again."""
    async def scenario(w):
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        for i in (1, 2):
            need = mei.profile.add_need(text=f"beans {i}", kind=PHYSICAL, category="coffee", max_price=40.0)
            await mei.buy(cand(await shop.produce("coffee")), reservation=40, need=need)
        first, second = mei.open_orders
        send, seen = mei.client.send_message, []

        async def meanwhile(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] == "agora.collect" or first not in mei.open_orders and not seen:
                seen.append(json.loads(json.dumps(st.snapshot_buyer(mei), default=st._jsonable)))
            return await send(url, msg, *a, **kw)
        mei.client.send_message = meanwhile
        mei._order_changed(first, verdict=[True, 5])
        await mei.settle_waiting()                       # (the one it is about, and then the other)
        (snap,) = [s for s in seen if first not in s["open_orders"]][:1]
        assert [n["status"] for n in snap["needs"]] == ["satisfied", "pending"] and list(snap["open_orders"]) == [second]
        await mei.judge(second, False)
        assert [n.status for n in mei.profile.needs] == ["satisfied", "open"]
    run(scenario)


def test_the_last_snapshot_does_not_fall_into_what_somebody_has_begun(tmp_path):
    async def scenario():
        node = Node(parse_config(doc("consumer"), base_dir=tmp_path), http=httpx.AsyncClient())
        node.agent = build_agent(node.cfg, identity=IDENT, services=fake_services())
        written = []
        node.snapshot = lambda: written.append(1)
        async with node.turn:                                           # the principal has pressed something, and it is being done
            node.last_snapshot()
            assert written == []
        node.last_snapshot()
        assert written == [1]
    asyncio.run(scenario())


# ------------------------------------------------------------------ answers from anybody


@pytest.mark.parametrize("items", [["x"], "x", {"offer": 1}, [None, {"offer": 5}, {"endorsement": 7}], 3])
def test_a_shapeless_answer_costs_nobody_the_round(items):
    async def scenario(w):
        shop, alice, odd = shop_of(w), w.person("alice", ["coffee"], funds=300.0), shop_of(w, "odd")
        await w.up()

        async def on_query(ctx, data, handle):
            return reply({"type": "agora.query.reply", "items": items})
        odd.handlers["agora.query"] = on_query
        odd.capabilities["coffee"]["advises"] = True
        await odd.publish_capabilities()
        await shop.publish_capabilities()
        await w.gossip()
        alice.friends[odd.did] = odd.rpc_url
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        need.attempts = 1
        for ask in (market.ask_reviewers, market.ask_peers):
            assert await ask(alice, need) == []
        await shop.produce("coffee")
        await w.gossip()
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["completed"]
    run(scenario)


def test_something_that_is_no_key_is_turned_away_at_the_door():
    """She said yes to somebody who had sent no key along. The answer could not be sealed, and every round of the next two weeks ended there."""
    async def scenario(w):
        ann, eve = person(w, "ann"), person(w, "eve")
        await w.up()
        for bad in ("no key", "", 7, None, "A" * 43):                   # (the last one is a key: the one that makes every secret the same)
            token = sign_instruction(eve.key, {"type": "agora.friend.request", "target": ann.did, "note": "hi", "card": eve.social.my_card(), "key": bad})
            assert (await eve.send(ann.rpc_url, {"type": "agora.friend.request", "request": token}))
            assert ann.social.incoming == {}, bad
        ann.social.granted["h"] = {"to": eve.did, "url": eve.rpc_url, "key": OneTimeKey().dump(), "their_key": "no key", "at": clock.now()}      # from before
        await ann.step()
        assert ann.social.granted == {} and ann.metrics.counters["social_errors"] == 1
    run(scenario)


def test_an_author_with_too_many_objects_does_not_make_the_store_look_through_everything():
    """One message with four hundred requests from one name, and for each of them the store went through all it had."""
    clock.set_clock(clock.VirtualClock())

    def ask(who, i):
        later(1.0)
        return make_intent(KeyPair.from_seed(who), consumer_url="http://x.example", text=f"coffee {i}", kind=PHYSICAL, category="coffee",
                           max_price=30.0, region="SG")

    class Counting(dict):
        looks = 0

        def values(self):
            Counting.looks += 1
            return super().values()
    store = ObjectStore()
    store.per_topic, store.per_kind = ({k: 10**6 for k in x} for x in (store.per_topic, store.per_kind))
    for i in range(300):
        store.add(ask(f"somebody {i}", i))
    store._objects, crowd = Counting(store._objects), KeyPair.from_seed("a crowd").did
    for i in range(60):
        store.add(ask("a crowd", i))
        mine = [p["text"] for _, p in store.intents.values() if p["consumer"] == crowd]
        assert mine == [f"coffee {k}" for k in range(max(0, i + 1 - PER_AUTHOR["intent"]), i + 1)]        # the newest ones
    assert Counting.looks == 1 and store.count("intent") == 300 + PER_AUTHOR["intent"]
    # From now on it stays within its share. What it sends runs out after a while, and is not kept in some corner for good
    for i in range(200):
        later(DAY / 2)
        store.gc()
        store.add(ask("a crowd", i))
    kept = [len(c) for c in store._crowds.values()]
    assert 0 < store.count("intent") < PER_AUTHOR["intent"] and sum(kept) <= 2 * store.count("intent") + 31, kept


# ------------------------------------------------------------------ everything at once


class Busy:
    """Every message, and every answer, waits for a few turns of the others. Some answers get lost, and now and then the bank says no."""

    def __init__(self, seed, lost=0.05, refused=0.05):
        self.rng, self.lost, self.refused, self.real = random.Random(seed), lost, refused, {}

    async def turns(self, most=12):
        for _ in range(self.rng.randrange(most)):
            await asyncio.sleep(0)

    def begin(self, *agents):
        for a in agents:
            self.real[a] = a.client.send_message
            a.client.send_message = self._slow(a.client.send_message)

    def end(self):
        for a, send in self.real.items():
            a.client.send_message = send

    def _slow(self, send):
        async def slow(url, msg, *a, **kw):
            await self.turns()
            if msg["parts"][0]["data"]["type"] == "agora.transfer" and self.rng.random() < self.refused:
                await self.turns()
                return {"message": reply({"type": "agora.error", "error": "not now"})}
            res = await send(url, msg, *a, **kw)
            await self.turns()
            if self.rng.random() < self.lost:
                raise httpx.ReadTimeout("the answer got lost")
            return res
        return slow


async def everything_at_once(w, seed):
    """Orders of every age and in every state, and in one hour all that the parties can do to them, and the round of the escrow and
    the carrier, in an order drawn at random. Afterwards everything calms down, and the books are looked at."""
    busy = Busy(seed)
    rng = busy.rng
    shop, paper = shop_of(w, inventory=60), paper_of(w)
    people = [w.person(f"p{i}", ["coffee"], funds=3000.0) for i in range(3)]
    await w.up()
    w.carrier.confirm_return = lambda co: rng.random() < 0.6                      # (a parcel takes its time)
    orders = {}

    async def order():
        who, goods = rng.choice(people), rng.random() < 0.6
        who.renew_mandates(who.principal.key)
        n = len(orders)
        tok = await shop.produce("coffee") if goods else await paper.publish(text(f"r{n}", price=5.0, content=f"text {n}", title=f"report {n}"))
        neg = await who._negotiate(cand(tok), 40.0)
        told = rng.random() < 0.6
        eid, _, receipt = await pay_into_escrow(w, who, neg, tell=told)
        orders[eid] = (who, shop if goods else paper, goods, receipt)
        if not told and rng.random() < 0.4:                                       # taken on, and then the seller fell silent
            await tell(orders[eid][1], w.escrow, "agora.escrow.lock", escrowId=eid)
    for wait in (0, 27, 3 - 1 / 3, 1):
        await days(w, wait)
        for _ in range(4):
            await order()
    later(DAY)

    async def return_it(who, eid):
        slip = sign_instruction(who.key, {"type": "agora.return-order", "checkout": w.escrow.contracts[eid]["checkout"]})
        d = who.status_data(await who.send(w.carrier.rpc_url, {"type": "agora.return", "order": slip}))
        await tell(who, w.escrow, "agora.escrow.dispute", escrowId=eid, evidence=d.get("delivery"))

    def moves(eid):
        who, seller, goods, receipt = orders[eid]
        fund = {"type": "agora.escrow.fund", "escrowId": eid, "receipt": receipt}
        return [lambda: tell(who, w.escrow, "agora.escrow.release", escrowId=eid),
                lambda: tell(who, w.escrow, "agora.escrow.reclaim", escrowId=eid),
                lambda: tell(who, w.escrow, "agora.escrow.dispute", escrowId=eid),
                lambda: tell(seller, w.escrow, "agora.escrow.claim", escrowId=eid),
                lambda: tell(seller, w.escrow, "agora.escrow.cancel", escrowId=eid),
                lambda: tell(seller, w.escrow, "agora.escrow.cancel", escrowId=eid, delivered=True),
                lambda: who.send(w.escrow.rpc_url, fund),
                *([lambda: return_it(who, eid)] * 2 if goods else [])]

    async def after_a_while(what):
        for _ in range(rng.randrange(200)):
            await asyncio.sleep(0)
        await what()
    busy.begin(w.escrow, w.carrier, shop, paper, *people)
    for _ in range(3):
        todo = [m for eid in orders for m in rng.sample(moves(eid), rng.randrange(4))]
        todo += [w.escrow.upkeep] * 3 + [w.carrier.upkeep] * 2 + [shop.follow_up_orders, paper.follow_up_orders]
        await asyncio.gather(*(after_a_while(m) for m in todo), return_exceptions=True)
        later(rng.choice((HOUR, 8 * HOUR, DAY)))
    busy.end()
    w.carrier.confirm_return = None
    await days(w, 50, w.carrier)

    paid_in, paid_out = {}, {}
    for m in w.bank.done.values():
        if m["payee"] == w.escrow.did:
            paid_in[m["reference"]] = m["amount"]
        elif m["payer"] == w.escrow.did:
            what = m["reference"].split(":")
            paid_out.setdefault(what[0], {}).setdefault(what[1], []).append(m["amount"])
    for eid in orders:
        c, out = w.escrow.contracts[eid], paid_out.get(eid, {})
        assert c["status"] in ("released", "refunded", "cancelled"), (seed, eid, c["status"])
        fee = jws_decode_unverified(c["settlement"])[1]["escrowFee"]
        assert list(out) == [c["status"]] and sum(out[c["status"]]) == pytest.approx(paid_in[eid] - fee), (seed, eid, c["status"], out)
    books_balance(w)
    return {c["status"] for c in w.escrow.contracts.values()}


@pytest.mark.parametrize("seed", range(50))
def test_whatever_happens_at_the_same_time_every_order_is_settled_once(seed):
    run(lambda w: everything_at_once(w, seed))


async def a_rush(w, seed):
    """Ten people want one of six at the same moment. Requests cross, answers get lost, the shop, the carrier and the escrow go about
    their things meanwhile. In the end as many were sold as are missing on the shelf, and who has none has its money."""
    busy = Busy(seed, lost=0.06, refused=0.02)
    shop = shop_of(w, inventory=3)
    people = [w.person(f"p{i}", ["coffee"], funds=300.0) for i in range(10)]
    await w.up()
    batches = [await shop.produce("coffee"), await shop.produce("coffee")]
    everybody = [w.escrow, w.carrier, shop, *people]
    busy.begin(*everybody)
    rounds = [shop.follow_up_orders, w.escrow.upkeep, w.carrier.upkeep]
    outcomes = await asyncio.gather(*(p.buy(cand(busy.rng.choice(batches)), reservation=40) for p in people), *(r() for r in rounds * 3))
    for _ in range(4):
        later(busy.rng.choice((60.0, HOUR, 9 * HOUR)))
        await asyncio.gather(*(p.follow_up_orders() for p in people), *(r() for r in rounds * 2))
    busy.end()
    for _ in range(12):
        await days(w, 2 / 3, w.carrier)
        for x in (*people, shop):
            await x.follow_up_orders()
    sold = [c for c in w.escrow.contracts.values() if c["status"] == "released"]
    assert sum(lst.inventory for lst in shop.listings.values()) + len(sold) == 6, (seed, len(sold), [lst.inventory for lst in shop.listings.values()])
    assert sum(1 for p in w.carrier.shipped.values() if not p.get("never")) == len(sold), seed
    paid = {c["payer"]: c["co"]["total"]["amount"] for c in sold}
    assert len(paid) == len(sold)
    for p in people:
        assert w.bank.balances[p.principal_did] == pytest.approx(300.0 - paid.get(p.principal_did, 0.0)) and p.open_orders == {}, seed
    books_balance(w)
    return Counter(o["status"] for o in outcomes[:10])


@pytest.mark.parametrize("seed", range(6))
def test_ten_people_want_one_of_six_at_the_same_moment(seed):
    run(lambda w: a_rush(w, seed))
