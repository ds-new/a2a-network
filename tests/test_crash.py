"""What is left when a process dies, or an answer does not arrive.

  * the bank carries out each order once per reference, a batch as a whole or not at all, and can be asked;
  * the escrow finishes a settlement it began and never starts a second one on top of it;
  * the buyer knows what it paid for even if it dies the moment the bank is told to pay;
  * the write-ahead log: numbering, torn lines, a disk that is full;
  * a small market in which every process is killed at every step (agora/node/crashtest.py; here a sample
    of the points of failure, the full list takes a few minutes and is run by scripts and CI);
  * a network of real processes that get SIGKILL while they trade.
"""

import asyncio
import json
import os
import shutil
import tempfile
from pathlib import Path

import httpx
import pytest

from agora import clock
from agora.node import crashtest as ct
from agora.node import store as st
from agora.node.audit import audit, main as audit_main
from agora.node.localnet import LocalNet, summarize, write_configs
from agora.protocol.mandates import payment_mandate
from agora.protocol.records import sign_instruction, verify_payment_receipt
from tests.test_hardening import cand, shelf, shop_of
from tests.test_prosumer import run


def lose_answers(agent, to: str, kind: str, times: int = 1) -> dict:
    """Requests of ``kind`` from ``agent`` to ``to`` arrive and are carried out; the answer never comes back."""
    send, seen = agent.client.send_message, {"n": 0}

    async def lossy(url, msg, *a, **kw):
        res = await send(url, msg, *a, **kw)
        data = next((p["data"] for p in msg["parts"] if "data" in p), {})
        if url == to and data.get("type") == kind and seen["n"] < times:
            seen["n"] += 1
            raise httpx.ReadTimeout("no answer")
        return res
    agent.client.send_message = lossy
    return seen


# --------------------------------------------------------------------------- the bank


