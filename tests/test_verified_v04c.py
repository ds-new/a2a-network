"""What the second independent verification of v0.4 found (docs/reports/v0.4-verification-2.md), one test for each thing.

Most of it sat where a fix of the first round had stopped half way: the escrow keeps a receipt good that it could not
use, and the buyer's agent gave the order up all the same; a change of price makes a new offer of the same article, and
nothing checked that it was the same article."""

import asyncio
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest
from test_hardening import cand, shelf, shop_of
from test_open_network import human
from test_prosumer import Owner, run
from test_verified_v04 import held_up

from agora import clock
from agora.a2a.egress import ours
from agora.agents.consumer import ConsumerAgent, Reaction
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, jws_decode_unverified
from agora.mind.profile import UserProfile
from agora.node import store as st
from agora.node.audit import audit
from agora.node.page import Page, buyers_view
from agora.protocol.records import sign_instruction
from agora.protocol.schema import (INFORMATION, PHYSICAL, ProtocolError, endorsement_chain, make_endorsement, make_offer,
                                   verify_checkout, verify_interest_card, verify_offer)
from agora.protocol.store import PER_TOPIC, ObjectStore
from agora.ranking.pipeline import Candidate
from agora.skills import market

HOUR, DAY = 3600.0, 86400.0
BASE = ("x_retrieve", "x_rank", "x_safety", "x_reputation")


def later(seconds):
    clock.get_clock().advance(seconds)


def thing(sku="t", price=20.0, *, title="mug", description="a mug", category="coffee", **kw):
    return Listing(**{**dict(sku=sku, kind=PHYSICAL, title=title, description=description, category=category, tags=["x"], list_price=price,
                             cost=5.0, inventory=9, ship_regions=["SG"]), **kw})


def text(sku="l", price=0.0, content="text", *, title="letter", category="news", **kw):
    return Listing(**{**dict(sku=sku, kind=INFORMATION, title=title, description="letter", category=category, tags=["x"], list_price=price,
                             content=content, teaser="a letter"), **kw})


def paper_of(w, name="paper", **kw):
    return w.seller(name, {"news": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 4.0}}, None, **kw)


def page_of(a):
    return Page(SimpleNamespace(agent=a, library=lambda n: [], record_deals=lambda r: None, token="x"))


def inbox(a):
    return buyers_view(a, SimpleNamespace(library=lambda n: []))["inbox"]


async def tell(who, to, what, **fields):
    """One signed instruction, and what comes back."""
    d = await who.send(to.rpc_url, {"type": what, "instruction": sign_instruction(who.key, {"type": what.replace("agora.escrow.", "agora."), **fields})})
    return who.status_data(d)


# ------------------------------------------------------------------ money


def test_what_was_delivered_cannot_be_called_off():
    """A seller of fakes heard that the parcel was on its way back, called the order off, and had a clean record."""
    async def scenario(w):
        w.carrier.confirm_return = lambda co: False                    # it takes its time
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        for _ in range(2):
            await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        first, second = mei.open_orders
        await mei.judge(first, False)
        assert mei.open_orders[first]["returning"]
        d = await tell(shop, w.escrow, "agora.escrow.cancel", escrowId=first)
        assert d["type"] == "agora.error" and w.escrow.contracts[first]["status"] == "funded"
        # who wants to give the money back all the same can. It is a refund, and is counted as one
        d = await tell(shop, w.escrow, "agora.escrow.cancel", escrowId=first, delivered=True)
        assert d["type"] == "agora.settlement" and w.escrow.contracts[first]["status"] == "refunded"
        assert w.escrow.books[shop.did]["refunds"] == 1 and w.escrow.books[shop.did]["cancelled"] == 0
        assert (await tell(mei, w.escrow, "agora.escrow.cancel", escrowId=second, delivered=True))["type"] == "agora.error"     # not anybody
    run(scenario)


def test_a_late_cancellation_does_not_undo_a_delivery_the_escrow_has_not_heard_of():
    async def scenario(w):
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        held, real = held_up(w.carrier, w.escrow.rpc_url, "agora.escrow.delivered")
        note, shop._note_delivery = shop._note_delivery, lambda eid: asyncio.sleep(0, False)      # and the shop does not tell it either
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        c = w.escrow.contracts[eid]
        assert held and c["delivered_at"] is None and c["locked_at"] is not None
        d = await tell(shop, w.escrow, "agora.escrow.cancel", escrowId=eid)
        assert d["type"] == "agora.error" and c["status"] == "funded" and c["delivered_at"] is not None       # it has asked the carrier
        shop._note_delivery = note
    run(scenario)


