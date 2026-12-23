"""What the fifth independent verification found (docs/reports/v0.4-verification-5.md), one test for each: H1, M1, M3, M4, L1 - L3 (M2 is in
test_open_network.py), and the protections that could be taken out without any test noticing."""

import asyncio
import contextlib
import json
import time
from collections import Counter, defaultdict

import httpx
import pytest
from test_hardening import cand, pay_into_escrow, shop_of
from test_node import doc, fake_services
from test_prosumer import run
from test_social import person, request_of
from test_verified_v04c import days

from agora import clock
from agora.a2a.client import ROUND, A2AClient, Patience, patience_of_its_own
from agora.agents.base import AgoraAgent
from agora.agents.social import SAME_PERSON_A_DAY, TELL_AT_ONCE
from agora.crypto import KeyPair, jws_decode_unverified
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.node import store as st
from agora.node.config import parse_config
from agora.node.page import Page
from agora.node.runtime import Node, resolve_services
from agora.protocol.records import NO_WORD
from agora.protocol.schema import INFORMATION, PHYSICAL, make_intent
from agora.protocol.store import ObjectStore

# --------------------------------------------------------------------------- H1: one admirer


def test_somebody_who_asks_a_thousand_times_is_answered_once():
    """She has said that she would like to meet this person. Every request of theirs was said yes to at once, and each answer that did not
    get through was kept, written down with all the others, and sent again in every round, one after the other."""
    async def scenario(w):
        ann, eve = person(w, "ann"), person(w, "eve")
        await w.up()
        ann.principal.yes.add(eve.did)
        await ann.step()
        await ann.step()
        assert any(o["to"] == eve.did for o in ann.social.outgoing.values())
        written, tried = [0], []
        ann.note = lambda op, data: written.__setitem__(0, written[0] + len(json.dumps(data, default=st._jsonable)))

        async def nobody_home(url, data):
            tried.append(data["type"])
        push, ann._push = ann._push, nobody_home
        for _ in range(60):
            await eve.send(ann.rpc_url, {"type": "agora.friend.request", "request": request_of(eve, ann)})
        assert len(ann.social.granted) == 1 and tried.count("agora.friend.accept") == SAME_PERSON_A_DAY and written[0] < 60_000
        (last,) = ann.social.granted
        clock.get_clock().advance(86400.0)
        await eve.send(ann.rpc_url, {"type": "agora.friend.request", "request": request_of(eve, ann)})      # tomorrow is another day,
        assert len(ann.social.granted) == 1 and last not in ann.social.granted                            # and it is the newest that they wait for
        ann._push = push
        await ann.step()
        assert ann.social.granted == {}                                     # (they are no longer waiting for any of them: nothing came of it)
    run(scenario)


def test_acceptances_that_do_not_get_through_take_a_round_no_longer_than_one_answer():
    async def scenario(w):
        ann = person(w, "ann")
        cast = [person(w, f"p{i}") for i in range(TELL_AT_ONCE + 3)]
        await w.up()
        for i, p in enumerate(cast):
            ann.social.granted[f"r{i}"] = {"to": p.did, "url": p.rpc_url, "key": "", "their_key": "", "at": clock.now()}
        at_once, most, tried = 0, 0, Counter()

        async def slow(h):
            nonlocal at_once, most
            at_once += 1
            most = max(most, at_once)
            tried[h] += 1
            await asyncio.sleep(0.05)
            at_once -= 1
            return False
        ann.social._send_acceptance = slow
        t = time.monotonic()
        await ann.step()
        assert most == len(tried) == TELL_AT_ONCE and time.monotonic() - t < 0.15
        clock.get_clock().advance(60.0)
        await ann.step()
        assert set(tried) == set(ann.social.granted)                        # those whose turn it was longest ago
    run(scenario)


def test_whoever_is_blocked_while_the_answer_is_on_its_way_does_not_become_a_friend():
    async def scenario(w):
        ann, ben = person(w, "ann"), person(w, "ben")
        await w.up()
        ben.principal.yes.add(ann.did)
        await ben.step()
        await ben.step()                                                  # ben's agent asks ann
        (h,) = ann.social.incoming
        push = ann._push

        async def meanwhile(url, data):
            res = await push(url, data)
            await ann.unfriend(ben.did, block=True)
            return res
        ann._push = meanwhile
        await ann.social.answer_request(h, True)
        assert ben.did not in ann.friends and ben.did not in ann.social.contacts
    run(scenario)


