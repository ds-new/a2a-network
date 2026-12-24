"""v0.5: what others ask for, from the seller's side.

A seller answers a request with the thing that was asked for, or not at all: by what a model made of the words if it has one, else by the words
themselves. What it has nothing for is shown to its principal, who may have it after all; and then whoever asked is told at once."""

import asyncio
import json

import httpx
import pytest
from test_hardening import shop_of
from test_news_at_the_door import beans, essay
from test_node import doc, fake_services
from test_prosumer import run
from test_reading import Model, verdicts

from agora import clock
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, jws_decode_unverified
from agora.llm import LLMUnavailable
from agora.mind.reading import Reader
from agora.node import store as st
from agora.node.config import ConfigError, parse_config
from agora.node.page import sellers_view
from agora.node.runtime import Node, build_agent
from agora.protocol.schema import INFORMATION, PHYSICAL, make_intent, wording

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


async def asked(w, text, *, most=40.0, things=("oolong", "jasmine pearls"), **kw):
    """A shop with several things of one category, and a request that has just reached it."""
    shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0, browse=False)
    await w.up()
    for i, t in enumerate(things):
        await shop.publish(beans(20.0 + i, 8.0, sku=f"s{i}", title=t))
    shop.make_listing = None
    need = alice.profile.add_need(text=text, kind=PHYSICAL, category="coffee", max_price=most, **kw)
    return shop, alice, need


def titles(alice):
    return [c.offer["title"] for c in alice.queue]


# ------------------------------------------------------------------------------------------------ by words


def test_a_request_is_answered_with_what_has_most_of_its_words():
    async def scenario(w):
        shop, alice, need = await asked(w, "jasmine pearls, please")
        await shop.on_new_object("intent", (await intent(alice, need, shop))[1])
        assert titles(alice) == ["jasmine pearls"] and alice.queue[0].source == "intent"
        await shop.step()
        assert titles(alice) == ["jasmine pearls"]                                   # answered once
    run(scenario)


async def intent(alice, need, shop):
    token = make_intent(alice.key, consumer_url=alice.rpc_url, text=need.text, kind=need.kind, category=need.category, max_price=need.max_price, quantity=need.quantity, region="SG")
    need.intent_token = token
    await alice.ingest([token])
    got = shop.store.add(token)
    return token, got[1] if got else None


def test_who_can_choose_what_to_have_does_not_answer_with_something_else():
    async def scenario(w):
        shop, alice, need = await asked(w, "darjeeling")
        shop.makes_to_wish = True                    # (a node: it has things to make by their name)
        _, it = await intent(alice, need, shop)
        await shop.on_new_object("intent", it)
        await shop.step()
        assert alice.queue == [] and [r["text"] for r in shop.unanswered()] == ["darjeeling"] and it["intentId"] not in shop.answered_intents
        await shop.publish(beans(25.0, 8.0, sku="s9", title="Darjeeling, first flush"))
        await shop.step()
        assert titles(alice) == ["Darjeeling, first flush"] and shop.unanswered() == []
    run(scenario)


def test_what_would_be_too_dear_is_answered_with_a_price_for_the_one_who_asks():
    async def scenario(w):
        shop, alice, need = await asked(w, "oolong", most=16.0, things=("oolong",))
        _, it = await intent(alice, need, shop)
        await shop.on_new_object("intent", it)
        (c,) = alice.queue
        assert c.offer["for"] == alice.did and 12.6 <= c.offer["price"]["amount"] <= 13.06 and shop.count("private_prices") == 1          # (9.20 + 16) / 2, and a little
        shop2, bob, need = await asked(w, "oolong", most=9.0, things=("oolong",))       # under what it has to bring in
        _, it = await intent(bob, need, shop2)
        assert shop2.answer_to(it) is None
    run(scenario)


# ------------------------------------------------------------------------------------------------ by a model that reads


