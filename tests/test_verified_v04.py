"""What the independent verification of v0.4 found. Each test is one of its findings, turned round.

  * money is counted in whole cents: what is moved and what the receipt says are the same number;
  * a payment receipt is used up when what it is for has been done and written down, not before;
  * a seller's record holds what the seller took on, not what somebody else can stage at no cost;
  * a stranger without an account leaves no traces in the bank;
  * someone who is blocked is answered like anyone else, and what people write about themselves stays in its box;
  * an open request is not an open door: each seller gets a few answers to it, not the whole queue;
  * a model's answer of any shape costs the agent nothing but the model;
  * authority that runs out is renewed, by the principal and nobody else;
  * goods that came back are counted once, whatever is killed when;
  * a "no" to something sent again is about the second time, not about the first;
  * information that was paid for is read in the end, however long its buyer was away;
  * an escrow takes on what it can judge and pay out, and nothing else;
  * an order that was called off is off, also for a request that is still on its way;
  * what a seller shows for a delivery is a claim: the carrier's signature counts, or the promised text itself;
  * goods that go back have the time to get there;
  * a state directory belongs to one process, and a full disk is a reason to wait, not to die.
"""

import asyncio
import json
import os

import httpx
import pytest
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from test_crash import lose_answers
from test_hardening import cand, pay_into_escrow, shelf, shop_of
from test_llm_brain import MockLLM, llm_brain
from test_open_network import human
from test_prosumer import peer, run
from test_social import person

from agora import clock
from agora.agents import infra, merchant
from agora.agents.infra import LabelerAgent
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, jws_decode_unverified, jws_sign
from agora.llm import LLMClient
from agora.mind.brain import Decision, LLMBrain
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.memory import Recent
from agora.mind.trajectory import Trajectories
from agora.net import MemoryNetwork
from agora.node import crashtest
from agora.node import store as st
from agora.node.config import ConfigError, _Table, parse_config
from agora.node.config import _need as need_of
from agora.node.localnet import free_ports
from agora.node.page import buyers_view
from agora.node.runtime import Node
from agora.protocol.mandates import MandateError, renewed, standing_mandates
from agora.protocol.records import make_content, make_delivery, make_label, sign_instruction, verify_settlement
from agora.protocol.schema import INFORMATION, PHYSICAL, ProtocolError, checkout_hash, is_money, make_offer, verify_intent
from agora.ranking.pipeline import Candidate

DAY = 86400.0


def test_what_counts_as_money():
    for x in (0.01, 1, 9.99, 0.1 + 0.2, 123456.78, 1e9):
        assert is_money(x), x
    for x in (0, 0.0, -1, 0.001, 1e-15, 9.995001, 0.005, float("nan"), float("inf"), True, "5", None):
        assert not is_money(x), x


async def transfer(w, who, orders):
    tokens = [sign_instruction(who, {"type": "agora.transfer-order", "currency": "USD", **o}) for o in orders]
    return w.escrow.status_data(await w.escrow.send(w.bank.rpc_url, {"type": "agora.transfer", "orders": tokens}))


def test_half_a_cent_cannot_be_made_into_a_cent():
    async def scenario(w):
        await w.up()
        mallory = KeyPair.from_seed("mallory")
        w.bank.open_account(mallory.did, 10.0)
        w.bank.open_account(w.escrow.did, 50.0)
        for amount in (9.995001, 0.004, 1e-15):
            assert (await transfer(w, mallory, [{"to": w.escrow.did, "amount": amount, "reference": "x"}]))["type"] == "agora.error"
        d = await transfer(w, mallory, [{"to": w.escrow.did, "amount": 3.0000000000000004, "reference": "y"}])   # (a sum of floats)
        assert jws_decode_unverified(d["receipts"][0])[1]["amount"] == 3.0
        assert w.bank.balances[mallory.did] == 7.0 and w.bank.balances[w.escrow.did] == 53.0
    run(scenario)


def test_strangers_leave_no_traces_in_the_bank():
    async def scenario(w):
        await w.up()
        stranger, tenant = KeyPair.from_seed("stranger"), KeyPair.from_seed("tenant")
        w.bank.open_account(tenant.did, 1.0)
        for who, to in ((stranger, stranger), (stranger, tenant), (tenant, tenant)):   # nothing to pay with; nothing moves
            assert (await transfer(w, who, [{"to": to.did, "amount": 0.01, "reference": "r"}]))["type"] == "agora.error"
        many = [{"to": stranger.did, "amount": 0.01, "reference": f"r{i}"} for i in range(w.bank.max_orders + 1)]
        assert (await transfer(w, tenant, many))["type"] == "agora.error"
        assert (await transfer(w, tenant, [{"to": stranger.did, "amount": 0.01, "reference": "r" * 1000}]))["type"] == "agora.error"
        for i in range(5):
            fake = jws_sign({"iss": "x", "i": i}, stranger, typ="x")
            await w.escrow.send(w.bank.rpc_url, {"type": "agora.pay", "openPaymentMandate": fake, "paymentMandate": "x", "reference": "r"})
        assert w.bank.done == {} and dict(w.bank.spent) == {} and w.bank.balances[tenant.did] == 1.0
    run(scenario)


