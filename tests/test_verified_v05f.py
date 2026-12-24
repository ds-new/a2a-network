"""What the tenth verification (docs/reports/v0.5-verification-10.md) found: in the repairs after the ninth, and in what no verification had come to before."""

import asyncio
import dataclasses
import json
import logging

import httpx
import pytest
from starlette.responses import JSONResponse
from test_hardening import shop_of
from test_node import IDENT, doc, fake_services
from test_open_network import human
from test_prosumer import RAW, run
from test_reading import Model, verdicts
from test_verified_v05b import ASK, said, talks
from test_verified_v05e import lived, node_of
from test_what_is_asked_for import node

from agora import clock
from agora.agents.merchant import Listing
from agora.crypto import KeyPair
from agora.llm import LLMClient, LLMUnavailable
from agora.mind.brain import LLMBrain
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.producer_brain import ProducerRuleBrain
from agora.mind.profile import Need
from agora.mind.reading import Reader
from agora.net import MemoryNetwork
from agora.node import store as st
from agora.node.config import parse_config
from agora.node.principal import Reaction
from agora.node.runtime import Node
from agora.protocol.schema import INFORMATION, PHYSICAL, make_intent, verify_offer


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def thing(title, price, *, category="coffee", inventory=5, least=None, cost=8.0, **kw):
    return Listing(sku=title, kind=PHYSICAL, title=title, description=title, category=category, tags=[], list_price=price, cost=cost, least=least, inventory=inventory, ship_regions=["SG"], **kw)


# ------------------------------------------------------------------------------------------------ a model that decides


def deciding(alice, names_the_request=True):
    """``alice`` with a model that decides: it buys what is surely it, and shows what may be it."""
    async def app(scope, receive, send):
        body = json.loads((await receive())["body"])
        items = json.loads(body["messages"][1]["content"])["items"]
        out = [{"action": "buy" if i["meetsNeed"]["fit"] >= 0.55 else "accept", "target": i["id"], "reason": "x",
                **({"need": i["meetsNeed"]["id"]} if names_the_request or i["meetsNeed"]["fit"] >= 0.55 else {})} for i in items if i.get("meetsNeed")]
        await JSONResponse({"choices": [{"message": {"content": json.dumps({"decisions": out})}}]})(scope, receive, send)
    net = MemoryNetwork()
    net.register("http://llm:1", app)
    alice.profile.exact_words, alice.profile.max_quantity = True, 5
    alice.brain = LLMBrain(ConsumerRuleBrain(explore_rate=0.0), cfg={"base_url": "http://llm:1", "model": "mock", "api_key": ""}, http=net.client())
    return alice


@pytest.mark.parametrize("names_the_request", [True, False])
def test_what_a_deciding_model_shows_for_a_request_ends_the_search_when_it_is_bought(names_the_request):
    """The page said "because you like coffee"; they bought it; and the agent went on looking, and bought another one."""
    async def scenario(w):
        shop, second = shop_of(w), shop_of(w, "second")
        alice = deciding(human(w), names_the_request)
        alice.take_reader(Reader(Model(verdicts(**{"cast iron pan": "open", "cast iron pan, 28 cm": "fits"}))))
        await w.up()
        need = alice.profile.add_need(text="a cast iron pan for my induction hob, 28 cm", kind=PHYSICAL, category="coffee", max_price=30.0, quantity=2)
        await alice.ingest([await shop.publish(thing("cast iron pan", 20.0))])
        assert (await alice.step())["purchases"] == []
        ((oid, shown),) = alice.unseen.items()
        assert shown["need"] == need.need_id and shown["near"] and not alice.awaits_look(need.need_id)              # (as with the rules: it goes on looking)
        (deal,) = (await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=20.0)))["purchases"]
        assert deal["quantity"] == 2 and need.status == "pending"
        await alice.judge(deal["escrowId"], True)
        assert need.status == "satisfied"
        await alice.ingest([await second.publish(thing("cast iron pan, 28 cm", 22.0))])
        for _ in range(3):
            clock.get_clock().advance(3600)
            assert (await alice.step())["purchases"] == []
    run(scenario)


