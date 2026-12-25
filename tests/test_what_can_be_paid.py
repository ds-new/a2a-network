"""An agent knows what it may still spend, and does not depend on one escrow, one bank or one carrier (v0.8).

Until v0.7 an agent whose budget was used up did not know it: it went on looking, bargaining and agreeing, and at the end of each of these the bank said no.
And if the first escrow on its list was away, the one bank, or the one carrier, it bought nothing until that was back, however many others there were.
"""

import dataclasses
import json

import pytest
from test_crash import lose_answers
from test_hardening import cand, shop_of
from test_prosumer import Net, Owner, goods, peer

from agora import clock
from agora.agents.consumer import BANK_SAID_NO_S, ConsumerAgent, Reaction
from agora.agents.infra import BankAgent, EscrowAgent, LogisticsAgent
from agora.crypto import KeyPair
from agora.mind.brain import Decision
from agora.mind.profile import UserProfile
from agora.node import store as st
from agora.protocol.mandates import (MandateError, open_payment_mandate, payment_mandate, payment_mandates, standing_mandates,
                                     verify_payment_chain)
from agora.protocol.schema import INFORMATION, PHYSICAL, verify_intent, verify_offer

DAY = 86400.0


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def run(scenario):
    import asyncio

    async def go():
        w = Net()
        await scenario(w)
    asyncio.run(go())


def buyer(w, name="alice", *, budget=400.0, funds=300.0, **more):
    owner = Owner(name, ["coffee"])
    a = ConsumerAgent(name, **w._buy(owner, UserProfile(likes={"coffee": 0.8}, stated_likes={"coffee"}, price_max={"coffee": 40.0}, region="SG", attention_per_tick=4),
                                     budget=budget, **more), **w._base())
    for b in a.banks:
        next(x for x in w.agents if x.did == b).open_account(a.principal_did, funds)
    w.agents.append(a)
    return a


def away(w, *agents):
    w.net.away = {f"127.0.0.1:{a.port}" for a in agents}


# --------------------------------------------------------------------------- what is left


def test_an_agent_keeps_count_of_what_it_may_still_spend_as_the_bank_does():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=100.0)
        await w.up()
        assert alice.left_at(w.bank.did) == alice.can_pay() == 100.0
        first = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert first["status"] == "completed" and alice.can_pay() == round(100.0 - first["amount"], 2)
        clock.get_clock().advance(10 * DAY)
        second = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert alice.can_pay() == round(100.0 - first["amount"] - second["amount"], 2)
        assert 100.0 - w.bank.spent_since(alice.principal_did, alice.did, clock.now() - 30 * DAY) == pytest.approx(alice.can_pay())
        # it slides: what was paid thirty days ago does not count any more, at the bank and here
        clock.get_clock().advance(20 * DAY + 60)
        alice.renew_mandates(alice.principal.key)
        assert alice.can_pay() == round(100.0 - second["amount"], 2)
        # (and it is written down: a restart does not begin it anew)
        again = type(alice)("alice", **w._buy(alice.principal, UserProfile(region="SG"), budget=100.0), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)))
        assert again.can_pay() == alice.can_pay()
    run(scenario)


def test_what_is_ordered_counts_from_the_moment_it_is_paid_and_what_comes_back_does_not():
    async def scenario(w):
        shop, bad = shop_of(w), shop_of(w, "bad")
        alice = buyer(w, budget=100.0)
        alice.principal.quality = {bad.did: 0.0}
        await w.up()
        assert (await alice.buy(cand(await bad.produce("coffee")), reservation=40))["status"] == "refunded" and alice.can_pay() == 100.0
        lose_answers(alice, w.escrow.rpc_url, "agora.escrow.release", times=50)             # paid, here, and not closed yet
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["escrowId"] in alice.open_orders and alice.can_pay() == round(100.0 - out["amount"], 2)
        log = [{"op": "order", "id": out["escrowId"], "set": dict(alice.open_orders[out["escrowId"]]), "need": None, "t": clock.now()},
               {"op": "order_over", "id": out["escrowId"], "status": "completed", "t": clock.now(), "purpose": None}]
        again = type(alice)("alice", **w._buy(alice.principal, UserProfile(region="SG"), budget=100.0), **{**w._base(), "port": alice.port})
        st.catch_up(again, log)                       # (out of the log, too)
        assert again.can_pay() == alice.can_pay()
    run(scenario)