def test_a_payment_the_escrow_could_not_write_down_can_be_shown_again():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        real, failed = w.escrow.note, []

        def note(op, data):
            if op == "contract" and data["set"].get("status") == "funded" and not failed:
                failed.append(op)
                raise OSError(28, "No space left on device")
            return real(op, data)
        w.escrow.note = note
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "unsettled" and failed
        clock.get_clock().advance(3600)
        closed = await alice.follow_up_orders()
        assert [o["status"] for _, o in closed] == ["completed"] and alice.open_orders == {}
    run(scenario)


def test_a_snapshot_taken_while_a_payment_goes_back_does_not_lose_it(tmp_path):
    async def scenario():
        clock.set_clock(clock.VirtualClock())
        m = crashtest.Market(tmp_path)
        for h in m.hosts.values():
            await h.boot()
        bank, esc, alice = m.hosts["bank"], m.hosts["escrow"], m.hosts["alice"]
        a, key = alice.node.agent, alice.node.principal_key
        order = sign_instruction(key, {"type": "agora.transfer-order", "to": esc.did, "amount": 30.0, "currency": "USD", "reference": "gone"})
        (receipt,) = a.status_data(await a.send(f"{bank.url}/a2a", {"type": "agora.transfer", "orders": [order]}))["receipts"]
        started, gate = asyncio.Event(), asyncio.Event()

        async def hangs(url, msg, *x, **kw):
            started.set()
            await gate.wait()
            raise httpx.ReadTimeout("the bank did not answer")
        esc.node.agent.client.send_message = hangs
        show = {"type": "agora.escrow.fund", "escrowId": "gone", "receipt": receipt}
        ask = asyncio.create_task(a.send(f"{esc.url}/a2a", show))
        await started.wait()
        esc.node.snapshot()                      # a tick is over just now ...
        esc.dead = True                          # ... and then the process is killed
        gate.set()
        await asyncio.gather(ask, return_exceptions=True)
        await esc.boot()
        d = a.status_data(await a.send(f"{esc.url}/a2a", show))
        assert d["type"] == "agora.escrow.fund_refused" and d["returned"] == 30.0
        again = a.status_data(await a.send(f"{esc.url}/a2a", show))          # told again, and only told
        assert again["type"] == "agora.escrow.fund_refused" and again["returned"] == 30.0
        assert bank.node.agent.balances[key.did] == crashtest.FUNDS["alice"] and bank.node.agent.balances[esc.did] == 0
        for h in m.hosts.values():
            h.node.journal.close()
            h.node.ahead.close()
    try:
        asyncio.run(scenario())
    finally:
        clock.set_clock(clock.Clock())


@pytest.mark.parametrize("taken_on", [False, True])
def test_a_rival_cannot_ruin_a_record_with_orders_the_seller_never_heard_of(taken_on):
    async def scenario(w):
        shop = shop_of(w)
        customers = [w.person(f"c{i}", ["coffee"], funds=300.0) for i in range(4)]
        rival = w.person("rival", ["coffee"], funds=100.0)
        lab = LabelerAgent("lab", **w._base())
        w.agents.append(lab)
        await w.up()
        lab.peers[w.escrow.did] = peer(w.escrow)
        tok = await shop.produce("coffee")
        for c in customers:
            assert (await c.buy(cand(tok), reservation=40))["status"] == "completed"
        for _ in range(3):
            neg = await rival._negotiate(cand(tok), 40.0)
            eid, _, _ = await pay_into_escrow(w, rival, neg, tell=False)
            if taken_on:                         # the seller put its name to having the order, and then did not deliver
                await shop.send(w.escrow.rpc_url, {"type": "agora.escrow.lock", "instruction": sign_instruction(
                    shop.key, {"type": "agora.lock", "escrowId": eid})})
            clock.get_clock().advance(DAY + 60)
            d = rival.status_data(await rival.send(w.escrow.rpc_url, {"type": "agora.escrow.reclaim", "instruction": sign_instruction(
                rival.key, {"type": "agora.reclaim", "escrowId": eid})}))
            s = verify_settlement(d["settlement"])
            assert (s["status"], s["reason"]) == ("refunded" if taken_on else "cancelled", "not-delivered")
        assert w.bank.balances[rival.principal_did] == 100.0                        # the money came back in any case
        row = w.escrow.books[shop.did]
        assert (row["sales"], row["refunds"], row["cancelled"]) == ((4, 3, 0) if taken_on else (4, 0, 3))
        labels = [jws_decode_unverified(t)[1]["label"] for t in await lab.analyze()]
        assert labels == (["scam-risk"] if taken_on else [])
    run(scenario)


