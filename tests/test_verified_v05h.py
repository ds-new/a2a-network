"""What the twelfth verification (docs/reports/v0.5-verification-12.md) found: in the repairs after the eleventh, and in outages that last for months."""

import asyncio
import dataclasses
import json
import logging

import httpx
import pytest
from test_hardening import shop_of
from test_node import IDENT, doc, fake_services
from test_open_network import human
from test_prosumer import run
from test_verified_v05e import lived, node_of
from test_verified_v05f import asks, thing
from test_what_is_asked_for import node

from agora import clock
from agora.agents.infra import BankAgent
from agora.crypto import jws_decode_unverified
from agora.llm import LLMClient, LLMUnavailable
from agora.node import store as st
from agora.node.audit import main as audit
from agora.node.config import parse_config
from agora.node.principal import Reaction
from agora.node.runtime import Node
from agora.protocol.mandates import payment_mandate
from agora.protocol.records import sign_instruction
from agora.protocol.schema import INFORMATION, PHYSICAL, verify_offer

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


# ------------------------------------------------------------------------------------------------ away for months


async def pays(who, w, reference, amount):
    """``who`` pays the escrow; the receipt."""
    pm = payment_mandate(who.key, transaction_id=reference, payee=w.escrow.did, amount=amount, currency="USD", holder=who.principal_did)
    return who.status_data(await who.send(w.bank.rpc_url, {"type": "agora.pay", "openPaymentMandate": who.open_payment, "paymentMandate": pm, "reference": reference}), "agora.payment.receipt")["receipt"]


