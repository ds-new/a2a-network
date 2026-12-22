"""Third verification round: the arithmetic of money, and the instant of delivery.

  * money only moves forwards: the bank refuses amounts that are not positive, by mandate or by transfer order;
  * what an escrow pays out for an order is what came in for it: checkouts whose numbers do not add up, or
    that promise more in referral fees than the price, are not checkouts at all;
  * a buyer cannot take its money back in the instant the seller delivers: the seller has the escrow hold
    the money first, and hands over paid content only once the escrow has it on record;
  * a seller that could not be reached when the buyer had paid is told again; the need waits for that order
    instead of being ordered a second time;
  * a claim that fails for a passing reason is made again;
  * unpaid escrow contracts, and tasks of dropped negotiations, do not pile up.
"""

import asyncio

import pytest
from test_hardening import accept, cand, pay_into_escrow, rfq_as, shelf, shop_of
from test_order_safety import DAY, info_shop
from test_prosumer import run

from agora import clock
from agora.a2a.types import TaskState
from agora.crypto import KeyPair
from agora.protocol.mandates import (checkout_mandate, open_checkout_mandate, open_payment_mandate, payment_mandate,
                                     _sign)
from agora.protocol.records import sign_instruction, verify_checkout_signature, verify_settlement
from agora.protocol.schema import (INFORMATION, MAX_REFERRAL_BPS, PHYSICAL, ProtocolError, check_checkout, make_checkout,
                                   make_offer, make_signed, verify_checkout, verify_offer)

# --------------------------------------------------------------------------- the bank


def test_money_only_moves_forwards():
    async def scenario(w):
        alice = w.person("alice", funds=300.0)
        thief = KeyPair.from_seed("thief")
        w.bank.open_account(thief.did, 0.0)
        await w.up()
        before = dict(w.bank.balances)
        # 1) a mandate the thief signs for itself, with no amount range in it, and a "payment" of -100 to alice
        loose = _sign({"vct": "mandate.payment.open.1", "constraints": [], "cnf": {"kid": thief.did},
                       "payment_instrument": {"type": "agora.account", "holder": thief.did},
                       "iat": clock.now(), "exp": clock.now() + 3600}, thief)
        for amount in (-100.0, 0.0):
            pm = payment_mandate(thief, transaction_id="t1", payee=alice.principal_did, amount=amount, currency="USD",
                                 holder=thief.did)
            res = await alice.send(w.bank.rpc_url, {"type": "agora.pay", "openPaymentMandate": loose,
                                                    "paymentMandate": pm, "reference": "t1"})
            assert alice.status_data(res)["type"] == "agora.error"
        # 2) a signed transfer order of a negative amount
        for amount in (-50.0, 0.0):
            order = sign_instruction(thief, {"type": "agora.transfer-order", "to": alice.principal_did, "amount": amount,
                                             "currency": "USD", "reference": "gift"})
            res = await alice.send(w.bank.rpc_url, {"type": "agora.transfer", "orders": [order]})
            assert alice.status_data(res)["type"] == "agora.error"
        assert dict(w.bank.balances) == before
        # ... or of an amount in a currency this ledger does not keep
        order = sign_instruction(alice.key, {"type": "agora.transfer-order", "to": thief.did, "amount": 5.0,
                                             "currency": "XYZ", "reference": "odd"})
        assert alice.status_data(await alice.send(w.bank.rpc_url, {"type": "agora.transfer", "orders": [order]}))["type"] == "agora.error"
        assert dict(w.bank.balances) == before
        # 3) and a mandate whose own range is nonsense authorizes nothing
        odd = open_payment_mandate(thief, thief.did, max_amount=-1.0, budget=-1.0)
        pm = payment_mandate(thief, transaction_id="t2", payee=alice.principal_did, amount=-1.0, currency="USD", holder=thief.did)
        res = await alice.send(w.bank.rpc_url, {"type": "agora.pay", "openPaymentMandate": odd, "paymentMandate": pm,
                                                "reference": "t2"})
        assert alice.status_data(res)["type"] == "agora.error" and dict(w.bank.balances) == before
    run(scenario)