def test_what_cannot_be_paid_is_not_asked_for():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=35.0)
        await w.up()
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        assert alice.within_means(need)
        await alice.ingest([await shop.produce("coffee")])
        await alice.step()
        assert need.status == "satisfied"
        left, sent = alice.can_pay(), alice.count("a2a_sent")
        assert 0 < left < 16
        need = alice.profile.add_need(text="more beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        await alice.ingest([await shop.produce("coffee")])
        rfqs = shop.metrics.counters["rfqs"]
        for _ in range(3):
            await alice.step()
        # something is left, so it goes on looking for one that costs no more than that; and of whoever wants more it asks nothing
        assert alice.within_means(need) and need.status == "open" and alice.short_for(need) in (None, "found")
        assert verify_intent(need.intent_token)["maxPrice"] == alice.at_the_most(need) <= left < 40.0
        assert shop.metrics.counters["rfqs"] == rfqs and alice.count("a2a_sent") - sent < 16
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)       # (a person who points at it is told)
        assert out["status"] == "cannot_pay" and out["left"] == left and shop.metrics.counters["rfqs"] == rfqs
        assert alice.more_at(40.0) is None and alice.more_at(30.0) == pytest.approx(next(iter(alice.paid))[0] + 30 * DAY)
        # what there is to read may cost nothing: that is looked for all the same
        assert alice.within_means(alice.profile.add_need(text="a report", kind=INFORMATION, category="ai", max_price=5000.0))
        # with next to nothing left nobody is sent for anything
        alice.paid.append((clock.now(), round(left - 0.3, 2), w.bank.did))
        some = alice.profile.add_need(text="a spoon", kind=PHYSICAL, category="coffee", max_price=25.0)
        for _ in range(3):
            await alice.step()
        assert alice.can_pay() == 0.3 and not alice.within_means(some) and some.attempts == 0 and some.intent_token is None
    run(scenario)


def test_a_request_says_how_far_it_goes_now_and_not_what_is_left():
    """Whoever hears of a request whose limit was cut to what is left reads from it, to the cent, how much its principal has."""
    async def scenario(w):
        alice = buyer(w, budget=1000.0)
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=140.0)
        said = {}
        for left in (1000.0, 140.0, 139.99, 97.31, 60.0, 59.99, 12.34, 9.99, 1.07, 0.38, 0.01):
            alice.paid.clear()
            alice.paid.append((clock.now(), 1000.0 - left, w.bank.did))
            said[left] = alice.at_the_most(need)
        assert said == {1000.0: 140.0, 140.0: 140.0, 139.99: 125.0, 97.31: 80.0, 60.0: 60.0, 59.99: 50.0, 12.34: 10.0, 9.99: 8.0, 1.07: 1.0, 0.38: 0.3, 0.01: 0.01}
        need.quantity = 10                                             # (for each of them)
        alice.paid[0] = (clock.now(), 0.0, w.bank.did)
        assert alice.at_the_most(need) == 100.0
    run(scenario)


def test_what_there_is_no_money_for_waits_for_it_and_is_looked_for_then():
    """(Until v0.8 it was looked for in every round, and broadcast, and makers went to work on it.)"""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=35.0)
        await w.up()
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        alice.paid.append((clock.now(), alice.can_pay(), w.bank.did))
        assert alice.can_pay() == 0.0
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        before = alice.count("a2a_sent")
        for _ in range(3):              # there is none in the store that would do: else this is the round in which it is broadcast
            await alice.step()
            clock.get_clock().advance(3600)
        assert need.attempts == 0 and need.intent_token is None and "intents" not in alice.metrics.counters
        quiet = alice.count("a2a_sent") - before
        clock.get_clock().advance(30 * DAY)
        alice.renew_mandates(alice.principal.key)
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        before = alice.count("a2a_sent")
        for _ in range(3):
            await alice.step()
            clock.get_clock().advance(3600)
        assert need.attempts == 3 and need.intent_token is not None and alice.count("a2a_sent") - before > quiet
    run(scenario)