def test_the_bank_carries_out_each_order_once_and_a_batch_as_a_whole():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        bank = w.bank

        async def paid(ref, who=alice.key, mandate=None):
            return alice.status_data(await alice.send(bank.rpc_url, {
                "type": "agora.paid", "openPaymentMandate": mandate or alice.open_payment,
                "instruction": sign_instruction(who, {"type": "agora.paid", "reference": ref})}))

        async def pay(ref, amount):
            pm = payment_mandate(alice.key, transaction_id=ref, payee=w.escrow.did, amount=amount, currency="USD",
                                 holder=alice.principal_did)
            return alice.status_data(await alice.send(bank.rpc_url, {
                "type": "agora.pay", "openPaymentMandate": alice.open_payment, "paymentMandate": pm, "reference": ref}))
        # whether something was paid is a question with a final answer: what was not paid by now never will be
        assert (await paid("o-0"))["type"] == "agora.payment.none" and bank.balances[alice.principal_did] == 300.0
        assert "called off" in (await pay("o-0", 30.0))["error"] and (await paid("o-0"))["type"] == "agora.payment.none"
        assert bank.balances[alice.principal_did] == 300.0
        first = await pay("o-1", 30.0)
        again, asked = await pay("o-1", 30.0), await paid("o-1")
        assert (await paid("o-1", who=shop.key))["type"] == "agora.error"                    # not a question of others
        assert first["receipt"] == again["receipt"] == asked["receipt"]                     # the same payment, not another
        assert bank.balances[alice.principal_did] == 270.0 and bank.spent_since(alice.principal_did, alice.did, 0.0) == 30.0
        other = await pay("o-1", 31.0)                                                       # that reference is taken
        assert other["type"] == "agora.error" and "another payment" in other["error"]
        assert verify_payment_receipt(first["receipt"], bank=bank.did)["reference"] == "o-1"

        def order(to, amount, ref, key=w.escrow.key):
            return sign_instruction(key, {"type": "agora.transfer-order", "to": to, "amount": amount, "currency": "USD",
                                          "reference": ref})
        async def transfer(*orders):
            return w.escrow.status_data(await w.escrow.send(bank.rpc_url, {"type": "agora.transfer", "orders": list(orders)}))
        # 20 + 20 is more than the escrow has: not even the first of the two is carried out
        res = await transfer(order(shop.did, 20.0, "t-1"), order(alice.did, 20.0, "t-2"))
        assert res["type"] == "agora.error" and bank.balances[shop.did] == 0.0 and bank.balances[w.escrow.did] == 30.0
        ok = await transfer(order(shop.did, 20.0, "t-1"), order(alice.did, 10.0, "t-2"))
        # sent again under a new signature (a restarted escrow signs again), it is still the same order
        repeat = await transfer(order(shop.did, 20.0, "t-1"), order(alice.did, 10.0, "t-2"))
        assert ok["receipts"] == repeat["receipts"] and bank.balances[w.escrow.did] == 0.0 and bank.balances[shop.did] == 20.0
        assert sum(bank.balances.values()) == pytest.approx(300.0)
        # what is long over is forgotten, or the list would grow for ever (by a bank that was there all the time; one that was away waits: tests/test_verified_v05h.py)
        for _ in range(int(bank.keep_receipts_s // 21600) + 2):
            clock.get_clock().advance(21600.0)
            bank.housekeeping()
        assert bank.done == {}
    run(scenario)


def test_if_the_bank_cannot_write_it_down_the_money_does_not_move():
    async def scenario(w):
        w.bank.open_account("did:a", 100.0)

        def full(op, data):
            raise OSError("no space left on device")
        w.bank.note = full
        move = [{"payer": "did:a", "payee": "did:b", "amount": 10.0, "reference": "r"}]
        with pytest.raises(OSError):
            w.bank.execute_payments(move)
        assert w.bank.balances["did:a"] == 100.0 and w.bank.done == {}
        del w.bank.note
        assert len(w.bank.execute_payments(move)) == 1 and w.bank.balances["did:b"] == 10.0
    run(scenario)


# --------------------------------------------------------------------------- the escrow


def test_a_settlement_whose_bank_does_not_answer_is_finished_not_restarted():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        lost = lose_answers(w.escrow, w.bank.rpc_url, "agora.transfer")
        deal = await alice.buy(cand(tok), reservation=40)
        assert lost["n"] == 1 and deal["status"] == "unsettled"
        (eid,) = alice.open_orders
        c = w.escrow.contracts[eid]
        paid_out = w.bank.balances[shop.did]
        assert c["status"] == "settling" and paid_out > 0                  # the money moved, nobody was told
        # until that is settled nothing else can happen to the order: v0.3 called it funded again here, and the
        # seller's cancellation (or a dispute) would have paid the buyer back out of other people's money
        cancel = sign_instruction(shop.key, {"type": "agora.cancel", "escrowId": eid})
        res = shop.status_data(await shop.send(w.escrow.rpc_url, {"type": "agora.escrow.cancel", "instruction": cancel}))
        assert res["type"] == "agora.error" and c["status"] == "settling"
        assert await alice.follow_up_orders() == [] and eid in alice.open_orders   # not closed, not bought again
        await w.escrow.upkeep()
        assert c["status"] == "released" and w.bank.balances[shop.did] == paid_out and w.bank.metrics.counters["repeated_orders"] >= 1
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and alice.open_orders == {}
        assert sum(w.bank.balances.values()) == pytest.approx(300.0)
        # an answer that says no is different: nothing moved, and the order is as it was
        deal = await alice._negotiate(cand(tok), 40.0)
        w.escrow.bank.rpc_url, right = w.carrier.rpc_url, w.escrow.bank.rpc_url    # someone who does not do transfers
        out = await alice._settle(deal)
        (eid,) = alice.open_orders
        assert out["status"] == "unsettled" and w.escrow.contracts[eid]["status"] == "funded"
        w.escrow.bank.rpc_url = right
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed"
    run(scenario)


def test_a_quote_has_to_be_paid_while_it_is_valid():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        # paid in time and shown to the escrow a day later (the buyer was down): good
        neg = await alice._negotiate(cand(tok), 40.0)
        lost = lose_answers(alice, w.bank.rpc_url, "agora.pay")
        out = await alice._settle(neg)
        assert lost["n"] == 1 and out["status"] == "unsettled" and shelf(shop).inventory == 20
        clock.get_clock().advance(86400.0)
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and shelf(shop).inventory == 19
        # opened in time and paid a day later: the price has been free to change since, so the money goes back
        neg = await alice._negotiate(cand(tok), 40.0)
        real, held = alice._pay_for, w.bank.balances[alice.principal_did]

        async def late(*a, **kw):
            clock.get_clock().advance(86400.0)
            return await real(*a, **kw)
        alice._pay_for = late
        out = await alice._settle(neg)
        assert out["status"] == "fund_refused" and w.bank.balances[alice.principal_did] == held and alice.open_orders == {}
    run(scenario)


# --------------------------------------------------------------------------- buyer, seller and carrier


def test_a_buyer_that_never_hears_from_the_bank_neither_forgets_the_order_nor_pays_twice():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        need = alice.profile.add_need(text="beans", kind="physical", category="coffee", max_price=40.0)
        lose_answers(alice, w.bank.rpc_url, "agora.pay")
        await alice.ingest([tok])
        await alice.step()
        (eid,) = alice.open_orders
        assert alice.open_orders[eid]["receipt"] is None and need.status == "pending"
        spent = 300.0 - w.bank.balances[alice.principal_did]
        assert spent > 0                                                       # it was paid, and she does not know
        await alice.step()
        assert need.status == "satisfied" and alice.open_orders == {}
        assert 300.0 - w.bank.balances[alice.principal_did] == pytest.approx(spent)
        # the other way round: the request never got there. Asking does not pay; the need is open again
        need = alice.profile.add_need(text="more beans", kind="physical", category="coffee", max_price=40.0)
        real = alice.client.send_message

        async def cut(url, msg, *a, **kw):
            if url == w.bank.rpc_url and msg["parts"][0]["data"]["type"] in ("agora.pay", "agora.paid"):       # (it was there a moment ago)
                raise httpx.ConnectError("unreachable")
            return await real(url, msg, *a, **kw)
        alice.client.send_message = cut
        tok2 = await shop.produce("coffee")
        await alice.ingest([tok2])
        await alice.step()
        assert need.status == "pending" and len(alice.open_orders) == 1
        alice.client.send_message = real
        before = w.bank.balances[alice.principal_did]
        await alice.follow_up_orders()
        assert alice.open_orders == {} and w.bank.balances[alice.principal_did] == before and need.status == "open"
        assert alice.metrics.counters["orders_never_paid"] == 1
    run(scenario)


def test_a_buyer_that_was_interrupted_a_few_times_can_still_buy():
    """Each interruption leaves a negotiation behind at the seller. In v0.3 the third one locked the buyer out for
    an hour. (Found by killing the escrow of a running network.)"""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        real = alice.client.send_message

        async def escrow_down(url, msg, *a, **kw):
            if url == w.escrow.rpc_url:
                raise httpx.ConnectError("down")
            return await real(url, msg, *a, **kw)
        alice.client.send_message = escrow_down
        for _ in range(shop.max_open_per_buyer + 2):
            assert (await alice.buy(cand(tok), reservation=40))["status"] == "service_away"
        assert shop.negotiations == {}                              # she told the seller that it is off
        alice.client.send_message = real
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
    run(scenario)


def test_a_parcel_goes_out_once_and_its_escrow_hears_of_it_from_the_carrier():
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        lost = lose_answers(shop, w.carrier.rpc_url, "agora.ship")
        deal = await alice.buy(cand(tok), reservation=40)
        (eid,) = alice.open_orders
        # the parcel is on its way and the seller does not know. It must not call the order off, as v0.3 did:
        # that gave the buyer the goods and the money back
        assert lost["n"] == 1 and deal["status"] == "undelivered"
        assert w.escrow.contracts[eid]["status"] == "funded" and w.escrow.contracts[eid]["delivered_at"] is not None
        assert shelf(shop).inventory == 19 and shop._orders[eid]["fulfil"] is None
        await shop.follow_up_orders()                       # it asks: did this one go out?
        assert shop._orders[eid]["fulfil"] is not None and w.carrier.metrics.counters["shipments"] == 1
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and shelf(shop).inventory == 19 and w.carrier.metrics.counters["shipments"] == 1
        # a carrier that says no is something else: nothing was shipped, the buyer gets its money back
        w.carrier.confirm_delivery = lambda co: False
        had = w.bank.balances[alice.principal_did]
        deal = await alice.buy(cand(tok), reservation=40)
        assert deal["status"] == "cancelled" and w.bank.balances[alice.principal_did] == had and shelf(shop).inventory == 19
    run(scenario)


def test_a_buyer_cannot_take_its_money_back_for_a_parcel_the_carrier_delivered():
    """The carrier's word did not reach the escrow, and the escrow's waiting time is over: it asks."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        tok = await shop.produce("coffee")
        w.carrier.peers.pop(w.escrow.did, None)              # this carrier does not know where the escrow is ...
        lose_answers(shop, w.carrier.rpc_url, "agora.ship", times=99)     # ... and the seller never hears back
        await alice.buy(cand(tok), reservation=40)
        (eid,) = alice.open_orders
        c = w.escrow.contracts[eid]
        assert c["delivered_at"] is None and c["locked_at"] is not None
        clock.get_clock().advance(w.escrow.reclaim_after_s + 60)
        w.escrow._heard = clock.now()                        # (somebody has said something to it all the time)
        reclaim = {"type": "agora.escrow.reclaim"}

        async def take_back():
            instr = sign_instruction(alice.key, {"type": "agora.reclaim", "escrowId": eid})
            return alice.status_data(await alice.send(w.escrow.rpc_url, {**reclaim, "instruction": instr}))
        asked = w.escrow.client.send_message

        async def carrier_down(url, msg, *a, **kw):
            if url == w.carrier.rpc_url:
                raise httpx.ConnectError("down")
            return await asked(url, msg, *a, **kw)
        w.escrow.client.send_message = carrier_down
        no = await take_back()
        assert no["type"] == "agora.error" and "try again later" in no["error"] and c["status"] == "funded"
        w.escrow.client.send_message = asked
        no = await take_back()
        assert no["type"] == "agora.error" and "delivered" in no["error"] and c["delivered_at"] is not None
        ((_, done),) = await alice.follow_up_orders()        # what she gets instead is the proof, and the goods
        assert done["status"] == "completed" and w.bank.balances[shop.did] > 0
    run(scenario)


# --------------------------------------------------------------------------- the log


def test_the_log_numbers_its_entries_and_survives_a_torn_line(tmp_path):
    log = st.WriteAhead(tmp_path)
    log.append("a", {"x": 1})
    log.append("b", {"x": 2})
    log.close()
    with (tmp_path / st.AHEAD).open("a") as f:
        f.write('{"n": 3, "op": "c", "x"')                       # died while writing the third
    again = st.WriteAhead(tmp_path)
    assert [e["op"] for e in again.entries(0)] == ["a", "b"] and again.seq == 2
    again.append("c", {"x": 3})                                   # goes on a line of its own
    assert [(e["n"], e["op"]) for e in again.entries(1)] == [(2, "b"), (3, "c")]   # after a snapshot that has entry 1
    again.empty()
    again.append("d", {})
    assert [(e["n"], e["op"]) for e in again.entries(3)] == [(4, "d")]             # numbers go on after emptying
    assert again.entries(4) == [] and oct(os.stat(tmp_path / st.AHEAD).st_mode & 0o777) == "0o600"
    # a disk that takes only half of an entry: the caller is told, and the log is as before
    real = os.write
    try:
        os.write = lambda fd, b: real(fd, b[: len(b) // 2])
        with pytest.raises(OSError):
            again.append("e", {"y": 5})
    finally:
        os.write = real
    again.append("f", {})
    assert [(e["n"], e["op"]) for e in again.entries(3)] == [(4, "d"), (5, "f")]
    again.close()


# --------------------------------------------------------------------------- every step, every process


@pytest.mark.parametrize("kind", [{}, {"returns": True}, {"returns": True, "way_back": 0}])
def test_a_market_without_faults_balances(kind):
    m, bad = asyncio.run(ct.run_one(**kind))
    assert bad == [] and all(h.node.tick_errors == 0 for h in m.hosts.values())
    assert min(h.writes for h in m.hosts.values()) >= 2 and len(ct.points(m)) > 300


# the points where the first version of this test found the books wrong: a parcel shipped and forgotten, an
# order undone after it was shipped, an input paid for and not on the shelf
FOUND = [ct.Fault("carrier", "after", 1, 1), ct.Fault("carrier", "after", 1, 5), ct.Fault("carrier", "after", 2, 5),
         ct.Fault("carrier", "reply", 7, 0), ct.Fault("carrier", "reply", 8, 0), ct.Fault("farm", "before", 4, 1),
         ct.Fault("farm", "after", 4, 5), ct.Fault("maker", "before", 5, 1), ct.Fault("maker", "before", 5, 5),
         ct.Fault("maker", "before", 8, 1), ct.Fault("maker", "after", 8, 5)]


def test_kill_any_process_at_any_step_and_the_books_balance():
    m, _ = asyncio.run(ct.run_one())
    every = ct.points(m, down=(1, 5))
    for f in FOUND + every[:: max(1, len(every) // 40)]:
        _, bad = asyncio.run(ct.run_one(f))
        assert bad == [], f"{f}: {bad}"
    for seed in range(8):
        faults = ct.several(m, seed)
        _, bad = asyncio.run(ct.run_one(*faults))
        assert bad == [], f"{'; '.join(map(str, faults))}: {bad}"


def test_a_parcel_that_goes_back_and_a_payer_that_goes_off():
    m, _ = asyncio.run(ct.run_one(returns=True))
    every = ct.points(m, down=(1, 5))
    for f in every[:: max(1, len(every) // 20)]:
        _, bad = asyncio.run(ct.run_one(f, returns=True))
        assert bad == [], f"{f}: {bad}"
    m, _ = asyncio.run(ct.run_one())
    pairs = asyncio.run(ct.away(m))
    for pair in pairs[:: max(1, len(pairs) // 20)]:
        _, bad = asyncio.run(ct.run_one(*pair))
        assert bad == [], f"{'; '.join(map(str, pair))}: {bad}"


@pytest.mark.parametrize("returns", [False, True])
def test_when_nobody_waits_for_the_others_the_books_balance_too(returns):
    """The same market, with every message taking its own time and everybody going on meanwhile; with and without faults."""
    m, bad = asyncio.run(ct.run_one(returns=returns))
    assert bad == []
    for k in range(8):
        faults = ct.several(m, k) if k % 4 else ()
        _, bad = asyncio.run(ct.run_one(*faults, returns=returns, busy=k))
        assert bad == [], f"busy {k}; " + "; ".join(map(str, faults))


def test_a_process_that_is_gone_does_nothing_any_more():
    """What it was in the middle of when it died ends with it, and does not go on writing to a disk that somebody else reads."""
    async def scenario():
        clock.set_clock(clock.VirtualClock())
        try:
            m = ct.Market(Path(tempfile.mkdtemp()), ct.Fault("bank", "after", 1))
            for h in m.hosts.values():
                await h.boot()
            bank = m.hosts["bank"]
            old = bank.node.agent
            with pytest.raises(ct.Killed):
                old.note("paid", {"moves": []})
            for up_again in (False, True):
                if up_again:
                    await bank.boot()
                with pytest.raises(ct.Killed):
                    old.note("paid", {"moves": []})
                with pytest.raises(ct.Killed):
                    await old.send(m.hosts["escrow"].url + "/a2a", {"type": "agora.hello"})
            assert not bank.dead and bank.starts == 2
            await m.http.aclose()
        finally:
            clock.set_clock(clock.Clock())
    asyncio.run(scenario())


def test_the_crash_test_notices_a_log_that_is_not_read_back(monkeypatch):
    m, _ = asyncio.run(ct.run_one())
    monkeypatch.setattr(st.WriteAhead, "entries", lambda self, after, first=False: [])
    some = ct.points(m, how=("after",))[::4]
    wrong = sum(bool(asyncio.run(ct.run_one(f))[1]) for f in some)
    assert wrong >= len(some) // 4


# --------------------------------------------------------------------------- real processes, real SIGKILL


def test_real_processes_killed_while_they_trade_leave_books_that_agree(tmp_path, capsys):
    nodes = write_configs(tmp_path, small=True, tick_seconds=0.3)
    net = LocalNet(tmp_path, nodes, ticks=150, timeout=100, kills=10, seed=3)

    def traded(states):   # everyone has what they wanted (on a slow machine that takes longer than on a fast one)
        return ((states["escrow"].get("escrow") or {}).get("released", 0) >= 2
                and all(n["status"] == "satisfied" for n in states["alice"]["needs"])
                and any(d["status"] == "completed" for d in states["roaster"]["purchases"]))   # (heard of it, too)
    try:
        states = net.run(until=traded)
    finally:
        codes = net.stop()
    assert len(net.killed) == 10 and {"bank", "escrow"} & set(net.killed), net.killed
    assert all(c == 0 for c in codes.values()), codes             # each of them came back and stopped in order
    books = net.audit()
    assert books["problems"] == [] and books["orders"].get("released") == 2, books
    s = summarize(nodes, states)
    assert len(s["retail"]) == 1 and len(s["supply"]) == 1 and s["needs"] == {"satisfied": 1}   # once, not twice

    # the auditor has eyes: take one payout out of the bank's memory, or put one in twice, and it says so
    bank, escrow = tmp_path / "state" / "bank", tmp_path / "state" / "escrow"
    assert audit_main([str(bank), str(escrow)]) == 0 and "agree on every one" in capsys.readouterr().out
    right = (bank / st.STATE).read_text()
    for change in ("lost", "twice"):
        s = json.loads(right)
        payout = next(k for k in s["bank"]["done"] if k.split("|")[1].endswith(":merchant"))
        m = s["bank"]["done"][payout]
        if change == "lost":
            del s["bank"]["done"][payout]
        else:
            s["bank"]["done"][payout + "x"] = {**m, "reference": m["reference"] + "x"}
            s["bank"]["balances"][m["payer"]] -= m["amount"]
            s["bank"]["balances"][m["payee"]] += m["amount"]
        st.write_json(bank / st.STATE, s)
        assert audit(bank, [escrow])["problems"], change
        assert audit_main([str(bank), str(escrow)]) == 1
    shutil.rmtree(tmp_path / "state")