# --------------------------------------------------------------------------- checkouts that do not add up


def _offer(key):
    return make_offer(key, producer_url="http://m/a2a", kind=PHYSICAL, title="thing", description="a thing",
                      category="coffee", price=10.0, inventory=5, ship_regions=["SG"])[1]


def _checkout(key, buyer, escrow, carrier=None, **changes):
    token = make_checkout(key, buyer=buyer, offer=_offer(key), quantity=1, unit_price=10.0, escrow=escrow,
                          referral_chain=[], region="SG", round_idx=0, carrier=carrier)
    co = verify_checkout(token)
    co.pop("checkoutId", None)
    for path, value in changes.items():
        node, *rest = path.split("__")
        target = co
        for part in [node, *rest][:-1]:
            target = target[int(part)] if part.isdigit() else target[part]
        target[[node, *rest][-1]] = value
    return make_signed("checkout", co, key)


@pytest.mark.parametrize("changes", [
    {"referral__bps": 58_000},                       # pays out 5.8 times the price in referral fees
    {"referral__bps": MAX_REFERRAL_BPS + 1},
    {"referral__bps": -1},
    {"referral__chain": ["a"] * 7},
    {"total__amount": -10.0},
    {"total__amount": 0.0},
    {"total__amount": 1000.0},                       # not what the lines come to
    {"lineItems__0__quantity": 0},
    {"lineItems__0__quantity": -3},
    {"lineItems__0__quantity": 1.5},
    {"lineItems__0__unitPrice": -10.0},
    {"shipping__fee": -5.0},
    {"exp": 9e12},                                   # "valid" for thousands of years
    {"lineItems": []},
    {"lineItems__0__quantity": 10 ** 400},           # too large to multiply: refused, not a crash
    {"lineItems__0__quantity": True},
    {"total": [10.0]},
    {"total__currency": None},
    {"shipping": [1]},
    {"referral": "none"},
    {"iat": "now"},
])
def test_a_checkout_whose_numbers_do_not_add_up_is_no_checkout(changes):
    seller, buyer, escrow = KeyPair.from_seed("m"), KeyPair.from_seed("b"), KeyPair.from_seed("e")
    assert verify_checkout(_checkout(seller, buyer.did, escrow.did))["total"]["amount"] == 10.0
    bad = _checkout(seller, buyer.did, escrow.did, **changes)
    with pytest.raises(ProtocolError):
        verify_checkout(bad)
    with pytest.raises(ProtocolError):
        verify_checkout_signature(bad)               # nor does it settle anything later


def test_an_offer_with_numbers_out_of_range_is_not_taken():
    key = KeyPair.from_seed("m")
    good = _offer(key)
    for field, value in (("price", {"amount": -5.0, "currency": "USD"}), ("referral", {"bps": 20_000, "maxDepth": 3}),
                         ("referral", {"bps": 500, "maxDepth": 99}), ("inventory", -1), ("minQuantity", 0)):
        body = {k: v for k, v in good.items() if k != "offerId"}
        body[field] = value
        with pytest.raises(ProtocolError):
            verify_offer(make_signed("offer", body, key, "offerId"))