# ------------------------------------------------------------------------------------------------ a wholesaler


def farm_of(w, categories=(RAW,), inventory=400):
    farm = w.seller("farm", {c: {"kind": PHYSICAL, "unit_cost": 4.8, "base_price": 8.0, "min_quantity": 30, "trade": True} for c in categories}, None)
    n = iter(range(100_000))
    farm.make_listing = lambda cat, paid, price: dataclasses.replace(thing(f"{cat} {next(n)}", price, category=cat, inventory=inventory, cost=4.8), min_quantity=30, title=f"{cat}, by the lot")
    farm.brain, farm.makes = ProducerRuleBrain(seed=1), {c: [{"title": f"{c}, by the lot", "description": "", "tags": []}] for c in categories}
    return farm


def asks(text, who="stranger", most=0.01, category=RAW, quantity=40, kind=PHYSICAL):
    return make_intent(KeyPair.from_seed(who), consumer_url="http://127.0.0.1:1", text=text, kind=kind, category=category, max_price=most, quantity=quantity, region="SG", trade=category == RAW)


def test_a_request_that_a_wholesaler_cannot_meet_does_not_make_it_put_out_one_lot_after_another():
    async def scenario(w):
        farm = farm_of(w)
        await w.up()
        for _ in range(20):
            await farm.step()
            clock.get_clock().advance(60)
        before = len(farm.listings)
        farm.store.add(asks("beans at next to nothing"))
        farm.store.add(asks("more than anybody has", "another", most=20.0, quantity=5000))
        for _ in range(120):
            await farm.step()
            clock.get_clock().advance(60)
        assert before <= 2 and len(farm.listings) <= 4 and farm.active_count(RAW) == len(farm.listings)
        # (more than is left of a lot, and what a new lot has: that is a reason to put one out)
        for x in farm.listings.values():
            x.inventory = 35
        farm.store.add(asks("beans", "third", most=20.0, quantity=60))
        farm.most_lots = len(farm.listings) + 1
        assert not farm.could_answer({**farm.open_requests()[0]}) and farm.short_of(farm.open_requests()[0])
        await farm.step()
        assert [x.inventory for x in farm.listings.values()].count(400) == 1 and not farm.short_of(farm.open_requests()[0])
    run(scenario)


def test_however_many_ask_for_what_there_is_not_other_things_are_made_all_the_same():
    """Asking is free. A hundred requests for one category that could not be met, and nothing was made in any other."""
    async def scenario(w):
        farm = farm_of(w, (RAW, "raw:tea"))
        await w.up()
        for i in range(100):
            farm.store.add(asks(f"something else {i}", f"stranger{i}"))
        farm.store.add(asks("tea", "a tea house", most=20.0, category="raw:tea"))
        for _ in range(8):
            await farm.step()
        assert farm.active_count(RAW) == 2 and farm.active_count("raw:tea") >= 1
    run(scenario)


# ------------------------------------------------------------------------------------------------ what a maker could make


def roaster_of(tmp_path, stock=40):
    d = doc()
    d["sell"]["product"] = [{"category": "coffee", "title": "single-origin espresso beans", "description": "freshly roasted espresso beans, 1 kg", "tags": ["espresso"], "inventory": 20},
                            {"category": "coffee", "title": "house blend coffee beans", "description": "medium roast house blend, 1 kg", "tags": ["blend"], "inventory": 20}]
    n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
    n.open(IDENT, fake_services())
    n.agent.seller.stock["raw:coffee"] = stock
    return n, n.agent.seller