def test_an_answer_that_comes_when_there_is_no_money_is_kept_until_there_is():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=35.0)
        await w.up()
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        intent = await alice.publish_intent(need)
        await shop.ingest([intent])
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)                       # meanwhile the money goes elsewhere (the principal's own doing)
        alice.paid.append((clock.now(), alice.can_pay(), w.bank.did))
        assert not alice.within_means(need)
        shop.listings[next(iter(shop.listings))].inventory = 0
        token = await shop.produce("coffee")
        offer = verify_offer(token)
        assert await shop.propose(alice.did, alice.rpc_url, token, offer, intent_id=verify_intent(intent)["intentId"])
        heard = dict(shop.metrics.counters)
        for _ in range(6):              # (longer than anything else is held)
            report = await alice.step()
            assert report["decisions"]["hold"] == 1 and report["decisions"].keys() <= {"hold", "share_card"} and [c.offer_id for c in alice.queue] == [offer["offerId"]]
        assert offer["offerId"] not in alice.memory.decided and shop.metrics.counters.get("rfqs") == heard.get("rfqs")
        # a model is not shown it either: there is nothing to decide about it. What there is no money for is not among the needs that it reads
        obs = {"now": clock.now(), "items": list(alice.queue), "exclude": set()}
        await alice.llm_prepare(obs)
        assert obs["ruled_out"] == {offer["offerId"]: "no-money"} and not alice.llm_worth_asking(obs)
        assert alice.llm_observation(obs)["needs"] == alice.llm_observation(obs)["items"] == []
        buy = Decision("buy", offer["offerId"], {"need": need.need_id})
        assert await alice.validate_decisions([buy], obs) == [] and buy.args["veto"] == "no-money"
        # its principal allows for more: it is the first thing that is bought
        alice.grant(alice.open_checkout, payment_mandates(alice.principal.key, alice.did, max_amount=400.0, budget=400.0, payees={w.bank.did: [w.escrow.did]}))
        report = await alice.step()
        assert need.status == "satisfied" and [p["offerId"] for p in report["purchases"]] == [offer["offerId"]]
    run(scenario)