# --------------------------------------------------------------------------- M1: gossip


def carriers(w, *names):
    out = []
    for n in names:
        a = AgoraAgent(n, port=next(w.port), **w.kw)
        a.carry = {"coffee"}
        w.agents.append(a)
        out.append(a)
    return out


def test_notes_are_compared_whoever_else_says_that_he_exists():
    """Two addresses that answer a byte at a time took all the time there was for gossip, before the first exchange. Now notes are compared
    first, no exchange can take the time of the next, and one that takes too long counts as one that failed."""
    async def scenario(w):
        me, friend, slow = carriers(w, "me", "friend", "slow")
        await w.up()
        me.client.deadline_s = 0.2
        await friend.ingest([make_intent(KeyPair.from_seed("k"), consumer_url="http://k", text="beans", kind=PHYSICAL, category="coffee", max_price=9.0, region="SG")])
        order, send, fetch = [], me.client.send_message, me.client.fetch_card_from

        async def talk(url, msg, *a, **kw):
            order.append(url)
            if url == slow.rpc_url:
                await asyncio.sleep(60)
            return await send(url, msg, *a, **kw)

        async def card(url, **kw):
            order.append("card")
            if "stranger" in url:
                await asyncio.sleep(0.1)
            return await fetch(url, **kw)
        me.client.send_message, me.client.fetch_card_from = talk, card
        me._partners = lambda fanout: [me.peers[slow.did], me.peers[friend.did]]
        me.hear_of([{"base": f"http://stranger{i}.example", "topics": ["coffee"]} for i in range(40)])
        for _ in range(3):
            await me.gossip_round()
        assert me.store.count("intent") == 1 and me.count("gossip_ok") == 3 and order.index("card") > order.index(friend.rpc_url)
        assert slow.did not in me.peers and me.count("peers_dropped_unreachable") == 1
    run(scenario)


def test_an_exchange_does_not_wait_for_what_is_done_about_the_news():
    """A shop answered each request in the middle of the exchange that brought it, and where it is to be answered, whoever asks says himself."""
    async def scenario(w):
        shop, hub = shop_of(w), carriers(w, "hub")[0]
        await w.up()
        await shop.produce("coffee")
        await hub.ingest([make_intent(KeyPair.from_seed(f"mask {i}"), consumer_url=f"http://nowhere.example/{i}", text="coffee", kind=PHYSICAL, category="coffee",
                                      max_price=50.0, region="SG") for i in range(8)])
        gate, send = asyncio.Event(), shop.client.send_message

        async def nowhere(url, msg, *a, **kw):
            if "nowhere" in url:
                await gate.wait()
                raise httpx.ConnectError("nobody")
            return await send(url, msg, *a, **kw)
        shop.client.send_message = nowhere
        async with asyncio.timeout(1.0):
            assert await shop.compare_notes(shop.peers[hub.did]) == 8
        assert len(shop._reacting) == 8
        await asyncio.sleep(0.01)
        assert shop._answering == 8
        ROUND.set(Patience())
        seen = []
        shop._react(asyncio.sleep(0)), shop._react(_note_round(seen))
        gate.set()
        await shop.idle()
        assert shop._answering == 0 and seen == [None] and shop._reacting == set()
        ROUND.set(None)
    run(scenario)


async def _note_round(seen):
    seen.append(ROUND.get())          # (what is done about the news is not part of the round in which it came)


# --------------------------------------------------------------------------- M3: slow, and honest


def test_a_purchase_has_a_patience_of_its_own_and_whoever_is_paid_has_all_the_time_there_is():
    async def scenario():
        c = A2AClient()
        p = Patience()
        p.waited = 1e9
        with patience_of_its_own():
            assert ROUND.get() is None                  # outside of a round nothing changes
        ROUND.set(p)
        with patience_of_its_own():
            assert ROUND.get() is not p and ROUND.get().within(60.0) == 60.0
            ROUND.get().waited = 1e9
            assert ROUND.get().within(60.0) == 10.0     # but it has an end, too
            with patience_of_its_own(None):
                assert ROUND.get() is None              # (all the time there is)
        assert ROUND.get() is p and p.within(60.0) == 10.0
        ROUND.set(None)
        await c.aclose()
    asyncio.run(scenario())


