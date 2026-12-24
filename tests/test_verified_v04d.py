"""What the third independent verification of v0.4 found (docs/reports/v0.4-verification-3.md), one test for each thing.

It went after the second round's repairs: money that nobody has claimed, parcels on their way back, what a seller remembers
of a price that was too much, and what a buyer remembers of a shelf that was empty."""

import asyncio
import json
from types import SimpleNamespace

import httpx
import pytest
from test_hardening import cand, shop_of
from test_open_network import human
from test_prosumer import peer, run
from test_verified_v04 import held_up
from test_verified_v04c import DAY, HOUR, days, later, page_of, tell, text, thing

from agora import clock
from agora.agents.base import Peer
from agora.agents.infra import BankAgent, EscrowAgent
from agora.node import store as st
from agora.node.audit import audit
from agora.node.config import ConfigError, parse_config
from agora.node.page import buyers_view
from agora.node.runtime import Node, Services
from agora.protocol.mandates import payment_mandate
from agora.protocol.records import sign_instruction
from agora.protocol.schema import INFORMATION, PHYSICAL, verify_offer
from agora.skills import market


def money(w, *people):
    return tuple(round(w.bank.balances[getattr(p, "principal_did", p.did)], 2) for p in people)


# ------------------------------------------------------------------ money that nobody claims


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
        await days(w, 2 / 3)
        later(11 * HOUR)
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


def test_a_bank_that_was_restarted_still_finds_what_came_in(tmp_path):
    """Its snapshot had the payments in the order of the payers' names. A statement goes back from the newest until one is too old,
    and so it ended at the first old one: what an agent had left behind when it went off stayed there for good."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        others = [w.person(f"p{i}", ["coffee"], funds=300.0) for i in range(8)]
        await w.up()
        for p in others:
            assert (await p.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        await days(w, 5)
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        alice.renew_mandates(alice.principal.key)
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "unsettled"
        for path in (tmp_path / "ours", tmp_path / "older"):        # (a snapshot of the version before, sorted by name, as well)
            snap = st.snapshot_bank(w.bank)
            if path.name == "older":
                snap = json.loads(json.dumps(snap, sort_keys=True, default=st._jsonable))
            st.write_json(path, snap)
            again = BankAgent("bank", port=w.bank.port, http=w.net.client())
            st.restore_bank(again, st.read_json(path))
            assert [d["at"] for d in again.done.values()] == [d["at"] for d in w.bank.done.values()]
        w.net.register(again.base_url, again.app)
        w.bank = again
        await days(w, 2)
        assert money(w, alice) == (300.0,) and w.escrow.metrics.counters["unclaimed_returned"] == 1
    run(scenario)


@pytest.mark.parametrize("knocks", [True, False])
def test_an_escrow_that_was_away_for_a_month_looks_at_what_came_in_meanwhile(knocks):
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=90 * DAY)
        await w.escrow.upkeep()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40, need=need)
        app = w.net._apps.pop(f"127.0.0.1:{w.escrow.port}")
        for _ in range(31):
            later(DAY)
            await alice.follow_up_orders()
        w.net._apps[f"127.0.0.1:{w.escrow.port}"] = app
        assert money(w, alice)[0] < 300.0
        if knocks:                                                          # she is there when it comes back, and has the receipt
            alice.renew_mandates(alice.principal.key)
            await w.escrow.upkeep()
            later(600)
        else:
            await days(w, 1)
        await alice.follow_up_orders()
        assert money(w, alice) == (300.0,) and alice.open_orders == {} and need.status == "open"
    run(scenario)


def test_a_payment_that_was_in_somebodys_hand_is_looked_at_again():
    """The reader of the statement passed over a receipt that was being shown at that moment, and turned the page. What was being done
    with it failed, and nobody ever looked at it again."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = alice.open_orders
        await days(w, 2 / 3)
        later(12 * HOUR)
        w.escrow._drop(eid)                                                 # (pushed out by a crowd of unpaid contracts)
        real, now = w.escrow.client.send_message, {}

        async def wire(url, msg, *a, **kw):
            what = msg["parts"][0]["data"].get("type")
            if what == "agora.statement" and "shows" not in now:
                now["on its way"] = asyncio.Event()
                now["shows"] = asyncio.create_task(alice.follow_up_orders())
                await now["on its way"].wait()
            elif what == "agora.transfer" and not now.get("failed"):
                now["failed"] = True
                now["on its way"].set()
                await asyncio.sleep(0.05)
                raise httpx.ReadTimeout("no answer")
            return await real(url, msg, *a, **kw)
        w.escrow.client.send_message = wire
        await w.escrow.upkeep()
        await now["shows"]
        assert now["failed"]
        await days(w, 1)                                                    # and her computer goes off
        assert money(w, alice) == (300.0,) and w.bank.balances[w.escrow.did] == 0.0
    run(scenario)


