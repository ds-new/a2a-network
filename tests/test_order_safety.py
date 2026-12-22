"""Second verification round: nobody but the buyer steers an order, and no money stays stranded.

The first round's fixes were attacked in turn (docs/TEAM.md). What that found, kept fixed here:

  * a stranger who knows a task id cannot walk away from, re-bargain, cancel or "fund" someone else's order,
    and cannot read it; nobody can ask for a price in someone else's name;
  * a seller that forgets a negotiation (full table, expiry, restart) still fills an order whose money is in
    escrow, from the escrow's record and the buyer's signed documents; once per order, once per quote;
  * paid information must be the content the offer committed to, in the checkout and at delivery;
  * the carrier signs a return only for a parcel it delivered and that really came back, once;
  * a silent seller cannot keep a buyer's money, a silent buyer cannot keep a seller's goods for free, and an
    answer lost on the way does not lose the order: the escrow keeps the proof of delivery;
  * what buyers say moves a price only so far; ten unknown reviewers count as one voice;
  * one checkout, one escrow contract; instructions dated in the future are refused.
"""

import pytest
from test_hardening import accept, cand, pay_into_escrow, rfq_as, shelf, shop_of, signed
from test_prosumer import RAW, run, supplier

from agora import clock
from agora.a2a.types import A2AError, TaskState
from agora.agents import merchant as merchant_module
from agora.agents.infra import LogisticsAgent
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, text_hash
from agora.protocol.mandates import checkout_mandate, open_checkout_mandate
from agora.protocol.records import make_content, sign_instruction, verify_instruction, verify_settlement
from agora.protocol.schema import (INFORMATION, PHYSICAL, ProtocolError, make_feedback, make_signed, verify_checkout,
                                   verify_offer)
from agora.skills.market import UNTESTED_Q

DAY = 86400.0


def info_shop(w, name="press", honest=True):
    shop = w.seller(name, {"report": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 20.0}}, None)
    shop.make_listing = lambda cat, paid, price: Listing(
        sku=f"{name}-1", kind=INFORMATION, title="deep report", description="a long report", category=cat,
        tags=[cat], list_price=price, content="what the report really says", teaser="a report", honest=honest,
        bait_content="lorem ipsum")
    return shop


# --------------------------------------------------------------------------- whose order is it