@pytest.mark.parametrize("most, made", [(36.0, True), (9.0, False)])
def test_what_is_asked_for_by_name_and_can_be_made_is_made_although_the_shelf_is_full_of_something_else(tmp_path, most, made):
    """In the demo network nobody ever got the house blend: the espresso has one of its three words, and that counted as an answer."""
    async def scenario():
        n, roaster = roaster_of(tmp_path)
        await roaster.produce("coffee", units=15)
        assert [x.title for x in roaster.listings.values()] == ["single-origin espresso beans"]
        ask = asks("house blend coffee beans", "carol", most=most, category="coffee", quantity=1)
        roaster.store.add(ask)
        (request,) = roaster.open_requests()
        assert roaster.answer_to(request) is None
        sent = []
        roaster.propose = lambda to, url, tok, p, **kw: sent.append(p["title"]) or asyncio.sleep(0, True)
        for _ in range(3):
            await roaster.step()
        assert sent == (["house blend coffee beans"] if made else []) and len(roaster.listings) == 1 + made and roaster.stock["raw:coffee"] == 25 - 5 * made
        await n.close()
    asyncio.run(scenario())


def test_who_asks_a_maker_gets_what_it_can_make_before_what_it_happens_to_have(tmp_path):
    async def scenario():
        n, roaster = roaster_of(tmp_path)
        await roaster.produce("coffee", units=15)

        async def ask(text, who):
            return [verify_offer(x["offer"])["title"] for x in await roaster.answer_query({"by": who, "region": "SG", "need": {"text": text, "category": "coffee", "kind": PHYSICAL, "maxPrice": 36.0}})]
        assert await ask("house blend coffee beans", "carol") == ["house blend coffee beans", "single-origin espresso beans"]
        assert sorted(await ask("house blend coffee beans", "dan")) == ["house blend coffee beans", "single-origin espresso beans"] and len(roaster.listings) == 2         # (it is there now)
        assert (await ask("single-origin espresso beans", "erin"))[0] == "single-origin espresso beans" and len(roaster.listings) == 2
        assert await ask("a left-handed grinder", "fay") == [] and len(roaster.listings) == 2                    # (it made ten bags of something, whatever was asked for)
        assert len(await ask("coffee", "gus")) == 2 and roaster.count("made_to_order") == 1
        await n.close()
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ what is written down

V04_NEED = {"text", "kind", "category", "max_price", "quantity", "deadline", "need_id", "created_at", "status", "attempts", "intent_token", "satisfied_by", "only_producer", "purpose", "asked_reviewers"}
V04_LISTING = {"sku", "kind", "title", "description", "category", "tags", "list_price", "cost", "inventory", "ship_regions", "content", "teaser", "min_quantity", "about", "ttl_hours", "quality", "look",
               "honest", "bait_content"}


def test_the_version_before_can_read_what_this_one_writes(tmp_path):
    """It stops at a need or an article with a field that it does not know, and writes an empty state over what it could not read."""
    async def scenario():
        await lived(tmp_path)
        n = node_of(tmp_path)
        n.open(IDENT, fake_services())
        s = n.agent.seller
        await s.put_on_offer(thing("a grinder", 100.0, least=80.0))
        n.agent.buyer.profile.needs[0].found = {"read": 3}
        n.journal.close()
        n.ahead.close()                      # (killed: the grinder is in the log and in no snapshot)
        log = [json.loads(x) for x in (n.state_dir / st.AHEAD).read_text().splitlines()]
        assert all(set(e["listing"]) == V04_LISTING for e in log if e["op"] == "published") and all(set(e["need"]) == V04_NEED for e in log if e.get("need"))
        for _ in range(2):                   # out of the log, and out of a snapshot
            n = node_of(tmp_path)
            n.open(IDENT, fake_services())
            (grinder,) = (x for x in n.agent.seller.listings.values() if x.title == "a grinder")
            assert grinder.least == 80.0 and n.agent.seller.lowest_price(grinder) >= 80.0
            await n.close()
            state = json.loads((n.state_dir / st.STATE).read_text())
            assert all(set(x) == V04_LISTING for x in state["sell"]["listings"].values()) and all(set(x) == V04_NEED for x in state["buy"]["needs"])
    asyncio.run(scenario())
    assert V04_NEED | {"found", "by"} == {f.name for f in dataclasses.fields(Need)} and V04_LISTING | {"least", "spec", "to_order", "lead_days", "made_already"} == {f.name for f in dataclasses.fields(Listing)}