def test_a_bank_that_says_no_is_not_asked_again_at_once():
    """There may be less on the account than in the budget, and only the account's holder can see how much."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=400.0, funds=20.0)
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "payment_refused"
        assert alice.can_pay() < 40 and w.bank.balances[alice.principal_did] == 20.0
        n = w.escrow.metrics.counters.get("rejected_requests", 0), len(w.escrow.contracts)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] in ("walked", "cannot_pay") and len(w.escrow.contracts) == n[1]
        w.bank.open_account(alice.principal_did, 100.0)                                  # (nobody has told the agent)
        clock.get_clock().advance(BANK_SAID_NO_S + 60)
        assert alice.can_pay() == 400.0 and (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        alice.short[w.bank.did] = (clock.now() + 1000, 5.0)
        alice.renew_mandates(alice.principal.key)                                        # its principal has just seen to it
        assert alice.can_pay() > 300
    run(scenario)


def test_without_a_mandate_that_is_good_nothing_can_be_paid():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        clock.get_clock().advance(30 * DAY + 60)
        assert alice.can_pay() == 0.0 and (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "cannot_pay"
        assert "rfqs" not in shop.metrics.counters
    run(scenario)


# --------------------------------------------------------------------------- one of them is away


def two_of_each(w):
    """A second bank, a second escrow that has its account there, and a second carrier; both escrows take both carriers."""
    bank2 = BankAgent("bank-2", port=next(w.port), **w.kw)
    carrier2 = LogisticsAgent("carrier-2", port=next(w.port), **w.kw)
    w.escrow.carriers.add(carrier2.did)
    escrow2 = EscrowAgent("escrow-2", port=next(w.port), fee_bps=100, bank=peer(bank2), carriers=set(w.escrow.carriers), **w.kw)
    w.trusted.add(escrow2.did)
    w.agents += [bank2, carrier2, escrow2]
    return bank2, carrier2, escrow2


def everybody(w, bank2, carrier2, escrow2, *, budget=400.0):
    both = dict(escrows=[peer(w.escrow), peer(escrow2)], logistics=[peer(w.carrier), peer(carrier2)])
    shop = shop_of(w)
    shop.escrows, shop.carriers = {p.did: p for p in both["escrows"]}, {p.did: p for p in both["logistics"]}
    alice = buyer(w, bank=[peer(w.bank), peer(bank2)], bank_of={w.escrow.did: w.bank.did, escrow2.did: bank2.did}, budget=budget, **both)
    return shop, alice


@pytest.mark.parametrize("which", ["escrow", "bank", "carrier"])
def test_while_one_is_away_the_other_is_used(which):
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        assert len(w.escrow.contracts) == 1 and not escrow2.contracts and len(w.carrier.shipped) == 1        # the first of each, as long as it is there
        away(w, {"escrow": w.escrow, "bank": w.bank, "carrier": w.carrier}[which])
        first = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        if which == "carrier":
            # it was there a moment ago, so nobody asks. The goods wait for it, the order stays open, and the next one goes with the other
            assert first["status"] == "undelivered" and shop.silent
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed" and len(carrier2.shipped) == 1
        else:
            assert first["status"] == "completed" and alice.metrics.counters["paid_another_way"] == 1 and len(escrow2.contracts) == 1
            n = w.escrow.metrics.counters.get("a2a_sent", 0)
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed" and alice.metrics.counters["paid_another_way"] == 1
            assert w.escrow.metrics.counters.get("a2a_sent", 0) == n
        away(w)
        await alice.step()                    # (somebody looks whether it is back)
        await shop.step()
        assert not alice.silent and not shop.silent and not alice.open_orders
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        for b in (w.bank, bank2):
            assert min(b.balances.values()) >= 0
        total = sum(x for b in (w.bank, bank2) for x in b.balances.values())
        assert total == pytest.approx(600.0)
    run(scenario)


def test_a_seller_makes_sure_that_the_carrier_is_there_before_it_names_it():
    """What is ordered goes with the carrier that the order names, and that was found to be away when the thing had been paid for: every shop had to find that out for itself,
    with a customer's order. In a market of many small shops a second carrier was hardly any good (docs/DESIGN-v0.8.md, 8.3)."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed" and len(w.carrier.shipped) == 1
        clock.get_clock().advance(120.0)
        away(w, w.carrier)
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed" and len(carrier2.shipped) == 1
        assert list(shop.silent) == [w.carrier.did]
        # both are away: it is named all the same, and the goods go when it is back
        clock.get_clock().advance(120.0)
        away(w, w.carrier, carrier2)
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "undelivered"
        clock.get_clock().advance(120.0)
        away(w)
        await shop.step()
        await alice.step()
        assert not alice.open_orders and len(w.carrier.shipped) + len(carrier2.shipped) == 3
        # who has only one asks nobody
        only = peer(w.carrier)
        shop.carriers = {only.did: only}
        clock.get_clock().advance(120.0)
        shop.is_there = None                                       # type: ignore[assignment]
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
    run(scenario)


def test_nothing_is_begun_at_a_bank_that_is_not_there_and_with_one_of_each_it_waits():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        await alice.ingest([await shop.produce("coffee")])
        away(w, w.bank)
        report = await alice.step()
        assert [p["status"] for p in report["purchases"]] == ["service_away"]
        assert need.status == "open" and not alice.open_orders and not w.escrow.contracts and shop.negotiations == {}    # nothing hangs in the air
        away(w)
        await alice.step()
        assert need.status == "satisfied"
    run(scenario)