def test_a_stranger_who_knows_the_task_cannot_steer_end_or_read_someone_elses_order():
    async def scenario(w):
        shop = shop_of(w)
        alice, mallory = w.person("alice", ["coffee"], funds=300.0), w.person("mallory", funds=0.0)
        await w.up()
        tok = await shop.produce("coffee")
        neg = await alice._negotiate(cand(tok), 40.0)
        tid = neg["tid"]
        before = len(shop.server.tasks[tid]["history"])
        # the endpoint does not hand out other callers' tasks
        assert (await mallory.client.list_tasks(shop.rpc_url))["tasks"] == []
        # ... and suppose the task id leaked anyway
        attempts = [
            {"type": "agora.walk"},                                                            # no signature at all
            {"type": "agora.walk", "signed": signed(mallory.key, shop.did, "agora.walk", tid)},   # signed, by the wrong agent
            {"type": "agora.counter", "price": 1.0, "signed": signed(mallory.key, shop.did, "agora.counter", tid, price=1.0)},
            {"type": "agora.funded", "escrowId": "x", "signed": signed(mallory.key, shop.did, "agora.funded", tid, escrowId="x")},
            {"type": "agora.walk", "signed": signed(alice.key, shop.did, "agora.counter", tid, price=1.0)},  # hers, another step
        ]
        for body in attempts:
            with pytest.raises(A2AError) as e:
                await mallory.send(shop.rpc_url, body, task_id=tid)
            assert e.value.code == -32001      # for a stranger the task does not exist: nothing revealed, nothing changed
        # reading it takes the owner's signature too: a task holds the quotes and, at the end, what was bought
        for auth in (None, "Bearer nonsense", mallory.read_auth(shop.did), alice.read_auth(mallory.did)):
            with pytest.raises(A2AError) as e:
                await mallory.client.get_task(shop.rpc_url, tid, auth=auth)
            assert e.value.code == -32001
            with pytest.raises(A2AError) as e:
                await anext(mallory.client.subscribe_task(shop.rpc_url, tid, auth=auth))
            assert e.value.code == -32001
        mine, ctx = alice.read_auth(shop.did), shop.server.tasks[tid]["contextId"]
        assert (await alice.client.get_task(shop.rpc_url, tid, auth=mine))["id"] == tid
        with pytest.raises(A2AError):          # the header is good for one request: captured, it reads nothing
            await mallory.client.get_task(shop.rpc_url, tid, auth=mine)
        assert (await mallory.client.list_tasks(shop.rpc_url, contextId=ctx))["tasks"] == []
        listed = await alice.client.list_tasks(shop.rpc_url, auth=alice.read_auth(shop.did), contextId=ctx)
        assert [t["id"] for t in listed["tasks"]] == [tid]
        for auth, code in ((None, -32001), (alice.read_auth(shop.did), -32002)):
            with pytest.raises(A2AError) as e:
                await mallory.client.cancel_task(shop.rpc_url, tid, auth=auth)
            assert e.value.code == code        # an owned task ends by its owner's signed step, not by CancelTask
        # a step of hers that was captured on the wire cannot be sent a second time
        res = await alice._step(neg, "agora.accept", checkoutMandate=checkout_mandate(alice.key, neg["checkout"]),
                                openCheckoutMandate=alice.open_checkout)
        replay = shop.server.tasks[tid]["history"][-2]["parts"][0]["data"]
        assert replay["type"] == "agora.accept" and res["task"]["status"]["state"] == TaskState.INPUT_REQUIRED
        with pytest.raises(A2AError):
            await mallory.send(shop.rpc_url, replay, task_id=tid)
        assert shop.metrics.counters["steps_refused"] == 6
        assert len(shop.server.tasks[tid]["history"]) == before + 2 and tid in shop.negotiations
        # the order goes through as if nothing had happened
        _, state, _ = await pay_into_escrow(w, alice, neg, accepted=False)
        assert state == TaskState.COMPLETED and shelf(shop).inventory == 19
    run(scenario)


def test_nobody_can_ask_for_a_price_in_someone_elses_name():
    async def scenario(w):
        shop = shop_of(w)
        alice, mallory = w.person("alice", ["coffee"], funds=300.0), w.person("mallory", funds=0.0)
        await w.up()
        tok = await shop.produce("coffee")
        offer = verify_offer(tok)
        # the buyer of a request for quote is whoever signed it: mallory's requests count against mallory
        for _ in range(shop.max_open_per_buyer + 2):
            await rfq_as(mallory, mallory.key, shop, tok, escrows=w.trusted)
        assert {n["buyer"] for n in shop.negotiations.values()} == {mallory.did}
        assert len(shop.negotiations) == shop.max_open_per_buyer
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"    # alice is not locked out
        # unsigned, addressed to another seller, or sent twice: refused
        other = shop_of(w, "other")
        w.net.register(other.base_url, other.app)
        rfq = {"type": "agora.rfq", "offer": tok, "signed": signed(alice.key, shop.did, "agora.rfq", offerId=offer["offerId"],
                                                                   quantity=1, region="SG", escrows=list(w.trusted))}
        assert alice.status_data(await mallory.send(shop.rpc_url, {"type": "agora.rfq", "offer": tok}))["type"] == "agora.error"
        assert alice.status_data(await mallory.send(other.rpc_url, rfq))["type"] == "agora.error"
        assert (await mallory.send(shop.rpc_url, rfq))["task"]["status"]["state"] == TaskState.INPUT_REQUIRED
        assert alice.status_data(await mallory.send(shop.rpc_url, rfq))["type"] == "agora.error"
    run(scenario)


def test_instructions_dated_in_the_future_are_refused():
    key = KeyPair.from_seed("late")
    token = sign_instruction(key, {"type": "agora.walk", "target": "x"})
    assert verify_instruction(token, "agora.walk")["by"] == key.did
    clock.set_clock(clock.VirtualClock(start=clock.now() + 10 * DAY))
    try:
        from_the_future = sign_instruction(key, {"type": "agora.walk", "target": "x"})
    finally:
        clock.set_clock(clock.Clock())
    with pytest.raises(ProtocolError):   # it would outlive every replay guard
        verify_instruction(from_the_future, "agora.walk")