def test_two_escrows_do_not_send_the_same_money_to_and_fro():
    async def scenario(w):
        second = EscrowAgent("second", port=next(w.port), fee_bps=100, bank=peer(w.bank), carriers={w.carrier.did}, **w.kw)
        w.agents.append(second)
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        shop.payout = second.did                                            # an account that is nobody's to be paid on
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        before = len(w.bank.done)
        await days(w, 10, second)
        assert len(w.bank.done) == before + 1                               # back once, and there it stays
        assert w.escrow.metrics.counters["for_the_operator"] == 1
    run(scenario)


@pytest.mark.parametrize("reference", ["x" * 201, "x" * 420_000, ["x"], "", None, 5])
def test_nobody_can_spoil_a_statement_with_what_a_payment_is_called(reference):
    """Thirty-two payments of a cent, each with 420 kB for a reference, and the statement they were on was more than a node takes as
    an answer. From then on the escrow could not read it, and nobody's unclaimed money went back."""
    async def scenario(w):
        shop, alice, mallory = shop_of(w), w.person("alice", ["coffee"], funds=300.0), w.person("mallory", funds=1.0)
        await w.up()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        later(60)

        async def pays(ref, payee):
            pm = payment_mandate(mallory.key, transaction_id=ref, payee=payee, amount=0.01, currency="USD", holder=mallory.principal_did)
            return mallory.status_data(await mallory.send(w.bank.rpc_url, {
                "type": "agora.pay", "openPaymentMandate": mallory.open_payment, "paymentMandate": pm, "reference": ref}))
        assert (await pays(reference, w.escrow.did))["type"] == "agora.error"
        assert (await pays("r", "somebody"))["type"] == "agora.error"                   # nor to what is no account
        assert (await pays("x" * 200, w.escrow.did))["type"] == "agora.payment.receipt"
        assert money(w, mallory) == (0.99,)
        # and one receipt that cannot be read does not keep the others from being read
        w.bank.done = {"odd": {"payee": w.escrow.did, "at": clock.now(), "receipt": "no.such.thing"}, **w.bank.done}
        await days(w, 4 / 3)
        assert money(w, alice, mallory) == (300.0, 1.0) and w.escrow.metrics.counters["receipts_unreadable"] >= 1
    run(scenario)