def test_someone_who_is_blocked_is_answered_like_anyone_else():
    async def scenario(w):
        alice, bob, dave = (person(w, n) for n in ("alice", "bob", "dave"))
        await w.up()

        async def meet(who):
            d = who.status_data(await who.send(bob.rpc_url, {"type": "agora.social.meet", "meet": sign_instruction(who.key, {
                "type": "agora.social.meet", "target": bob.did, "card": who.social.my_card()})}))
            return [jws_decode_unverified(t)[1]["agent"] for t in d["cards"]]
        before = await meet(alice), await meet(dave)
        await bob.unfriend(dave.did, block=True)
        clock.get_clock().advance(DAY)
        after = await meet(alice), await meet(dave)
        assert before[0][0] == before[1][0] == after[0][0] == after[1][0] == bob.did
        assert dave.did not in bob.social.people and dave.did not in after[0]         # and yet nobody is told of him any more
        for _ in range(4):
            last = await meet(alice), await meet(dave)
        assert last == ([], [])                                                       # both have asked too often today
    run(scenario)


def test_what_someone_writes_about_themselves_cannot_pass_for_who_they_are():
    async def scenario(w):
        alice, mallory = person(w, "alice"), person(w, "mallory")
        await w.up()
        alice.social.contacts[mallory.did] = {"name": "Mallory", "did": "did:key:bob", "email": "m@example.org", "age": 7}

        class Node:
            @staticmethod
            def library(n):
                return []
        (c,) = buyers_view(alice, Node)["people"]["contacts"]
        assert c == {"did": mallory.did, "details": {"name": "Mallory", "did": "did:key:bob", "email": "m@example.org"}}
    run(scenario)


def test_one_seller_does_not_fill_the_queue_through_an_open_request():
    async def scenario(w):
        flood, honest = shop_of(w, "flood"), shop_of(w, "honest")
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()

        async def ask(text):
            return await alice.publish_intent(alice.profile.add_need(text=text, kind=PHYSICAL, category="coffee", max_price=40.0))

        async def answer(shop, i, intent):
            tok, o = make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title=f"thing {i}", description="x", category="coffee",
                                price=30.0, inventory=5, ship_regions=["SG"])
            sig = sign_instruction(shop.key, {"type": "agora.proposal", "target": alice.did, "offerId": o["offerId"], "pitch": "",
                                              "grounds": {"type": "intent", "id": verify_intent(intent)["intentId"]}})
            d = shop.status_data(await shop.send(alice.rpc_url, {"type": "agora.proposal", "offer": tok, "proposal": sig, "grounds": intent}))
            return "in" if d["queued"] else jws_decode_unverified(d["feedback"])[1]["reasons"][0]
        first = await ask("espresso beans")
        most = alice.profile.max_per_producer_per_day
        assert [await answer(flood, i, first) for i in range(most + 5)] == ["in"] * most + ["rate-limit"] * 5
        assert await answer(honest, 0, first) == "in"
        assert await answer(flood, 99, await ask("filter coffee")) == "in"            # another request is another matter
    run(scenario)


def test_a_decision_is_reduced_to_what_a_decision_consists_of():
    parse = LLMBrain._parse
    d = parse({"action": "accept", "target": "i1", "args": {"need": ["n1"], "reasons": 7, "near": True, "worth": 9, "alternatives": [["x", 1]]}})
    assert d.args == {} and d.target == "i1"
    d = parse({"action": "propose", "target": ["i1"], "args": {"to": "a1", "url": "http://evil", "anyway": True, "factor": "x"}, "reasons": "all"})
    assert d.args == {"to": "a1"} and d.target is None
    d = parse({"action": "reject", "target": "i1", "args": {"reasons": ["off-topic", 5]}, "reason": None})
    assert d.args == {"reasons": ["off-topic", "5"]}


def test_a_model_cannot_call_a_request_met_that_is_not():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee", "news"], funds=300.0)
        alice.profile.exact_words = True
        await w.up()
        need = alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        reading = alice.profile.add_need(text="harvest news", kind=INFORMATION, category="news", max_price=5.0)

        def item(cat, title, price):
            text = {"paid_content": title, "teaser": "t"} if price else {"content": title}
            tok, o = make_offer(shop.key, producer_url=shop.rpc_url, kind=INFORMATION, title=title, description=title, category=cat, price=price,
                                **text)
            return Candidate(o["offerId"], tok, o, "cold")
        essay, note, report = item("news", "an essay on ferries", 0.0), item("news", "harvest news", 0.0), item("news", "harvest news in depth", 3.0)
        obs = {"items": [essay, note, report], "now": clock.now()}
        say = lambda it, n: LLMBrain._parse({"action": "accept", "target": it.offer_id, "args": {"need": n}})  # noqa: E731
        out = await alice.validate_decisions([say(essay, need.need_id), say(note, reading.need_id), say(report, reading.need_id)], obs)
        assert [(d.args.get("need"), d.args.get("near")) for d in out] == [(reading.need_id, True), (reading.need_id, False), (reading.need_id, True)]      # shown all the same (as something like it, whatever the model calls it); only one of them closes a request
    run(scenario)