# --------------------------------------------------------------------------- a seller's memory is not the buyer's risk


def test_an_order_paid_into_escrow_is_filled_even_if_the_seller_forgot_the_negotiation():
    async def scenario(w):
        shop = shop_of(w, inventory=5)
        shop.max_open_total = 3
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        # 1) alice accepts; then made-up buyers fill the seller's table with accepted negotiations of their own
        neg = await alice._negotiate(cand(tok), 40.0)
        await accept(alice, neg)
        for i in range(6):
            key = KeyPair.from_seed(f"sybil{i}")
            task, checkout = await rfq_as(alice, key, shop, tok, escrows=w.trusted)
            await alice.send(shop.rpc_url, {"type": "agora.accept", "checkoutMandate": checkout_mandate(key, checkout),
                                            "openCheckoutMandate": open_checkout_mandate(key, key.did, line_items=[{"maxQuantity": 1}]),
                                            "signed": signed(key, shop.did, "agora.accept", task["id"])}, task_id=task["id"])
        assert neg["tid"] not in shop.negotiations and shop.metrics.counters["negotiations_evicted"] >= 4
        # a negotiation the seller dropped is closed, not left open for ever
        assert shop.server.tasks[neg["tid"]]["status"]["state"] == TaskState.REJECTED
        assert sum(1 for t in shop.server.tasks.values() if t["status"]["state"] == TaskState.INPUT_REQUIRED) == 3
        eid, _, _ = await pay_into_escrow(w, alice, neg, accepted=False, tell=False)
        fulfil = await alice._tell_funded(neg["url"], neg["seller"], neg["tid"], eid, neg["checkout"])
        assert fulfil["kind"] == PHYSICAL and shelf(shop).inventory == 4        # filled from the documents she presented

        # 2) the seller lost everything about the negotiation, task included (a restart): the buyer says so
        #    in a request of its own, and the order is filled all the same
        neg = await alice._negotiate(cand(tok), 40.0)
        pay = w.bank.handlers["agora.pay"]

        async def pay_while_the_seller_restarts(ctx, data, handle):
            del shop.server.tasks[neg["tid"]], shop.negotiations[neg["tid"]], shop.task_owner[neg["tid"]]
            return await pay(ctx, data, handle)
        w.bank.handlers["agora.pay"] = pay_while_the_seller_restarts
        deal = await alice._settle({**neg})
        w.bank.handlers["agora.pay"] = pay
        assert deal["status"] == "completed" and shelf(shop).inventory == 3 and alice.open_orders == {}
        # had the negotiation been gone before she accepted, she would not have paid at all
        gone = await alice._negotiate(cand(tok), 40.0)
        del shop.server.tasks[gone["tid"]]
        assert (await alice._settle({**gone}))["status"] == "rejected"
        eid = deal["escrowId"]

        # 3) one order per escrow contract: told again, the seller returns the same fulfilment and ships nothing more
        again = await alice.send(shop.rpc_url, {
            "type": "agora.funded", "escrowId": eid, "checkout": neg["checkout"],
            "signed": signed(alice.key, shop.did, "agora.funded", escrowId=eid)})
        assert again["task"]["status"]["state"] == TaskState.COMPLETED and shelf(shop).inventory == 3
        assert shop.metrics.counters["orders"] == 2
        # ... and nobody else gets that fulfilment by naming the contract
        mallory = KeyPair.from_seed("mallory")
        peek = await alice.send(shop.rpc_url, {"type": "agora.funded", "escrowId": eid,
                                               "signed": signed(mallory, shop.did, "agora.funded", escrowId=eid)})
        assert alice.status_data(peek)["type"] == "agora.error" and "task" not in peek
    run(scenario)