def test_what_an_escrow_pays_out_for_an_order_is_what_came_in_for_it():
    async def scenario(w):
        shop = shop_of(w)
        alice, mallory = w.person("alice", ["coffee"], funds=300.0), w.person("mallory", funds=100.0)
        await w.up()
        tok = await shop.produce("coffee")
        await pay_into_escrow(w, alice, await alice._negotiate(cand(tok), 40.0))     # honest money held in escrow
        held = w.bank.balances[w.escrow.did]
        assert held > 20
        # mallory is seller and buyer of her own "order": 10.00, of which 580% goes to her other identity
        seller, sybil = KeyPair.from_seed("mallory-shop"), KeyPair.from_seed("mallory-sybil")
        for bps in (58_000, 10_000, MAX_REFERRAL_BPS + 1):
            checkout = _checkout(seller, mallory.did, w.escrow.did, w.carrier.did, referral__bps=bps, referral__chain=[sybil.did])
            res = await mallory.send(w.escrow.rpc_url, {
                "type": "agora.escrow.open", "checkout": checkout, "checkoutMandate": checkout_mandate(mallory.key, checkout),
                "openCheckoutMandate": mallory.open_checkout})
            assert mallory.status_data(res)["type"] == "agora.error"
        assert w.bank.balances[w.escrow.did] == held and w.bank.balances.get(sybil.did, 0.0) == 0.0
        # at the limit the shares still fit inside the price: the seller gets what is left, nobody else's money moves
        checkout = _checkout(seller, mallory.did, w.escrow.did, w.carrier.did, referral__bps=MAX_REFERRAL_BPS, referral__chain=[sybil.did])
        opened = mallory.status_data(await mallory.send(w.escrow.rpc_url, {
            "type": "agora.escrow.open", "checkout": checkout, "checkoutMandate": checkout_mandate(mallory.key, checkout),
            "openCheckoutMandate": mallory.open_checkout}))
        pm = payment_mandate(mallory.key, transaction_id=opened["escrowId"], payee=w.escrow.did, amount=10.0, currency="USD",
                             holder=mallory.principal_did)
        paid = mallory.status_data(await mallory.send(w.bank.rpc_url, {
            "type": "agora.pay", "openPaymentMandate": mallory.open_payment, "paymentMandate": pm,
            "reference": opened["escrowId"]}))
        await mallory.send(w.escrow.rpc_url, {"type": "agora.escrow.fund", "escrowId": opened["escrowId"], "receipt": paid["receipt"]})
        release = sign_instruction(mallory.key, {"type": "agora.release", "escrowId": opened["escrowId"]})
        st = mallory.status_data(await mallory.send(w.escrow.rpc_url, {"type": "agora.escrow.release", "instruction": release}))
        assert st["type"] == "agora.settlement"
        fee = round(10.0 * w.escrow.fee_bps / 10_000, 2)
        assert w.bank.balances[sybil.did] == 5.0 and w.bank.balances[seller.did] == pytest.approx(5.0 - fee)
        assert w.bank.balances[w.escrow.did] == pytest.approx(held + fee)
    run(scenario)


# --------------------------------------------------------------------------- the instant of delivery


@pytest.mark.parametrize("kind,slow", [(PHYSICAL, "reclaim"), (PHYSICAL, "status"), (INFORMATION, "reclaim"),
                                       (INFORMATION, "status"), (INFORMATION, "delivered")])
def test_a_buyer_cannot_take_the_money_back_in_the_instant_the_seller_delivers(kind, slow):
    async def scenario(w):
        shop = shop_of(w) if kind == PHYSICAL else info_shop(w)
        alice = w.person("alice", ["coffee", "report"], funds=300.0)
        await w.up()
        tok = await (shop.produce("coffee") if kind == PHYSICAL else shop.produce("report", paid=True))
        neg = await alice._negotiate(cand(tok), 40.0)
        await accept(alice, neg)
        eid, _, _ = await pay_into_escrow(w, alice, neg, accepted=False, tell=False)   # paid; the seller is not told
        price = w.escrow.contracts[eid]["co"]["total"]["amount"]
        clock.get_clock().advance(DAY + 60)                                           # ... until the money can be reclaimed
        handler = w.escrow.handlers[f"agora.escrow.{slow}"]

        async def delayed(ctx, data, handle):      # whichever message is held up on the wire, the outcome must be whole
            await asyncio.sleep(0.02)
            return await handler(ctx, data, handle)
        w.escrow.handlers[f"agora.escrow.{slow}"] = delayed
        reclaim = sign_instruction(alice.key, {"type": "agora.reclaim", "escrowId": eid})
        told, back = await asyncio.gather(
            alice._tell_funded(neg["url"], neg["seller"], neg["tid"], eid, neg["checkout"]),
            alice.send(w.escrow.rpc_url, {"type": "agora.escrow.reclaim", "instruction": reclaim}))
        got_it = told is not None
        refunded = alice.status_data(back)["type"] == "agora.settlement"
        assert got_it != refunded                    # the goods or the money, never both, never neither
        assert w.bank.balances[alice.principal_did] == pytest.approx(300.0 if refunded else 300.0 - price)
        if kind == PHYSICAL:
            assert shelf(shop).inventory == (20 if refunded else 19)
            assert w.carrier.metrics.counters.get("shipments", 0) == (0 if refunded else 1)
        assert w.escrow.contracts[eid]["status"] == ("cancelled" if refunded else "funded")   # (the seller never had it)
        assert (w.escrow.contracts[eid]["delivered_at"] is not None) == got_it
        assert (eid in shop.unsettled) == got_it
    run(scenario)