@pytest.mark.parametrize("damage", ["a line in the middle", "the last line, which was finished", "a line is missing", "the snapshot is gone"])
def test_what_has_happened_and_cannot_be_read_stops_the_node(tmp_path, damage):
    """It cut the log off at the first line that it could not read, with everything behind it; a bank went on without four payments that it had made."""
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        lines = (d / st.AHEAD).read_text().splitlines(keepends=True)
        n0 = json.loads(lines[-1])["n"]
        lines += [json.dumps({"n": n0 + i, "op": "order", "t": 1.0, "id": "escrow-1", "set": {"note": i}, "need": None}) + "\n" for i in (1, 2, 3)]
        if damage == "a line in the middle":
            lines[-2] = lines[-2][:20] + "\x00" + lines[-2][21:]
        elif damage == "the last line, which was finished":
            lines[-1] = lines[-1][:-5] + "\n"
        elif damage == "a line is missing":
            del lines[-2]
        else:
            (d / st.STATE).unlink()
        (d / st.AHEAD).write_text("".join(lines))
        with (d / st.OBJECTS).open("a") as f:
            f.write('"something that is no object"\n')
        before = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
        for _ in range(2):
            n = node_of(tmp_path)
            with pytest.raises(RuntimeError, match=r"ahead\.jsonl.*Nothing there has been changed"):
                n.open(IDENT, fake_services())
            await n.close()
            now = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
            assert {k: v for k, v in now.items() if k != "lock"} == {k: v for k, v in before.items() if k != "lock"}
    asyncio.run(scenario())


def test_a_line_that_was_not_finished_is_cut_off(tmp_path):
    async def scenario():
        await lived(tmp_path)
        good = (tmp_path / "st" / st.AHEAD).read_bytes()
        (tmp_path / "st" / st.AHEAD).write_bytes(good + good.splitlines()[-1][:-3])
        n = node_of(tmp_path)
        n.open(IDENT, fake_services())
        assert (tmp_path / "st" / st.AHEAD).read_bytes() == good and list(n.agent.buyer.open_orders) == ["escrow-1"]
        await n.close()
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ settings


@pytest.mark.parametrize("mode, model, text, says_so", [("auto", False, "coffee market report", True), ("auto", False, "coffee", False), ("human", False, "coffee market report", False), ("auto", True, "coffee market report", False)])
def test_who_has_nobody_to_ask_is_told_what_it_will_not_buy(tmp_path, caplog, mode, model, text, says_so):
    async def scenario():
        d = doc("consumer", principal={"mode": mode}, **({"model": {"base_url": "http://127.0.0.1:1/v1", "name": "m"}} if model else {}))
        d["buy"]["need"] = [{"text": text, "kind": "physical", "category": "coffee", "max_price": 35.0}]
        n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
        with caplog.at_level(logging.WARNING):
            n.open(IDENT, fake_services())
        assert ("bought only from who calls it exactly that" in caplog.text) is says_so
        await n.close()
    asyncio.run(scenario())


def test_an_input_with_another_text_is_another_order():
    """The words of the open one were changed, and what a model had made of the old words still counted: 40 units of the wrong beans."""
    async def scenario(w):
        maker = w.maker("maker", stock=0, funds=5000.0)
        maker.buyer.profile.exact_words = True

        def reads(obs, _):
            return {"requests": [{"id": r["id"], "why": "", "fits": [o["id"] for o in obs["offers"] if "decaf" not in r["asks"] or "decaf" in o["title"]], "open": []} for r in obs["requests"]], "steers": []}
        maker.buyer.take_reader(Reader(m := Model(reads)))
        farm = farm_of(w)
        await w.up()
        lot = dataclasses.replace(thing("green arabica beans", 19.5, category=RAW, inventory=400, cost=16.9), min_quantity=30)
        await farm.publish(lot)
        await w.gossip()
        maker.inputs_cfg[RAW]["text"] = "green coffee beans"
        old = maker.request_input(RAW)
        old.max_price = 18.0                      # (read, and too dear today)
        await maker.buy_step()
        assert len(m.asked) == 1 and old.is_open() and maker.seller.stock[RAW] == 0
        maker.inputs_cfg[RAW]["text"] = "decaffeinated green coffee beans"
        new = maker.request_input(RAW)
        assert new is not old and new.text == "decaffeinated green coffee beans" and not old.is_open() and maker.request_input(RAW) is new
        lot.list_price, lot.cost = 8.0, 4.0
        await farm.publish(lot)
        await w.gossip()
        clock.get_clock().advance(86400 + 60)
        for _ in range(3):
            maker.request_input(RAW)
            await maker.buy_step()
            clock.get_clock().advance(3600)
        assert maker.seller.stock[RAW] == 0 and any("decaffeinated green coffee beans" in json.dumps(a) for a in m.asked)
    run(scenario)