@pytest.mark.parametrize("reads", [True, False])
def test_a_used_receipt_is_used_for_good(reads):
    """What was used is forgotten after a month: by then a receipt is too old. What the statement has not been read as far as is not
    too old to be sent back, so there nothing is forgotten (found when reading this over, in no version that anybody had)."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        receipt = next(m["receipt"] for m in w.bank.done.values() if m["payee"] == w.escrow.did)
        had = money(w, alice, shop)
        if not reads:
            del w.bank.handlers["agora.statement"]                          # a bank that does not know what that is
        w.escrow._receipts.update({f"x{i}": clock.now() for i in range(1000)})
        await days(w, 40)
        assert (len(w.escrow._receipts) < 1000) == reads
        d = alice.status_data(await alice.send(w.escrow.rpc_url, {"type": "agora.escrow.fund", "escrowId": "x", "receipt": receipt}))
        assert d["type"] == "agora.error" and ("too old" if reads else "already used") in d["error"] and money(w, alice, shop) == had
    run(scenario)


# ------------------------------------------------------------------ what is on its way back


def test_send_it_back_said_while_the_seller_claims_is_heard():
    """The escrow asked the carrier before it paid. Meanwhile the buyer said that it was sending the goods back, was told that the
    seller would have to wait for that, and the seller was paid."""
    async def scenario(w):
        back = {"arrived": False}
        w.carrier.confirm_return = lambda co: back["arrived"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        later(72 * HOUR + 1)
        c, track, said = w.escrow.contracts[eid], w.carrier.handlers["agora.track"], []

        async def slow(ctx, data, handle):
            if not said:
                said.append(await tell(mei, w.escrow, "agora.escrow.dispute", escrowId=eid))
            return await track(ctx, data, handle)
        w.carrier.handlers["agora.track"] = slow
        await shop.follow_up_orders()
        assert said[0]["type"] == "agora.dispute.noted" and c["status"] == "funded" and shop.unsettled
        later(DAY)
        back["arrived"] = True
        order = sign_instruction(mei.key, {"type": "agora.return-order", "checkout": c["checkout"]})
        await mei.send(w.carrier.rpc_url, {"type": "agora.return", "order": order})
        await w.carrier.upkeep()
        assert c["status"] == "refunded" and money(w, mei) == (300.0,)
    run(scenario)


@pytest.mark.parametrize("arrives", [True, False])
def test_the_carrier_says_that_a_parcel_is_on_its_way_back(arrives):
    """Her node went off after it had told the carrier and before it told the escrow. The carrier was asked, knew that the parcel was
    on its way, and did not say so."""
    async def scenario(w):
        back = {"arrived": False}
        w.carrier.confirm_return = lambda co: back["arrived"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        later(3 * HOUR)
        held_up(mei, w.escrow.rpc_url, "agora.escrow.dispute")
        await mei.judge(eid, False)
        c = w.escrow.contracts[eid]
        assert c.get("disputed_at") is None
        for _ in range(12):
            later(6 * HOUR)
            await w.carrier.upkeep()
            await w.escrow.upkeep()
        await shop.follow_up_orders()
        assert c["status"] == "funded" and c["disputed_at"] == c["delivered_at"] + 3 * HOUR        # since then, not since the claim
        later(DAY)
        back["arrived"] = arrives
        await w.carrier.upkeep()
        if not arrives:                                                     # it never gets there: the seller does not wait for ever
            later(7 * DAY)
            await shop.follow_up_orders()
        assert c["status"] == ("refunded" if arrives else "released")
        assert money(w, mei)[0] == 300.0 if arrives else money(w, shop)[0] > 0
    run(scenario)


def test_an_error_does_not_mean_that_it_did_not_come_back():
    """The parcel was in the carrier's house, and the carrier had no room on its disk to sign for it. It said "error"; the escrow took
    that for "no", and paid the seller."""
    async def scenario(w):
        back = {"arrived": False}
        w.carrier.confirm_return = lambda co: back["arrived"]
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        later(3 * HOUR)
        await mei.judge(eid, False)
        later(2 * DAY)
        back["arrived"] = True
        note = w.carrier.note

        def full(op, data):
            raise OSError(28, "No space left on device")
        w.carrier.note = full
        for _ in range(6):
            later(DAY)
            await mei.follow_up_orders()
            await shop.follow_up_orders()
        assert w.escrow.contracts[eid]["status"] == "funded"                            # it can wait for an answer
        w.carrier.note = note
        await w.carrier.upkeep()
        assert w.escrow.contracts[eid]["status"] == "refunded" and money(w, mei) == (300.0,)
    run(scenario)


# ------------------------------------------------------------------ too much for them, sold out


def quiet(w, *, cost=15.0, base=30.0, like=0.35):
    """A shop, and somebody who finds nothing by herself."""
    shop = w.seller("roaster", {"coffee": {"kind": PHYSICAL, "unit_cost": cost, "base_price": base}}, None)
    alice = w.person("alice", ["coffee"], funds=300.0, browse=False)
    alice.profile.likes["coffee"], alice.profile.info_price_max = like, 5.0
    return shop, alice


async def offered(shop, alice, item):
    tok = await shop.publish(item)
    await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
    await alice.step()
    return verify_offer(shop.offer_of_sku[item.sku][0])


def test_a_course_that_was_too_dear_does_not_shut_the_coffee_out():
    async def scenario(w):
        shop, alice = quiet(w)
        await w.up()
        await alice.share_card()
        await w.gossip()
        course = await offered(shop, alice, text("course", 7.0, "how to brew", title="brewing course", category="coffee"))
        beans = verify_offer(await shop.publish(thing("beans", 25.0)))
        assert shop.too_much_for(alice.did, course) and not shop.too_much_for(alice.did, beans)
        assert {k[1:]: v[0] for k, v in shop.too_dear.items()} == {(INFORMATION, "coffee"): 7.0}
    run(scenario)


def test_too_dear_is_for_as_long_as_it_is():
    async def scenario(w):
        shop, alice = quiet(w, cost=40.0, base=45.0)
        await w.up()
        await alice.share_card()
        await w.gossip()
        beans = await offered(shop, alice, thing("rare", 45.0, title="rare beans"))
        assert shop.too_much_for(alice.did, beans)
        later(HOUR)
        alice.profile.price_max["coffee"] = 80.0                            # she thinks again, and says so on her card
        await alice.share_card()
        await w.gossip()
        assert not shop.too_much_for(alice.did, beans)
        alice.profile.price_max["coffee"] = 40.0
        later(HOUR)
        await alice.share_card()
        await w.gossip()
        assert shop.too_much_for(alice.did, beans)
        later(7 * DAY)                                                      # and after a week it is worth a question, card or no card
        assert not shop.too_much_for(alice.did, beans)
        shop.too_dear[alice.did, PHYSICAL, "coffee"] = (20.0, clock.now() - 8 * DAY)       # what she said last month is no part of what she says now
        await alice.share_card()
        await w.gossip()
        await offered(shop, alice, thing("very rare", 48.0, title="very rare beans"))
        assert list(shop.too_dear.values()) == [(48.0, clock.now())]
        again = type(shop)("roaster", port=shop.port, http=w.net.client(), brain=shop.brain)
        st.restore_seller(again, json.loads(json.dumps(st.snapshot_seller(shop), default=st._jsonable)))
        assert again.too_dear == shop.too_dear != {}
    run(scenario)


def test_what_was_too_dear_is_the_price_that_was_shown():
    async def scenario(w):
        shop, alice = quiet(w)
        await w.up()
        await alice.share_card()
        await w.gossip()
        push = alice._push

        async def slow(url, data):                                          # it is marked down before her answer gets there
            if data["type"] == "agora.proposal.response":
                later(60)
                await shop.publish(thing("beans", 39.0))
            return await push(url, data)
        alice._push = slow
        beans = await offered(shop, alice, thing("beans", 45.0))
        assert beans["price"]["amount"] == 39.0 and [v[0] for v in shop.too_dear.values()] == [45.0]
        assert not shop.too_much_for(alice.did, beans)
    run(scenario)


def test_far_too_dear_counts_as_well():
    """A little over the limit was free six times. Far over the limit was turned away at the door, free for ever."""
    async def scenario(w):
        junk, alice = quiet(w, cost=1.0, base=51.0)
        await w.up()
        await alice.share_card()
        await w.gossip()
        for i in range(12):
            await offered(junk, alice, thing(f"j{i}", 51.0, title=f"junk {i}"))
        assert alice.memory.producers[junk.did]["proposed"] == 6
        for i in range(12, 30):
            await offered(junk, alice, thing(f"j{i}", 51.0, title=f"junk {i}"))
        assert junk.did in alice.blocked
    run(scenario)


def test_sold_out_until_its_seller_says_that_it_is_not():
    """At noon the last one was gone; at one a parcel had come back. Asked, the shop said that it had beans, and the agent left them
    aside until the next day."""
    async def scenario(w):
        shop, alice = quiet(w)
        await w.up()
        await alice.ingest([await shop.publish(thing("beans", 30.0, title="beans", inventory=1))])
        shop.listings["beans"].inventory = 0
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=12 * HOUR)
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["rejected"]
        later(HOUR)
        assert (await alice.step())["purchases"] == [] and need.status == "open"       # it has not come back yet
        shop.listings["beans"].inventory = 1
        assert [c.offer["title"] for c in await market.query_producers(alice, need)] == ["beans"]
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["completed"] and need.status == "satisfied"
    run(scenario)


def test_once_a_day_is_once_a_day_after_a_restart_too():
    async def scenario(w):
        shop, alice = quiet(w)
        await w.up()
        await alice.share_card()
        await w.gossip()
        for i in range(4):                                                  # marked down every hour, and restarted every hour
            await shop.publish(thing("beans", round(30.0 * 0.97 ** i, 2), title="beans"))
            shop.brain.news_only = False
            await shop.step()
            again = type(shop)("roaster", port=shop.port, **w._sell(shop.capabilities), **w.kw)
            st.restore_seller(again, json.loads(json.dumps(st.snapshot_seller(shop), default=st._jsonable)))
            again.store, again.metrics = shop.store, shop.metrics
            again.peers.update(shop.peers)
            w.net.register(again.base_url, again.app)
            shop = again
            later(HOUR)
        assert shop.metrics.counters["proposals"] == 1
    run(scenario)


# ------------------------------------------------------------------ silence, and things that nobody comes back to


def test_an_escrow_that_was_off_hears_people_out_first():
    """It was off for two days. Alice's agent had knocked every hour; the first thing the escrow did when it was back was to send her
    money away."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        app = w.net._apps.pop(f"127.0.0.1:{w.escrow.port}")
        for _ in range(48):
            later(HOUR)
            await alice.follow_up_orders()
        w.net._apps[f"127.0.0.1:{w.escrow.port}"] = app
        await w.escrow.upkeep()
        later(600)                                                          # (she asks once in ten minutes by now)
        await w.escrow.upkeep()
        await alice.follow_up_orders()
        assert alice.open_orders == {} and w.escrow.books[shop.did]["sales"] == 1
    run(scenario)