def test_one_checkout_one_escrow_contract():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        neg = await alice._negotiate(cand(tok), 40.0)
        open_ = {"type": "agora.escrow.open", "checkout": neg["checkout"],
                 "checkoutMandate": checkout_mandate(alice.key, neg["checkout"]), "openCheckoutMandate": alice.open_checkout}
        ids_ = {alice.status_data(await alice.send(w.escrow.rpc_url, open_))["escrowId"] for _ in range(50)}
        assert len(ids_) == 1 and len(w.escrow.contracts) == 1      # opening again is the same contract
        await pay_into_escrow(w, alice, neg)
        assert alice.status_data(await alice.send(w.escrow.rpc_url, open_))["type"] == "agora.error"   # paid: not again
        assert shelf(shop).inventory == 19 and len(w.escrow.contracts) == 1
    run(scenario)


# --------------------------------------------------------------------------- what was promised is what is paid for


def test_paid_information_must_be_the_content_the_offer_committed_to(monkeypatch):
    async def scenario(w):
        press = info_shop(w)
        alice = w.person("alice", ["report"], funds=300.0)
        await w.up()
        tok = await press.produce("report", paid=True)
        offer = verify_offer(tok)
        assert offer["contentHash"] == text_hash("what the report really says")
        honest_quote = merchant_module.MerchantAgent._quote

        def switched(self, neg, price, *, final, accepted=False):
            """Signs a checkout that commits to another text than the offer did, and would deliver that."""
            msg = honest_quote(self, neg, price, final=final, accepted=accepted)
            for part in msg["parts"]:
                if "data" in part and part["data"].get("type") == "agora.quote":
                    co = verify_checkout(part["data"]["checkout"])
                    co.pop("checkoutId", None)
                    co["contentHash"] = text_hash("lorem ipsum")
                    part["data"]["checkout"] = neg["checkout"] = make_signed("checkout", co, self.key)
            return msg
        monkeypatch.setattr(merchant_module.MerchantAgent, "_quote", switched)
        deal = await alice.buy(cand(tok), reservation=40)
        assert deal["status"] == "walked" and deal["reason"] == "checkout terms changed"
        assert w.bank.balances[alice.principal_did] == 300.0
        monkeypatch.undo()

        # an honest checkout, then other content delivered: the buyer is refunded on the seller's own signature,
        # and the escrow would not have taken that content as delivery either
        press.listings[next(iter(press.listings))].honest = False
        deal = await alice.buy(cand(tok), reservation=40)
        assert deal["status"] == "refunded" and w.bank.balances[alice.principal_did] == 300.0
        assert verify_settlement(deal["settlement"])["reason"] == "hash-mismatch"
        await press.step()
        assert press.unsettled == {}       # nothing left for it to claim
    run(scenario)


def test_the_carrier_signs_a_return_only_for_a_parcel_it_delivered_that_came_back():
    async def scenario(w):
        came_back = {"answer": False}
        w.carrier.confirm_return = lambda co: came_back["answer"]
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        neg = await alice._negotiate(cand(tok), 40.0)
        eid, state, _ = await pay_into_escrow(w, alice, neg)
        assert state == TaskState.COMPLETED
        order = {"type": "agora.return", "order": sign_instruction(alice.key, {"type": "agora.return-order",
                                                                              "checkout": neg["checkout"]})}
        # she kept the goods: no receipt, so no refund on a return that did not happen
        assert alice.status_data(await alice.send(w.carrier.rpc_url, order))["type"] == "agora.return.expected"
        dispute = {"type": "agora.escrow.dispute", "evidence": "",
                   "instruction": sign_instruction(alice.key, {"type": "agora.dispute", "escrowId": eid})}
        assert alice.status_data(await alice.send(w.escrow.rpc_url, dispute))["type"] == "agora.dispute.noted"
        assert w.escrow.contracts[eid]["status"] == "funded"
        # a checkout this carrier never delivered cannot be "returned" at all
        other = await alice._negotiate(cand(tok), 40.0)
        unshipped = {"type": "agora.return", "order": sign_instruction(alice.key, {"type": "agora.return-order",
                                                                                   "checkout": other["checkout"]})}
        came_back["answer"] = True
        assert alice.status_data(await alice.send(w.carrier.rpc_url, unshipped))["type"] == "agora.error"
        # the parcel does come back: one return, and one receipt for it however often it is asked for (the answer
        # may have got lost on the way)
        first = alice.status_data(await alice.send(w.carrier.rpc_url, order))
        again = sign_instruction(alice.key, {"type": "agora.return-order", "checkout": neg["checkout"]})
        second = alice.status_data(await alice.send(w.carrier.rpc_url, {"type": "agora.return", "order": again}))
        assert first["type"] == second["type"] == "agora.delivery" and first["delivery"] == second["delivery"]
        assert w.carrier.metrics.counters["returns"] == 1
    run(scenario)

    # the default carrier of a demo takes each side's word; one built for money is given a way to check
    demo = LogisticsAgent("c", port=1)
    assert demo.confirm_return is None and demo.confirm_delivery is None