def test_a_seller_that_reads_answers_with_what_was_asked_for_and_asks_the_model_once():
    async def scenario(w):
        shop, alice, need = await asked(w, "a tea that smells of flowers", things=("oolong", "jasmine pearls", "house blend"))
        m = Model(verdicts(**{"jasmine pearls": "fits", "house blend": "open"}))
        shop.text_reader = Reader(m)
        _, it = await intent(alice, need, shop)
        await shop.on_new_object("intent", it)
        assert alice.queue == [] and m.asked == []                                    # what has come in is read together, with the next round
        for _ in range(3):
            await shop.step()
        assert titles(alice) == ["jasmine pearls"] and len(m.asked) == 1 and [r["asks"] for r in m.asked[0]["requests"]] == ["a tea that smells of flowers"]
        assert "maxPrice" not in json.dumps(m.asked[0]) and alice.did not in json.dumps(m.asked[0])          # (who asks, and up to what price, is nothing to read)
    run(scenario)


def test_a_seller_that_reads_and_has_nothing_leaves_them_in_peace():
    async def scenario(w):
        shop, alice, need = await asked(w, "a tea that smells of flowers", things=("oolong", "house blend"))
        shop.text_reader = Reader(Model(verdicts()))
        _, it = await intent(alice, need, shop)
        await shop.step()
        assert alice.queue == [] and shop.count("proposals") == 0 and [r["intentId"] for r in shop.unanswered()] == [it["intentId"]]
        # what the principal adds is read with the next round, and answers it
        shop.text_reader = Reader(Model(verdicts(rosebuds="fits")))
        await shop.publish(beans(25.0, 8.0, sku="s9", title="rosebuds"))
        await shop.step()
        assert titles(alice) == ["rosebuds"]
    run(scenario)


def test_without_an_answer_of_the_model_words_decide_and_a_request_for_the_category_needs_no_model():
    async def scenario(w):
        shop, alice, need = await asked(w, "jasmine pearls")
        m = Model(lambda obs, n: LLMUnavailable("down"))
        shop.text_reader = Reader(m)
        await intent(alice, need, shop)
        await shop.step()
        assert titles(alice) == ["jasmine pearls"] and shop.count("reader_failed") == 1
        shop2, bob, any_ = await asked(w, "coffee")
        shop2.text_reader = Reader(m2 := Model(verdicts()))
        _, it = await intent(bob, any_, shop2)
        await shop2.step()
        assert len(bob.queue) == 1 and m2.asked == []
    run(scenario)


def test_strangers_who_invent_requests_use_up_half_of_the_days_questions_at_most():
    """... a quarter of them to read what they ask for and a quarter to be asked what to make for them (v0.7), and they do not keep a customer
    waiting for longer than until the next one."""
    async def scenario(w):
        shop, alice, need = await asked(w, "jasmine pearls", things=("oolong", "jasmine pearls"))
        m = Model(verdicts(**{"jasmine pearls": "fits"}))
        shop.text_reader, shop.makes_to_wish = (reader := Reader(m, calls_per_day=16)), True
        clock.get_clock().advance(DAY - clock.now() % DAY)
        await shop.publish(beans(25.0, 8.0, sku="again", title="jasmine pearls"))
        n, at, others = 0, None, []
        for half in range(48):
            for _ in range(20):                                     # forty an hour, each with a name of his own
                n += 1
                shop.store.add(make_intent(KeyPair.from_seed(f"stranger-{n}"), consumer_url="http://127.0.0.1:9/a2a", text=f"something else, number {n}", kind=PHYSICAL, category="coffee", max_price=40.0, region="SG"))
            if half == 20:
                shop.customers.add(alice.did)
                _, it = await intent(alice, need, shop)
                at = len(m.asked)
            await shop.read_requests()
            others.append(len(m.asked))
            assert reader.counts and reader._calls[1] == len(m.asked)
            clock.get_clock().advance(1800)
        assert [others[i] for i in (0, 1, 23, 47)] == [1, 1, 2, 3], others                     # a quarter of what there is by then, at any time of the day
        assert reader._for_others == others[-1] and reader._for_making == 0                    # (the other quarter is for what is to be made for them)
        assert any(r["asks"] == "jasmine pearls" for r in m.asked[at]["requests"]) and len(m.asked[at]["requests"]) == 12
        assert (it["intentId"], wording(shop.active_offer_tokens()[-1][1])) in shop.answers
    run(scenario)


