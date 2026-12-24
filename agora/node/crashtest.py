"""Kill any process of a small market at any moment, restart it, and see whether the books still balance.

    python -m agora.node.crashtest                 # every point of failure there is, about 5 minutes
    python -m agora.node.crashtest --agents maker  # only those of one agent
    python -m agora.node.crashtest --returns       # the same, and the first parcel the person gets goes back (16 hours)
    python -m agora.node.crashtest --away          # a payer goes off right after it has paid, and then something else fails
    python -m agora.node.crashtest --random 200    # 200 runs with two to five faults each, drawn at random
    python -m agora.node.crashtest --busy 200      # 200 runs in which all act at the same time, three out of four with faults

Six agents (bank, carrier, escrow, a wholesaler, a maker that buys its input, a person) trade for a few
days of virtual time over an in-memory transport, each with a real state directory. Every run has one
fault, and the faults are gone through one by one:

    before  the process dies when it is about to write entry number k of its log
    after   the process dies right after it wrote entry number k, before it did anything else
    reply   the process handled request number k, and its answer got lost on the way
    late    request number k did not get there in time: its sender hears nothing, asks again ten minutes later,
            and then the request arrives after all

The dead agent is down for a while (8 hours, or 40: longer than the escrow waits) and is then built again
from its directory, by the same code a node uses (``Node.open``). The agents take turns, except with ``--busy``:
there every message takes its own time, drawn at random, and everybody goes on meanwhile. At the end of every run the following must
hold. It is checked from the bank's ledger and the escrow's contracts, not from what the agents believe:

    * no money was made or lost, and the escrow is left with its fees and nothing else;
    * nobody paid twice for one need, and every need was met;
    * every order that was paid out was shipped once, and nothing was shipped that was not paid out;
    * units made = units on the shelf + units sold; input bought = input used + input in stock;
    * no order is left open anywhere.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import logging
import random
import shutil
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import httpx

from .. import clock
from ..agents.base import Peer
from ..crypto import KeyPair
from ..net import MemoryNetwork
from . import store as st
from .config import parse_config
from .runtime import Node, Services

NAMES = ("bank", "carrier", "escrow", "farm", "maker", "alice")
FUNDS = {"farm": 100.0, "maker": 1000.0, "alice": 400.0}
HOW = ("before", "after", "reply", "late")


class Killed(BaseException):
    """The process is gone. Not an Exception: nothing inside the agent gets to handle it."""


@dataclass(frozen=True)
class Fault:
    agent: str
    how: str
    at: int            # the at-th log entry (before, after) or request (reply, late), counted from 1
    down: int = 1      # for how many ticks the process stays away

    def __str__(self) -> str:
        return f"{self.agent}: {self.how} #{self.at}, down for {self.down}"


class Wire(MemoryNetwork):
    """The in-memory network, with processes that can be dead and answers that can get lost."""

    def __init__(self, market: "Market"):
        super().__init__()
        self.market = market

    async def handle_async_request(self, request):  # type: ignore[override]
        host = self.market.by_port.get(request.url.port)
        await self.market.a_moment()
        if host is None or host.dead:
            raise httpx.ConnectError("connection refused", request=request)
        body, life = request.method == "POST", host.starts
        if body and host.hit("late", host.handled + 1):
            host.handled += 1
            self.market.late.append((host, request))
            raise httpx.ReadTimeout("no answer in time", request=request)
        try:
            response = await super().handle_async_request(request)
            await response.aread()
        except Killed:
            raise httpx.ReadError("connection reset", request=request) from None
        if host.dead or host.starts != life:         # (dead, or dead and up again: whatever was to answer this is gone)
            raise httpx.ReadError("connection reset", request=request)
        if body:
            host.handled += 1
            if host.hit("reply", host.handled):
                raise httpx.ReadError("the answer got lost", request=request)
        await self.market.a_moment()
        return response

    async def deliver(self, host: "Host", request) -> None:
        """A request that was held up arrives. Nobody is waiting for the answer any more."""
        if host.dead:
            return
        with contextlib.suppress(Killed):
            await (await super().handle_async_request(request)).aread()


class Host:
    """One agent process: what is left when it dies is its directory."""

    def __init__(self, market: "Market", name: str, port: int):
        self.market, self.name, self.port = market, name, port
        self.url = f"http://127.0.0.1:{port}"
        self.dir = market.base / name
        self.identity = st.load_or_create_identity(self.dir, with_principal=name in FUNDS, seed=f"crash:{name}",
                                                   principal_seed=f"crash:{name}:p" if name in FUNDS else None)
        self.did = KeyPair.from_seed(self.identity["agent_seed"]).did
        self.principal = KeyPair.from_seed(self.identity["principal_seed"]).did if name in FUNDS else None
        self.node: Node | None = None
        self.dead = True
        self.back_at = 0
        self.writes = self.handled = self.starts = 0
        self.paid: list[int] = []        # which entries of its log say that the bank has paid for an order of its

    def peer(self, role: str) -> Peer:
        return Peer(self.did, self.url, f"{self.url}/a2a", [role], self.name)

    def hit(self, how: str, n: int) -> Fault | None:
        return next((f for f in self.market.faults if f.agent == self.name and f.how == how and f.at == n), None)

    async def boot(self) -> None:
        m = self.market
        if self.node is not None:   # what a dead process leaves open is closed by the system
            self.node.journal.close()
            self.node.ahead.close()
        self.node = Node(m.config(self.name), http=m.http)
        self.node.open(self.identity, m.services(self.name))
        write, send, life = self.node.agent.note, self.node.agent.client.send_message, self.starts + 1

        def alive() -> None:
            """What a process was in the middle of ends with it: it writes nothing more, and says nothing."""
            if self.dead or self.starts != life:
                raise Killed

        async def sends(*a, **kw):
            alive()
            answer = await send(*a, **kw)
            alive()
            return answer
        self.node.agent.client.send_message = sends

        def note(op: str, data: dict) -> None:
            alive()
            if op == "published":   # how many units a batch had when it was made
                m.batches.setdefault((self.name, data["listing"]["sku"]), data["listing"]["inventory"])
            self.writes += 1
            if op == "order" and data["set"].get("receipt"):
                self.paid.append(self.writes)
            if f := self.hit("before", self.writes):
                self.die(f)
            write(op, data)
            if f := self.hit("after", self.writes):
                self.die(f)
        self.node.agent.note = note
        if self.name == "carrier" and m.returns:
            self.node.agent.confirm_return = lambda co: m.sent_back is not None and m.round >= m.sent_back + m.way_back
        if self.name == "alice" and m.returns:
            self.node.agent.principal.inspect = m.look_at
            self.node.agent.profile.min_trust = 0.0      # one order that came to nothing and one that went back: there is no other maker
        m.wire.register(self.url, self.node.agent.app)
        self.dead = False
        self.starts += 1
        try:
            await self.node.join()
        except Killed:
            pass

    def die(self, f: Fault) -> None:
        self.dead = True
        self.back_at = self.market.round + f.down
        raise Killed


class Market:
    def __init__(self, base: Path, *faults: Fault, rounds: int = 0, hours: float = 8.0, returns: bool = False, way_back: int = 2,
                 busy: int | None = None):
        """``returns``: the person finds that the first thing that arrives is not what was promised, sends it back, and
        orders another one after three days: there is nobody else who has any. The parcel is on its way back for
        ``way_back`` rounds. ``busy``: nobody waits for the others to finish; how long everything takes is drawn with this
        number."""
        self.base, self.faults, self.hours, self.returns, self.way_back = base, faults, hours, returns, way_back
        self.haste = None if busy is None else random.Random(f"busy/{busy}")
        # every fault can cost the escrow's waiting times
        self.rounds = rounds or 16 + 8 * max(0, len(faults) - 1) + (18 + way_back if returns else 0)
        self.round = 0
        self.late: list[tuple[Host, httpx.Request]] = []
        self.bad: str | None = None      # the order that goes back
        self.sent_back: int | None = None      # and since when it is on its way
        self.batches: dict[tuple[str, str], int] = {}
        self.wire = Wire(self)
        self.http = self.wire.client()
        self.hosts = {n: Host(self, n, 31000 + i) for i, n in enumerate(NAMES)}
        self.by_port = {h.port: h for h in self.hosts.values()}

    def services(self, name: str) -> Services:
        h = self.hosts
        bank, carrier, escrow = h["bank"].peer("bank"), h["carrier"].peer("logistics"), h["escrow"].peer("escrow")
        return {"bank": Services(), "carrier": Services(escrows=[escrow]), "escrow": Services(bank=bank, logistics=carrier)}.get(
            name, Services(bank=bank, escrows=[escrow], logistics=carrier))

    def config(self, name: str):
        h = self.hosts
        role = {"bank": "bank", "carrier": "logistics", "escrow": "escrow", "farm": "producer", "maker": "prosumer",
                "alice": "consumer"}[name]
        d: dict = {"agent": {"name": name, "role": role, "port": h[name].port, "state_dir": name, "tick_seconds": 0,
                             "bootstrap": [h["bank"].url, h["escrow"].url, h["carrier"].url]}}
        svc = {"bank": h["bank"].url, "escrows": [h["escrow"].url], "logistics": h["carrier"].url}
        if name == "bank":
            d["bank"] = {"account": [{"did": h[n].principal, "balance": f} for n, f in FUNDS.items()]}
        elif name == "escrow":
            d["services"] = {"bank": svc["bank"], "logistics": svc["logistics"]}
        elif name == "farm":
            d["services"] = svc
            d["sell"] = {"referral_bps": 0, "regions": ["SG"],
                         "capability": [{"category": "raw:coffee", "kind": "physical", "unit_cost": 4.0, "base_price": 8.0,
                                         "min_quantity": 30, "trade": True},
                                        {"category": "coffee-news", "kind": "information", "unit_cost": 0.0,
                                         "base_price": 4.0, "paid_only": True}],
                         "product": [{"category": "raw:coffee", "title": "green beans lot", "inventory": 300},
                                     {"category": "coffee-news", "title": "coffee harvest report", "content": "yields are up",
                                      "teaser": "what the harvest brought"}]}
        elif name == "maker":
            d["services"] = svc
            d["sell"] = {"regions": ["SG"],
                         "capability": [{"category": "coffee", "kind": "physical", "unit_cost": 7.0, "base_price": 30.0,
                                         "inputs": {"raw:coffee": 1}, "input_price": {"raw:coffee": 8.0}}],
                         "product": [{"category": "coffee", "title": "espresso beans", "inventory": 10}]}
            d["buy"] = {"region": "SG", "budget": 5000.0, "max_item_price": 20.0, "max_order_amount": 800.0,
                        "use_evidence": False}
            d["input"] = [{"category": "raw:coffee", "lot": 40, "reorder_point": 10, "opening_stock": 5}]
        elif name == "alice":
            d["services"] = svc
            d["buy"] = {"region": "SG", "likes": {"coffee": 0.8}, "budget": 300.0, "use_evidence": False, "trial_hours": 16,       # (two rounds: what is new to her is not paid out at once)
                        "need": [{"text": "espresso beans", "kind": "physical", "category": "coffee", "max_price": 38.0,
                                  "ttl_hours": 400},
                                 {"text": "coffee harvest report", "kind": "information", "category": "coffee-news",
                                  "max_price": 6.0, "ttl_hours": 400}]}
        return parse_config(d, base_dir=self.base)

    def look_at(self, offer: dict) -> tuple[bool, int]:
        """What the person makes of a thing. (They remember it, whatever happens to their computer.)"""
        if offer["kind"] != "physical":
            return True, 4
        orders = self.hosts["alice"].node.agent.open_orders
        order = next((e for e, o in orders.items() if _payload(o["offer"])["offerId"] == offer["offerId"]), None)
        if self.bad is None and order is not None:
            self.bad, self.sent_back = order, self.round
        return (False, 1) if order == self.bad else (True, 4)

    async def a_moment(self, most: int = 12) -> None:
        """Others do something first."""
        for _ in range(self.haste.randrange(most) if self.haste is not None else 0):
            await asyncio.sleep(0)

    async def turn(self, h: "Host", times: int) -> None:
        for _ in range(times):
            await self.a_moment(150)
            if h.dead:
                continue
            try:
                await h.node.tick()
                h.node.snapshot_if_due()
            except Killed:
                pass
            if h.node.tick_errors and not self.faults:    # (parts of a tick may fail while somebody is down)
                raise RuntimeError(f"{h.name} failed without a fault")

    async def run(self) -> None:
        for h in self.hosts.values():
            await h.boot()
        done = 0
        while done < self.rounds:
            self.round += 1
            held, self.late = self.late, []
            done += not held                            # (a request that is late is ten minutes late: that round is short)
            clock.get_clock().advance(600.0 if held else self.hours * 3600)
            for h in self.hosts.values():
                if h.dead and self.round >= h.back_at:
                    await h.boot()
            if self.haste is not None:
                await asyncio.gather(*(self.turn(h, 3) for h in self.hosts.values()))
            else:
                for h in self.hosts.values():
                    await self.turn(h, 1)
            for host, request in held:
                await self.wire.deliver(host, request)
        await self.http.aclose()

    # ---------------------------------------------------------------- the books
    def check(self) -> list[str]:
        """What is wrong. Empty if nothing is."""
        bank, escrow = self.hosts["bank"].node.agent, self.hosts["escrow"].node.agent
        farm, maker, alice = (self.hosts[n].node.agent for n in ("farm", "maker", "alice"))
        carrier = self.hosts["carrier"].node.agent
        bad: list[str] = []

        def expect(ok: bool, what: str) -> None:
            if not ok:
                bad.append(what)

        total = sum(bank.balances.values())
        expect(abs(total - sum(FUNDS.values())) < 0.005, f"money: {total:.2f} instead of {sum(FUNDS.values()):.2f}")
        states = Counter(c["status"] for c in escrow.contracts.values())
        expect(not states["funded"] and not states["settling"], f"contracts left hanging: {dict(states)}")
        paid = [c for c in escrow.contracts.values() if c["status"] == "released"]
        fees = sum(_payload(c["settlement"])["escrowFee"] for c in paid)
        expect(abs(bank.balances[escrow.did] - fees) < 0.005,
               f"the escrow holds {bank.balances[escrow.did]:.2f}, its fees are {fees:.2f}")
        spent = Counter()
        for c in paid:
            spent[c["payer"]] += c["co"]["total"]["amount"]
        for name, face in (("alice", alice), ("maker", maker.buyer)):
            got = FUNDS[name] - spent[face.principal_did] + sum(
                s["amount"] for c in paid for s in _payload(c["settlement"])["splits"] if s["to"] == face.principal_did)
            expect(abs(bank.balances[face.principal_did] - got) < 0.005,
                   f"{name} has {bank.balances[face.principal_did]:.2f}, its settled orders say {got:.2f}")
            expect(not face.open_orders, f"{name} still has open orders")
        lines = Counter((c["payer"], c["co"]["lineItems"][0]["category"]) for c in paid)
        for cat in ("coffee", "coffee-news"):
            n = lines[(alice.principal_did, cat)]
            expect(n == 1, f"alice bought {cat} {n} times for one need")
        expect(all(n.status == "satisfied" for n in alice.profile.needs),
               f"alice's needs: {[(n.category, n.status) for n in alice.profile.needs]}")
        expect(not farm.unsettled and not maker.seller.unsettled, "a seller still waits for a settlement")
        goods = [c for c in paid if c["co"]["lineItems"][0]["kind"] == "physical"]
        from ..protocol.schema import checkout_hash  # noqa: PLC0415
        back = [c for c in escrow.contracts.values()
                if c["status"] == "refunded" and _payload(c["settlement"])["reason"] == "returned"]
        expect(len(back) == self.returns, f"{len(back)} orders came back instead of {int(self.returns)}")
        parcels = {h for h, p in carrier.shipped.items() if not p.get("never")}
        expect(parcels == {checkout_hash(c["checkout"]) for c in goods + back},
               f"{len(parcels)} parcels for {len(goods)} paid orders and {len(back)} that came back")
        for name, m, cat in (("farm", farm, "raw:coffee"), ("maker", maker.seller, "coffee")):
            sold = sum(c["co"]["lineItems"][0]["quantity"] for c in goods if c["co"]["merchant"] == m.did)
            made = self.made(name, cat)
            left = sum(lst.made_yet() for lst in m.listings.values() if lst.category == cat)
            expect(made == sold + left, f"{name}: made {made} {cat}, sold {sold}, {left} on the shelf")
        bought = sum(c["co"]["lineItems"][0]["quantity"] for c in goods if c["payer"] == maker.buyer.principal_did)
        used = self.made("maker", "coffee")
        expect(5 + bought == used + maker.seller.stock["raw:coffee"],
               f"maker: 5 + {bought} units of input, used {used}, {maker.seller.stock['raw:coffee']} in stock")
        expect(all(v >= 0 for v in maker.seller.stock.values()), "negative stock")
        return bad

    def made(self, name: str, category: str) -> int:
        """Units made, in the batches the seller knows of. (A batch that was lost with the process, inputs
        included, was never made.)"""
        face = self.hosts[name].node.agent
        m = getattr(face, "seller", None) or face
        return sum(self.batches[name, sku] for sku, lst in m.listings.items() if lst.category == category)


def _payload(token: str) -> dict:
    from ..crypto import jws_decode_unverified  # noqa: PLC0415
    return jws_decode_unverified(token)[1]


async def run_one(*faults: Fault, keep: Path | None = None, **kw) -> tuple[Market, list[str]]:
    base = keep or Path(tempfile.mkdtemp(prefix="agora-crash-"))
    clock.set_clock(clock.VirtualClock())
    try:
        m = Market(base, *faults, **kw)
        await m.run()
        return m, m.check()
    finally:
        clock.set_clock(clock.Clock())
        if keep is None:
            shutil.rmtree(base, ignore_errors=True)


def points(m: Market, agents: tuple[str, ...] = NAMES, how: tuple[str, ...] = HOW, down: tuple[int, ...] = (1,)) -> list[Fault]:
    """Every fault there is, from a run without one."""
    out = []
    for name in agents:
        h = m.hosts[name]
        for kind in how:
            asked = kind in ("reply", "late")
            out += [Fault(name, kind, k, d) for k in range(1, (h.handled if asked else h.writes) + 1)
                    for d in ((0,) if asked else down)]
    return out


def several(m: Market, seed: int) -> tuple[Fault, ...]:
    """Two to five faults at once, anywhere."""
    rng = random.Random(seed)
    return tuple(rng.sample(points(m, down=(1, 2, 5)), rng.randint(2, 5)))


async def away(m: Market, **kw) -> list[tuple[Fault, ...]]:
    """A payer goes off when it has just paid, before it has told anybody. After a day the escrow finds the money and sends it
    back. The payer comes back later, or in the very hour in which that happens. Every fault that the bank or the escrow can
    have in that time, or after it."""
    out = []
    for first in [Fault(h.name, "after", k, down) for h in m.hosts.values() for k in h.paid for down in (3, 5)]:
        out += [(first, f) for f in points((await run_one(first, **kw))[0], ("bank", "escrow"))]
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="agora-crashtest", description=__doc__.split("\n\n")[0])
    ap.add_argument("--agents", nargs="*", default=list(NAMES), choices=NAMES)
    ap.add_argument("--how", nargs="*", default=list(HOW), choices=HOW)
    ap.add_argument("--down", nargs="*", type=int, default=[1, 5], help="ticks (of 8 hours) a killed process stays away")
    ap.add_argument("--shard", default="0/1", help="i/n: do every n-th point, starting at i (to split the work)")
    ap.add_argument("--returns", action="store_true", help="the first parcel the person gets is sent back")
    ap.add_argument("--way-back", type=int, default=2, metavar="N", help="... and takes N ticks to get there")
    ap.add_argument("--away", action="store_true", help="instead: a payer goes off for a day or two right after it paid, and one fault at the bank or the escrow")
    ap.add_argument("--random", type=int, default=0, metavar="N", help="instead: N runs with two to five faults each")
    ap.add_argument("--busy", type=int, default=0, metavar="N", help="instead: N runs in which all act at the same time, three out of four with "
                    "two to five faults")
    args = ap.parse_args(argv)
    logging.disable(logging.WARNING)
    kw = {"returns": args.returns, "way_back": args.way_back}
    m, bad = asyncio.run(run_one(**kw))
    if bad:
        print("the market does not balance even without a fault:", *bad, sep="\n  ")
        return 1
    i, n = (int(x) for x in args.shard.split("/"))
    todo: list[tuple[Fault, ...]] = [(f,) for f in points(m, tuple(args.agents), tuple(args.how), tuple(args.down))]
    if args.busy:
        todo = [several(m, k) if k % 4 else () for k in range(args.busy)]
    elif args.random:
        todo = [several(m, k) for k in range(args.random)]
    elif args.away:
        todo = asyncio.run(away(m, **kw))
    failed = 0
    for k in range(i, len(todo), n):
        _, bad = asyncio.run(run_one(*todo[k], **kw, **({"busy": k} if args.busy else {})))
        if bad:
            failed += 1
            print((f"busy {k}; " if args.busy else "") + "; ".join(map(str, todo[k])) + ":", *bad, sep="\n    ", flush=True)
    what = ("everybody at the same time, and several faults in three out of four" if args.busy else "several faults each" if args.random
            else "two faults each" if args.away else "one fault each")
    print(f"{len(todo[i::n])} runs with {what}: {failed} left the books wrong")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
