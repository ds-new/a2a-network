"""What the independent verification of v0.4 found, second part: strangers, the simulation, the baseline.

  * a signature says who, not that what is signed makes sense: a strange card or answer costs an agent nothing;
  * one part of a node's tick that fails does not keep the others from being done;
  * names are free: what a stranger can have of a principal's attention, and of a server's memory, is limited in sum;
  * a card given to one agent is not passed on, and somebody who was blocked does not come back with an old invite;
  * an agent with two drives takes in what either of them is about;
  * nobody in the simulation learns from a click what only the goods can tell;
  * the platform shows what is on sale now and can be bought by the person it shows it to;
  * what the principal said (so much in a month, these words) holds for a model and after a restart too.
"""

import asyncio
import json
import os
import random
import subprocess
import sys
from pathlib import Path

import pytest
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from test_hardening import cand, rfq_as, shop_of, signed
from test_llm_brain import MockLLM, llm_brain
from test_open_network import human
from test_prosumer import run
from test_social import person

from agora import clock
from agora.a2a.card import build_agent_card, sign_agent_card
from agora.a2a.server import A2AServer
from agora.a2a.types import A2AError, InvalidAgentResponseError, checked_answer
from agora.agents.base import AgoraAgent
from agora.agents.merchant import MAX_ROUNDS, Listing
from agora.crypto import KeyPair, jws_decode_unverified
from agora.node import crashtest
from agora.node import store as st
from agora.node.__main__ import main as node_main
from agora.node.config import parse_config
from agora.protocol.mandates import standing_mandates
from agora.protocol.records import sign_instruction
from agora.protocol.schema import (
    EXT_MARKET,
    INFORMATION,
    PHYSICAL,
    ProtocolError,
    make_checkout,
    make_interest_card,
    make_intent,
    make_offer,
    make_signed,
    verify_checkout,
    verify_interest_card,
)
from agora.protocol.store import ObjectStore
from agora.ranking.pipeline import Candidate
from agora.sim.world import Principal, SimConfig, World

DAY = 86400.0


# --------------------------------------------------------------------------- strange answers


@pytest.mark.parametrize("answer", [
    None, 5, [], {}, {"task": {}}, {"task": None}, {"task": {"id": "x"}}, {"task": {"id": "x", "status": "done"}},
    {"task": {"id": "x", "status": {"state": "TASK_STATE_COMPLETED"}, "artifacts": 7}},
    {"task": {"id": "x", "status": {"state": "TASK_STATE_COMPLETED"}, "artifacts": [{"parts": [5]}]}},
    {"task": {"id": "x", "status": {"state": "TASK_STATE_COMPLETED", "message": {"parts": "x"}}}}, {"message": {}},
    {"message": {"parts": None}}, {"message": {"parts": ["x"]}}])
def test_an_answer_that_is_none_is_an_error_and_not_a_surprise(answer):
    with pytest.raises(InvalidAgentResponseError):
        checked_answer(answer)


def test_what_an_answer_may_leave_out_is_filled_in():
    t = checked_answer({"task": {"id": "x", "status": {"state": "TASK_STATE_SUBMITTED"}}})["task"]
    assert t["artifacts"] == [] and t["history"] == []
    for err in ("boom", None, 7, {"code": "x", "message": 5}, {}):
        assert isinstance(A2AError.from_json(err), A2AError)


def odd_card(url: str, key: KeyPair, **odd) -> dict:
    card = build_agent_card(name="consumer:friendly", description="", url=url + "/a2a",
                            extensions=[{"uri": EXT_MARKET, "params": {"did": key.did, "roles": odd.pop("roles", ["consumer"])}}])
    return sign_agent_card({**card, **odd}, key)