def test_looking_for_what_nobody_has_does_not_cut_a_purchase_short():
    """Everybody takes a third of the time an answer may take. After thirty answers in a round the others got a sixth, which none of them
    could keep: what was to be had at once was never bought, or was paid for and the shop was blamed for not delivering."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        await shop.produce("coffee")
        send, during = alice.client.send_message, {}

        async def watch(url, msg, *a, **kw):
            during.setdefault(msg["parts"][0]["data"]["type"], ROUND.get())
            return await send(url, msg, *a, **kw)
        alice.client.send_message = watch
        tired = Patience()
        tired.waited = 1e9
        ROUND.set(tired)
        alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        rep = await alice.step()
        ROUND.set(None)
        assert [p["status"] for p in rep["purchases"]] == ["completed"]
        assert during["agora.rfq"] is not tired and during["agora.rfq"] is during["agora.accept"] is not None and during["agora.funded"] is None
        assert during["agora.find"] is tired                # (looking for it is part of the round)
    run(scenario)


def test_several_are_asked_at_the_same_time_and_what_is_new_comes_first():
    async def scenario(w):
        shops, alice = [shop_of(w, f"shop{i}") for i in range(3)], w.person("alice", ["coffee"])
        await w.up()
        for s in shops:
            await s.produce("coffee")
            await alice.ingest(s.current_offers())
        send, at_once, most = alice.client.send_message, 0, 0

        async def slow(url, msg, *a, **kw):
            nonlocal at_once, most
            at_once += 1
            most = max(most, at_once)
            await asyncio.sleep(0.01)
            try:
                return await send(url, msg, *a, **kw)
            finally:
                at_once -= 1
        alice.client.send_message = slow
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        got = await alice.skills.call(alice, "query_producers", need=need)
        assert len({c.producer for c in got}) == 3 == most
        brain, seen = ConsumerRuleBrain(), Counter()
        for i in range(4):
            alice.profile.add_need(text=f"unicorn {i}", kind=PHYSICAL, category="coffee", max_price=1.0).attempts = 3
        for hour in range(8):
            order = [n.text for n in brain._in_turn(alice, {"now": hour * 3600.0})]
            assert order[0] == "coffee" and len(set(order)) == 5
            seen[order[1]] += 1
        assert len(seen) == 4 and set(seen.values()) == {2}
    run(scenario)


def test_a_shop_that_delivers_late_is_not_held_to_have_failed():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        send, silent = alice.client.send_message, [True]

        async def no_word(url, msg, *a, **kw):
            res = await send(url, msg, *a, **kw)
            if silent[0] and msg["parts"][0]["data"]["type"] == "agora.funded":
                raise httpx.ReadTimeout("no complete answer in time")
            return res
        alice.client.send_message = no_word
        need = alice.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        c = cand(tok)
        out = await alice.buy(c, 40.0, need=need)
        await alice._book_purchase(c, {**out, "need": need.need_id}, need, {"purchases": [], "needs_satisfied": []}, defaultdict(list))
        assert out["status"] == "undelivered" and alice.owes_us() == {shop.did} and not alice.memory.producers[shop.did]["negative"]
        less = (await alice.skills.call(alice, "trust", items=[c]))[shop.did]
        silent[0] = False
        ((_, done),) = await alice.follow_up_orders()
        assert done["status"] == "completed" and alice.owes_us() == set() and alice.memory.producers[shop.did]["bought_ok"] == 1
        assert (await alice.skills.call(alice, "trust", items=[c]))[shop.did] > less
    run(scenario)


# --------------------------------------------------------------------------- M4 and L3: limits that are what they say


def test_an_answer_has_as_long_as_the_configuration_says(tmp_path):
    for i, (local, seconds) in enumerate(((True, 60), (True, 300), (False, 300), (False, 10))):
        d = doc("consumer", limits={"answer_seconds": seconds})
        d["agent"].update(state_dir=f"st{i}", **({} if local else {"public_url": "https://alice.example"}))
        node = Node(parse_config(d, base_dir=tmp_path))
        for http in (node.http, node.http_own):
            assert http.timeout.read == http.timeout.pool == seconds and http.timeout.connect == min(30, seconds)
        asyncio.run(node.close())


def test_a_service_that_sends_a_byte_at_a_time_does_not_keep_a_node_from_starting(tmp_path):
    async def scenario():
        async def drip(r, w):
            with contextlib.suppress(Exception):
                await r.readuntil(b"\r\n\r\n")
                w.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: 1000000\r\n\r\n")
                while True:
                    w.write(b" ")
                    await w.drain()
                    await asyncio.sleep(0.05)
            w.close()
        slow = await asyncio.start_server(drip, "127.0.0.1", 0)
        d = doc("consumer", limits={"answer_seconds": 5})
        d["agent"]["service_wait_s"] = 0.2
        d["services"]["labelers"] = [f"http://127.0.0.1:{slow.sockets[0].getsockname()[1]}"]
        cfg = parse_config(d, base_dir=tmp_path)
        t = time.monotonic()
        async with httpx.AsyncClient(trust_env=False) as http:
            with pytest.raises(RuntimeError, match="not reachable"):
                await resolve_services(cfg, http)
        assert time.monotonic() - t < 3.0
        slow.close()
    asyncio.run(scenario())


# --------------------------------------------------------------------------- L1: a purchase that ended just before the end


def test_what_was_bought_is_on_record_after_a_crash_and_can_be_complained_about(tmp_path):
    async def scenario(w):
        shop = shop_of(w)
        await w.up()
        tok = await shop.produce("coffee")
        d = doc("consumer")
        node = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
        services = fake_services()
        identity = st.load_or_create_identity(node.state_dir, with_principal=True)
        node.open(identity, services)
        mei = node.agent
        from test_prosumer import peer
        mei.bank, mei.logistics, mei.escrows = peer(w.bank), peer(w.carrier), {w.escrow.did: peer(w.escrow)}
        mei.store.trusted_escrows = {w.escrow.did}
        from agora.protocol.mandates import standing_mandates
        mei.grant(*standing_mandates(node.principal_key, mei.did, line_items=[{"kind": PHYSICAL, "maxQuantity": 2}, {"kind": INFORMATION, "maxQuantity": 1}],
                                     max_amount=200.0, budget=400.0, allowed_payees=[w.escrow.did]))
        w.net.register(mei.base_url, mei.app)
        w.bank.open_account(mei.principal_did, 300.0)
        mei.principal.inspect = lambda offer: None                            # (she looks when she has the time)
        need = mei.profile.needs[0]
        c = cand(tok)
        out = await mei.buy(c, 40.0, need=need)
        node.record_deals({"purchases": [{**out, "need": need.need_id, "why": "need"}]})
        node.snapshot()
        (eid,) = mei.open_orders
        assert [x["status"] for x in node.deals] == ["delivered"]
        await mei.judge(eid, True, 5)                                         # she keeps it, and at this moment the process is killed

        again = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
        again.journal.close(), again.ahead.close()
        again.journal, again.ahead = st.ObjectJournal(again.state_dir), st.WriteAhead(again.state_dir)
        again.open(identity, services)
        her = again.agent
        her.escrows = mei.escrows
        assert [(x["status"], x["escrow"]) for x in again.deals] == [("completed", w.escrow.did)] and her.memory.producers[shop.did]["bought_ok"] == 1
        assert her.profile.needs[0].status == "satisfied"
        page = Page(again)
        assert (await page.complain({"escrowId": eid}))["noted"] is True and her.blocked == {shop.did}
        # and one that was begun and ended after the last snapshot is there as well
        again.deals.clear()
        order = json.loads(json.dumps({"offer": tok, "producer": shop.did, "kind": PHYSICAL, "quantity": 1, "unitPrice": 30.0, "amount": 30.0, "escrow": w.escrow.did, "ctx": {}}))
        again._purchase_ended("e2", order, "refunded", clock.now())
        assert again.deals[0]["status"] == "refunded" and again.deals[0]["title"] == c.offer["title"] and again.deals[0]["escrowId"] == "e2"
        await again.close()
        await node.close()
    run(scenario)


def test_the_log_knows_when_something_was_sent_back_and_what_an_input_costs_on_average():
    """Read back from the log it has to come out as it was, to the day and the cent."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        offer = jws_decode_unverified(tok)[1]
        order = {"offer": tok, "producer": shop.did, "ctx": {}, "kind": PHYSICAL, "escrow": w.escrow.did, "reclaimableAt": 1.0}
        for who, status in ((alice, "refunded"), (w.person("bob", ["coffee"]), "refunded")):
            who.open_orders["e"] = dict(order)
            st.buyer_catches_up(who, {"op": "order_over", "id": "e", "status": status, "t": clock.now() - 2 * 86400.0})
        assert alice.memory.sent_back and list(alice.memory.sent_back.values())[0] == [clock.now() - 2 * 86400.0]
        assert alice.memory.done_with(offer) and alice.memory.producers[shop.did]["refunded"] == 1
        maker = w.maker("mill")
        maker.seller.stock["raw:coffee"], maker.seller.input_cost["raw:coffee"] = 10, 8.0
        st.seller_catches_up(maker.seller, {"op": "order_over", "id": "e", "status": "completed", "purpose": "input", "category": "raw:coffee", "units": 30, "unitPrice": 4.0,
                                            "t": clock.now()})
        assert maker.seller.stock["raw:coffee"] == 40 and maker.seller.input_cost["raw:coffee"] == 6.0       # (half of what it was, half of what is new)
    run(scenario)