def test_what_may_be_spent_is_divided_among_the_banks_and_each_takes_only_its_own_mandate():
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two, budget=60.0)
        await w.up()
        assert (alice.left_at(w.bank.did), alice.left_at(bank2.did), alice.can_pay()) == (30.0, 30.0, 30.0)
        paid = []
        for _ in range(4):
            out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
            paid += [out["amount"]] if out["status"] == "completed" else []
        assert len(paid) == 2 and sum(paid) <= 60.0 and len(w.escrow.contracts) == len(escrow2.contracts) == 1         # one through each, and then there is no more
        # the mandate for the one is no good at the other, whoever shows it
        eid = "x" * 20
        for bank, mandate, ok in ((w.bank, alice.open_payments[w.bank.did], True), (bank2, alice.open_payments[w.bank.did], False)):
            pm = payment_mandate(alice.key, transaction_id=eid, payee=w.escrow.did, amount=1.0, currency="USD", holder=alice.principal_did)
            got = alice.status_data(await alice.send(bank.rpc_url, {"type": "agora.pay", "openPaymentMandate": mandate, "paymentMandate": pm, "reference": eid}))
            assert (got["type"] == "agora.payment.receipt") == ok, got
        with pytest.raises(MandateError):
            alice.grant(alice.open_checkout, {"did:key:zSomeOtherBank": alice.open_payment})
    run(scenario)


def test_mandates_for_several_banks_add_up_to_what_was_agreed_to():
    me, agent = KeyPair.from_seed("me"), KeyPair.from_seed("agent")
    got = payment_mandates(me, agent.did, max_amount=50.0, budget=100.0, payees={"did:key:a": ["did:key:e1"], "did:key:b": ["did:key:e2"], "did:key:c": []})
    pay = lambda to, bank, amount: payment_mandate(agent, transaction_id="t", payee=to, amount=amount, currency="USD", holder=me.did, bank=bank)      # noqa: E731
    assert verify_payment_chain(got["did:key:a"], pay("did:key:e1", "did:key:a", 33.33), bank="did:key:a")
    for bad in (lambda: verify_payment_chain(got["did:key:a"], pay("did:key:e1", "did:key:a", 33.34), bank="did:key:a"),          # more than its part
                lambda: verify_payment_chain(got["did:key:a"], pay("did:key:e1", "did:key:a", 1.0), bank="did:key:b"),            # another bank
                lambda: verify_payment_chain(got["did:key:a"], pay("did:key:e2", "did:key:a", 1.0), bank="did:key:a"),            # not whom it may pay there
                lambda: verify_payment_chain(got["did:key:c"], pay("did:key:e1", "did:key:c", 1.0), bank="did:key:c")):           # nobody at all
        with pytest.raises(MandateError):
            bad()
    # one from before v0.8 names no bank, and is good at the one its principal has
    old = open_payment_mandate(me, agent.did, max_amount=50.0, budget=100.0, allowed_payees=["did:key:e1"])
    assert verify_payment_chain(old, pay("did:key:e1", None, 5.0), bank="did:key:whichever")


def test_the_node_writes_down_each_mandate_and_where_an_order_was_paid():
    async def scenario(w):
        two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        lose_answers(alice, w.escrow.rpc_url, "agora.escrow.release", times=50)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        o = alice.open_orders[out["escrowId"]]
        assert o["bank"] == w.bank.did
        saved = json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable))
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG"), bank=list(alice.banks.values()), bank_of=alice.bank_of, escrows=list(alice.escrows.values()),
                                                logistics=list(alice.carriers.values()), budget=400.0), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, saved)
        assert again.open_payments == alice.open_payments and again.open_checkout == alice.open_checkout and again.can_pay() == alice.can_pay()
        # an order from before v0.8 does not say where it was paid: at the one bank there was
        del again.open_orders[out["escrowId"]]["bank"]
        assert again._paid_at(again.open_orders[out["escrowId"]]) == w.bank.did
    run(scenario)