def test_nobody_is_paid_for_a_silence_that_nobody_could_break():
    """The same for the other waiting times: a buyer who wants to send something back while the escrow is off, and a seller who
    wants to say that it has delivered."""
    async def scenario(w):
        shop, mei = shop_of(w), human(w, "mei")
        w.carrier.confirm_return = lambda co: False
        await w.up()
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        c = w.escrow.contracts[eid]
        later(4 * DAY)                                                      # the escrow is off all that time ...
        await w.escrow.upkeep()
        await shop.follow_up_orders()                                       # ... and the seller is the first to come
        assert c["status"] == "funded"
        await mei.judge(eid, False)
        assert c["disputed_at"] is not None
        await days(w, 7)
        await shop.follow_up_orders()                                       # it never came back: then it is the seller's
        assert c["status"] == "released"
        await mei.follow_up_orders()
        # an escrow that is there for a moment every day only: it is over two weeks later all the same
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        for day in range(1, 18):
            later(DAY)
            await w.escrow.upkeep()
            await shop.follow_up_orders()
            assert (w.escrow.contracts[eid]["status"] == "released") == (day == 17), day      # three days, and fourteen
    run(scenario)


def test_how_long_it_was_there_is_in_the_snapshot():
    async def scenario(w):
        await w.up()
        await days(w, 3)

        def again(escrow):
            new = EscrowAgent("escrow", port=escrow.port, fee_bps=100, bank=escrow.bank, carriers=escrow.carriers, http=w.net.client())
            st.restore_escrow(new, json.loads(json.dumps(st.snapshot_escrow(escrow), default=st._jsonable)))
            return new
        paid = clock.now()
        later(HOUR)
        one = again(w.escrow)
        one.notice_absence()                                                # restarted within the hour: never away
        assert len(one._there) == 1 and one._silent_until(paid, DAY) == paid + DAY
        later(13 * HOUR)
        two = again(one)
        two.notice_absence()
        assert len(two._there) == 2 and two._silent_until(paid, DAY) == paid + 25 * HOUR      # it was there for one hour: eleven more
        later(12 * HOUR)
        three = again(two)
        st.catch_up(three, [{"op": "receipt", "id": "x", "t": clock.now() - HOUR, "n": 1}])     # its log says that it was there till an hour ago
        three.notice_absence()
        assert len(three._there) == 2 and three._silent_until(paid, DAY) == paid + DAY
        # books that the version before last wrote: what came in before the update is not sent back by itself
        old = st.snapshot_escrow(three)
        del old["read_until"], old["there"]
        four = again(three)
        st.restore_escrow(four, old)
        assert four._read_until == clock.now()
    run(scenario)