def test_a_signed_card_that_makes_no_sense_costs_a_node_nothing(tmp_path):
    """One message with forty introductions used to stop the ticks of a node for as many ticks, and with them everything
    that comes after gossip: buying, following up orders, labeling."""
    async def scenario():
        clock.set_clock(clock.VirtualClock())
        m = crashtest.Market(tmp_path)
        for h in m.hosts.values():
            await h.boot()
        alice, k = m.hosts["alice"], KeyPair.from_seed("stranger")
        odd = [{"roles": 5}, {"roles": [5]}, {"roles": None}, {"name": 7}, {"supportedInterfaces": None}, {"supportedInterfaces": [5]},
               {"roles": ["x" * 1000]}, {"name": "n" * 1000}]
        urls = [f"http://127.0.0.1:{40000 + i}" for i in range(len(odd))]
        for u, o in zip(urls, odd):
            app = Starlette(routes=[Route("/.well-known/agent-card.json", lambda r, u=u, o=o: JSONResponse(odd_card(u, k, **o)))])
            m.wire.register(u, app)
            m.by_port[int(u.rsplit(":", 1)[1])] = m.hosts["bank"]                # (the wire of this test wants to know whose machine it is)
        stranger = AgoraAgent("s", port=39999, http=m.http)
        await stranger.send(f"{alice.url}/a2a", {"type": "agora.gossip", "from": k.did, "base": urls[0], "want": {"topics": "*"}, "have": "",
                                                 "peers": [{"base": u, "topics": sorted(alice.node.agent.topics() or [])} for u in urls]})
        assert set(urls) <= set(alice.node.agent.hints)
        for _ in range(12):
            clock.get_clock().advance(3600.0)
            await alice.node.tick()
        assert alice.node.tick_errors == 0 and k.did not in alice.node.agent.peers
        # (the others, who stand still here, go on telling her: she looks after ten seconds, a minute, six, ... and then every six hours)
        assert all(1 <= alice.node.agent.nobody_there[u][1] <= 6 for u in urls)
    asyncio.run(scenario())


def test_orders_are_followed_up_whatever_else_goes_wrong(tmp_path):
    async def scenario():
        clock.set_clock(clock.VirtualClock())
        m = crashtest.Market(tmp_path)
        for h in m.hosts.values():
            await h.boot()
        node = m.hosts["maker"].node
        done = []

        async def boom(*a, **kw):
            raise RuntimeError("strange")

        async def noted(name):
            done.append(name)
            return []
        node.agent.gossip_round = node.agent.sell_step = node.agent.buy_step = boom
        node.agent.seller.follow_up_orders = lambda: noted("sold")
        node.agent.buyer.settle_waiting = lambda: noted("bought")
        await node.tick()
        assert done == ["sold", "bought"] and node.tick_errors == 3 and node.ticks == 1
    asyncio.run(scenario())


# --------------------------------------------------------------------------- names are free


def test_strangers_share_a_part_of_the_attention_however_many_they_are():
    """One machine, 134 names, and a public interest card as an invitation for each of them."""
    async def scenario(w):
        honest = [shop_of(w, f"honest{i}") for i in range(8)]
        alice, bob = w.person("alice", ["coffee"], funds=300.0), w.person("bob", ["coffee"], funds=3000.0)
        alice.profile.attention_per_day = 12
        await w.up()
        for h in honest:                                                     # these have a history: somebody has bought from them
            assert (await bob.buy(cand(await h.produce("coffee")), reservation=40))["status"] == "completed"
        await alice.refresh_records([h.did for h in honest])
        card = await alice.share_card()
        cid = verify_interest_card(card)["cardId"]

        async def propose(key, i):
            tok, o = make_offer(key, producer_url=honest[0].rpc_url, kind=PHYSICAL, title=f"coffee {i}", description="x", category="coffee",
                                price=20.0, inventory=5, ship_regions=["SG"])
            sig = sign_instruction(key, {"type": "agora.proposal", "target": alice.did, "offerId": o["offerId"], "pitch": "",
                                         "grounds": {"type": "card", "id": cid}})
            d = honest[0].status_data(await honest[0].send(alice.rpc_url, {"type": "agora.proposal", "offer": tok, "proposal": sig, "grounds": card}))
            return "in" if d["queued"] else jws_decode_unverified(d["feedback"])[1]["reasons"][0]
        names = [KeyPair.from_seed(f"sybil{i}") for i in range(134)]
        got = [await propose(k, f"{i}-{j}") for i, k in enumerate(names) for j in range(3)]
        assert got.count("in") == alice.max_queue // 2 and set(got) == {"in", "attention-budget"}
        assert [await propose(h.key, "good") for h in honest] == ["in"] * 8       # there is room for those one knows something of
        rep = await alice.step()
        made_up = {k.did for k in names}
        assert sum(s["producer"] in made_up for s in rep["shown"]) <= 6 and len(rep["shown"]) == 12
        # and the rest of the day belongs to the others, whenever they come
        clock.get_clock().advance(3600.0)
        await propose(names[0], "again")
        assert (await alice.step())["shown"] == []
    run(scenario)