# --------------------------------------------------------------------------- L2: carriers that hang


def test_a_carrier_that_hangs_costs_a_shop_one_wait_and_not_one_for_every_order():
    async def scenario(w):
        n = 6
        shop, alice = shop_of(w, inventory=n + 5), w.person("alice", ["coffee"], funds=5000.0)
        await w.up()
        await shop.produce("coffee")
        for _ in range(n):
            await pay_into_escrow(w, alice, await alice._negotiate(cand(shop.current_offers()[-1]), 40.0))
        await days(w, 3.4)
        ask, asked = w.escrow.client.send_message, []

        async def hangs(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] == "agora.track" and hanging:
                asked.append(url)
                await asyncio.sleep(3600)
            return await ask(url, msg, *a, **kw)
        w.escrow.client.send_message, w.escrow.patience_s, hanging = hangs, 0.1, [True]
        t = time.monotonic()
        assert await shop.follow_up_orders() == 0
        assert len(asked) == 1 and time.monotonic() - t < 0.5         # (and the escrow does not wait for longer than its patience: the limit is its own)
        hanging.clear()
        assert await shop.follow_up_orders() == n                    # the carrier is back: all of them
    run(scenario)


def test_an_escrow_waits_for_a_carrier_no_longer_than_its_patience_also_when_the_money_goes_back():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        eid = await pay_into_escrow(w, alice, await alice._negotiate(cand(tok), 40.0), tell=False)
        eid = eid if isinstance(eid, str) else next(iter(w.escrow.contracts))
        c = w.escrow.contracts[eid]
        c["locked_at"] = clock.now()                                 # the shop said that it was about to ship, and was not heard of again
        clock.get_clock().advance(w.escrow._reclaimable_at(c) - clock.now() + 60.0)
        ask = w.escrow.client.send_message

        async def hangs(url, msg, *a, **kw):
            if msg["parts"][0]["data"]["type"] == "agora.call-off":
                await asyncio.sleep(3600)
            return await ask(url, msg, *a, **kw)
        w.escrow.client.send_message, w.escrow.patience_s = hangs, 0.05
        t = time.monotonic()
        with pytest.raises(Exception, match=NO_WORD):
            await w.escrow._reclaim(eid)
        assert time.monotonic() - t < 1.0
    run(scenario)