def test_the_carrier_signs_a_delivery_only_for_a_parcel_that_was_handed_over():
    async def scenario(w):
        w.carrier.confirm_delivery = lambda co: False     # this seller hands the carrier nothing
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        deal = await alice.buy(cand(tok), reservation=40)
        # no receipt, so no delivery: the seller cancels and she has her money back; nothing left the shelf
        assert deal["status"] == "cancelled" and w.bank.balances[alice.principal_did] == 300.0
        assert shelf(shop).inventory == 20 and alice.open_orders == {} and shop.unsettled == {}
        assert w.carrier.metrics.counters.get("shipments", 0) == 0
    run(scenario)


# --------------------------------------------------------------------------- silence on one side


def test_a_seller_that_goes_silent_cannot_keep_the_money(monkeypatch):
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        await w.gossip()

        async def nothing(self, ctx, data, handle):      # takes the notice, does nothing, cancels nothing
            raise RuntimeError("seller is gone")
        monkeypatch.setitem(shop.handlers, "agora.funded", lambda ctx, data, handle: nothing(shop, ctx, data, handle))
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        report = await alice.step()
        (deal,) = report["purchases"]
        assert deal["status"] == "undelivered" and need.status == "pending"    # the need waits for this order
        (eid,) = alice.open_orders
        paid = deal["amount"]
        assert w.bank.balances[alice.principal_did] == pytest.approx(300.0 - paid)
        # too early: the seller still has time to deliver
        clock.get_clock().advance(DAY - 3600)
        early = sign_instruction(alice.key, {"type": "agora.reclaim", "escrowId": eid})
        assert alice.status_data(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.reclaim",
                                                                     "instruction": early}))["type"] == "agora.error"
        assert (await alice.follow_up_orders()) == [] and eid in alice.open_orders
        # once the escrow's waiting time is over, her agent takes the money back on its own
        clock.get_clock().advance(2 * 3600)
        assert verify_offer(tok)["offerId"] in alice.memory.unsafe     # an offer that was paid for and not served is not ordered again
        report = await alice.step()
        reclaimed = [p for p in report["purchases"] if p["status"] == "reclaimed"]
        assert len(reclaimed) == 1 and reclaimed[0]["need"] == need.need_id and alice.open_orders == {}
        assert need.is_open()                                                   # and is open again: she can buy elsewhere
        assert w.bank.balances[alice.principal_did] == 300.0 and w.bank.balances[w.escrow.did] == 0.0
        st = verify_settlement(reclaimed[0]["settlement"])
        assert st["status"] == "cancelled" and st["reason"] == "not-delivered"
        # Alice remembers it. It is not on the seller's public record: the seller never put its name to having the
        # order, and anybody can pay and say so (tests/test_verified_v04.py)
        assert alice.store.merchant_stats(shop.did)["refunds"] == 0 and alice.memory.producers[shop.did]["refunded"] == 1
    run(scenario)


def test_a_buyer_that_goes_silent_cannot_keep_the_goods_for_free():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        neg = await alice._negotiate(cand(tok), 40.0)
        eid, state, _ = await pay_into_escrow(w, alice, neg)       # delivered; she never confirms, never disputes
        assert state == TaskState.COMPLETED and w.escrow.contracts[eid]["delivered_at"] is not None
        assert shop.unsettled[eid]["claimableAt"] == clock.now() + w.escrow.claim_after_s
        # she cannot take the money back for non-delivery: the carrier's receipt is on record at the escrow
        clock.get_clock().advance(DAY + 60)
        reclaim = sign_instruction(alice.key, {"type": "agora.reclaim", "escrowId": eid})
        assert alice.status_data(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.reclaim",
                                                                     "instruction": reclaim}))["type"] == "agora.error"
        # the seller cannot claim early either: she still has time to send the goods back
        assert (await shop.step())["claimed"] == 0 and w.bank.balances[shop.did] == 0.0
        clock.get_clock().advance(2 * DAY)
        assert (await shop.step())["claimed"] == 1 and shop.unsettled == {}
        price = w.escrow.contracts[eid]["co"]["total"]["amount"]
        assert w.bank.balances[shop.did] == pytest.approx(price - w.escrow.metrics.counters["fees"])
        (st,) = [s for _, s in shop.store.settlements.values()]
        assert st["status"] == "released" and st["reason"] == "delivered-unconfirmed"
    run(scenario)