def test_authority_is_renewed_by_the_principal_and_nobody_else():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=5000.0)
        await w.up()

        async def buy():
            return (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"]
        assert await buy() == "completed"
        old = alice.open_checkout, alice.open_payment
        clock.get_clock().advance(30 * DAY + 60)
        assert alice.mandates_until() < clock.now() and await buy() != "completed"
        with pytest.raises(MandateError):
            renewed(alice.open_payment, alice.key)
        alice.renew_mandates(alice.principal.key)
        assert alice.mandates_until() > clock.now() + 29 * DAY and await buy() == "completed"
        say = lambda t: {k: v for k, v in jws_decode_unverified(t)[1].items() if k not in ("iat", "exp", "jti")}  # noqa: E731
        assert [say(t) for t in old] == [say(alice.open_checkout), say(alice.open_payment)]          # the same authority, another term
    run(scenario)


def test_goods_that_came_back_are_counted_once_whatever_is_killed_when():
    """The parcel comes back, the shop puts the goods on the shelf and lists them again, and is killed before its next
    snapshot. Read back from its log, it had them on the shelf and did not know that it had; so it took them back again."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        made, before = shelf(shop).inventory, st.snapshot_seller(shop)
        log = []
        shop.note = lambda op, data: log.append({"op": op, "t": clock.now(), **data})
        alice.principal.quality = {shop.did: 0.0}                                    # not what was promised: it goes back
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "refunded"
        await shop.step()
        await shop.markdown("coffee")                                                 # lists what is on the shelf again
        assert shelf(shop).inventory == made and [e["op"] for e in log].count("order_closed") == 1
        again = shop_of(w, "again")
        again.listings.clear()
        st.restore_seller(again, before)
        for e in log:
            st.seller_catches_up(again, e)
        (order,) = again._orders.values()
        assert again.listings[order["sku"]].inventory == made and order["back"] and again.unsettled == {}
    run(scenario)


# --------------------------------------------------------------------------- a "no" is about the present


def clock_ahead(monkeypatch, module, key, seconds: float) -> None:
    """What this key signs from now on is dated ``seconds`` ahead."""
    real = module.sign_instruction

    def skewed(k, payload):
        if k is not key:
            return real(k, payload)
        clock.get_clock().advance(seconds)
        try:
            return real(k, payload)
        finally:
            clock.get_clock().advance(-seconds)
    monkeypatch.setattr(module, "sign_instruction", skewed)


def test_an_order_is_paid_out_once_whatever_the_bank_says_later(monkeypatch):
    """The bank paid the seller and its answer got lost. Then the escrow's clock was set six minutes ahead, so the bank
    turned its second order down. That was taken for "nothing has happened": the order could be refunded as well."""
    async def scenario(w):
        shop = shop_of(w)
        alice, bob = w.person("alice", ["coffee"], funds=300.0), w.person("bob", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        await pay_into_escrow(w, bob, await bob._negotiate(cand(tok), 40.0), tell=False)     # other people's money lies there too
        lose_answers(w.escrow, w.bank.rpc_url, "agora.transfer")
        await alice.buy(cand(tok), reservation=40)
        (eid,) = alice.open_orders
        c, sold = w.escrow.contracts[eid], w.bank.balances[shop.did]
        assert c["status"] == "settling" and sold > 0
        with monkeypatch.context() as m:
            clock_ahead(m, infra, w.escrow.key, 360.0)
            await w.escrow.upkeep()
        assert c["status"] == "settling" and w.escrow.metrics.counters["settlements_refused_later"] == 1
        back = sign_instruction(alice.key, {"type": "agora.return-order", "checkout": c["checkout"]})
        ret = alice.status_data(await alice.send(w.carrier.rpc_url, {"type": "agora.return", "order": back}))
        d = alice.status_data(await alice.send(w.escrow.rpc_url, {
            "type": "agora.escrow.dispute", "instruction": sign_instruction(alice.key, {"type": "agora.dispute", "escrowId": eid}),
            "evidence": ret["delivery"]}))
        assert d["type"] == "agora.error"
        await w.escrow.upkeep()
        assert c["status"] == "released" and w.bank.balances[shop.did] == sold
        owed = sum(x["co"]["total"]["amount"] for x in w.escrow.contracts.values() if x["status"] == "funded")
        assert w.bank.balances[w.escrow.did] >= owed
    run(scenario)


def test_an_order_that_was_paid_is_not_forgotten_because_the_mandate_has_changed():
    """The bank paid and its answer got lost; before the buyer asked, its principal had lowered what it may spend."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        lose_answers(alice, w.bank.rpc_url, "agora.pay")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = alice.open_orders
        assert alice.open_orders[eid]["receipt"] is None and w.bank.balances[alice.principal_did] < 300.0
        alice.open_checkout, alice.open_payment = standing_mandates(
            alice.principal.key, alice.did, line_items=[{"kind": PHYSICAL, "maxQuantity": 1}], max_amount=1.0, budget=1.0,
            allowed_payees=[w.escrow.did])
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and alice.open_orders == {}
    run(scenario)


def test_a_payment_that_was_called_off_does_not_arrive_later():
    """The bank is slow, not down: the order to pay is still on its way when the buyer has given up and asks."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held, real = held_up(alice, w.bank.rpc_url, "agora.pay")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        await alice.follow_up_orders()
        assert alice.open_orders == {} and alice.metrics.counters["orders_never_paid"] == 1
        late = alice.status_data(await real(*held[0]))                       # now it gets there
        assert late["type"] == "agora.error" and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


def test_a_seller_does_not_call_off_what_the_carrier_has_shipped(monkeypatch):
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        lose_answers(shop, w.carrier.rpc_url, "agora.ship")
        await alice.buy(cand(tok), reservation=40)
        (eid,) = alice.open_orders
        with monkeypatch.context() as m:
            clock_ahead(m, merchant, shop.key, 360.0)
            await shop.follow_up_orders()                                    # the carrier takes no order with such a date
        assert eid in shop._orders and w.escrow.contracts[eid]["status"] == "funded"
        await shop.follow_up_orders()
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and w.carrier.metrics.counters["shipments"] == 1
    run(scenario)


def held_up(agent, to: str, kind: str):
    """The first request of ``kind`` to ``to`` does not get there in time. Returns (what is held, the way it would have gone)."""
    real, held = agent.client.send_message, []

    async def slow(url, msg, *a, **kw):
        if url == to and msg["parts"][0].get("data", {}).get("type") == kind and not held:
            held.append((url, msg))
            raise httpx.ReadTimeout("no answer")
        return await real(url, msg, *a, **kw)
    agent.client.send_message = slow
    return held, real


@pytest.mark.parametrize("who", ["seller", "escrow"])
def test_a_shipping_order_that_is_late_ships_nothing(who):
    """The carrier has not got the order to ship yet when the seller calls the sale off, or the buyer takes its money back."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held, real = held_up(shop, w.carrier.rpc_url, "agora.ship")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = alice.open_orders
        clock.get_clock().advance(23.6 * 3600)
        if who == "seller":
            await shop.follow_up_orders()                                    # too late to ship: it calls the order off
            assert w.escrow.contracts[eid]["status"] == "cancelled" and shop._orders == {}
        else:
            clock.get_clock().advance(3600.0)
            await alice.follow_up_orders()
            assert w.escrow.contracts[eid]["status"] == "refunded"
            await shop.follow_up_orders()
        assert w.bank.balances[alice.principal_did] == 300.0 and shelf(shop).inventory == 20 and shop._orders == {}
        order = sign_instruction(shop.key, {"type": "agora.ship-order", "checkout": w.escrow.contracts[eid]["checkout"], "escrowId": eid})
        held[0][1]["parts"][0]["data"]["order"] = order                      # (dated anew: the test has let a day go by)
        late = shop.status_data(await real(*held[0]))
        assert late["type"] == "agora.error" and "called off" in late["error"] and "shipments" not in w.carrier.metrics.counters
        # nobody else can call an order off, and one that was shipped cannot be called off by anyone
        deal = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        co = w.escrow.contracts[deal["escrowId"]]["checkout"]
        ask = lambda key: {"type": "agora.call-off", "order": sign_instruction(key, {"type": "agora.call-off", "checkout": co})}  # noqa: E731
        assert alice.status_data(await alice.send(w.carrier.rpc_url, ask(alice.key)))["type"] == "agora.error"
        assert shop.status_data(await shop.send(w.carrier.rpc_url, ask(shop.key)))["type"] == "agora.delivery"
    run(scenario)


def test_a_dispute_that_the_bank_holds_up_is_a_refund_in_the_end():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        alice.principal.quality = {shop.did: 0.0}
        lose_answers(w.escrow, w.bank.rpc_url, "agora.transfer")
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        deal = await alice.buy(cand(await shop.produce("coffee")), reservation=40, need=need)
        assert deal["status"] == "unsettled" and need.status == "pending"
        await w.escrow.upkeep()
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "refunded" and done["rating"] == 1 and w.bank.balances[alice.principal_did] == 300.0
        assert alice.open_orders == {}
    run(scenario)


# --------------------------------------------------------------------------- information that was paid for


def paper_of(w, text: str):
    """Somebody who sells one piece of writing at a time."""
    n = iter(range(100))
    return w.seller("paper", {"news": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 4.0}}, lambda cat, paid, p: Listing(
        sku=f"issue-{next(n)}", kind=INFORMATION, title="harvest report", description="the harvest this week", category=cat, tags=["harvest"],
        list_price=p, content=text, teaser="the harvest"))