def test_honest_content_is_handed_over_only_once_the_escrow_has_it_on_record():
    async def scenario(w):
        press = info_shop(w)
        alice = w.person("alice", ["report"], funds=300.0)
        await w.up()
        tok = await press.produce("report", paid=True)
        noted = w.escrow.handlers["agora.escrow.delivered"]

        async def down(ctx, data, handle):
            raise RuntimeError("escrow is busy")
        w.escrow.handlers["agora.escrow.delivered"] = down
        deal = await alice.buy(cand(tok), reservation=40)
        # the seller filled the order but could not register the delivery: the content stays with it for now
        assert deal["status"] == "undelivered" and press.metrics.counters["orders"] == 1
        (eid,) = alice.open_orders
        assert press._orders[eid]["noted"] is False and w.escrow.contracts[eid]["delivered_at"] is None
        w.escrow.handlers["agora.escrow.delivered"] = noted
        # at her next tick she asks again; this time the delivery goes on record and the content with it
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and press._orders[eid]["noted"] is True
        assert press.metrics.counters["orders"] == 1 and alice.open_orders == {}
    run(scenario)


# --------------------------------------------------------------------------- failures that pass


def test_a_seller_that_could_not_be_reached_is_told_again_and_the_need_is_not_ordered_twice():
    async def scenario(w):
        shop, other = shop_of(w), shop_of(w, "other")
        alice = w.person("alice", ["coffee"], funds=300.0, compare_quotes=False)
        await w.up()
        for m in (shop, other):
            await m.produce("coffee")
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        real, state = alice.send, {"down": True}

        async def send(url, data, **kw):          # whichever seller she picks cannot be reached when she reports the payment
            if state["down"] and data.get("type") == "agora.funded":
                raise ConnectionError("seller unreachable")
            return await real(url, data, **kw)
        alice.send = send
        first = await alice.step()
        (deal,) = first["purchases"]
        assert deal["status"] == "undelivered" and need.status == "pending" and len(alice.open_orders) == 1
        spent = 300.0 - w.bank.balances[alice.principal_did]
        seller = shop if deal["producer"] == shop.did else other
        assert seller.metrics.counters.get("orders", 0) == 0
        # still unreachable at the next tick: she does not order the same thing from someone else meanwhile
        second = await alice.step()
        assert second["purchases"] == [] and w.bank.balances[alice.principal_did] == pytest.approx(300.0 - spent)
        state["down"] = False
        third = await alice.step()
        (done,) = third["purchases"]
        assert done["status"] == "completed" and done["followedUp"] and done["producer"] == seller.did
        assert need.status == "satisfied" and alice.open_orders == {}
        assert shop.metrics.counters.get("orders", 0) + other.metrics.counters.get("orders", 0) == 1
        assert w.bank.balances[alice.principal_did] == pytest.approx(300.0 - spent)     # paid once
    run(scenario)


def test_a_claim_that_fails_for_a_passing_reason_is_made_again():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        eid, _, _ = await pay_into_escrow(w, alice, await alice._negotiate(cand(tok), 40.0))   # delivered, never confirmed
        clock.get_clock().advance(3 * DAY + 60)
        transfer = w.bank.handlers["agora.transfer"]

        async def bank_down(ctx, data, handle):
            raise RuntimeError("bank is down")
        w.bank.handlers["agora.transfer"] = bank_down
        assert (await shop.step())["claimed"] == 0
        assert eid in shop.unsettled and w.escrow.contracts[eid]["status"] == "funded"   # nothing lost, nothing forgotten
        w.bank.handlers["agora.transfer"] = transfer
        assert (await shop.step())["claimed"] == 1 and shop.unsettled == {}
        assert w.escrow.contracts[eid]["status"] == "released" and w.bank.balances[shop.did] > 0
    run(scenario)