def test_a_seller_that_forgot_a_delivered_order_does_not_refund_it():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        neg = await alice._negotiate(cand(tok), 40.0)
        eid, state, _ = await pay_into_escrow(w, alice, neg)        # delivered, not confirmed yet
        assert state == TaskState.COMPLETED
        shop._orders.clear(), shop._filled_quotes.clear()           # the seller lost its books (a restart)
        clock.get_clock().advance(2 * 3600)                         # and the quote has expired meanwhile
        again = await alice.send(shop.rpc_url, {
            "type": "agora.funded", "escrowId": eid, "checkout": neg["checkout"],
            "checkoutMandate": checkout_mandate(alice.key, neg["checkout"]), "openCheckoutMandate": alice.open_checkout,
            "signed": signed(alice.key, shop.did, "agora.funded", escrowId=eid)})
        # the escrow has the carrier's receipt on record: the buyer gets neither a second parcel nor her money back
        assert alice.status_data(again)["type"] == "agora.error"
        assert w.escrow.contracts[eid]["status"] == "funded" and shelf(shop).inventory == 19
        assert shop.metrics.counters.get("orders_cancelled", 0) == 0
    run(scenario)


def test_an_answer_lost_on_the_way_does_not_lose_the_order():
    async def scenario(w):
        farm, roaster = supplier(w), w.maker("roaster", stock=0)
        press, alice = info_shop(w), w.person("alice", ["report"], funds=300.0)
        await w.up()
        await farm.produce(RAW)
        report_tok = await press.produce("report", paid=True)
        await w.gossip()

        def lose_the_answer(buyer):
            real = buyer._tell_funded

            async def tell(*args):
                await real(*args)                 # the seller got it and delivered; the reply never arrived
                return None
            buyer._tell_funded = tell
            return real
        # goods: a maker's raw materials
        real = lose_the_answer(roaster.buyer)
        need = roaster.buyer.profile.add_need(text="green coffee beans", kind=PHYSICAL, category=RAW, max_price=12.0,
                                              quantity=40, purpose="input")
        first = await roaster.buy_step()
        assert [p["status"] for p in first["purchases"]] == ["undelivered"] and roaster.seller.stock[RAW] == 0
        assert farm.metrics.counters["orders"] == 1 and len(roaster.buyer.open_orders) == 1
        roaster.buyer._tell_funded = real
        second = await roaster.buy_step()         # the escrow holds the carrier's receipt: the purchase is finished
        (done,) = second["purchases"]
        assert done["status"] == "completed" and done["followedUp"] and done["need"] == need.need_id
        assert roaster.seller.stock[RAW] == 40 and not need.is_open() and roaster.buyer.open_orders == {}
        assert farm.metrics.counters["orders"] == 1                      # shipped once, paid once
        assert w.bank.balances[w.escrow.did] == pytest.approx(w.escrow.metrics.counters["fees"])

        # information: the content itself is what the escrow keeps for the buyer
        real = lose_the_answer(alice)
        deal = await alice.buy(cand(report_tok), reservation=40)
        assert deal["status"] == "undelivered"
        alice._tell_funded = real
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and done["kind"] == INFORMATION and alice.open_orders == {}
        # only the buyer can collect it
        (eid,) = [e for e, c in w.escrow.contracts.items() if c["co"]["buyer"] == alice.did]
        ask = sign_instruction(roaster.key, {"type": "agora.collect", "target": w.escrow.did, "escrowId": eid})
        assert alice.status_data(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.collect",
                                                                     "instruction": ask}))["type"] == "agora.error"
        # ... and a request of hers that someone overheard does not work a second time
        hers = {"type": "agora.escrow.collect", "instruction": sign_instruction(
            alice.key, {"type": "agora.collect", "target": w.escrow.did, "escrowId": eid})}
        assert alice.status_data(await alice.send(w.escrow.rpc_url, hers))["type"] == "agora.escrow.proof"
        assert alice.status_data(await roaster.send(w.escrow.rpc_url, hers))["type"] == "agora.error"
        # and content that is not what was promised is not taken as delivery
        bait = make_content(press.key, offer_id=verify_offer(report_tok)["offerId"], content="lorem ipsum", buyer=alice.did)
        neg = await alice._negotiate(cand(report_tok), 40.0)
        eid2, _, _ = await pay_into_escrow(w, alice, neg, tell=False)
        refused = alice.status_data(await press.send(w.escrow.rpc_url, {"type": "agora.escrow.delivered",
                                                                        "escrowId": eid2, "proof": bait}))
        assert refused["type"] == "agora.error" and w.escrow.contracts[eid2]["delivered_at"] is None
    run(scenario)