def test_paid_information_is_read_however_long_its_buyer_was_away():
    async def scenario(w):
        text = "frost in the south, prices up a tenth"
        shop = paper_of(w, text)
        alice = w.person("alice", ["coffee", "news"], funds=300.0)
        await w.up()
        tok = await shop.produce("news")
        library, real = {}, alice.client.send_message
        alice.on_content = lambda eid, offer, content: library.__setitem__(eid, content)

        async def dying(url, msg, *a, **kw):
            res = await real(url, msg, *a, **kw)
            if msg["parts"][0].get("data", {}).get("type") == "agora.funded":
                raise httpx.ReadTimeout("killed before it could read the answer")
            return res
        for seller_remembers, escrow_keeps in ((True, True), (False, True), (True, False), (False, False)):
            library.clear()
            alice.memory.read = Recent()
            alice.client.send_message = dying
            await alice.buy(cand(tok), reservation=5)
            (eid,) = alice.open_orders
            clock.get_clock().advance(80 * 3600.0)                            # longer than the seller has to wait
            assert await shop.follow_up_orders() == 1 and library == {}
            alice.client.send_message = real
            clock.get_clock().advance((40 if not escrow_keeps else 1) * DAY)
            w.escrow.housekeeping()
            if not seller_remembers:
                shop._orders.clear()
            assert (w.escrow.contracts[eid]["proof"] is not None) == escrow_keeps
            alice.renew_mandates(alice.principal.key)
            ((_, done),) = await alice.follow_up_orders()
            had = seller_remembers or escrow_keeps
            assert library == ({eid: text} if had else {}) and done["status"] == ("completed" if had else "dispute_rejected")
            tok = await shop.produce("news")
    run(scenario)


