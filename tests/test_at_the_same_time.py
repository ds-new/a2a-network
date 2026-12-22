"""Several things happen to the same order at the same time.

A hundred real processes showed what one after the other had hidden: while the escrow makes its round, waiting for the bank
with one order, the parties to the next one go on. What the round found out before it began is not true any more when it gets
there."""

import asyncio
import random

import httpx
import pytest
from test_hardening import cand, pay_into_escrow, shop_of
from test_prosumer import run
from test_verified_v04c import DAY, HOUR, days, later, paper_of, tell, text

from agora.agents.base import reply
from agora.agents.infra import EscrowAgent
from agora.crypto import jws_decode_unverified
from agora.protocol.records import sign_instruction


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