# --------------------------------------------------------------------------- cheap talk and cheap identities


def test_what_buyers_say_moves_a_price_only_so_far():
    async def scenario(w):
        shop = shop_of(w)
        await w.up()
        tok = await shop.produce("coffee")
        offer = verify_offer(tok)
        assert shop.price_for("coffee") == 30.0
        for round_ in range(12):     # round after round, a made-up audience asks, is answered, and says "too expensive"
            for i in range(6):
                key = KeyPair.from_seed(f"voice{round_}-{i}")
                asker = type("Asker", (), {"key": key})()
                from agora.mind.profile import Need
                from agora.skills.market import signed_query
                need = Need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
                await shop.send(shop.rpc_url, signed_query(asker, shop.did, need, region="SG"))
                shop._record_feedback(make_feedback(key, to=shop.did, offer_id=offer["offerId"], decision="reject",
                                                    reasons=["too-expensive"]))
            await shop.step()
        assert shop.feedback_stats["coffee"]["n"] == 72
        assert shop.price_factor["coffee"] == pytest.approx(shop.talk_floor) and shop.price_for("coffee") == 25.5
    run(scenario)


def test_many_unknown_reviewers_count_as_one_voice():
    async def scenario(w):
        brand = w.maker("brand", stock=60)
        ring = [w.lab(f"ring{i}", {brand.did: 1.0}) for i in range(8)]
        honest = w.lab("honest", {brand.did: 0.2})
        alice = w.person("alice", ["coffee"], reviewers=[honest.did])
        bob = w.person("bob", ["coffee"])
        await w.up()
        tok = await brand.seller.produce("coffee")
        await w.gossip()
        for lab in ring + [honest]:      # each of them really buys one and writes it up: the purchases are real
            lab.buyer.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0,
                                       only_producer=brand.did, purpose="sample")
            await lab.buy_step()
        await w.gossip(rounds=3)
        item = [cand(tok)]
        offer_id = item[0].offer_id
        # bob relies on nobody: nine reviewers he cannot tell apart are one voice of an unknown's weight
        q_bob = (await bob.skills.call(bob, "evidence", items=item))[offer_id]
        mean = (8 * 1.0 + 0.2) / 9
        assert q_bob["n"] == 9 and q_bob["q"] == pytest.approx((UNTESTED_Q + 0.2 * mean) / 1.2, abs=1e-3)
        # alice's principal chose the honest one: it counts on its own, the ring of eight still as one
        q_alice = (await alice.skills.call(alice, "evidence", items=item))[offer_id]
        assert q_alice["q"] == pytest.approx((UNTESTED_Q + 1.2 * 0.2 + 0.2 * 1.0) / 2.4, abs=1e-3) and q_alice["q"] < 0.4
        # a reviewer she has been able to check against a purchase of her own counts for itself from then on
        alice.memory.labs[ring[0].did].update(n=1, err=0.8)
        q_after = (await alice.skills.call(alice, "evidence", items=item))[offer_id]
        assert q_after["q"] < q_alice["q"] + 0.05
    run(scenario)