# --------------------------------------------------------------------------- what an escrow takes on


def test_an_escrow_takes_on_what_it_can_judge_and_pay_out():
    async def scenario(w):
        shop, paper = shop_of(w), paper_of(w, "frost")
        alice = w.person("alice", ["coffee", "news"], funds=300.0)
        await w.up()
        goods, text = await shop.produce("coffee"), await paper.produce("news")
        ours, w.escrow.carriers = w.escrow.carriers, set()                    # an escrow whose configuration names no carrier
        assert (await alice.buy(cand(goods), reservation=40))["status"] == "escrow_refused"
        assert (await alice.buy(cand(text), reservation=5))["status"] == "completed"
        w.escrow.carriers = ours
        # a receipt by somebody who is no carrier of this escrow is none, for a delivery as for a return
        nobody = KeyPair.from_seed("nobody in particular")
        eid, _, _ = await pay_into_escrow(w, alice, await alice._negotiate(cand(goods), 40.0), tell=False)
        c = w.escrow.contracts[eid]
        for status, who, kind in (("delivered", shop, "agora.escrow.delivered"), ("returned", alice, "agora.escrow.dispute")):
            paper = make_delivery(nobody, checkout_hash=checkout_hash(c["checkout"]), merchant=shop.did, buyer=alice.did, status=status, region=None)
            d = who.status_data(await who.send(w.escrow.rpc_url, {
                "type": kind, "escrowId": eid, "proof": paper, "evidence": paper,
                "instruction": sign_instruction(who.key, {"type": "agora.dispute", "escrowId": eid})}))
            assert d["type"] in ("agora.error", "agora.dispute.noted") and c["status"] == "funded" and c["delivered_at"] is None
        # an order whose price would go to the escrow itself could never be closed
        with pytest.raises(ProtocolError):
            w.escrow._shares({**c["co"], "payTo": w.escrow.did})
        shop.payout = w.escrow.did
        assert (await alice.buy(cand(goods), reservation=40))["status"] == "walked"           # (since v0.8 the buyer does not ask it to)
    run(scenario)


# --------------------------------------------------------------------------- the process


def a_bank(tmp_path, port: int) -> Node:
    return Node(parse_config({"agent": {"name": "bank", "role": "bank", "port": port, "state_dir": "bank", "tick_seconds": 0.05},
                              "bank": {"account": [{"did": "did:key:zA", "balance": 100.0}]}}, base_dir=tmp_path))


def test_a_node_that_is_started_twice_leaves_the_books_alone(tmp_path):
    async def scenario():
        clock.set_clock(clock.Clock())
        first = a_bank(tmp_path, free_ports(1)[0])
        await first.start()
        try:
            order = {"payer": "did:key:zA", "payee": "did:key:zB", "amount": 1.0, "reference": "r"}
            first.agent.execute_payments([order])
            log = (tmp_path / "bank" / "ahead.jsonl").read_bytes()
            assert b'"paid"' in log
            second = a_bank(tmp_path, first.cfg.port)
            with pytest.raises(RuntimeError, match=f"pid {os.getpid()}"):
                await second.run()
            assert (tmp_path / "bank" / "ahead.jsonl").read_bytes() == log
        finally:
            await first.close()
        third = a_bank(tmp_path, first.cfg.port)                             # the first is gone: now it can
        await third.start()
        assert third.agent.balances["did:key:zB"] == 1.0
        await third.close()
    asyncio.run(scenario())


def test_a_node_outlives_a_snapshot_that_cannot_be_written(tmp_path, monkeypatch):
    async def scenario():
        clock.set_clock(clock.Clock())
        node, failed, real = a_bank(tmp_path, free_ports(1)[0]), [], st.write_json
        node.max_ticks = 6

        def full(path, data, mode=0o600):
            if path.name == st.STATE and node.ticks in (2, 3):
                failed.append(node.ticks)
                raise OSError(28, "No space left on device")
            return real(path, data, mode)
        monkeypatch.setattr(st, "write_json", full)
        monkeypatch.setattr(node, "snapshot_if_due", node.snapshot)
        await node.run()
        assert failed == [2, 3] and node.ticks == 6
    asyncio.run(scenario())