def test_only_what_could_be_a_deal_is_read():
    async def scenario(w):
        shop, alice, need = await asked(w, "a tea that smells of flowers", most=5.0)                    # less than either has to bring in
        shop.text_reader = Reader(m := Model(verdicts()))
        await intent(alice, need, shop)
        await shop.step()
        assert m.asked == [] and shop.unanswered() != []
    run(scenario)


# ------------------------------------------------------------------------------------------------ the principal has it


def test_what_the_principal_puts_on_offer_for_somebody_reaches_them_at_once():
    async def scenario(w):
        shop, alice, need = await asked(w, "a left-handed grinder", things=("oolong",))
        _, it = await intent(alice, need, shop)
        await shop.put_on_offer(beans(35.0, 20.0, sku="g", title="grinder for the other hand"), it["intentId"])
        assert titles(alice) == ["grinder for the other hand"] and alice.queue[0].source == "intent"
        await shop.put_on_offer(essay(3.0, category="coffee"), "nobody asked this")                         # for nobody in particular
        assert len(alice.queue) == 1 and len(shop.active_offer_tokens()) == 3
    run(scenario)


def node(tmp_path, kind="prosumer", **sell):
    d = doc(kind)
    d["sell"] = {**d["sell"], **sell}
    cfg = parse_config(d, base_dir=tmp_path)
    n = Node(cfg, http=httpx.AsyncClient())
    n.token = "t" * 40
    n.agent = build_agent(cfg, identity=st.load_or_create_identity(n.state_dir, with_principal=True), services=fake_services())
    n._first_start()
    return n


def test_from_the_page_something_new_can_be_put_on_offer_also_for_somebody_who_asks(tmp_path):
    async def scenario():
        n = node(tmp_path)
        seller = getattr(n.agent, "seller", n.agent)
        them = KeyPair.from_seed("them")
        ask = make_intent(them, consumer_url="http://127.0.0.1:9/a2a", text="a <b>left-handed</b> grinder", kind=PHYSICAL, category="coffee", max_price=40.0, region="SG", quantity=1)
        seller.store.add(ask)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            s = (await c.get("/local/state")).json()
            (wanted,) = s["wanted"]
            assert wanted["text"] == "a <b>left-handed</b> grinder" and wanted["maxPrice"] == 40.0 and s["sells"]["coffee"] == PHYSICAL
            r = await c.post("/local/offer", json={"category": "coffee", "title": "Left-handed grinder", "description": "steel burrs", "price": 35, "pieces": 3, "least": 30, "for": wanted["request"]})
            assert r.status_code == 201 and r.json()["offer"]["inventory"] == 3 and r.json()["offer"]["price"] == 35.0
            s = (await c.get("/local/state")).json()
            assert s["wanted"] == [] and "Left-handed grinder" in [o["title"] for o in s["offers"]]
            assert seller.count("proposals") == 1
            lst = next(x for x in seller.listings.values() if x.title == "Left-handed grinder")
            assert lst.least == 30.0 < seller.lowest_price(lst) <= 31.8 and lst.ship_regions
            for wrong, what in (({"title": ""}, "title"), ({"title": "x" * 300}, "title"), ({"price": 0}, "price"), ({"price": "many"}, "price"), ({"pieces": 0}, "pieces"), ({"pieces": 1.5}, "pieces"),
                                ({"least": 99}, "least"), ({"description": "x" * 3000}, "description"), ({"category": "cars"}, "category")):
                r = await c.post("/local/offer", json={"category": "coffee", "title": "Mug", "price": 9, "pieces": 1, **wrong})
                assert r.status_code == 400 and what in r.json()["error"], (wrong, r.json())
        await n.http.aclose()
        again = json.loads(json.dumps(st.snapshot_seller(seller), default=st._jsonable))
        assert any(x["title"] == "Left-handed grinder" for x in again["listings"].values() if isinstance(x, dict)) or "Left-handed grinder" in json.dumps(again)
    asyncio.run(scenario())