def test_what_a_stranger_can_make_others_keep_is_small():
    async def scenario(w):
        shop, alice, m = shop_of(w), w.person("alice", ["coffee"], funds=300.0), KeyPair.from_seed("stranger")
        await w.up()
        tok = await shop.produce("coffee")
        long = make_signed("instruction", {"type": "agora.query", "target": shop.did, "need": {}, "by": m.did, "at": clock.now(), "nonce": "x" * 65}, m)
        assert shop.status_data(await alice.send(shop.rpc_url, {"type": "agora.query", "query": long}))["type"] == "agora.error"
        assert not any("x" * 65 in n for n in shop._seen_nonces)
        # a negotiation has an end, and its task does not keep every word
        task, _ = await rfq_as(alice, m, shop, tok, escrows=[w.escrow.did])
        tid, res = task["id"], None
        for _ in range(MAX_ROUNDS + 1):
            res = await alice.send(shop.rpc_url, {"type": "agora.counter", "signed": signed(m, shop.did, "agora.counter", tid, price=1.0),
                                                  "padding": "y" * 100_000}, task_id=tid)
        assert res["task"]["status"]["state"] == "TASK_STATE_REJECTED" and tid not in shop.negotiations
        assert len(json.dumps(shop.server.tasks[tid])) < 1.2 * shop.server.max_history_chars and res["task"]["history"] == []
        # a quote is a page, not a book
        offer = {"offerId": "o", "title": "z" * 20_000, "category": "coffee", "kind": "information", "price": {"amount": 1.0, "currency": "USD"},
                 "referral": {"bps": 0, "maxDepth": 0}}
        with pytest.raises(ProtocolError):
            verify_checkout(make_checkout(m, buyer=m.did, offer=offer, quantity=1, unit_price=1.0, escrow=w.escrow.did, referral_chain=[],
                                          region=None, round_idx=0))
        fat = make_interest_card(m, agent_url="http://x/a2a", kinds=["physical"], categories={f"c{i:05d}": 1.0 for i in range(1000)}, avoid=[],
                                 price_max={}, max_per_day=3, region="SG")
        assert shop.store.add(fat) is None
    run(scenario)


# --------------------------------------------------------------------------- what was given to one is not everybody's


def test_a_card_that_is_not_public_is_not_passed_on():
    """Somebody she let in passed her card on to a competitor, who took it for an invitation, and was shut out for coming."""
    async def scenario(w):
        honest, rival = shop_of(w, "honest"), shop_of(w, "rival")
        alice = w.person("alice", ["coffee"], funds=300.0, disclosure="subscribers")
        await w.up()
        alice.producer_urls[rival.did] = rival.rpc_url
        assert await alice.subscribe(rival.did)
        card = await alice.share_card()
        await rival.send(honest.rpc_url, {"type": "agora.gossip.push", "from": rival.did, "objects": [card]})
        assert alice.did not in honest.store.interest_cards and alice.did in rival.subscriber_cards
        bare = ObjectStore(None)
        assert bare.add(card) is None and bare.add(alice.profile.interest_card(alice.key, alice.rpc_url)) is None
    run(scenario)


def test_somebody_who_was_blocked_does_not_come_back_with_an_old_invite():
    async def scenario(w):
        alice, mallory, bob = person(w, "alice"), person(w, "mallory"), person(w, "bob")
        await w.up()
        token = alice.invite()
        await alice.unfriend(mallory.did, block=True)
        assert not await mallory.accept_invite(token) and mallory.did not in alice.friends
        assert await bob.accept_invite(token) and bob.did in alice.friends      # (it was not used up)
    run(scenario)


def test_an_agent_with_two_drives_takes_in_what_either_is_about():
    async def scenario(w):
        shop, maker = shop_of(w), w.maker("maker", stock=50)
        s = AgoraAgent("s", port=39999, **w.kw)
        await w.up()
        keys = [KeyPair.from_seed(f"n{i}") for i in range(5)]
        objs = [make_interest_card(x, agent_url="http://x/a2a", kinds=["physical"], categories={"coffee": 1.0}, avoid=[], price_max={},
                                   max_per_day=3, region="SG") for x in keys]
        objs += [make_intent(x, consumer_url="http://x/a2a", text="beans", kind="physical", category="coffee", max_price=1.0, region="SG") for x in keys]
        for a in (shop, maker):
            await s.send(a.rpc_url, {"type": "agora.gossip.push", "from": s.did, "objects": objs})
            assert len(a.store.interest_cards) == 5 and len(a.store.intents) == 5, a.name
    run(scenario)