# --------------------------------------------------------------------------- nobody noticed when these were gone


def test_no_snapshot_is_written_in_the_middle_of_what_the_principal_has_begun(tmp_path):
    async def scenario():
        for i, end in enumerate(("join", "loop", "close")):
            d = doc("consumer")
            d["agent"]["state_dir"] = f"st{i}"
            node = Node(parse_config(d, base_dir=tmp_path), max_ticks=0)
            node.open(st.load_or_create_identity(node.state_dir, with_principal=True), fake_services())

            async def quiet(*a, **kw):
                return None
            node.agent.bootstrap = node.announce = quiet
            written = []
            node.snapshot = lambda written=written: written.append(1)
            async with node.turn:                 # somebody has pressed a button, and it is being done
                await getattr(node, end)()
                assert written == [], end
            if end != "close":
                await getattr(node, end)()
                assert written == [1], end
                await node.close()
    asyncio.run(scenario())


def test_the_lists_for_those_who_send_too_much_have_an_end():
    s = ObjectStore()
    s.per_author["intent"] = 1
    clock.set_clock(clock.VirtualClock())
    for i in range(2100):
        k = KeyPair.from_seed(f"crowd {i}")
        for j in range(2):
            s.add(make_intent(k, consumer_url="http://x", text=f"t{j}", kind=PHYSICAL, category=f"c{i}", max_price=5.0, region="SG"))
    assert 1000 < len(s._crowds) <= 2000 and s.count("intent") <= 2100