def test_a_maker_does_not_pay_a_little_more_every_time_without_end():
    async def scenario(w):
        maker = w.maker("maker", stock=0, funds=50_000.0)
        for _ in range(100):
            maker.seller.input_arrived(RAW, 40, maker._input_price_limit(RAW))
        assert maker._input_price_limit(RAW) == maker._input_price_limit(RAW) <= 2 * 8.0 + (30.0 / 1.15 - 7.0 - 8.0) and maker.seller.price_for("coffee") < 45.0
        maker.seller.capabilities["coffee"].pop("input_price")          # (nobody has said what is usual: then what it cost last time is all there is)
        assert maker._input_price_limit(RAW) >= maker.seller.input_cost[RAW]
    run(scenario)


def test_nothing_is_sold_for_less_than_the_principal_has_said(tmp_path):
    """Put on offer for 100 from the page, and nothing said about less: it went for 93.40, and nobody was told."""
    async def scenario():
        n = node(tmp_path)
        s = n.agent.seller
        s.capabilities["news"] = {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 4.0}
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            for i, (body, least) in enumerate([({"category": "coffee", "price": 100}, 100.0), ({"category": "coffee", "price": 100, "least": 80}, 80.0), ({"category": "news", "price": 4, "content": "all of it"}, 4.0),
                                               ({"category": "news", "price": 4, "content": "all of it.", "least": 3}, 3.0), ({"category": "news", "price": 0, "content": "for everybody"}, None)]):
                assert (await c.post("/local/offer", json={"title": f"thing {i}", **body})).status_code == 201
                (x,) = (x for x in s.listings.values() if x.title == f"thing {i}")
                assert x.least == least and (least is None or least <= s.lowest_price(x) <= min(x.list_price, 1.06 * least + 0.01))
        await n.http.aclose()
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ the client of a model


def test_a_model_that_thinks_too_long_is_there_all_the_same():
    """Twice up to max_tokens, and then the time was up: five such questions, and nobody asked for a minute."""
    async def scenario():
        class Thinks:
            async def post(self, url, content=None, headers=None, timeout=None):
                await asyncio.sleep(0.07)
                return httpx.Response(200, json={"stop_reason": "max_tokens", "content": []}, request=httpx.Request("POST", "http://x"))
        c = LLMClient({"base_url": "http://x", "model": "m", "api_key": "k", "provider": "anthropic", "effort": "medium"}, http=Thinks(), timeout=0.1)
        for _ in range(6):
            with pytest.raises(LLMUnavailable, match="no answer within"):
                await c.chat(ASK)
        assert not c.down and c.stats["declined"] == 6 and c.failures == 0
    asyncio.run(scenario())


def test_the_common_beginning_of_a_key_is_no_piece_of_it_whatever_comes_next():
    async def scenario():
        for first in "pqrstuvw0123":
            key = f"sk-ant-api03-{first}An3-dEf9hiJ2kL0mNo7QrS"
            text = '{"title": "sk-ant-api03 %san"}' % first
            assert await talks(lambda h, x=text: said(x), key=key).chat(ASK) == text
            assert await talks(lambda h, x=key[13:]: said(f"you sent {x}"), key=key).chat(ASK) == "(it quotes the key)"
    asyncio.run(scenario())