def test_an_escrow_says_where_its_account_is_and_whose_word_it_goes_by():
    async def scenario(w):
        _, carrier2, _ = two_of_each(w)
        alice = buyer(w)
        await w.up()
        said = alice.status_data(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.terms"}), "agora.escrow.terms")
        assert said["bank"] == w.bank.did and said["feeBps"] == 100 and said["carriers"] == sorted([w.carrier.did, carrier2.did]) and said["reclaimAfterHours"] == 24.0
    run(scenario)


def test_a_seller_ships_with_the_carrier_that_its_quote_names():
    """Whichever it would take today: the quote is what both sides, and the escrow, have agreed to."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        alice.carriers = {carrier2.did: peer(carrier2), w.carrier.did: peer(w.carrier)}            # she would rather have the second
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        assert len(carrier2.shipped) == 1 and not w.carrier.shipped
        alice.carriers = {"did:key:zSomebodyElse": dataclasses.replace(peer(carrier2), did="did:key:zSomebodyElse")}
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "rejected" and len(carrier2.shipped) == 1
        assert standing_mandates                              # (what a principal signs with one bank is what it was)
    run(scenario)


# --------------------------------------------------------------------------- there is something, and it is not to be had


def dear_and(w, name, cost, price):
    """A seller of coffee that does not go below its price by much."""
    return w.seller(name, {"coffee": {"kind": PHYSICAL, "unit_cost": cost, "base_price": price}}, goods("coffee", cost=cost, inventory=5))


def test_what_was_bargained_for_in_vain_does_not_stand_in_the_way():
    """Seven rounds over the same bag of beans, up to the same price every time, and nobody else was asked: that is how one request in ten ended (until v0.8)."""
    async def scenario(w):
        near, far = dear_and(w, "near", 40.0, 47.0), dear_and(w, "far", 42.0, 49.0)
        alice = buyer(w)
        alice.profile.compare_quotes = False
        await w.up()
        offers = {s.did: verify_offer(await s.produce("coffee"))["offerId"] for s in (near, far)}
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=44.0, ttl_s=5 * DAY)
        await alice.step()
        # the second best is asked in the same round, and neither is asked again tomorrow morning
        asked = [s.metrics.counters["rfqs"] for s in (near, far)]
        assert asked == [1, 1] and need.status == "open" and all(alice.memory.of_no_use(need, o) for o in offers.values())
        await alice.step()
        await alice.step()
        assert [s.metrics.counters["rfqs"] for s in (near, far)] == asked
        assert need.attempts >= 1 and alice.is_asked_for(need)                      # ... but others hear of it
        # whoever may pay more asks again, and so does everybody after a day
        need.max_price = 60.0
        assert not any(alice.memory.of_no_use(need, o) for o in offers.values())
        need.max_price = 44.0
        clock.get_clock().advance(DAY + 60)
        assert not any(alice.memory.of_no_use(need, o) for o in offers.values())
        # another request of the same person is another matter
        clock.get_clock().advance(-60 - DAY)
        assert not alice.memory.of_no_use(alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=44.0), offers[near.did])
    run(scenario)


def test_what_the_rules_turn_away_does_not_stand_in_the_way_either():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        await alice.ingest([await shop.produce("coffee")])
        alice.blocked.add(shop.did)
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        for _ in range(3):
            await alice.step()
        assert need.attempts >= 2 and alice.is_asked_for(need) and "rfqs" not in shop.metrics.counters
    run(scenario)


def test_a_person_is_shown_the_one_that_costs_a_little_more_than_they_said():
    async def scenario(w):
        near, far = dear_and(w, "near", 40.0, 47.0), dear_and(w, "far", 42.0, 49.0)
        alice = buyer(w)
        await w.up()
        for s in (near, far):
            await s.produce("coffee")
        await w.gossip()
        rule, alice.principal.looks = alice.principal.react, False
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=44.0)
        await alice.step()
        assert not alice.unseen and need.status == "open"                              # (an agent that is alone has nobody to ask)
        alice.memory.no_use.clear()
        alice.principal.looks, alice.principal.react = True, lambda offer, visibility: None
        await alice.step()
        (oid, w_), = alice.unseen.items()
        assert w_["asks"] == min(alice._last_word.values()) > 44.0 * 0.94 and w_["near"] and w_["need"] == need.need_id and w_["offer"] == near.offer_of_sku[next(iter(near.offer_of_sku))][0]
        assert not alice.awaits_look(need.need_id)                                     # it goes on looking meanwhile
        await alice.step()
        assert len(alice.unseen) == 1 and alice.unseen[oid]["at"] == w_["at"]          # shown once
        report = await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=w_["asks"]))
        assert report["purchases"][0]["status"] == "completed" and need.status == "satisfied"
        alice.principal.react = rule
    run(scenario)