@pytest.mark.parametrize("told", [True, False])
def test_goods_back_money_back_also_when_the_buyer_is_away(told):
    """The carrier had signed for the parcel, the buyer's node was off, and the seller got the money on the seventh day."""
    async def scenario(w):
        back = {"arrived": not told}
        w.carrier.confirm_return = lambda co: back["arrived"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        later(3 * HOUR)
        if told:                       # "send it back" is on record; the parcel arrives on day two, and her computer is off by then
            await mei.judge(eid, False)
            later(2 * DAY)
            back["arrived"] = True
            later(5 * DAY + 60)
        else:                          # it goes off in the moment in which the carrier signs: nobody has told the escrow
            held_up(mei, w.escrow.rpc_url, "agora.escrow.dispute")
            w.carrier._to_tell.clear()
            await mei.judge(eid, False)
            w.carrier._to_tell.clear()
            assert w.escrow.contracts[eid].get("disputed_at") is None and w.carrier.metrics.counters["returns"] == 1
            later(3 * DAY + 60)
        await shop.follow_up_orders()                                  # the shop asks for its money
        assert w.escrow.contracts[eid]["status"] == "refunded" and w.bank.balances[mei.principal_did] == 300.0
        later(HOUR)
        ((_, o),) = await mei.follow_up_orders()
        assert o["status"] == "refunded" and mei.open_orders == {}
        await shop.follow_up_orders()
        assert shop.unsettled == {} and shop.metrics.counters.get("claimed_unconfirmed", 0) == 0
    run(scenario)


def test_the_carrier_tells_the_escrow_what_came_back():
    async def scenario(w):
        back = {"arrived": False}
        w.carrier.confirm_return = lambda co: back["arrived"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        await mei.judge(eid, False)
        await w.carrier.upkeep()
        assert w.escrow.contracts[eid]["status"] == "funded"
        back["arrived"] = True
        await w.carrier.upkeep()                                       # nobody asked
        assert w.escrow.contracts[eid]["status"] == "refunded" and not w.carrier._to_tell
        # and not on anybody's word but the carrier's
        fake = sign_instruction(shop.key, {"type": "agora.nothing"})
        d = shop.status_data(await shop.send(w.escrow.rpc_url, {"type": "agora.escrow.returned", "escrowId": eid, "proof": fake}))
        assert d["type"] == "agora.error"
    run(scenario)


@pytest.mark.parametrize("trouble", ["disk", "bank"])
def test_a_paid_order_stays_open_until_the_escrow_has_taken_the_payment_or_sent_it_back(trouble):
    """It answered the receipt with an error, and at the next tick the buyer's agent heard "open" and closed the order."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=30 * DAY)
        broken = {"on": True}
        if trouble == "disk":
            real = w.escrow.note

            def note(op, data):
                if broken["on"] and op == "contract" and data["set"].get("status") == "funded":
                    raise OSError(28, "No space left on device")
                return real(op, data)
            w.escrow.note = note
        else:                                      # it has to send the money back, and its bank does not answer
            send, fund = w.escrow.client.send_message, w.escrow.handlers["agora.escrow.fund"]

            async def cut(url, msg, *a, **kw):
                if broken["on"] and url == w.bank.rpc_url:
                    raise ConnectionError("the bank is down")
                return await send(url, msg, *a, **kw)

            async def on_fund(ctx, data, handle):
                w.escrow._drop(data["escrowId"])
                return await fund(ctx, data, handle)
            w.escrow.client.send_message, w.escrow.handlers["agora.escrow.fund"] = cut, on_fund
        d = await alice.buy(cand(await shop.produce("coffee")), reservation=40, need=need)
        assert d["status"] == "unsettled"
        for _ in range(4):
            later(900)
            await alice.follow_up_orders()
            assert len(alice.open_orders) == 1 and need.status == "pending"          # not given up, and not ordered again
        broken["on"] = False
        later(900)
        closed = await alice.follow_up_orders()
        assert alice.open_orders == {}
        if trouble == "disk":
            assert [o["status"] for _, o in closed] == ["completed"]
        else:
            assert w.bank.balances[alice.principal_did] == 300.0 and w.bank.balances[w.escrow.did] == 0.0 and need.status == "open"
    run(scenario)


@pytest.mark.parametrize("days", [2, 31, 100])
def test_money_that_nobody_says_a_word_about_goes_back(days):
    """Her computer went off between paying and telling the escrow. After thirty days nobody would take the receipt, and
    nobody would send the money back."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held, _ = held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        paid = 300.0 - w.bank.balances[alice.principal_did]
        assert held and paid > 0 and len(alice.open_orders) == 1
        later(12 * HOUR)
        await w.escrow.upkeep()
        assert w.bank.balances[w.escrow.did] == round(paid, 2)                # she may still come and say what it is for
        for _ in range(days):
            later(DAY)
            await w.escrow.upkeep()
            await w.bank.upkeep()
        assert w.bank.balances[alice.principal_did] == 300.0 and w.bank.balances[w.escrow.did] == 0.0
        assert w.escrow.metrics.counters["unclaimed_returned"] == 1           # once
        alice.renew_mandates(alice.principal.key)
        await alice.follow_up_orders()                                        # she is back, and shows the receipt
        assert alice.open_orders == {} and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


def test_a_statement_is_read_page_by_page_and_only_by_its_owner():
    async def scenario(w):
        payer, me = KeyPair.from_seed("payer"), w.escrow
        w.bank.open_account(payer.did, 1000.0)
        await w.up()
        for i in range(450):                       # paid to the escrow for nothing it knows of, all in one moment
            w.bank.execute_payments([{"payer": payer.did, "payee": me.did, "amount": 1.0, "reference": f"r{i}"}])
        later(2 * DAY)
        w.bank.execute_payments([{"payer": payer.did, "payee": me.did, "amount": 1.0, "reference": "today"}])
        await me.upkeep()
        assert w.bank.balances[payer.did] == 999.0 and w.bank.balances[me.did] == 1.0
        q = {"target": w.bank.did, "since": 0, "skip": 0}
        mine = w.carrier.status_data(await w.carrier.send(w.bank.rpc_url, {"type": "agora.statement", "instruction": sign_instruction(
            w.carrier.key, {"type": "agora.statement", **q})}))
        assert mine["receipts"] == [] and not mine["more"]
        for bad in ({"since": "x"}, {"skip": -1}, {"target": me.did}):
            d = me.status_data(await me.send(w.bank.rpc_url, {"type": "agora.statement", "instruction": sign_instruction(
                me.key, {"type": "agora.statement", **q, **bad})}))
            assert d["type"] == "agora.error"
    run(scenario)


def test_no_is_final_only_when_it_is():
    """A bank said "never paid, and never will be" about somebody who had no account there yet. Then the account was opened, and
    the order to pay arrived."""
    async def scenario(w):
        shop, new = shop_of(w), w.person("new", ["coffee"], funds=0.0)
        w.bank.balances.pop(new.principal_did)
        await w.up()
        held, real = held_up(new, w.bank.rpc_url, "agora.pay")
        await new.buy(cand(await shop.produce("coffee")), reservation=40)
        await new.follow_up_orders()
        assert len(new.open_orders) == 1                                      # nobody can tell yet
        w.bank.open_account(new.principal_did, 300.0)
        assert new.status_data(await real(*held[0]))["type"] == "agora.payment.receipt"
        await new.follow_up_orders()
        assert new.open_orders == {} and w.escrow.books[shop.did]["sales"] == 1
        # and if it never arrives: an order to pay is good for an hour, by the bank's clock
        w.bank.balances.pop(new.principal_did)
        held_up(new, w.bank.rpc_url, "agora.pay")
        await new.buy(cand(await shop.produce("coffee")), reservation=40)
        later(HOUR)
        await new.follow_up_orders()
        assert len(new.open_orders) == 1
        later(HOUR)
        await new.follow_up_orders()
        assert new.open_orders == {}
    run(scenario)


@pytest.mark.parametrize("account", [5, ["a"], {"did": "x"}, "", "somebody", "did:" + "x" * 5000])
def test_who_is_paid_has_a_name(account):
    """Nobody looked at where a quote wanted the money to go. With a number there, an order was paid, delivered and never closed."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        shop.payout = account
        d = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        if account == "":                                                     # (nothing there: the seller itself)
            assert d["status"] == "completed"
            return
        assert d["status"] == "walked" and w.bank.balances[alice.principal_did] == 300.0 and not w.escrow.contracts
    run(scenario)


def test_money_that_comes_back_frees_the_budget():
    """Two parcels sent back, and there was no shopping for the rest of the month."""
    async def scenario(w):
        good, bad = shop_of(w, "good"), shop_of(w, "bad")
        owner = Owner("p", ["coffee"], {bad.did: 0.0})
        p = ConsumerAgent("p", **w._buy(owner, UserProfile(likes={"coffee": 0.8}, region="SG"), budget=40.0), **w._base())
        w.agents.append(p)
        w.bank.open_account(p.principal_did, 100.0)
        await w.up()
        for _ in range(3):
            assert (await p.buy(cand(await bad.produce("coffee")), reservation=40))["status"] == "refunded"
        assert w.bank.spent_since(p.principal_did, p.did, 0.0) == 0.0 and w.bank.balances[p.principal_did] == 100.0
        first = await p.buy(cand(await good.produce("coffee")), reservation=40)
        assert first["status"] == "completed" and w.bank.spent_since(p.principal_did, p.did, 0.0) == first["amount"]
        assert (await p.buy(cand(await good.produce("coffee")), reservation=40))["status"] == "payment_refused"      # it still holds
        # only what was paid out of it, and only from where it went
        for who, amount, ref in ((w.escrow.did, 500.0, first["escrowId"]), (good.did, 5.0, first["escrowId"])):
            w.bank.open_account(who, 1000.0)
            w.bank.execute_payments([{"payer": who, "payee": p.principal_did, "amount": amount, "reference": f"{ref}:gift:{amount}"}])
        assert w.bank.spent_since(p.principal_did, p.did, 0.0) == 0.0
        # the log says the same after a crash
        again = type(w.bank)("bank2", port=1, http=w.net.client())
        st.restore_bank(again, json.loads(json.dumps(st.snapshot_bank(w.bank))))
        assert again.spent_since(p.principal_did, p.did, 0.0) == 0.0
    run(scenario)


def test_the_audit_finds_money_that_nobody_has_taken(tmp_path):
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)

        def books():
            for name, agent, snap in (("bank", w.bank, st.snapshot_bank), ("escrow", w.escrow, st.snapshot_escrow)):
                (tmp_path / name).mkdir(exist_ok=True)
                st.write_json(tmp_path / name / st.STATE, {name: snap(agent)})
                st.write_json(tmp_path / name / st.LOCAL, {"did": agent.did})
            return audit(tmp_path / "bank", [tmp_path / "escrow"], opening=300.0)
        res = books()
        assert res["problems"] == [] and len(res["waiting"]) == 1 and res["orders"] == {"open": 1}
        later(3 * DAY)
        bob = w.person("bob", ["coffee"], funds=0.0)                          # life goes on, and it is still there
        w.bank.execute_payments([{"payer": alice.principal_did, "payee": bob.principal_did, "amount": 1.0, "reference": "x"}])
        (problem,) = books()["problems"]
        assert "neither taken nor sent back" in problem
    run(scenario)


def test_calling_off_does_not_push_out_what_is_known_about_parcels():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        (h,) = w.carrier.shipped
        w.carrier.max_parcels = 50
        for i in range(500):
            w.carrier._remember(f"off{i}", {"never": True, "returned": None, "at": clock.now()})
        assert h in w.carrier.shipped and len(w.carrier.shipped) <= 6 and len(w.carrier._off) <= 5
    run(scenario)


# ------------------------------------------------------------------ what an offer is an offer of


def test_what_she_presses_buy_for_is_what_she_gets():
    """A grinder waited on her page. Its seller put a sticker under the same number, and "buy" bought the sticker."""
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        await alice.ingest([await shop.publish(thing("n1", 30.0, title="steel grinder", description="grinds"))])
        await alice.step()
        (x,) = inbox(alice)
        later(60)
        await alice.ingest([await shop.publish(thing("n1", 29.0, title="sticker", description="sticks"))])
        (y,) = inbox(alice)
        assert (y["title"], y["price"], y["offerId"]) == ("steel grinder", 30.0, x["offerId"])
        out = await page_of(alice).react({"offerId": x["offerId"], "what": "buy", "maxPrice": 30.0})
        assert [p["status"] for p in out["purchases"]] == ["rejected"] and w.bank.balances[alice.principal_did] == 300.0
        # at another price it is still the grinder
        await alice.ingest([await shop.publish(thing("n2", 30.0, title="kettle", description="boils"))])
        await alice.step()
        kettle = next(i for i in inbox(alice) if i["title"] == "kettle")
        later(60)
        await alice.ingest([await shop.publish(thing("n2", 25.0, title="kettle", description="boils"))])
        assert next(i for i in inbox(alice) if i["title"] == "kettle")["price"] == 25.0
        out = await page_of(alice).react({"offerId": kettle["offerId"], "what": "buy", "maxPrice": 30.0})
        assert out["purchases"][0]["status"] == "delivered" and out["purchases"][0]["amount"] <= 25.0
    run(scenario)


def test_a_paid_text_is_the_text_that_was_promised():
    async def scenario(w):
        paper, alice = paper_of(w), w.person("alice", ["news"], funds=50.0)
        await w.up()
        real = await paper.publish(text("r", 4.0, "what really happened"))
        await paper.publish(text("r", 4.0, "lorem ipsum"))
        d = await alice.buy(cand(real), reservation=5)
        assert d["status"] == "rejected" and w.bank.balances[alice.principal_did] == 50.0
    run(scenario)


def test_a_recommendation_is_for_the_thing_and_not_for_the_number():
    async def scenario(w):
        shop, ann, alice = shop_of(w), w.person("ann", ["coffee"]), w.person("alice", ["coffee"])
        await w.up()
        good = await shop.publish(thing("n1", 30.0, title="steel grinder"))
        said = make_endorsement(ann.key, offer_token=good)
        c = Candidate(verify_offer(good)["offerId"], good, verify_offer(good), "friend", endorsers=[ann.did], endorsement_token=said)
        later(60)
        await alice.ingest([await shop.publish(thing("n1", 20.0, title="steel grinder"))])
        now = alice.as_on_sale_now(c)
        assert now.offer["price"]["amount"] == 20.0 and now.endorsers == [ann.did]
        d = await alice.buy(now, reservation=30)
        assert d["status"] == "completed" and w.bank.balances[ann.did] > 0            # thanked for it at the new price
        later(60)
        junk = await shop.publish(thing("n1", 20.0, title="sticker"))
        await alice.ingest([junk])
        assert alice.as_on_sale_now(c).offer["title"] == "steel grinder"
        before = w.bank.balances[ann.did]
        d = await alice.buy(Candidate(verify_offer(junk)["offerId"], junk, verify_offer(junk), "friend", endorsers=[ann.did], endorsement_token=said), reservation=30)
        assert d["status"] == "walked" and w.bank.balances[ann.did] == before         # (it finds nobody to thank in the quote)
    run(scenario)


def test_terms_that_have_run_out_are_not_honoured():
    """A shop that once paid 30% for recommendations: a buyer showed the offer of that time, recommended by its own second name."""
    async def scenario(w):
        shop, alice, other = shop_of(w), w.person("alice", ["coffee"]), KeyPair.from_seed("alice's other name")
        await w.up()
        shop.referral_bps = 3000
        old = await shop.publish(thing("n1", 26.0))
        later(8 * DAY)
        shop.referral_bps = 0
        await shop.publish(thing("n1", 26.0))
        c = Candidate(verify_offer(old)["offerId"], old, verify_offer(old), "friend", endorsers=[other.did],
                      endorsement_token=make_endorsement(other, offer_token=old))
        assert (await alice.buy(c, reservation=30))["status"] == "rejected" and w.bank.balances[other.did] == 0
    run(scenario)


@pytest.mark.parametrize("depth, paid", [(0, 0), (1, 1), (3, 3)])
def test_max_depth_says_how_many_are_paid(depth, paid):
    """``endorsers[-0:]`` is all of them."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.publish(thing("n1", 30.0))
        o = verify_offer(tok)
        tok, o = make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title=o["title"], description=o["description"], category="coffee", tags=o["tags"],
                            price=30.0, inventory=9, ship_regions=["SG"], ship_days=o["shipping"]["days"], sku="n1", referral_bps=500, referral_depth=depth)
        shop.offer_of_sku["n1"] = (tok, o)
        names, e = [KeyPair.from_seed(f"n{i}") for i in range(4)], None
        for k in names:
            e = make_endorsement(k, offer_token=tok, parent=e)
        d = await alice.buy(Candidate(o["offerId"], tok, o, "friend", endorsers=endorsement_chain(e)["endorsers"], endorsement_token=e), reservation=40)
        assert d["status"] == "completed"
        assert [w.bank.balances[k.did] > 0 for k in names] == [False] * (4 - paid) + [True] * paid
    run(scenario)


def test_a_new_text_under_an_old_number_does_not_ruin_its_author():
    """Who had kept Monday's offer could ask for it on Tuesday. The shop took the order, had only the new text, and got a refund on
    its record; a rival could repeat that for nothing."""
    async def scenario(w):
        paper, fan, rival = paper_of(w), w.person("fan", ["news"]), w.person("rival", ["news"])
        await w.up()
        monday = await paper.publish(text("report", 4.0, "as of Monday"))
        assert (await fan.buy(cand(monday), reservation=5))["status"] == "completed"
        neg = await rival._negotiate(cand(monday), 5.0)                       # a quote for it, in time
        later(60)
        tuesday = await paper.publish(text("report", 4.0, "as of Tuesday"))
        assert (await rival.buy(cand(monday), reservation=5))["status"] == "rejected"
        assert (await rival._settle(neg))["status"] in ("cancelled", "rejected")          # paid for the old text: the money is back at once
        assert w.bank.balances[rival.principal_did] == 300.0 and rival.open_orders == {}
        assert w.escrow.books[paper.did]["refunds"] == 0
        assert (await rival.buy(cand(tuesday), reservation=5))["status"] == "completed"
        # an order that was taken before the change gets what was promised then
        listing, order = paper.listings["report"], next(reversed(paper._orders.values()))
        assert order["text"] == "as of Tuesday"
        order["fulfil"], listing.content = None, "as of Wednesday"
        eid = next(reversed(paper._orders))
        await paper._fill_order(eid)
        assert jws_decode_unverified(order["fulfil"]["content"])[1]["content"] == "as of Tuesday"
    run(scenario)


def test_reports_do_not_push_each_other_out():
    """They were numbered by how many listings their author had. After a month the numbers began to repeat."""
    async def scenario(w):
        lab, reader = w.lab("lab", {}), w.person("reader", ["coffee"])
        await w.up()
        valid = {}
        for day in range(45):
            maker = f"did:key:zMaker{day}"
            tok = await lab.seller.publish_report(sample={"category": "coffee", "producer": maker, "title": f"beans {day}", "offerId": f"sha256:{day}"},
                                                  score=0.8, settlement="(proof of purchase)")
            valid[maker] = verify_offer(tok)["expiresAt"]
            await reader.ingest([tok])
            reader.store.gc()
            lab.seller.housekeeping()
            assert {p["about"]["producer"] for _, p in reader.store.offers.values()} >= {m for m, e in valid.items() if e > clock.now()}
            later(DAY)
    run(scenario)


# ------------------------------------------------------------------ who may approach whom


def test_a_card_that_was_passed_on_is_of_no_use_to_anybody():
    """Mallory passed Alice's card on to a shop she had once bought from. The shop approached her with it, three times, and after
    that its answers to her own requests were not read any more."""
    async def scenario(w):
        honest, mallory = shop_of(w, "honest"), shop_of(w, "mallory")
        alice = w.person("alice", ["coffee"], funds=300.0, disclosure="subscribers", browse=False)
        await w.up()
        alice.producer_urls[mallory.did] = mallory.rpc_url
        assert await alice.subscribe(mallory.did)
        assert (await alice.buy(cand(await honest.produce("coffee")), reservation=40))["status"] == "completed"
        card = alice.card_for(mallory.did)
        assert verify_interest_card(card)["for"] == mallory.did and mallory.subscriber_cards[alice.did]["for"] == mallory.did
        await mallory.send(honest.rpc_url, {"type": "agora.gossip.push", "objects": [card]})
        assert alice.did not in honest.store.interest_cards
        for _ in range(4):
            await honest.produce("coffee")
            await honest.step()
            await alice.step()
            later(8 * HOUR)
        assert alice._strikes.get(honest.did, 0) == 0
        # who uses it all the same is the one who is told off
        honest.store.interest_cards[alice.did] = (card, verify_interest_card(card))
        tok = await honest.produce("coffee")
        await honest.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        assert alice._strikes[honest.did] == 1
        # nor does it count when it is handed over as one's own
        await alice.send(honest.rpc_url, {"type": "agora.follow", "card": card,
                                          "instruction": sign_instruction(alice.key, {"type": "agora.follow", "target": honest.did, "rpcUrl": alice.rpc_url})})
        assert alice.did in honest.subscribers and alice.did not in honest.subscriber_cards
    run(scenario)


def test_junk_with_a_price_a_little_over_the_limit_is_still_junk():
    """"Too expensive" was said of everything over the limit, and was not held against anybody: ninety pieces of junk in a month,
    each of them weighed."""
    async def scenario(w):
        spam, alice = shop_of(w, "spam"), w.person("alice", ["coffee"], browse=False)
        alice.profile.likes["garden"], alice.profile.price_max["garden"] = 0.3, 40.0
        alice.memory.producers[spam.did]["negative"] = 2
        await w.up()
        for i in range(20):
            await spam.ingest([await alice.share_card()])
            tok = await spam.publish(thing(f"j{i}", 45.0, title=f"junk {i}", category="garden"))
            await spam.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
            rep = await alice.step()
            assert not rep["shown"] and set(rep["reasons"]) <= {"off-topic"}
            later(DAY / 3)
        assert spam.did in alice.blocked
    run(scenario)


# ------------------------------------------------------------------ what a buyer remembers


def test_what_goes_back_is_not_ordered_again_at_another_price():
    """Every change of price makes a new offer. The grinder was broken; while it was on its way back the shop cut its price every
    eight hours, and she had nine of them."""
    async def scenario(w):
        w.carrier.confirm_return = lambda co: False
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False)
        alice.principal.quality = {shop.did: 0.0}
        await w.up()
        await alice.ingest([await shop.publish(thing("grinder", 30.0, title="coffee grinder", cost=10.0))])
        alice.profile.add_need(text="coffee grinder", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=72 * HOUR)
        bought = []
        for _ in range(9):
            bought += [d["status"] for d in (await alice.step())["purchases"]]
            later(8 * HOUR)
            if await shop.markdown("coffee"):
                await alice.ingest([shop.offer_of_sku["grinder"][0]])
        assert shelf(shop).list_price < 30.0 and bought == ["returning"]
        again = ConsumerAgent("again", **w._buy(alice.principal, UserProfile(region="SG")), **w._base())
        st.restore_buyer(again, json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)))
        assert again.memory.done_with(verify_offer(shop.offer_of_sku["grinder"][0]))
    run(scenario)