def test_what_came_of_a_decision_is_noted_as_long_as_its_record_is_held(tmp_path):
    t = Trajectories(limit=20, path=tmp_path / "t.jsonl")
    for r in range(25):
        ten = [Decision("accept", f"{r}-{i}") for i in range(10)]
        t.add(agent="a", drive="buy", phase=None, messages=[], decisions=ten, kept={id(d) for d in ten}, calls=1, fallback=False)
    for r in range(25):
        t.outcome("a", "accept", f"{r}-0", "reaction", 0.5)
    assert len(t._waiting) == 200 and t.flush() == 25
    got = [json.loads(x)["reward"] for x in (tmp_path / "t.jsonl").read_text().splitlines()]
    assert got == [None] * 5 + [0.5] * 20 and not t._waiting


# --------------------------------------------------------------------------- what is shown for a delivery


def answers_with(shop, make):
    """This seller delivers nothing and says it has: ``make(checkout token, checkout)`` is what it shows for it."""
    async def fulfil(listing, token, eid):
        co = jws_decode_unverified(token)[1]
        return {"type": "agora.fulfilment", "kind": listing.kind, **make(token, co)}
    shop.fulfil = fulfil


@pytest.mark.parametrize("principal", ["agent", "person"])
def test_a_seller_cannot_sign_for_the_carrier(principal):
    async def scenario(w):
        w.carrier.confirm_delivery = lambda co: False                        # it signs for what it was handed, and that is nothing
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0) if principal == "agent" else human(w)
        await w.up()
        answers_with(shop, lambda token, co: {"delivery": make_delivery(
            shop.key, checkout_hash=checkout_hash(token), merchant=co["merchant"], buyer=co["buyer"], status="delivered", region="SG")})
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = alice.open_orders
        assert out["status"] == "undelivered" and alice.open_orders[eid].get("deliveredAt") is None       # nothing on her page
        assert w.escrow.contracts[eid]["status"] == "funded" and w.bank.balances[shop.did] == 0.0
        clock.get_clock().advance(25 * 3600.0)
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "reclaimed" and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


@pytest.mark.parametrize("then", ["nothing", "the real text"])
def test_worthless_evidence_is_no_reason_to_give_an_order_up(then):
    """The seller answers with a text under a key nobody knows: no proof of delivery, and none against the seller."""
    async def scenario(w):
        paper = paper_of(w, "frost")
        alice = w.person("alice", ["coffee", "news"], funds=300.0)
        await w.up()
        nobody, library = KeyPair.from_seed("throwaway"), {}
        alice.on_content = lambda eid, offer, content: library.__setitem__(eid, content)
        answers_with(paper, lambda token, co: {"content": make_content(nobody, offer_id=co["lineItems"][0]["offerId"], content="haha", buyer=co["buyer"])})
        paper._note_delivery = lambda eid: asyncio.sleep(0, True)            # and it says that the escrow has it
        out = await alice.buy(cand(await paper.produce("news")), reservation=5)
        (eid,) = alice.open_orders
        assert out["status"] == "undelivered"
        clock.get_clock().advance(DAY + 60.0)
        if then == "the real text":
            co = w.escrow.contracts[eid]["co"]
            proof = make_content(paper.key, offer_id=co["lineItems"][0]["offerId"], content="frost", buyer=alice.did)
            await paper.send(w.escrow.rpc_url, {"type": "agora.escrow.delivered", "escrowId": eid, "proof": proof})
        ((_, done),) = await alice.follow_up_orders()
        if then == "nothing":
            assert done["status"] == "reclaimed" and w.bank.balances[alice.principal_did] == 300.0 and library == {}
        else:
            assert done["status"] == "completed" and library == {eid: "frost"}
    run(scenario)


def test_the_quote_says_whose_word_counts_for_the_parcel():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        ours, shop.logistics = shop.logistics, peer(w.escrow)                 # a carrier she does not work with
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "rejected"      # (she has said which she works with, and the seller has none of them)
        there, shop.there = shop.there, lambda peers: list(peers) or [shop.logistics]    # one that takes no notice of that
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "walked"
        shop.logistics, shop.there = ours, there
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
    run(scenario)


# --------------------------------------------------------------------------- back it goes


def test_goods_that_go_back_have_the_time_to_get_there():
    async def scenario(w):
        back = {"arrived": False}
        w.carrier.confirm_return = lambda co: back["arrived"]                 # it signs for a parcel once it has it
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        tok = await shop.produce("coffee")
        need = mei.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        await mei.buy(cand(tok), reservation=40, need=need)
        (eid,) = mei.open_orders
        clock.get_clock().advance(3 * 3600.0)
        assert await mei.judge(eid, False) == [] and mei.open_orders[eid]["returning"] and need.status == "open"
        page = buyers_view(mei, NoNode())
        assert page["arrived"] == [] and page["goingBack"][0]["returnBy"] == clock.now() + 7 * DAY
        # the parcel takes five days: longer than a silent buyer has, and the seller has to wait for it
        for _ in range(5):
            clock.get_clock().advance(DAY)
            assert await mei.follow_up_orders() == [] and (await shop.step())["claimed"] == 0
        back["arrived"] = True
        clock.get_clock().advance(3600.0)
        ((_, done),) = await mei.follow_up_orders()
        assert done["status"] == "refunded" and w.bank.balances[mei.principal_did] == 300.0
        await shop.step()
        assert shelf(shop).inventory == 20 and shop.unsettled == {}
        # she says that she is sending the next one back, and keeps it. That holds the money up for a week, once
        back["arrived"] = False
        mei.memory.unsafe = Recent()
        await mei.buy(cand(tok), reservation=40)
        (eid,) = mei.open_orders
        await mei.judge(eid, False)
        clock.get_clock().advance(7 * DAY + 60)
        assert await mei.follow_up_orders() == [] and mei.open_orders[eid]["returning"]
        assert (await shop.step())["claimed"] == 1 and w.escrow.contracts[eid]["status"] == "released"
        clock.get_clock().advance(3600.0)
        ((_, done),) = await mei.follow_up_orders()
        assert done["status"] == "dispute_rejected" and mei.open_orders == {}
        # or she thinks better of it
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        await mei.judge(eid, False)
        ((_, done),) = await mei.judge(eid, True, 3)
        assert done["status"] == "completed" and done["rating"] == 3
    run(scenario)