@pytest.mark.parametrize("delivered", [True, False])
def test_an_order_that_nobody_comes_back_to_is_closed_after_a_month(delivered):
    async def scenario(w):
        shop, mei = shop_of(w), human(w, "mei")
        await w.up()
        if not delivered:                                                   # she pays, and her computer is stolen before it has told the shop
            async def nothing(*a, **kw):
                return None
            mei._tell_funded = nothing
        await mei.buy(cand(await shop.produce("coffee")), reservation=40)
        (eid,) = mei.open_orders
        c = w.escrow.contracts[eid]
        assert c["status"] == "funded" and (c["delivered_at"] is not None) == delivered
        await days(w, 30)
        assert c["status"] == "funded"
        await days(w, 5)
        assert c["status"] == ("released" if delivered else "cancelled") and w.escrow.metrics.counters["orders_forgotten"] == 1
        assert money(w, mei)[0] == 300.0 if not delivered else money(w, shop)[0] > 0
    run(scenario)


def test_one_parcel_that_cannot_be_looked_up_does_not_keep_the_others_waiting():
    async def scenario(w):
        shop, mei, sam = shop_of(w), human(w, "mei"), human(w, "sam")
        await w.up()
        w.carrier.confirm_return = lambda co: False
        for p in (sam, mei):
            await p.buy(cand(await shop.produce("coffee")), reservation=40)
            await p.judge(next(iter(p.open_orders)), False)

        def scans(co):
            if co["buyer"] == sam.did:
                raise ConnectionError("no answer from the scan system for this one")
            return True
        w.carrier.confirm_return = scans
        await w.carrier.upkeep()
        assert money(w, mei) == (300.0,) and money(w, sam)[0] < 300.0 and w.carrier.metrics.counters["parcels_not_looked_up"] == 1
    run(scenario)