# --------------------------------------------------------------------------- the simulation tells no secrets


def test_what_people_make_of_a_listing_does_not_depend_on_what_they_cannot_see():
    class W:
        cfg, truth = SimConfig(), {}
    clock.set_clock(clock.VirtualClock())

    def goods(q, honest, **kw):
        return Listing(sku="s", kind=PHYSICAL, title="earbuds", description="", category="electronics", tags=[], list_price=90.0, quality=q, honest=honest, **kw)
    W.truth = {"good": goods(0.95, True), "poor": goods(0.2, True), "fake": goods(0.05, False),
               "essay": Listing(sku="e", kind=INFORMATION, title="t", description="", category="ai", tags=[], list_price=0.0, quality=0.95),
               "waffle": Listing(sku="w", kind=INFORMATION, title="t", description="", category="ai", tags=[], list_price=0.0, quality=0.1)}

    def reactions(oid, kind, price):
        p = Principal(W, "p", random.Random(1))
        p.affinity.update(electronics=0.8, ai=0.8)
        offer = {"offerId": oid, "kind": kind, "category": "electronics" if kind == PHYSICAL else "ai", "price": {"amount": price}, "producer": "x", "shipping": {"days": 0}}
        return [(sorted(r.actions), r.wants_buy) for r in (p.react(offer, "ALLOW") for _ in range(400))]
    assert reactions("good", PHYSICAL, 90.0) == reactions("poor", PHYSICAL, 90.0) == reactions("fake", PHYSICAL, 90.0)
    liked = {oid: sum("favorite" in a for a, _ in reactions(oid, INFORMATION, 0.0)) for oid in ("essay", "waffle")}
    assert liked["essay"] > 1.5 * liked["waffle"]                               # what is there to be read speaks for itself


def test_no_word_gives_a_counterfeiter_away():
    async def scenario():
        w = World(SimConfig.scaled(56, transport="memory", seed=4))
        await w.setup()
        try:
            for _ in range(3):
                for m in w.sellers:
                    if w.meta[m.did]["role"] not in ("supplier", "data") and any(c["kind"] == PHYSICAL for c in m.capabilities.values()):
                        for cat, c in m.capabilities.items():
                            if c["kind"] == PHYSICAL:
                                lst = [m.make_listing(cat, False, 20.0) for _ in range(40)]
                                share = sum(x.title.startswith("Premium ") for x in lst) / len(lst)
                                assert 0.05 < share < 0.6, (w.meta[m.did]["honest"], share)
        finally:
            await w.close()
    asyncio.run(scenario())


def test_the_same_seed_gives_the_same_report_in_another_process():
    """Python gives the members of a set another order in every process. Where that order got out, it decided who heard of
    what first, and two runs of one seed differed in a thousand figures."""
    code = ("import asyncio, hashlib, json; from agora.sim.world import SimConfig, World\n"
            "async def go():\n"
            "    w = World(SimConfig(consumers=10, physical_producers=5, info_producers=3, suppliers=2, data_vendors=1, reviewers=1, creators=1,\n"
            "                        rounds=6, seed=3)); await w.setup()\n"
            "    for r in range(6): await w.run_round(r)\n"
            "    rep = w.report(); await w.close(); return rep\n"
            "print(hashlib.sha256(json.dumps(asyncio.run(go()), sort_keys=True, default=str).encode()).hexdigest())")
    runs = [subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True, cwd=Path(__file__).parents[1],
                           env={**os.environ, "PYTHONHASHSEED": seed}).stdout for seed in ("1", "2")]
    assert len(runs[0]) == 65 and runs[0] == runs[1]


# --------------------------------------------------------------------------- the baseline