def test_a_release_whose_answer_is_lost_is_not_a_second_order():
    async def scenario(w):
        shop, other = shop_of(w), shop_of(w, "other")
        alice = w.person("alice", ["coffee"], funds=300.0, compare_quotes=False)
        await w.up()
        for m in (shop, other):
            await m.produce("coffee")
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        real, state = alice.send, {"lose": True}

        async def send(url, data, **kw):          # the escrow releases the money; its answer never arrives
            res = await real(url, data, **kw)
            if state["lose"] and data.get("type") == "agora.escrow.release":
                state["lose"] = False
                raise ConnectionError("connection lost")
            return res
        alice.send = send
        first = await alice.step()
        (deal,) = first["purchases"]
        seller = shop if deal["producer"] == shop.did else other
        (eid,) = alice.open_orders
        # delivered and paid for: this is not held against the seller, and the offer is not written off
        assert deal["status"] == "unsettled" and need.status == "pending"
        assert alice.memory.producers[seller.did]["negative"] == 0 and deal["offerId"] not in alice.memory.unsafe
        assert w.escrow.contracts[eid]["status"] == "released" and w.bank.balances[seller.did] > 0
        spent = 300.0 - w.bank.balances[alice.principal_did]
        second = await alice.step()               # she asks the escrow how the order stands, and gets the settlement
        (done,) = second["purchases"]
        assert done["status"] == "completed" and done["followedUp"] and done["escrowId"] == eid
        assert need.status == "satisfied" and alice.open_orders == {}
        assert verify_settlement(done["settlement"])["status"] == "released"
        assert len(alice.store.reviews) == 1      # and the review the purchase earns is written
        third = await alice.step()
        assert third["purchases"] == []
        assert shop.metrics.counters.get("orders", 0) + other.metrics.counters.get("orders", 0) == 1
        assert w.bank.balances[alice.principal_did] == pytest.approx(300.0 - spent)     # paid once
    run(scenario)


@pytest.mark.parametrize("good", [True, False])
def test_a_seller_paid_while_the_buyer_was_away_is_a_closed_purchase(good):
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0, compare_quotes=False)
        await w.up()
        await shop.produce("coffee")
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        real, state = alice.send, {"away": True}

        async def send(url, data, **kw):          # she loses the escrow right after the delivery, for days
            if state["away"] and url == w.escrow.rpc_url and data.get("type") in (
                    "agora.escrow.release", "agora.escrow.dispute", "agora.escrow.collect"):
                raise ConnectionError("escrow unreachable")
            return await real(url, data, **kw)
        alice.send = send
        first = await alice.step()
        (deal,) = first["purchases"]
        (eid,) = alice.open_orders
        assert deal["status"] == "unsettled" and need.status == "pending"
        clock.get_clock().advance(3 * DAY + 60)    # the seller waits its time, then takes the money for goods delivered
        assert (await shop.step())["claimed"] == 1 and w.escrow.contracts[eid]["status"] == "released"
        state["away"] = False
        if not good:                               # ... and what she finds in the parcel is not what was promised
            alice.principal.inspect = lambda offer: (False, 2)
        second = await alice.step()
        (done,) = [p for p in second["purchases"] if p.get("escrowId") == eid]
        assert done["followedUp"] and alice.open_orders.get(eid) is None
        (_, review), = alice.store.reviews.values()
        if good:
            assert done["status"] == "completed" and need.status == "satisfied" and review["rating"] >= 3
            assert shop.metrics.counters["orders"] == 1          # the need is met: nothing is ordered again
        else:
            # too late to dispute: the money is gone, the review says what she got, and the need is still hers
            assert done["status"] == "dispute_rejected" and need.status != "satisfied" and review["rating"] == 1
    run(scenario)