# ------------------------------------------------------------------ one bad piece


def test_one_bad_piece_does_not_shut_out_the_batch_for_ever():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False)
        alice.principal.quality, alice.profile.min_trust = {shop.did: 0.0}, 0.0
        await w.up()
        offer = verify_offer(await shop.publish(thing("grinder", 30.0, title="coffee grinder", cost=10.0)))
        assert (await alice.buy(cand(shop.offer_of_sku["grinder"][0]), reservation=40))["status"] == "refunded"

        def shut(a=alice):
            return a.done_with({**offer, "offerId": "what it is called at another price"})
        assert shut()
        later(3 * DAY)
        assert not shut()
        alice.memory.went_back(offer)                                       # the next one was no better
        later(11 * DAY)
        assert shut()
        again = type(alice)("again", **w._buy(alice.principal, type(alice.profile)(region="SG")), **w._base())
        st.restore_buyer(again, json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)))
        assert shut(again)
        later(DAY)
        assert not shut() and not shut(again)
    run(scenario)


def test_what_hung_and_came_is_not_shut_out_after_a_crash():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        log = []
        alice.note = lambda op, data: log.append(json.loads(json.dumps({"n": len(log) + 1, "op": op, "t": clock.now(), **data}, default=st._jsonable)))
        need = alice.profile.add_need(text="beans", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=30 * DAY)
        tok = await shop.produce("coffee")
        await alice.ingest([tok])
        held_up(shop, w.carrier.rpc_url, "agora.ship")                      # the carrier does not answer the shop

        def shut(a):
            return a.done_with({**verify_offer(tok), "offerId": "what it is called at another price"})
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["undelivered"] and shut(alice)
        snap, mark = json.loads(json.dumps(st.snapshot_buyer(alice), default=st._jsonable)), len(log)
        later(HOUR)
        assert [p["status"] for p in (await alice.step())["purchases"]] == ["completed"] and need.status == "satisfied" and not shut(alice)
        again = type(alice)("alice", **w._buy(alice.principal, type(alice.profile)(region="SG")), port=alice.port, **w.kw)
        st.restore_buyer(again, snap)
        assert shut(again)
        st.catch_up(again, log[mark:])
        assert not shut(again)
    run(scenario)