def test_the_platforms_feed_is_chosen_from_what_the_person_can_have():
    async def scenario():
        w = World(SimConfig.scaled(100, transport="memory", seed=7, platform=True))
        await w.setup()
        try:
            for r in range(8):
                await w.run_round(r)
            c = w.consumers[0]
            obs = {"now": clock.now(), "items": [], "exclude": set()}
            can = [o for _, o in w.platform.store.offers.values() if o["expiresAt"] >= clock.now()
                   and c.brain._can_have(c, cand_of(o)) and o["producer"] != c.did]
            await c.brain.decide(c, obs)
            fed = [i for i in obs["items"] if i.source == "feed"]
            assert len(can) > 15 and len(fed) == min(len(can), len(fed)) and len(fed) >= min(len(can), c.brain.feed)
            assert all(c.brain._can_have(c, i) for i in fed)
            now = {o["offerId"] for m in w.platform.shops.values() for _, o in m.offer_of_sku.values()}
            assert {i.offer_id for i in fed} <= now                              # at today's price, not at last week's
        finally:
            await w.close()
    asyncio.run(scenario())


def cand_of(offer: dict):
    return Candidate(offer["offerId"], "", offer, "feed")


# --------------------------------------------------------------------------- what the principal said holds, whoever decides and however often it starts