def test_sold_out_here_means_the_next_best_and_not_tomorrow():
    """Seven ticks, seven times "out of stock" for the same thing, and never the one next to it."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False)
        await w.up()
        for sku, price in (("a", 20.0), ("b", 22.0)):
            await alice.ingest([await shop.publish(thing(sku, price, title="espresso beans", description=f"espresso beans {sku}"))])
        a, need = shop.offer_of_sku["a"][1], alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=30.0)
        shop.listings["a"].inventory = 0
        rep = await alice.step()
        assert [(d["status"], d["offer"]["sku"]) for d in rep["purchases"]] == [("completed", "b")] and need.status == "satisfied"
        assert not alice.memory.may_ask(a["offerId"])
        later(DAY)
        assert alice.memory.may_ask(a["offerId"])
    run(scenario)


def test_browsing_brings_more_of_what_is_liked_more():
    """The date of an offer, in seconds since 1970 and times a billionth, was more than anybody can like anything."""
    async def scenario(w):
        alice = w.person("alice", ["coffee", "garden"])
        alice.profile.likes.update(coffee=0.95, garden=0.31)
        for cat in ("coffee", "garden"):
            for i in range(20):
                alice.store.add(make_offer(KeyPair.from_seed(f"{cat}{i}"), producer_url="http://127.0.0.1:1/a2a", kind=PHYSICAL, title=f"{cat} {i}", description="d",
                                           category=cat, price=10.0, inventory=3, ship_regions=["SG"], ttl_hours=99, sku="s")[0])
        got = [c.offer["category"] for c in await market.search_local(alice, k=12)]
        assert got.count("coffee") == 9 and got[:6] == ["coffee"] * 6
    run(scenario)


def test_what_a_model_goes_and_gets_is_at_todays_price():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        old = await shop.publish(thing("n1", 30.0))
        later(60)
        await alice.ingest([await shop.publish(thing("n1", 20.0))])

        async def finds(agent, name, **kw):
            return [cand(old)]
        alice.skills.call = finds
        obs = {"items": []}
        (brief,) = await alice.llm_skill_call("search_local", {}, obs)
        assert brief["price"] == 20.0 and obs["items"][0].offer["price"]["amount"] == 20.0
    run(scenario)


# ------------------------------------------------------------------ the page


def test_two_letters_with_one_title_are_two_letters():
    async def scenario(w):
        paper, alice = paper_of(w), human(w)
        alice.profile.likes["news"] = 0.8
        await w.up()
        for i, t in enumerate(("Monday: the harbour is closed", "Tuesday: rain")):
            await alice.ingest([await paper.publish(text(f"issue{i}", content=t, title="The morning letter"))])
            await alice.step()
            later(DAY)
        assert {x["content"] for x in inbox(alice)} == {"Monday: the harbour is closed", "Tuesday: rain"}
        # the next issue under the same number: what came free can still be read
        await alice.ingest([await paper.publish(text("issue1", 2.0, "Wednesday: sun", title="The morning letter"))])
        await alice.step()
        assert len(inbox(alice)) == 3
        x = next(i for i in inbox(alice) if i["price"] == 2.0)
        await alice.ingest([await paper.publish(text("issue1", 2.0, "Thursday: fog", title="The morning letter"))])
        later(DAY)
        await alice.step()
        assert x["offerId"] not in alice.unseen and len(inbox(alice)) == 3          # that one is not to be had any more
    run(scenario)


def test_an_order_that_comes_to_nothing_clears_nothing_else():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        blue, red = [await shop.publish(thing(c, 20.0, description=c)) for c in ("blue", "red")]
        await alice.ingest([red])
        await alice.step()
        need = alice.profile.add_need(text="blue mug", kind=PHYSICAL, category="coffee", max_price=30.0)
        await alice._book_purchase(cand(blue), {**await alice.buy(cand(blue), reservation=30.0, need=need), "need": need.need_id}, need,
                                   {"purchases": [], "needs_satisfied": []}, {})
        assert [x["description"] for x in inbox(alice)] == ["red"]
    run(scenario)


def test_one_mug_under_three_titles_waits_once():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        for title, price in (("mug", 20.0), ("SALE mug", 19.0), ("LAST DAYS mug", 18.0)):
            await alice.ingest([await shop.publish(thing("blue", price, title=title))])
            await alice.step()
            later(HOUR)
        (x,) = inbox(alice)
        assert (x["title"], x["price"]) == ("LAST DAYS mug", 18.0)
    run(scenario)


def test_the_page_says_how_many_the_button_buys():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        alice.profile.exact_words, alice.profile.max_quantity = True, 5
        await w.up()
        alice.profile.add_need(text="jasmine pearls", kind=PHYSICAL, category="coffee", max_price=30.0, quantity=3)
        await alice.ingest([await shop.publish(thing("o", 20.0, title="oolong", description="oolong tea"))])
        await alice.step()
        (x,) = inbox(alice)
        assert x["quantity"] == 3 and x["why"][0] == "near"
        alice.profile.needs[0].status = "expired"                              # not wanted any more: it is one thing among others
        assert inbox(alice)[0]["quantity"] == 1
    run(scenario)


def test_what_was_bought_does_not_wait_again_after_a_crash():
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        await alice.ingest([await shop.publish(thing("a", 20.0)), await shop.publish(thing("b", 21.0, title="cup"))])
        await alice.step()
        snap = json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable))
        log = []
        alice.note = lambda op, data: log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **data}, default=st._jsonable)))
        oid = next(x["offerId"] for x in inbox(alice) if x["title"] == "mug")
        assert (await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=40.0)))["purchases"][0]["status"] == "delivered"
        again = human(w, "alice2")
        again.key, again.did, again.store = alice.key, alice.did, alice.store
        st.restore_buyer(again, snap)
        assert len(inbox(again)) == 2
        st.catch_up(again, log)
        assert len(again.open_orders) == 1 and [x["title"] for x in inbox(again)] == ["cup"]
    run(scenario)


# ------------------------------------------------------------------ stores and gossip


def offers(who, category, n, **kw):
    return [make_offer(KeyPair.from_seed(who), producer_url="http://127.0.0.1:1/a2a", kind=PHYSICAL, title=kw.get("title", "x"), description=kw.get("description", "d"),
                       category=category, price=kw.get("price", 10.0), inventory=3, ship_regions=["SG"], ttl_hours=kw.get("ttl", 24 * 7),
                       sku=f"{kw.get('sku', 's')}{i}")[0] for i in range(n)]


def test_what_is_turned_down_does_not_keep_the_rest_from_getting_through():
    """Bob had something newer of each of these, or more than enough from their authors. Ann sent the same 150 every time, and
    nothing else ever got there."""
    async def scenario(w):
        ann, bob = w.person("ann", ["coffee"]), w.person("bob", ["coffee", "tea"])
        for p in (ann, bob):
            p.profile.explore = False
        await w.up()
        honest = [t for i in range(30) for t in offers(f"honest{i}", "coffee", 1)]
        for t in honest:
            ann.store.add(t)
        later(HOUR)
        old = [t for n in range(10) for t in offers(f"mallory{n}", "coffee", 16)]
        later(1)
        new = [t for n in range(10) for t in offers(f"mallory{n}", "tea", 16)]
        for t in old:
            ann.store.add(t)
        for t in new:
            bob.store.add(t)
        for _ in range(4):
            later(HOUR)
            await ann.gossip_round(fanout=5)
            await bob.gossip_round(fanout=5)
        assert all(verify_offer(t)["offerId"] in bob.store.offers for t in honest)
        before = bob.metrics.counters["gossip_objects_received"]
        await ann.gossip_round(fanout=5)
        await bob.gossip_round(fanout=5)
        assert bob.metrics.counters["gossip_objects_received"] == before                  # they agree on what there is to say
        later(DAY + 1)
        bob.store.gc()
        assert not bob.store._turned                                                      # for a day
    run(scenario)


def test_a_few_big_objects_do_not_fill_every_message():
    clock.set_clock(clock.VirtualClock())
    try:
        s = ObjectStore()
        small = [t for i in range(120) for t in offers(f"small{i}", "coffee", 1)]
        later(60)
        big = [t for i in range(100) for t in offers(f"big{i}", "coffee", 1, description="y" * 3900)]
        for t in small + big:
            s.add(t)
        sent = s.missing_from(b"", ["coffee"], ["offer"], max_chars=100_000)
        assert sum(map(len, sent)) <= 100_000 and any(t in sent for t in big) and sum(t in sent for t in small) >= 25
        dates = [verify_offer(t)["createdAt"] for t in s.missing_from(b"", ["coffee"], ["offer"], max_chars=10 ** 7, limit=300)]
        assert len(dates) == 220 and dates == sorted(dates, reverse=True)                  # if it all fits: the newest first
    finally:
        clock.set_clock(clock.Clock())


def test_an_old_price_does_not_come_back_when_the_newer_offer_has_run_out():
    clock.set_clock(clock.VirtualClock())
    try:
        (week,), _ = offers("shop", "coffee", 1, price=30.0, ttl=24 * 7), later(HOUR)
        (sale,) = offers("shop", "coffee", 1, price=45.0, ttl=24)
        a, b, c = ObjectStore(), ObjectStore(), ObjectStore()
        a.add(week), a.add(sale), b.add(sale), c.add(week)
        later(25 * HOUR)
        for s in (a, b, c):
            s.gc()
        for s in (a, b):
            for t in c.missing_from(s.holdings(None, ["offer"]), None, ["offer"]):
                s.add(t)
        again = ObjectStore()
        for t in (week, sale):                    # read back from the file after a restart
            again.add(t)
        assert not a.offers and not b.offers and not again.offers
    finally:
        clock.set_clock(clock.Clock())


def test_a_topic_knows_how_many_it_holds():
    """Offers of sellers one deals with stay past the limit and are not counted. Replaced later, they were taken off the count again."""
    clock.set_clock(clock.VirtualClock())
    try:
        s = ObjectStore()
        known = {KeyPair.from_seed(f"known{i}").did for i in range(20)}
        s.known = known.__contains__

        def strangers(n, start):
            for i in range(start, start + n):
                later(1)
                s.add(offers(f"stranger{i % 400}", "coffee", 1, sku=f"s{i}-")[0])
        strangers(260, 0)
        for r in range(12):
            for i in range(20):
                later(1)
                s.add(offers(f"known{i}", "coffee", 1, price=10.0 - r / 100)[0])
            strangers(300 if r == 5 else 30, 1000 * (r + 1))
            held = s._topics["coffee"]
            free = s._uncounted[("coffee", "offer")]
            assert s._held[("coffee", "offer")] == len(held) - len(free) <= PER_TOPIC["offer"] and free <= set(held)
            assert sum(o.author in known for o in held.values()) == 20
    finally:
        clock.set_clock(clock.Clock())


# ------------------------------------------------------------------ whose address is this


def test_an_own_address_in_other_clothes_is_an_own_address():
    assert ours("127.0.0.1") and ours("::ffff:127.0.0.1") and ours("::ffff:7f00:1")
    for a in ("93.184.216.34", "::ffff:8.8.8.8", "2606:2800:21f:cb07:6820:80da:af6b:8b2c", "64:ff9b::808:808", "2002:808:808::1"):
        assert not ours(a)


def test_a_host_that_may_bind_to_anything_still_calls_others():
    """Behind keepalived or haproxy, programs can bind to addresses that are not theirs. Every address was "ours" there."""
    code = """