def test_the_audit_knows_how_long_money_has_been_waiting_in_a_quiet_market(tmp_path):
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        held_up(alice, w.escrow.rpc_url, "agora.escrow.fund")
        await alice.buy(cand(await shop.produce("coffee")), reservation=40)      # the last thing that anybody pays for a fortnight

        def books():
            for name, agent, snap in (("bank", w.bank, st.snapshot_bank), ("escrow", w.escrow, st.snapshot_escrow)):
                (tmp_path / name).mkdir(exist_ok=True)
                st.write_json(tmp_path / name / st.STATE, {name: snap(agent)})
                st.write_json(tmp_path / name / st.LOCAL, {"did": agent.did})
                (tmp_path / name / st.AHEAD).touch()
            return audit(tmp_path / "bank", [tmp_path / "escrow"])
        assert books()["problems"] == [] and "0.0 days ago" in books()["waiting"][0]
        later(14 * DAY)
        w.escrow.notice_absence()                                           # (it is there, and for some reason does not do its work)
        assert "14.0 days ago" in books()["problems"][0]
    run(scenario)


# ------------------------------------------------------------------ found on the page itself


def test_nobody_asks_in_vain_for_more_than_the_agent_may_order():
    """Three pieces of tea were asked for on the page. The mandate allows for two at a time, so every shop turned the order away, and
    the page said "looked 21 times" and nothing else."""
    async def scenario(w):
        shop, alice = w.seller("teahouse", {"tea": {"kind": PHYSICAL, "unit_cost": 8.0, "base_price": 17.0}}, None), human(w, "alice")
        await w.up()
        await alice.ingest([await shop.publish(thing("t", 17.0, title="Tieguanyin oolong", category="tea", cost=8.0))])
        page, ask = page_of(alice), {"text": "tieguanyin oolong", "kind": "physical", "category": "tea", "max_price": 22.0}
        with pytest.raises(ConfigError, match="at most 2 of one thing"):
            await page.need({**ask, "quantity": 3})
        with pytest.raises(ConfigError, match="at most 1 of one thing"):
            await page.need({**ask, "kind": "information", "quantity": 2})
        assert buyers_view(alice, SimpleNamespace(library=lambda n: []))["mandates"]["maxQuantity"] == 2 and alice.profile.needs == []
        await page.need({**ask, "quantity": 2})
        assert [(p["status"], p["quantity"]) for p in (await alice.step())["purchases"]] == [("delivered", 2)]
    run(scenario)


def test_a_node_that_is_to_get_more_than_it_may_order_says_so_when_it_starts(tmp_path):
    def node(**buy):
        need = {"text": "beans", "kind": "physical", "category": "coffee", "max_price": 30.0, "quantity": 5}
        cfg = parse_config({"agent": {"name": "mei", "role": "consumer", "port": 34571, "state_dir": "mei"},
                            "services": {"bank": "http://127.0.0.1:1", "escrows": ["http://127.0.0.1:2"], "logistics": "http://127.0.0.1:3"},
                            "buy": {"region": "SG", "need": [need], **buy}}, base_dir=tmp_path)
        n = Node(cfg)
        ident = st.load_or_create_identity(tmp_path / "mei", with_principal=True)
        other = Peer("did:key:zother", "http://127.0.0.1:1", "http://127.0.0.1:1/a2a", ["bank"], "x")
        n.open(ident, Services(bank=other, escrows=[other], logistics=other))
        return n.agent.profile.needs
    with pytest.raises(ConfigError, match="at most 2 of one thing"):
        node()
    assert [x.quantity for x in node(max_quantity=5)] == [5]
