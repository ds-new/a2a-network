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
from test_prosumer import RAW, run, supplier
from test_social import person
from test_verified_v04c import DAY, HOUR, days, later, paper_of, tell, text

from agora import clock
from agora.agents.base import reply
from agora.agents.infra import EscrowAgent
from agora.crypto import KeyPair, jws_decode_unverified
from agora.node import store as st
from agora.protocol.records import sign_instruction
from agora.protocol.schema import PHYSICAL, make_intent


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
        gate.set()
        await asyncio.gather(*pushes)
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


@pytest.mark.parametrize("seed", range(12))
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