import fcntl, socket, struct
from agora.a2a.egress import ours
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
fcntl.ioctl(s, 0x8914, struct.pack("16sh14s", b"lo", 0x49, b""))                                    # lo is up
fcntl.ioctl(s, 0x8916, struct.pack("16sH2s4s8s", b"lo:1", 2, b"", socket.inet_aton("198.18.0.5"), b""))   # and has another address
open("/proc/sys/net/ipv4/ip_nonlocal_bind", "w").write("1")
s.bind(("93.184.216.34", 0))                                                                        # indeed: to anything
print([ours(a) for a in ("198.18.0.5", "::ffff:198.18.0.5", "93.184.216.34", "198.18.0.9")])
"""
    cmd = ["unshare", "-rn", sys.executable, "-c", code]
    try:
        got = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        pytest.skip("no unshare here")
    if got.returncode != 0 or "[" not in got.stdout:
        pytest.skip("no network namespace of our own here: " + got.stderr.strip()[-200:])
    assert got.stdout.strip().splitlines()[-1] == "[True, True, False, False]"


def test_a_checkout_names_accounts():
    from test_protocol import KeyPair as K  # noqa: PLC0415, N811

    from agora.protocol.schema import make_checkout  # noqa: PLC0415
    shop, buyer, escrow = K.from_seed("s"), K.from_seed("b"), K.from_seed("e")
    _, offer = make_offer(shop, producer_url="http://127.0.0.1:1/a2a", kind=PHYSICAL, title="t", description="d", category="c", price=5.0, inventory=1,
                          ship_regions=["SG"], sku="1")
    kw = dict(buyer=buyer.did, offer=offer, quantity=1, unit_price=5.0, region="SG", round_idx=0)
    verify_checkout(make_checkout(shop, escrow=escrow.did, referral_chain=[buyer.did], pay_to=buyer.did, **kw))
    for bad in (dict(escrow="e", referral_chain=[]), dict(escrow=escrow.did, referral_chain=["x"]), dict(escrow=escrow.did, referral_chain=[], pay_to="x")):
        with pytest.raises(ProtocolError):
            verify_checkout(make_checkout(shop, **bad, **kw))


def test_the_button_goes_by_the_price_on_the_page():
    """What had been free when it came had a "buy" button once it cost something, and the button did nothing: it went by the old price."""
    async def scenario(w):
        shop, paper, alice = shop_of(w), paper_of(w), human(w)
        alice.profile.likes["news"] = 0.8
        await w.up()
        await alice.ingest([await shop.publish(thing("n1", 20.0)), await paper.publish(text("l", 0.0))])
        await alice.step()
        later(60)
        await alice.ingest([await shop.publish(thing("n1", 24.0)), await paper.publish(text("l", 2.0))])
        mug, letter = (next(x for x in inbox(alice) if x["title"] == t) for t in ("mug", "letter"))
        assert mug["price"] == 24.0 and (letter["price"], letter["content"]) == (0.0, "text")      # what came free stays free
        out = await page_of(alice).react({"offerId": mug["offerId"], "what": "buy"})               # no limit named: what the page says
        assert out["purchases"][0]["status"] == "delivered" and out["purchases"][0]["amount"] <= 24.0
    run(scenario)


# ------------------------------------------------------------------ what the third verification found in the fixes of the second


@pytest.mark.parametrize("how", ["answer lost", "killed before it is sent", "killed after it was sent", "disk full"])
def test_a_payment_that_goes_back_cannot_fund_its_order_any_more(how):
    """The escrow sent unclaimed money back and did not get to write that down. The payer came back, showed its receipt for an order
    that was still open, and had goods for money that was no longer there: another buyer's."""
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"], funds=300.0), human(w, "bob")
        await w.up()
        await bob.buy(cand(await shop.produce("coffee")), reservation=40)             # delivered, he has not looked yet
        (bobs,) = bob.open_orders
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        later(1.1 * DAY)
        w.escrow.reclaim_after_s = 10 * DAY
        note, send, log = w.escrow.note, w.escrow.client.send_message, []

        class Killed(BaseException):
            pass

        def writes(op, data):
            if op == "receipt" and (how == "disk full" or how == "killed after it was sent" and "back" in data):
                raise OSError(28, "No space left on device") if how == "disk full" else Killed()
            log.append(json.loads(json.dumps({"op": op, "t": clock.now(), **data}, default=st._jsonable)))

        async def sends(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] == "agora.transfer":
                if how == "killed before it is sent":
                    raise Killed()
                await send(url, msg, *a, **kw)
                if how == "answer lost":
                    raise ConnectionError("no answer")
            return await send(url, msg, *a, **kw)
        before = json.loads(json.dumps(st.snapshot_escrow(w.escrow), default=st._jsonable))
        w.escrow.note, w.escrow.client.send_message = writes, sends
        try:
            await w.escrow.upkeep()
        except Killed:
            again = type(w.escrow)("escrow", port=w.escrow.port, fee_bps=100, bank=w.escrow.bank, carriers={w.carrier.did}, http=w.net.client())
            st.restore_escrow(again, before)
            st.catch_up(again, log)
            again.peers.update(w.escrow.peers)
            again.reclaim_after_s = 10 * DAY
            w.net.register(again.base_url, again.app)
            w.escrow = again
        else:
            w.escrow.note, w.escrow.client.send_message = note, send
        later(300)
        await alice.follow_up_orders()                                               # she is back
        for _ in range(3):
            later(HOUR)
            await w.escrow.upkeep()
            await alice.follow_up_orders()
            await shop.follow_up_orders()
        assert alice.open_orders == {}
        bought = w.escrow.books.get(shop.did, {"sales": 0})["sales"]                 # her order went through, or her money is back: not both
        assert (bought, w.bank.balances[alice.principal_did]) in ((0, 300.0), (1, w.bank.balances[bob.principal_did]))
        ((_, d),) = await bob.judge(bobs, True)
        assert d["status"] == "completed"                                            # and his money is there
        assert w.bank.balances[w.escrow.did] == pytest.approx(w.escrow.metrics.counters["fees"]) and not w.escrow._returning
    run(scenario)