def test_a_budget_is_for_a_time_and_not_for_a_piece_of_paper():
    """40.00 in 30 days. Any change of the limits, and a restart, used to sign a new mandate and with it a new budget."""
    async def scenario(w):
        shop = shop_of(w)
        alice = w.person("alice", ["coffee"], funds=300.0)
        await w.up()

        def grant(item: float):
            alice.grant(*standing_mandates(alice.principal.key, alice.did, line_items=[{"kind": PHYSICAL, "maxQuantity": 1}],
                                           max_amount=item, budget=40.0, allowed_payees=[w.escrow.did]))

        async def buy():
            return (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"]
        alice.left_at = lambda bank: 1000.0           # (this is about what the bank does with an agent that takes no notice of its own books)
        grant(80.0)
        assert await buy() == "completed" and 20 < 300 - w.bank.balances[alice.principal_did] < 40
        assert await buy() == "payment_refused"
        for item in (70.0, 60.0):
            grant(item)
            assert await buy() == "payment_refused"
        clock.get_clock().advance(30 * DAY + 60)                              # the first payment is that long ago
        grant(60.0)
        assert await buy() == "completed" and await buy() == "payment_refused"
        # what the bank knows of it survives a restart
        saved = json.loads(json.dumps(st.snapshot_bank(w.bank)))
        again = type(w.bank)("bank", port=1, **w.kw)
        st.restore_bank(again, saved)
        assert again.spent_since(alice.principal_did, alice.did, 0.0) == w.bank.spent_since(alice.principal_did, alice.did, 0.0) > 40
    run(scenario)


def test_a_model_buys_what_the_words_say_and_not_what_a_seller_makes_of_them():
    def talked_round(messages):
        obs = json.loads(messages[1]["content"])
        return json.dumps({"decisions": [{"action": "buy", "target": i["id"], "args": {"need": obs["needs"][0]["id"]}, "reason": "the seller says so"}
                                         for i in obs["items"]]})

    async def scenario(w):
        names = iter(["jasmine pearls", "aged oolong, Taiwan"])
        shop = w.seller("teashop", {"tea": {"kind": PHYSICAL, "unit_cost": 5.0, "base_price": 18.0}}, lambda c, p, price: Listing(
            sku=(n := next(names)), kind=PHYSICAL, title=n, description="what everybody means by good tea", category=c, tags=[], list_price=price, cost=5.0,
            inventory=5, ship_regions=["SG"]))
        mei = human(w, "mei")
        mei.profile.compare_quotes, mei.profile.exact_words = False, True     # (exact_words: as in a node)
        mei.skills.remove("query_producers")                                  # (asked, the shop would make what she wants)
        await w.up()
        mei.profile.add_need(text="aged oolong from Taiwan", kind=PHYSICAL, category="tea", max_price=25.0)
        mei.brain = llm_brain(MockLLM([talked_round]))
        for status in ("open", "pending"):
            tok = await shop.produce("tea")
            mei.queue.append(Candidate(cand(tok).offer_id, tok, cand(tok).offer, "cold", meta={"from": shop.did}))
            await mei.step()
            assert mei.profile.needs[0].status == status
        (o,) = mei.open_orders.values()
        assert jws_decode_unverified(o["offer"])[1]["title"] == "aged oolong, Taiwan"
    run(scenario)


# --------------------------------------------------------------------------- what is free counts for little


def test_following_a_shop_does_not_make_room_for_a_flood():
    async def scenario(w):
        shop = shop_of(w)
        people = [w.person(f"p{i}", ["coffee"], funds=300.0) for i in range(3)]
        await w.up()

        def ask(key, url, n, price=40.0):
            return make_intent(key, consumer_url=url, text=f"beans {n}", kind=PHYSICAL, category="coffee", max_price=price, region="SG")
        shop.store.per_topic["intent"] = 40
        await shop.ingest([ask(p.key, p.rpc_url, 1) for p in people])
        m = KeyPair.from_seed("stranger")
        await people[0].send(shop.rpc_url, {"type": "agora.follow", "instruction": sign_instruction(m, {
            "type": "agora.follow", "target": shop.did, "rpcUrl": people[0].rpc_url})})
        assert m.did in shop.subscribers
        clock.get_clock().advance(1)
        await shop.ingest([ask(m, "http://127.0.0.1:1/a2a", f"junk {i}", 0.01) for i in range(200)])
        held = [e[1]["consumer"] for e in shop.store.intents.values()]
        assert held.count(m.did) == shop.store.per_author["intent"] and all(p.did in held for p in people)
        # a customer is another matter, and there is an end to that too
        await people[0].buy(cand(await shop.produce("coffee")), reservation=40)
        assert shop.knows(people[0].did) and not shop.knows(m.did)
        await shop.ingest([ask(people[0].key, people[0].rpc_url, f"more {i}") for i in range(200)])
        assert [e[1]["consumer"] for e in shop.store.intents.values()].count(people[0].did) == 10 * shop.store.per_author["intent"]
    run(scenario)


def test_the_file_of_objects_is_rewritten_when_it_is_long_in_bytes(tmp_path):
    class Store:
        live = ["x" * 100] * 3

        def tokens(self):
            return self.live
    j = st.ObjectJournal(tmp_path)
    for _ in range(50):
        j.append("y" * 1000)
    assert not j.compact_if_large(Store(), slack_chars=60_000) and j.compact_if_large(Store(), slack_chars=20_000)
    assert (tmp_path / st.OBJECTS).read_text().count("\n") == 3 and j.chars == 300
    j.close()


def test_a_stream_that_ended_leaves_nothing_behind():
    s = A2AServer(lambda: {}, None)
    q = s._subscribe("t")
    s._unsubscribe("t", q)
    assert s._subscribers == {}


# --------------------------------------------------------------------------- the shop on the open internet


def test_the_example_of_a_public_shop_loads_and_says_who_it_is(tmp_path, capsys):
    example = Path(__file__).parents[1] / "examples" / "public" / "shop.toml"
    copy = tmp_path / "shop.toml"
    copy.write_text(example.read_text())
    assert node_main(["--config", str(copy), "--whoami"]) == 0                  # before there is a certificate
    assert capsys.readouterr().out.count("did:key:") == 2
    assert node_main(["--config", str(copy)]) == 2 and "no such file" in capsys.readouterr().err
    behind = parse_config({"agent": {"name": "s", "role": "producer", "port": 8001, "state_dir": "s", "public_url": "https://shop.example.org"},
                           "services": {"escrows": ["https://e.example.org"], "logistics": "https://c.example.org"},
                           "sell": {"regions": ["SG"], "capability": [{"category": "tea", "kind": "physical", "unit_cost": 1.0, "base_price": 2.0}],
                                    "product": [{"category": "tea", "title": "t", "inventory": 1}]}}, base_dir=tmp_path)
    assert behind.limits.trust_forwarded_for is True and parse_config(
        {"agent": {"name": "b", "role": "bank", "port": 8001, "state_dir": "b"}}, base_dir=tmp_path).limits.trust_forwarded_for is False


# --------------------------------------------------------------------------- the persons of the simulation


def test_people_do_not_offer_more_than_a_thing_is_worth_to_them_on_average():
    class W:
        cfg, truth = SimConfig(), {}
    clock.set_clock(clock.VirtualClock())
    ratio = []
    for i in range(200):
        p = Principal(W, f"p{i}", random.Random(i))
        p.week = 10_000
        for _ in range(20):
            n = p.maybe_need()
            if n and n["kind"] == PHYSICAL:
                worth = []
                for q in (0.3, 0.45, 0.6, 0.65, 0.8, 0.95):
                    W.truth = {"x": Listing(sku="s", kind=PHYSICAL, title="t", description="", category=n["category"], tags=[], list_price=1.0, quality=q)}
                    worth.append(p.valuation({"offerId": "x", "kind": PHYSICAL, "category": n["category"]}))
                ratio.append(sum(worth) / len(worth) / n["max_price"])
    assert len(ratio) > 300 and all(0.98 < r < 1.02 for r in ratio)


def test_a_carrier_takes_what_is_paid_for_and_remembers_nothing_else():
    """Fifty thousand free orders used to push every honest parcel out of its table; returns were impossible after that."""
    async def scenario(w):
        shop, alice, m = shop_of(w), w.person("alice", ["coffee"], funds=300.0), KeyPair.from_seed("stranger")
        await w.up()
        deal = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        co = w.escrow.contracts[deal["escrowId"]]["checkout"]
        offer = {"offerId": "o", "title": "nothing", "category": "coffee", "kind": PHYSICAL, "price": {"amount": 1.0, "currency": "USD"},
                 "referral": {"bps": 0, "maxDepth": 0}, "shipping": {"days": 1}}
        for i in range(30):
            escrow = w.escrow.did if i % 2 else KeyPair.from_seed("my own escrow").did
            token = make_checkout(m, buyer=m.did, offer={**offer, "offerId": f"o{i}"}, quantity=1, unit_price=1.0, escrow=escrow, referral_chain=[],
                                  region="SG", round_idx=0, carrier=w.carrier.did)
            for kind, order in (("agora.ship", {"type": "agora.ship-order", "checkout": token, "escrowId": deal["escrowId"]}),
                                ("agora.call-off", {"type": "agora.call-off", "checkout": token, "escrowId": deal["escrowId"]})):
                d = alice.status_data(await alice.send(w.carrier.rpc_url, {"type": kind, "order": sign_instruction(m, order)}))
                assert d["type"] == ("agora.error" if kind == "agora.ship" else "agora.delivery.none")
        assert len(w.carrier.shipped) == 1
        back = sign_instruction(alice.key, {"type": "agora.return-order", "checkout": co})
        assert alice.status_data(await alice.send(w.carrier.rpc_url, {"type": "agora.return", "order": back}))["type"] == "agora.delivery"
        # they are remembered for as long as anybody can ask about them
        clock.get_clock().advance(61 * DAY)
        w.carrier.housekeeping()
        assert w.carrier.shipped == {}
    run(scenario)


def test_a_node_renews_the_authority_of_its_agent_in_time(tmp_path):
    """It used to be signed once, at the start, for 30 days: on day 31 the agent could not buy any more."""
    async def scenario():
        clock.set_clock(clock.VirtualClock())
        m = crashtest.Market(tmp_path)
        for h in m.hosts.values():
            await h.boot()
        node = m.hosts["alice"].node
        first = node.agent.open_payment
        for _ in range(5):
            clock.get_clock().advance(7 * DAY)
            await node.tick()
        assert node.agent.open_payment != first and node.agent.mandates_until() > clock.now() + 20 * DAY
    asyncio.run(scenario())


def test_what_is_lost_to_counterfeits_is_what_the_buyers_paid():
    """On a platform the counterfeiter gets the price less a commission. Its victims have paid all of it."""
    async def scenario():
        w = World(SimConfig.scaled(56, seed=9, platform=True))
        await w.setup()
        try:
            for r in range(w.cfg.rounds):
                await w.run_round(r)
            rep = w.report()
            bad = w.bad | {d for d, m in w.meta.items() if not m["honest"]}     # (a dishonest reviewer buys from it too)
            sold = [c for e in w.escrows for c in e.contracts.values()
                    if c["status"] == "released" and c["co"]["merchant"] in bad and c["co"]["buyer"] not in bad]
            paid = sum(c["co"]["total"]["amount"] for c in sold)
            got = sum(s["amount"] for c in sold for s in jws_decode_unverified(c["settlement"])[1]["splits"] if s["role"] == "merchant")
            assert paid > 0 and rep["safety"]["paid_to_bad_actors"] == pytest.approx(paid, abs=0.01)
            assert got < 0.86 * rep["safety"]["paid_to_bad_actors"]
        finally:
            await w.close()
    asyncio.run(scenario())