def test_who_sells_by_hand_only_needs_no_product_in_the_settings(tmp_path):
    """Somebody who has things to sell now and then, and nothing that is made again and again: they put on offer what they have, and the agent makes up nothing."""
    d = doc()
    d["sell"]["capability"].append({"category": "old books", "kind": "physical", "unit_cost": 1.0, "base_price": 5.0})
    with pytest.raises(ConfigError, match="old books.*by hand"):
        parse_config(d)
    d["principal"] = {"mode": "human"}

    async def scenario():
        n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
        n.open({"agent_seed": "a" * 64, "principal_seed": "b" * 64}, fake_services())
        s = n.agent.seller
        card = jws_decode_unverified(s.capability_card())[1]["categories"]
        assert (card["old books"]["madeToOrder"], card["coffee"]["madeToOrder"]) == (False, True)
        s.stock["raw:coffee"] = 100
        for text, cat, most in (("old books", "old books", 9.0), ("beans", "coffee", 35.0)):
            s.store.add(make_intent(KeyPair.from_seed("ann"), consumer_url="http://a/a2a", text=text, kind=PHYSICAL, category=cat, max_price=most, quantity=1, region="SG"))
        s.propose = lambda *a, **kw: asyncio.sleep(0, True)
        for _ in range(5):
            await s.step()
        assert {x.category for x in s.listings.values()} == {"coffee"} and await s.produce("old books") is None
        got = await s.answer_query({"by": "did:key:x", "need": {"text": "old books", "category": "old books", "kind": "physical", "maxPrice": 9.0}, "region": "SG"})
        view = sellers_view(s)
        assert got == [] and view["makes"] == ["coffee"] and [w["text"] for w in view["wanted"]] == ["old books"]
        await n.close()
    asyncio.run(scenario())


def test_an_article_to_read_from_the_page(tmp_path):
    async def scenario():
        d = {"agent": {"name": "writer", "role": "producer", "port": 1, "state_dir": "w"}, "services": doc("prosumer")["services"],
             "sell": {"capability": [{"category": "travel", "kind": "information", "base_price": 3.0, "unit_cost": 0.0}], "product": [{"category": "travel", "title": "Lisbon", "content": "..."}]}}
        cfg = parse_config(d, base_dir=tmp_path)
        n = Node(cfg, http=httpx.AsyncClient())
        n.token = "t" * 40
        n.agent = build_agent(cfg, identity=st.load_or_create_identity(n.state_dir, with_principal=True), services=fake_services())
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            r = await c.post("/local/offer", json={"category": "travel", "title": "Porto in two days", "price": 4, "content": "First, the bridge."})
            assert r.status_code == 201, r.json()
            r = await c.post("/local/offer", json={"category": "travel", "title": "Faro", "price": 0, "content": "The beach."})
            assert r.status_code == 201
            assert (await c.post("/local/offer", json={"category": "travel", "title": "Braga", "price": 4})).status_code == 400       # nothing to read
        paid, free = [p for _, p in n.agent.active_offer_tokens()][-2:]
        assert "content" not in paid and paid["contentHash"] and paid["teaser"] == "Porto in two days" and free["content"] == "The beach."
        await n.http.aclose()
    asyncio.run(scenario())


def test_what_is_wanted_leaves_out_what_is_none_of_our_business():
    async def scenario(w):
        shop, alice, need = await asked(w, "darjeeling")
        shop.makes_to_wish = True
        for text, kind, cat in (("a car", PHYSICAL, "cars"), ("an essay on tea", INFORMATION, "coffee")):
            shop.store.add(make_intent(alice.key, consumer_url=alice.rpc_url, text=text, kind=kind, category=cat, max_price=9.0, region="SG"))
        own = make_intent(shop.key, consumer_url=shop.rpc_url, text="samovar", kind=PHYSICAL, category="coffee", max_price=9.0, region="SG")
        shop.store.add(own)
        _, it = await intent(alice, need, shop)
        assert [r["text"] for r in shop.open_requests()] == ["darjeeling"] == [r["text"] for r in shop.unanswered()]
        shop.blocked_by.add(alice.did)
        assert shop.open_requests() == []
        shop.blocked_by.clear()
        clock.get_clock().advance(it["expiresAt"] - clock.now() + 1)
        assert shop.open_requests() == []
        assert Listing(sku="x", kind=PHYSICAL, title="t", description="t", category="coffee", tags=[], list_price=1.0).inventory == 0
    run(scenario)