def test_goods_said_to_go_back_that_never_do_leave_neither_side_waiting_for_ever():
    async def scenario(w):
        shop, other = shop_of(w), shop_of(w, "other")
        alice = w.person("alice", ["coffee"], funds=300.0, compare_quotes=False)
        await w.up()
        for m in (shop, other):
            await m.produce("coffee")
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        inspect = alice.principal.inspect
        alice.principal.inspect = lambda offer: (False, 1)     # she does not like what arrived ...
        w.carrier.confirm_return = lambda co: False            # ... and never hands the parcel back to the carrier
        first = await alice.step()
        (deal,) = first["purchases"]
        (eid,) = alice.open_orders
        assert deal["status"] == "returning" and w.escrow.contracts[eid]["status"] == "funded"
        # the escrow waits for the parcel for a week; the need is hers to fill elsewhere meanwhile
        assert need.status == "open"
        alice.principal.inspect = inspect
        second = await alice.step()
        done = [p for p in second["purchases"] if p["status"] == "completed"]
        assert len(done) == 1 and done[0]["producer"] != deal["producer"] and need.status == "satisfied"
        first_seller = shop if deal["producer"] == shop.did else other
        clock.get_clock().advance(3 * DAY + 60)
        assert (await first_seller.step())["claimed"] == 0
        clock.get_clock().advance(4 * DAY)
        assert (await first_seller.step())["claimed"] == 1
        await alice.step()
        assert alice.open_orders == {} and need.status == "satisfied"
    run(scenario)


# --------------------------------------------------------------------------- what costs nothing is not kept for ever


def test_unpaid_escrow_contracts_and_tasks_of_dropped_negotiations_do_not_pile_up():
    async def scenario(w):
        shop = shop_of(w)
        shop.max_open_total = 4
        w.escrow.max_unpaid = 5
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        first = None
        for i in range(30):      # made-up buyers ask for a price and open an escrow contract each; nobody pays
            key = KeyPair.from_seed(f"sybil{i}")
            _, checkout = await rfq_as(alice, key, shop, tok, escrows=w.trusted)
            own = open_checkout_mandate(key, key.did, line_items=[{"maxQuantity": 1}])
            res = alice.status_data(await alice.send(w.escrow.rpc_url, {
                "type": "agora.escrow.open", "checkout": checkout, "checkoutMandate": checkout_mandate(key, checkout),
                "openCheckoutMandate": own}))
            first = first or res["escrowId"]
        assert len(w.escrow.contracts) == 5 and len(w.escrow._by_checkout) == 5 and first not in w.escrow.contracts
        assert len(shop.negotiations) == 4 and len(shop.task_owner) == 30   # a finished task still has an owner
        open_tasks = [t for t in shop.server.tasks.values() if t["status"]["state"] not in TaskState.TERMINAL]
        assert len(open_tasks) == 4 and shop.metrics.counters["negotiations_evicted"] == 26
        # an honest order still goes through in the middle of all this
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
        # and a quote nobody took up is closed when it expires
        clock.get_clock().advance(3601)
        await shop.step()
        assert shop.negotiations == {}
        assert all(t["status"]["state"] in TaskState.TERMINAL for t in shop.server.tasks.values())
        # and finished tasks, with who owned them, are forgotten a day later
        clock.get_clock().advance(DAY + 1)
        await shop.step()
        assert shop.server.tasks == {} and shop.task_owner == {}
    run(scenario)


def test_check_checkout_accepts_what_sellers_really_sign():
    key, buyer, escrow = KeyPair.from_seed("m"), KeyPair.from_seed("b"), KeyPair.from_seed("e")
    for qty, unit in ((1, 24.38), (40, 6.67), (3, 0.01), (2, 149.995)):
        token = make_checkout(key, buyer=buyer.did, offer=_offer(key), quantity=qty, unit_price=unit, escrow=escrow.did,
                              referral_chain=[], region="SG", round_idx=0)
        co = check_checkout(verify_checkout(token))
        assert co["total"]["amount"] == pytest.approx(round(round(unit, 2) * qty, 2))