class NoNode:
    """What the page's view of a buyer needs of a node."""
    deals: list = []

    def library(self, n):
        return []


def test_the_date_on_the_page_is_not_later_than_what_the_seller_has_to_wait_for():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        t0 = clock.now()
        lose_answers(alice, shop.rpc_url, "agora.funded", times=2)            # her computer is closed before the news gets there
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = alice.open_orders
        clock.get_clock().advance(50 * 3600.0)
        await alice.follow_up_orders()
        (a,) = buyers_view(alice, NoNode())["arrived"]
        assert a["takenAsGoodAt"] == t0 + 71 * 3600.0 and a["sellerCanClaimAt"] is None
        clock.get_clock().advance(20.9 * 3600.0)
        assert await alice.follow_up_orders() == []
        await alice.judge(eid, False)                                         # in time
        assert w.escrow.contracts[eid]["status"] == "refunded" and w.bank.balances[alice.principal_did] == 300.0
        # away for longer than that: she gets half a day to look, and is told that the seller need not wait for it
        lose_answers(alice, shop.rpc_url, "agora.funded", times=2)
        alice.memory.unsafe = Recent()
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        t0 = clock.now()
        clock.get_clock().advance(80 * 3600.0)
        await alice.follow_up_orders()
        (a,) = buyers_view(alice, NoNode())["arrived"]
        assert a["takenAsGoodAt"] == clock.now() + 12 * 3600.0 and a["sellerCanClaimAt"] == t0 + 72 * 3600.0
    run(scenario)


# --------------------------------------------------------------------------- a model, a page and their numbers


def test_a_warning_reaches_the_page_whoever_decided_to_show_the_item():
    accept_all = lambda m: json.dumps({"decisions": [{"action": "accept", "target": i["id"]} for i in json.loads(m[1]["content"])["items"]]})  # noqa: E731

    async def scenario(w):
        shop, lab = shop_of(w), KeyPair.from_seed("lab")
        alice = human(w)
        for skill in ("x_safety", "x_rank"):
            alice.skills.remove(skill)
        alice.labelers = {lab.did}
        await w.up()
        await alice.ingest([make_label(lab, subject=shop.did, subject_type="agent", label="scam-risk", severity=0.4, evidence=[])])
        tok = await shop.produce("coffee")
        alice.queue.append(Candidate(cand(tok).offer_id, tok, cand(tok).offer, "cold", meta={"from": shop.did}))
        alice.brain = llm_brain(MockLLM([accept_all]))
        await alice.step()
        (item,) = buyers_view(alice, NoNode())["inbox"]
        assert item["caution"] is True
    run(scenario)


def test_the_key_to_a_model_is_in_nothing_that_is_kept(tmp_path):
    key = "sk-live-0123456789"

    async def refuses(req):
        return JSONResponse({"error": {"message": f"no plan for key {req.headers['authorization'].split()[-1]}"}}, status_code=403)

    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        net = MemoryNetwork()
        net.register("http://llm:9999", Starlette(routes=[Route("/v1/chat/completions", refuses, methods=["POST"])]))
        kept = Trajectories(path=tmp_path / "t.jsonl")
        client = LLMClient({"base_url": "http://llm:9999/v1", "model": "m", "api_key": key}, http=net.client())
        alice.brain = LLMBrain(ConsumerRuleBrain(explore_rate=0.0), client=client, log=kept)
        tok = await shop.produce("coffee")
        alice.queue.append(Candidate(cand(tok).offer_id, tok, cand(tok).offer, "cold", meta={"from": shop.did}))
        await alice.step()
        kept.flush()
        said = json.dumps([*alice.memory.events, (tmp_path / "t.jsonl").read_text() if (tmp_path / "t.jsonl").exists() else ""], default=str)
        assert client.stats["failed"] == 1 and key not in said and "no plan for key [key]" in said
    run(scenario)


@pytest.mark.parametrize("number", ["Infinity", "NaN", "1e300", "-1"])
def test_a_price_is_a_number_one_can_add_up(number):
    with pytest.raises(ConfigError):
        need_of(_Table(json.loads('{"text": "x", "kind": "physical", "category": "coffee", "max_price": %s}' % number), "body"))