@pytest.mark.parametrize("days, asks_again", [(40, True), (61, False)])
def test_a_payment_that_goes_back_goes_back_once(days, asks_again, caplog):
    """The bank had sent it back, its answer was lost, and the escrow was off for two months: by then the bank had forgotten, and sent it back again, out of what others had paid in."""
    async def scenario(w):
        alice, bob = human(w), human(w, "bob")
        await w.up()
        receipt, others = await pays(alice, w, "no-such-order", 50.0), await pays(bob, w, "x", 120.0)
        w.escrow._receipts[jws_decode_unverified(others)[1]["transactionId"]] = clock.now()                 # (an order that it holds the money for)
        send = w.escrow.send

        async def lost(url, data, **kw):
            res = await send(url, data, **kw)
            if data["type"] == "agora.transfer":
                raise ConnectionError("the answer got lost")
            return res
        async def shows_it():
            return json.dumps(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.fund", "escrowId": "no-such-order", "receipt": receipt}))
        w.escrow.send = lost
        await shows_it()
        w.escrow.send = send
        assert w.bank.balances[alice.principal_did] == 300.0 and len(w.escrow._returning) == 1
        # (off, and what it was about to do is read from the disk)
        again = json.loads(json.dumps(st.snapshot_escrow(w.escrow)))
        w.escrow._returning.clear()
        st.restore_escrow(w.escrow, again)
        for _ in range(days):               # (the bank is there all the time)
            clock.get_clock().advance(DAY)
            w.bank.housekeeping()
        with caplog.at_level(logging.ERROR):
            for _ in range(2):
                await w.escrow.upkeep()
        assert w.bank.balances[alice.principal_did] == 300.0 and w.bank.balances[w.escrow.did] == 120.0
        assert len(w.escrow._returning) == (0 if asks_again else 1) and caplog.text.count("Somebody has to look at it") == (0 if asks_again else 1)
        if not asks_again:                   # (nor if they show the receipt once more)
            assert "long ago" in await shows_it() and w.bank.balances[alice.principal_did] == 300.0
        # a state of the version before gives no date: it is not later than when the escrow was there last
        old = st.snapshot_escrow(w.escrow)
        old["returning"] = {"r": {"to": "x", "amount": 1.0, "currency": "USD", "reference": "y", "why": "z"}}
        st.restore_escrow(w.escrow, json.loads(json.dumps(old)))
        assert w.escrow._returning["r"]["at"] == w.escrow._there[-1][1]
    run(scenario)


def test_a_bank_that_was_off_forgets_nothing_before_everybody_has_had_the_chance_to_ask():
    async def scenario(w):
        alice = human(w)
        await w.up()
        receipt = await pays(alice, w, "x", 50.0)
        w.bank.housekeeping()
        clock.get_clock().advance(61 * DAY)
        w.bank.housekeeping()
        ask = sign_instruction(alice.key, {"type": "agora.paid", "reference": "x"})
        got = alice.status_data(await alice.send(w.bank.rpc_url, {"type": "agora.paid", "instruction": ask, "openPaymentMandate": alice.open_payment}), "agora.payment.receipt")
        assert got["receipt"] == receipt                    # (and not: it never was)
        # restarted: it knows since when it is there again
        again = BankAgent("again", port=1)
        st.restore_bank(again, json.loads(json.dumps(st.snapshot_bank(w.bank))))
        assert (again._seen_at, again._back_at) == (w.bank._seen_at, w.bank._back_at) and len(again.done) == 1
        for _ in range(31):
            clock.get_clock().advance(DAY / 4)
            again.housekeeping()
        assert len(again.done) == 1
        for _ in range(4 * 30):
            clock.get_clock().advance(DAY / 4)
            again.housekeeping()
        assert again.done == {}
        st.restore_bank(again, {"done": {"a|b": {"at": clock.now() - 70 * DAY, "payer": "a", "reference": "b"}}})      # (of a version that does not say when it was there last)
        again.housekeeping()
        assert len(again.done) == 1
    run(scenario)


@pytest.mark.parametrize("days", [40, 62])
def test_who_paid_an_escrow_that_was_off_for_months_gets_the_money_back(days, caplog):
    """The receipt was "too old", the bank did not list the payment any more, and the money stayed where it was; nobody was told."""
    async def scenario(w):
        alice = human(w)
        await w.up()
        await w.escrow.upkeep()
        clock.get_clock().advance(3600.0)
        receipt = await pays(alice, w, "an order", 50.0)
        for _ in range(days):
            clock.get_clock().advance(DAY)
            w.bank.housekeeping()                    # (the bank is there, and the escrow is not)
        with caplog.at_level(logging.WARNING):
            await w.escrow.upkeep()
            clock.get_clock().advance(DAY)
            await w.escrow.upkeep()
        st.restore_escrow(w.escrow, json.loads(json.dumps(st.snapshot_escrow(w.escrow))))
        try:
            await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.fund", "escrowId": "an order", "receipt": receipt})
        except Exception:  # noqa: BLE001  (sent back already)
            pass
        for _ in range(3):
            clock.get_clock().advance(DAY)
            await w.escrow.upkeep()
        assert w.bank.balances[alice.principal_did] == 300.0 and w.bank.balances.get(w.escrow.did, 0.0) == 0.0
        assert ("nobody has read for" in caplog.text) is (days > 58)
    run(scenario)


# ------------------------------------------------------------------------------------------------ the same article


def test_an_article_is_paid_for_once_whoever_picks_it_out_and_whatever_offer_it_is_in():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        shop.capabilities["news"] = {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 4.0}
        alice.profile.exact_words, alice.profile.likes["news"], alice.profile.info_price_max = True, 0.9, 6.0
        await w.up()

        def article(price, sku="a"):
            return dataclasses.replace(thing("espresso guide", price, category="news"), sku=sku, kind=INFORMATION, content="the secret of the crema", inventory=0, ship_regions=[])
        await alice.ingest([await shop.publish(article(4.0)), await shop.publish(article(4.5, "b"))])
        await alice.step()
        assert alice.unseen
        first = next(oid for oid, x in alice.unseen.items() if verify_offer(x["offer"])["price"]["amount"] == 4.0) if any(verify_offer(x["offer"])["price"]["amount"] == 4.0 for x in alice.unseen.values()) else next(iter(alice.unseen))
        (deal,) = (await alice.reacted(first, Reaction({"click"}, wants_buy=True, reservation=5.0)))["purchases"]
        assert deal["status"] == "completed" and alice.unseen == {}                      # (nor does it wait in another offer)
        spent = w.bank.balances[alice.principal_did]
        need = alice.profile.add_need(text="espresso guide", kind=INFORMATION, category="news", max_price=5.0)
        for price in (4.0, 3.0, 2.0):
            clock.get_clock().advance(2 * DAY)
            await alice.ingest([await shop.publish(article(price))])
            rep = await alice.step()
            assert rep["purchases"] == [] and alice.unseen == {}
        assert w.bank.balances[alice.principal_did] == spent and need.status in ("open", "expired")
        # killed before the next snapshot: the log says that it was bought, and the text is known from it
        again = w.person("again")
        order = {"offer": shop.offer_of_sku["a"][0], "producer": shop.did, "ctx": {}, "kind": INFORMATION}
        again.order_ended(order, "completed", clock.now())
        assert again.memory.done_with(verify_offer(shop.offer_of_sku["b"][0]))
    run(scenario)


# ------------------------------------------------------------------------------------------------ the page


def test_bargaining_in_vain_does_not_push_a_purchase_off_the_list(tmp_path):
    """A seller that does not come down, tried again every round: after four hours the real purchase was gone, and could not be complained about."""
    async def scenario():
        n = node(tmp_path)
        o = {"producer": "did:key:x", "category": "coffee", "amount": 30.0}
        n.record_deals({"purchases": [{**o, "offer": {"title": "bought"}, "status": "completed", "escrowId": "one"}]})
        for i in range(600):                 # (the same thing, and then ever another one)
            n.record_deals({"purchases": [{**o, "offer": {"title": "too dear"}, "status": "walked"}]})
            n.record_deals({"purchases": [{**o, "offer": {"title": f"too dear {i}"}, "status": "walked"}]})
        assert len(n.deals) == 500 and [d["title"] for d in n.deals if d["status"] == "completed"] == ["bought"]
        assert [d["times"] for d in n.deals if d["title"] == "too dear"] == [600]
        await n.http.aclose()
    asyncio.run(scenario())


def test_what_was_only_like_it_goes_when_the_request_is_over(tmp_path):
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        alice.profile.exact_words = True
        await w.up()
        await alice.ingest([await shop.publish(thing("a hand grinder", 25.0))])
        alice.profile.add_need(text="a hand grinder with steel burrs", kind=PHYSICAL, category="coffee", max_price=30.0, ttl_s=3 * 3600)
        await alice.step()
        assert [x["near"] for x in alice.unseen.values()] == [True]
        clock.get_clock().advance(4 * 3600)                  # (it has run out)
        await alice.step()
        assert not any(x.get("near") for x in alice.unseen.values())
    run(scenario)


# ------------------------------------------------------------------------------------------------ what a seller makes, and whom it tells


def test_requests_from_where_nobody_is_are_given_up_and_do_not_keep_others_waiting():
    async def scenario(w):
        shop = shop_of(w, inventory=5000)
        await w.up()
        await shop.publish(thing("espresso beans", 20.0, inventory=5000))
        for i in range(1100):
            shop.store.add(asks("espresso beans", f"nobody {i}", most=30.0, category="coffee", quantity=1))
        honest, tried = asks("espresso beans", "honest", most=30.0, category="coffee", quantity=1), []
        who = jws_decode_unverified(honest)[1]["consumer"]

        async def propose(to, url, tok, p, **kw):
            tried.append(to)
            return True if to == who else None
        shop.propose, shop.brain.make = propose, False
        for r in range(400):
            if r == 60:
                shop.store.add(honest)
                since = len(tried)
            await shop.step()
            clock.get_clock().advance(240)
        assert tried.index(who) - since <= 2 * shop.brain.send_budget and tried.count(who) == 1
        most = max(tried.count(x) for x in set(tried))
        assert most <= 6 and len(shop._not_there) <= 1000
        n = len(tried)
        for _ in range(20):                  # (and then it is quiet)
            clock.get_clock().advance(6 * 3600)
            await shop.step()
        assert len(tried) - n <= 1100
        shop.not_reached("x")
        assert shop.was_not_there("x") and not shop.was_not_there("y")
    run(scenario)


def test_of_two_products_with_one_name_the_right_one_is_made(tmp_path):
    async def scenario():
        d = doc()
        d["sell"]["product"] = [{"category": "coffee", "title": "house blend", "description": "250 g, ground for filter", "inventory": 10},
                                {"category": "coffee", "title": "house blend", "description": "1 kg bag, whole beans", "inventory": 10}]
        n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
        n.open(IDENT, fake_services())
        s, told = n.agent.seller, []
        s.stock["raw:coffee"] = 100
        s.propose = lambda to, url, tok, p, **kw: told.append(p["description"]) or asyncio.sleep(0, True)
        s.store.add(asks("house blend, whole beans, 1 kg", "ann", most=36.0, category="coffee", quantity=1))
        for _ in range(3):
            await s.step()
            clock.get_clock().advance(3600)
        assert [x.description for x in s.listings.values()][0] == "1 kg bag, whole beans" and told == ["1 kg bag, whole beans"]
        await n.close()
    asyncio.run(scenario())


def test_who_asks_for_two_things_of_a_kind_hears_of_the_one_there_is(tmp_path):
    """Only the newest request of each person was looked at: a decaf that nobody has hid the house blend."""
    async def scenario(w):
        shop, told = shop_of(w), []
        await w.up()
        shop.makes_to_wish, shop.makes = True, {"coffee": [{"title": "house blend", "description": "", "tags": []}]}
        await shop.publish(thing("house blend", 20.0))
        shop.propose = lambda to, url, tok, p, **kw: told.append((p["title"], kw["intent_id"])) or asyncio.sleep(0, True)
        shop.store.add(first := asks("house blend", "ann", most=25.0, category="coffee", quantity=1))
        clock.get_clock().advance(60)
        shop.store.add(asks("a decaf from Peru", "ann", most=25.0, category="coffee", quantity=1))
        clock.get_clock().advance(60)
        shop.store.add(asks("something for the cat", "ann", most=25.0, category="coffee", quantity=1))
        for _ in range(3):
            await shop.step()
            clock.get_clock().advance(3600)
        assert told == [("house blend", jws_decode_unverified(first)[1]["intentId"])]
    run(scenario)


# ------------------------------------------------------------------------------------------------ the log, the page, the model


@pytest.mark.parametrize("damage", ["gone", "emptied"])
def test_a_log_that_is_not_there_is_not_made_good_for_by_an_empty_one(tmp_path, caplog, damage):
    """A bank whose log was deleted (a backup of the .json files does that) started, and had forgotten five payments."""
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        if damage == "gone":
            (d / st.AHEAD).unlink()
        else:
            (d / st.AHEAD).write_text("")
        for _ in range(2):
            n = node_of(tmp_path)
            with caplog.at_level(logging.WARNING):
                if damage == "gone":
                    with pytest.raises(RuntimeError, match="ahead.jsonl is missing.*Nothing there has been changed"):
                        n.open(IDENT, fake_services())
                    assert not (d / st.AHEAD).exists() and "is empty" not in caplog.text
                else:
                    n.open(IDENT, fake_services())
                    assert "ahead.jsonl is empty" in caplog.text
            await n.close()
            if damage == "emptied":
                return
        (d / st.AHEAD).write_text("")         # (whoever accepts that)
        n = node_of(tmp_path)
        n.open(IDENT, fake_services())
        await n.close()
    asyncio.run(scenario())


def test_the_audit_says_why_it_cannot_tell(tmp_path):
    async def scenario(w):
        for name, agent, snap in (("bank", w.bank, st.snapshot_bank), ("escrow", w.escrow, st.snapshot_escrow)):
            (tmp_path / name).mkdir()
            st.write_json(tmp_path / name / st.STATE, {name: snap(agent)})
            st.write_json(tmp_path / name / st.LOCAL, {"did": agent.did})
            (tmp_path / name / st.AHEAD).touch()
    run(scenario)
    bank, escrow = str(tmp_path / "bank"), str(tmp_path / "escrow")
    assert audit([bank, escrow]) == 0
    for args, why in (([escrow, bank], "not the state directory of a bank"), ([bank, bank], "not the state directory of an escrow"), ([bank, str(tmp_path / "x")], "No such file")):
        with pytest.raises(SystemExit, match=why):
            audit(args)
    (tmp_path / "bank" / st.AHEAD).unlink()
    with pytest.raises(SystemExit, match="ahead.jsonl is missing"):
        audit([bank, escrow])


def test_half_an_invite_whatever_is_left_of_it(tmp_path):
    async def scenario():
        n = node(tmp_path)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            whole = (await c.post("/local/invite", json={})).json()["invite"]
            for x in [whole[:-i] for i in range(1, 90)] + ["W10.W10.W10", "bnVsbA.bnVsbA.bnVsbA", "MQ.MQ.MQ"]:
                r = await c.post("/local/join", json={"invite": x})
                assert (r.status_code, r.json()) == (200, {"friends": False}), x
        await n.http.aclose()
    asyncio.run(scenario())


@pytest.mark.parametrize("status, counts", [(504, True), (408, True), (500, False), (529, False), (401, False)])
def test_a_question_that_somebody_in_between_gave_up_on_may_have_been_answered(status, counts):
    async def scenario():
        class Gateway:
            async def post(self, url, content=None, headers=None, timeout=None):
                return httpx.Response(status, text="no", request=httpx.Request("POST", "http://x"))
        c = LLMClient({"base_url": "http://x", "model": "m", "api_key": ""}, http=Gateway(), backoff_s=0.0)
        with pytest.raises(LLMUnavailable) as e:
            await c.chat([{"role": "user", "content": "x"}])
        assert e.value.free is not counts
    asyncio.run(scenario())


def test_since_when_something_is_known_is_written_down_exactly_enough():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice")
        await w.up()
        offer = verify_offer(await shop.publish(thing("espresso beans", 20.0)))
        clock.get_clock().advance(0.4)
        need = alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=30.0)
        clock.get_clock().advance(0.2)
        alice.memory.decided.add(offer["offerId"])
        alice.memory.bought.add(offer["offerId"])
        for old in (False, True):                        # (a state of the version before says nothing about it: then it counts for every request that is there)
            s = json.loads(json.dumps(st.snapshot_buyer(alice), default=sorted))
            if old:
                del s["since"]
            again = w.person("again" + str(old))
            st.restore_buyer(again, s)
            assert again.memory.decided_for(offer, need) and again.memory.done_with(offer, need)
            clock.get_clock().advance(60)
            later = again.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=30.0)
            assert not again.memory.decided_for(offer, later) and not again.memory.done_with(offer, later)
    run(scenario)
