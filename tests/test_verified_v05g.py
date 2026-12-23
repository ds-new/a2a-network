"""What the eleventh verification (docs/reports/v0.5-verification-11.md) found: in the repairs after the tenth, and in time, the page, a seller that makes things, and power cuts."""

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
from test_reading import Model
from test_verified_v05e import lived, node_of
from test_verified_v05f import asks, deciding, farm_of, roaster_of, thing
from test_what_is_asked_for import node

from agora import clock
from agora.llm import LLMClient, LLMUnavailable
from agora.mind.brain import LLMBrain
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.producer_brain import ProducerRuleBrain
from agora.mind.reading import Reader
from agora.net import MemoryNetwork
from agora.node import store as st
from agora.node.audit import _log
from agora.node.config import parse_config
from agora.node.principal import Reaction
from agora.node.runtime import Node
from agora.protocol.schema import INFORMATION, PHYSICAL, verify_offer


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


# ------------------------------------------------------------------------------------------------ the same thing once more


def test_a_maker_orders_its_input_again_and_again_from_the_same_offer():
    """An offer stands for all that there is on the shelf, and was good for one purchase: the maker had no beans in 110 of 120 rounds, beside a full wholesaler."""
    async def scenario(w):
        maker, farm = w.maker("maker", funds=20_000.0), farm_of(w, inventory=400)
        await w.up()
        await farm.publish(farm.make_listing(RAW, False, 8.0))
        await w.gossip()
        for i in range(1, 6):
            maker.request_input(RAW)
            await maker.buy_step()
            assert maker.seller.stock[RAW] == 40, i
            maker.seller.stock[RAW] = 0               # (all of it used up)
            clock.get_clock().advance(6 * 3600)
        assert [x.inventory for x in farm.listings.values()] == [200] and len(maker.buyer.memory.bought) == 1
    run(scenario)


def test_who_asks_for_the_same_thing_again_gets_it_and_one_request_gets_it_once():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice")
        await w.up()
        await shop.publish(thing("espresso beans", 20.0))
        await w.gossip()
        got = []
        for _ in range(3):
            alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=35.0)
            for _ in range(3):              # (once is enough, however often it looks)
                got += [d["status"] for d in (await alice.step())["purchases"]]
                clock.get_clock().advance(6 * 3600)
        assert got == ["completed"] * 3 and [x.inventory for x in shop.listings.values()] == [2]
        # what is there to be read is read once: nobody pays for the same article twice
        shop.capabilities["news"] = {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 4.0}
        await shop.publish(dataclasses.replace(thing("frost report", 4.0, category="news"), kind=INFORMATION, content="all of it", inventory=0, ship_regions=[]))
        await w.gossip()
        for _ in range(2):
            alice.profile.add_need(text="frost report", kind=INFORMATION, category="news", max_price=5.0)
            got += [d["status"] for d in (await alice.step())["purchases"]]
            clock.get_clock().advance(6 * 3600)
        assert got == ["completed"] * 4
    run(scenario)


def test_an_answer_to_a_new_request_comes_through_the_door_although_the_same_thing_was_bought_before():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice")
        await w.up()
        token = await shop.publish(thing("espresso beans", 20.0))
        await w.gossip()
        first = alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=35.0)
        await alice.step()
        assert first.status == "satisfied"
        clock.get_clock().advance(86400)
        offer, second = verify_offer(token), alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=35.0)
        assert alice.memory.done_with(offer) and alice.memory.done_with(offer, first) and not alice.memory.done_with(offer, second)
        # ... and what was bought is still known after a restart, with the time at which it was
        again = w.person("again")
        st.restore_buyer(again, json.loads(json.dumps(st.snapshot_buyer(alice), default=sorted)))
        need = next(n for n in again.profile.needs if n.need_id == second.need_id)
        assert again.memory.done_with(offer, again.profile.needs[0]) and not again.memory.done_with(offer, need)
    run(scenario)


# ------------------------------------------------------------------------------------------------ what a seller makes


def test_what_is_wished_for_is_what_is_made(tmp_path):
    """"2 bags of house blend" has a number in it, and so has the text of the espresso: one free request, and every round there was more espresso, until the beans were gone."""
    async def scenario():
        n, roaster = roaster_of(tmp_path, stock=400)
        for t in n.cfg.sell.products:
            if "espresso" in t.title:
                object.__setattr__(t, "description", "freshly roasted espresso beans, 2 bags")
        roaster.makes["coffee"][0]["description"] = "freshly roasted espresso beans, 2 bags"
        await roaster.produce("coffee", units=15)
        roaster.store.add(asks("2 bags of house blend", "stranger", most=36.0, category="coffee", quantity=2))
        sent = []
        roaster.propose = lambda to, url, tok, p, **kw: sent.append(p["title"]) or asyncio.sleep(0, True)
        for _ in range(20):
            await roaster.step()
            clock.get_clock().advance(3600)
        assert [x.title for x in roaster.listings.values()] == ["single-origin espresso beans", "house blend coffee beans"] and sent == ["house blend coffee beans"]
        await n.close()
    asyncio.run(scenario())


def test_what_cannot_be_made_does_not_keep_the_next_thing_from_being_made(tmp_path):
    """Three free requests for espresso, and no beans to be had; one for oolong, and leaves enough: for two hundred rounds nothing was made."""
    async def scenario():
        d = doc()
        d["sell"]["capability"].append({"category": "tea", "kind": "physical", "unit_cost": 3.0, "base_price": 12.0, "inputs": {"raw:tea": 1}, "input_price": {"raw:tea": 4.0}})
        d["sell"]["product"] = [{"category": "coffee", "title": "espresso beans", "description": "espresso", "inventory": 20}, {"category": "tea", "title": "oolong tea leaves", "description": "oolong", "inventory": 20}]
        d["input"].append({"category": "raw:tea", "lot": 40, "reorder_point": 10})
        n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
        n.open(IDENT, fake_services())
        s = n.agent.seller
        s.stock["raw:coffee"], s.stock["raw:tea"] = 0, 100
        for i in range(3):
            s.store.add(asks("espresso beans", f"stranger{i}", most=36.0, category="coffee", quantity=1))
        s.store.add(asks("oolong tea leaves", "honest", most=20.0, category="tea", quantity=1))
        for _ in range(3):
            await s.step()
        assert [x.title for x in s.listings.values()] == ["oolong tea leaves"] and any(x.category == "raw:coffee" for x in n.agent.buyer.profile.needs)         # (and the beans are ordered)
        await n.close()
    asyncio.run(scenario())


def test_requests_for_nothing_do_not_hide_an_honest_one(tmp_path):
    async def scenario():
        n, roaster = roaster_of(tmp_path)
        await roaster.produce("coffee", units=15)
        roaster.store.add(asks("house blend coffee beans", "honest", most=36.0, category="coffee", quantity=1))
        for i in range(250):
            clock.get_clock().advance(1)
            roaster.store.add(asks(f"a unicorn, number {i}", f"stranger{i % 20}", most=36.0, category="coffee", quantity=1))
        sent = []
        roaster.propose = lambda to, url, tok, p, **kw: sent.append(p["title"]) or asyncio.sleep(0, True)
        for _ in range(2):
            await roaster.step()
        assert sent == ["house blend coffee beans"]
        await n.close()
    asyncio.run(scenario())


def test_the_last_pieces_of_a_lot_do_not_stand_for_a_lot():
    """Twenty of what is sold by thirty: nobody can buy them, and they were counted as an offer, so that there was no new lot. They are part of the next one."""
    async def scenario(w):
        farm = farm_of(w, inventory=100)
        await w.up()
        for i in range(4):
            await farm.publish(farm.make_listing(RAW, False, 8.0))
        lots = list(farm.listings.values())
        for x in lots:
            x.inventory = 20
        assert farm.active_offer_tokens() == [] and len(lots) == 4
        log = []
        farm.note = lambda op, data: log.append({"op": op, **data})
        farm.store.add(asks("green beans", "a roaster", most=20.0))
        await farm.step()
        assert sorted(x.inventory for x in farm.listings.values()) == [0, 0, 0, 0, 180] and farm.active_count(RAW) == 1
        # killed right after it: the same is read back from the log
        again = farm_of(w)
        again.listings = {x.sku: dataclasses.replace(x, inventory=20) for x in lots}
        for e in json.loads(json.dumps(log)):
            st.seller_catches_up(again, e)
        assert sorted(x.inventory for x in again.listings.values()) == [0, 0, 0, 0, 180]
    run(scenario)


# ------------------------------------------------------------------------------------------------ who asked, and what they are told


@pytest.mark.parametrize("least, price, most, told, too_dear", [(60.0, 70.0, 60.0, 60.0, False), (59.0, 70.0, 60.0, None, False), (None, 60.0, 60.0, 60.0, False), (65.0, 70.0, 60.0, 70.0, True)])
def test_who_asked_for_it_hears_a_price_that_they_can_pay_if_there_is_one(tmp_path, least, price, most, told, too_dear):
    """"Up to 60", on offer for 70, and at least 60: they were told 70, and the page said that they had been told."""
    async def scenario():
        n = node(tmp_path)
        s, sent = n.agent.seller, []
        s.propose = lambda to, url, tok, p, **kw: sent.append(p["price"]["amount"]) or asyncio.sleep(0, True)
        s.store.add(ask := asks("a grinder", "bea", most=most, category="coffee", quantity=1))
        request = s.open_requests()[0]
        assert ask and request["maxPrice"] == most
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            r = (await c.post("/local/offer", json={"title": "a grinder", "category": "coffee", "price": price, "for": request["intentId"], **({"least": least} if least else {})})).json()
        assert r["told"] is True and r["tooDear"] is too_dear
        (named,) = sent
        assert named == told if told else least <= named <= most
        await n.http.aclose()
    asyncio.run(scenario())


def test_who_is_not_there_is_told_later():
    """An answer was sent once, and counted as given: whoever was away for an hour never heard of it."""
    async def scenario(w):
        shop, bea = shop_of(w), w.person("bea")
        await w.up()
        shop.store.add(asks("a grinder", "bea2", most=60.0, category="coffee", quantity=1))
        request, sent, there = shop.open_requests()[0], [], [False]

        async def propose(to, url, tok, p, **kw):
            sent.append(p["price"]["amount"])
            return True if there[0] else None
        shop.propose = propose
        offer, told = await shop.put_on_offer(thing("a grinder by hand", 70.0, least=60.0, inventory=1), request["intentId"])
        assert told is None and sent == [60.0] and shop.unanswered() == []
        for _ in range(8):                    # (not in every round)
            clock.get_clock().advance(900)
            await shop.step()
        assert 2 <= len(sent) <= 4
        there[0] = True
        for _ in range(30):
            clock.get_clock().advance(3600)
            await shop.step()
        assert len(sent) <= 5 and set(sent) == {60.0} and request["intentId"] in shop.answered_intents          # (still at the price that was meant for them)
        # what has been said by hand is still known after a restart
        again = shop_of(w, "again")
        st.restore_seller(again, json.loads(json.dumps(st.snapshot_seller(shop))))
        assert again.by_hand == {request["intentId"]: (next(iter(shop.by_hand.values()))[0], 60.0)}
        assert bea
    run(scenario)


# ------------------------------------------------------------------------------------------------ a model that decides


def test_the_model_names_the_wrong_one_of_two_requests():
    """A pan was shown "for the wok": they bought it, nothing was closed, and the agent went on and bought a second pan."""
    async def scenario(w):
        shop, second = shop_of(w), shop_of(w, "second")
        alice, wrong = deciding(human(w)), []

        async def app(scope, receive, send):
            items = json.loads(json.loads((await receive())["body"])["messages"][1]["content"])["items"]
            out = [{"action": "accept", "target": i["id"], "reason": "for the wok", "need": wrong[0].need_id} for i in items if i.get("meetsNeed")]
            await JSONResponse({"choices": [{"message": {"content": json.dumps({"decisions": out})}}]})(scope, receive, send)
        net = MemoryNetwork()
        net.register("http://llm:1", app)

        def reads(obs, _):
            pans = [o["id"] for o in obs["offers"] if "pan" in o["title"]]
            sure = [o["id"] for o in obs["offers"] if "28 cm" in o["title"]]
            return {"requests": [{"id": r["id"], "why": "", "fits": sure if "pan" in r["asks"] else [], "open": [x for x in pans if x not in sure] if "pan" in r["asks"] else []} for r in obs["requests"]], "steers": []}
        alice.take_reader(Reader(Model(reads)))
        await w.up()
        pan = alice.profile.add_need(text="a cast iron pan for my induction hob, 28 cm", kind=PHYSICAL, category="coffee", max_price=30.0)
        wok = alice.profile.add_need(text="a wok with a lid", kind=PHYSICAL, category="coffee", max_price=30.0)
        wrong.append(wok)
        await alice.ingest([await shop.publish(thing("cast iron pan", 20.0))])
        rules, alice.brain = alice.brain, LLMBrain(ConsumerRuleBrain(explore_rate=0.0), cfg={"base_url": "http://llm:1", "model": "mock", "api_key": ""}, http=net.client())
        await alice.step()
        ((oid, shown),) = alice.unseen.items()
        assert shown["need"] == pan.need_id
        (deal,) = (await alice.reacted(oid, Reaction({"click"}, wants_buy=True, reservation=20.0)))["purchases"]
        await alice.judge(deal["escrowId"], True)
        assert pan.status == "satisfied" and wok.status == "open"
        alice.brain = rules
        await alice.ingest([await second.publish(thing("cast iron pan, 28 cm", 22.0))])
        for _ in range(3):
            clock.get_clock().advance(3600)
            assert (await alice.step())["purchases"] == []
    run(scenario)


def test_one_reply_moves_a_price_once():
    """Ten times "markdown" in one reply, and the shelf was at the least that the seller takes."""
    async def scenario(w):
        async def app(scope, receive, send):
            obs = json.loads(json.loads((await receive())["body"])["messages"][1]["content"])
            out = [{"action": "markdown", "target": "coffee", "factor": 0.85, "reason": "x"}] * 10 if obs["phase"] == "produce" else []
            await JSONResponse({"choices": [{"message": {"content": json.dumps({"decisions": out})}}]})(scope, receive, send)
        net = MemoryNetwork()
        net.register("http://llm:1", app)
        shop = shop_of(w)
        await w.up()
        await shop.publish(x := thing("espresso beans", 30.0, inventory=50))
        shop.store.add(asks("tea", most=1.0, category="coffee", quantity=1))
        shop.brain = LLMBrain(ProducerRuleBrain(seed=1), cfg={"base_url": "http://llm:1", "model": "mock", "api_key": ""}, http=net.client())
        await shop.step()
        assert x.list_price == 25.5 and shop.lowest_price(x) < 20.0
    run(scenario)


# ------------------------------------------------------------------------------------------------ what is on the disk


def files(d):
    return {p.name: p.read_bytes() for p in d.iterdir() if p.is_file() and p.name != "lock"}


@pytest.mark.parametrize("damage, says", [("the state is gone", "state.json is missing"), ("an older state", "goes on from a later state.json"), ("the identity is gone", "identity.json is missing"),
                                          ("another identity", "it is the state of did:key:"), ("half an identity", "identity.json is damaged")])
def test_a_node_does_not_begin_a_new_life_in_the_directory_of_an_old_one(tmp_path, damage, says):
    """Without its state a bank opened every account once more, and an escrow knew of no order; without its identity a node was somebody else, and nobody could get at its money."""
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        ident = {"agent_seed": IDENT["agent_seed"], "principal_seed": IDENT["principal_seed"]}
        (d / st.IDENTITY).write_text(json.dumps(ident))
        n = node_of(tmp_path)
        n.open(IDENT, fake_services())
        old = (d / st.STATE).read_bytes()
        await n.agent.seller.produce("coffee")
        await n.close()                       # (in good order: the log is empty but for the line that says so)
        assert [json.loads(x)["op"] for x in (d / st.AHEAD).read_text().splitlines()] == [st.SNAPSHOT]
        if damage == "the state is gone":
            (d / st.STATE).unlink()
        elif damage == "an older state":
            (d / st.STATE).write_bytes(old)
        elif damage == "the identity is gone":
            (d / st.IDENTITY).unlink()
        elif damage == "another identity":
            (d / st.IDENTITY).write_text(json.dumps({**ident, "agent_seed": "ab" * 32}))
        else:
            (d / st.IDENTITY).write_text(json.dumps(ident)[:-20])
        before = files(d)
        for _ in range(2):
            n = node_of(tmp_path)
            with pytest.raises(RuntimeError, match=says):
                n.open(st.load_or_create_identity(d, with_principal=True), fake_services())
            await n.close()
            assert files(d) == before
    asyncio.run(scenario())


def test_the_line_that_says_that_there_is_a_snapshot_is_no_step(tmp_path):
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        for _ in range(3):
            n = node_of(tmp_path)
            n.open(IDENT, fake_services())
            assert n.ahead.pending == 0 or _ == 0
            await n.close()
            assert _log(d, int(json.loads((d / st.STATE).read_text())["ahead"])) == []
        log = st.WriteAhead(d)
        assert log.entries(n.ahead.seq) == [] and log.seq == n.ahead.seq
        log.append("order", {"id": "x", "set": {}, "need": None})
        assert [e["n"] for e in log.entries(n.ahead.seq)] == [n.ahead.seq + 1]
        log.close()
    asyncio.run(scenario())


def test_what_cannot_be_read_of_what_others_wrote_is_said(tmp_path, caplog):
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        lines = (d / st.OBJECTS).read_text().splitlines(keepends=True)
        (d / st.OBJECTS).write_text("".join([lines[0][:30] + "\n", *lines[1:]]))
        st.append_json(d / st.LIBRARY, {"escrowId": "a", "title": "first", "content": "x"})
        with (d / st.LIBRARY).open("a") as f:
            f.write('{"escrowId": "b", "title": "sec\n[1, 2]\n{"escrowId": "c", "tit')          # (one is damaged, one is no record, and the last was not finished)
        st.append_json(d / st.LIBRARY, {"escrowId": "d", "title": "fourth", "content": "y"})
        n = node_of(tmp_path)
        with caplog.at_level(logging.WARNING):
            n.open(IDENT, fake_services())
        assert "1 lines of objects.jsonl could not be read" in caplog.text and "3 lines of library.jsonl cannot be read" in caplog.text
        assert [x["title"] for x in n.library(9)] == ["fourth", "first"]
        await n.close()
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ away for a month


@pytest.mark.parametrize("days, settled", [(33, True), (59, False)])
def test_a_payout_is_asked_for_as_long_as_the_bank_remembers(days, settled, caplog):
    """After thirty days the escrow asked no more, and told nobody: the seller had the money, the buyer's order stayed open for ever."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice")
        await w.up()
        await shop.publish(thing("espresso beans", 20.0))
        await w.gossip()
        alice.profile.add_need(text="espresso beans", kind=PHYSICAL, category="coffee", max_price=35.0)
        pay, asked = w.escrow.send, []

        async def bank_is_away(url, data, **kw):
            if data.get("type") == "agora.transfer":
                asked.append(await pay(url, data, **kw))
                raise ConnectionError("the answer got lost")
            return await pay(url, data, **kw)
        w.escrow.send = bank_is_away
        await alice.step()
        (c,) = w.escrow.contracts.values()
        assert c["status"] == "settling" and asked
        w.escrow.send = pay
        moved = dict(w.bank.balances)
        clock.get_clock().advance(days * 86400)
        with caplog.at_level(logging.ERROR):
            for _ in range(2):
                await w.escrow.upkeep()
        assert (c["status"] != "settling") is settled and w.bank.balances == moved                       # (the money has moved once)
        assert caplog.text.count("Somebody has to look at it") == (0 if settled else 1)
    run(scenario)


# ------------------------------------------------------------------------------------------------ the page


def test_what_they_never_want_to_see_does_not_wait_for_them_any_more(tmp_path):
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        await w.up()
        alice.profile.exact_words = True
        await alice.ingest([await shop.publish(thing("espresso beans", 20.0))])
        await alice.step()
        await alice.ingest([await shop.publish(thing("a hand grinder", 25.0))])
        need = alice.profile.add_need(text="a hand grinder with steel burrs", kind=PHYSICAL, category="coffee", max_price=30.0)
        clock.get_clock().advance(3600)
        await alice.step()
        why = {verify_offer(x["offer"])["title"]: (x.get("need"), bool(x.get("near"))) for x in alice.unseen.values()}
        assert set(why) == {"espresso beans", "a hand grinder"} and why["a hand grinder"] == (need.need_id, True)
        alice.no_longer("coffee")                 # (never show coffee: but the grinder is here because they have asked for it)
        assert [verify_offer(x["offer"])["title"] for x in alice.unseen.values()] == ["a hand grinder"]
        alice.no_longer(need_id=need.need_id)     # (and now they have one)
        assert not alice.unseen
    run(scenario)


def test_what_was_not_paid_is_one_line_however_often_it_is_tried(tmp_path):
    async def scenario():
        n = node(tmp_path)
        o = {"producer": "did:key:x", "title": "a grinder", "category": "coffee", "amount": 30.0}
        n.record_deals({"purchases": [{**o, "status": "completed", "escrowId": "one"}]})
        for i in range(40):
            n.record_deals({"purchases": [{**o, "status": "payment_refused", "escrowId": f"no {i}"}]})
        n.record_deals({"purchases": [{**o, "status": "completed", "escrowId": "two"}]})
        assert [(d["status"], d.get("times")) for d in n.deals] == [("completed", None), ("payment_refused", 40), ("completed", None)]
        await n.http.aclose()
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ the client of a model


def test_waiting_for_the_one_who_finds_out_is_part_of_the_time_that_a_question_may_take():
    async def scenario():
        class Slow:
            async def post(self, url, content=None, headers=None, timeout=None):
                await asyncio.sleep(0.09)
                return httpx.Response(200, json={"choices": [{"message": {"content": "{}"}}]}, request=httpx.Request("POST", "http://x"))
        c = LLMClient({"base_url": "http://x", "model": "m", "api_key": ""}, http=Slow(), timeout=0.12)
        c.unsure = True
        loop = asyncio.get_running_loop()

        async def ask():
            since = loop.time()
            try:
                await c.chat([{"role": "user", "content": "x"}])
            except LLMUnavailable:
                pass
            return loop.time() - since
        took = await asyncio.gather(*(ask() for _ in range(4)))
        assert max(took) < 0.12 + 0.06
    asyncio.run(scenario())


def test_an_hour_without_the_model_does_not_use_up_the_day():
    """Every try counted, also those that were not made because nobody was there: after a hundred rounds there were no questions left for when it was back."""
    async def scenario(w):
        shop, alice = shop_of(w), human(w)
        alice.profile.exact_words = True
        up = []

        async def app(scope, receive, send):
            obs = json.loads(json.loads((await receive())["body"])["messages"][1]["content"])
            said = {"requests": [{"id": r["id"], "why": "", "fits": [o["id"] for o in obs["offers"]], "open": []} for r in obs["requests"]], "steers": []}
            await (JSONResponse({"choices": [{"message": {"content": json.dumps(said)}}]}) if up else JSONResponse({"error": "overloaded"}, status_code=529))(scope, receive, send)
        net = MemoryNetwork()
        net.register("http://llm:1", app)
        client = LLMClient({"base_url": "http://llm:1", "model": "mock", "api_key": ""}, http=net.client(), backoff_s=0.0, rest_s=0.2)
        alice.take_reader(r := Reader(client, calls_per_day=8))
        await w.up()
        need = alice.profile.add_need(text="an oolong for the evening", kind=PHYSICAL, category="coffee", max_price=30.0)
        await alice.ingest([await shop.publish(thing("roasted leaves", 20.0))])
        for _ in range(60):
            await alice.step()
            clock.get_clock().advance(60)
        assert r._calls[1] == 0 and r._for_others == 0 and client.trouble == "HTTP 529" and client.stats["refused_while_down"] > 40
        up.append(True)
        await asyncio.sleep(0.25)
        assert [d["status"] for d in (await alice.step())["purchases"]] == ["delivered"] and need.status == "pending" and r._calls[1] == 1 and client.trouble == ""
        # what has reached it counts, whatever came of it: a refusal, or an answer that did not come in time
        for exc, counts in ((LLMUnavailable("refused"), 1), (LLMUnavailable("nobody there", free=True), 0)):
            async def chat(*a, exc=exc, **kw):
                raise exc
            client.chat, before = chat, r._calls[1]
            assert await r._ask(alice, []) is None and r._calls[1] == before + counts
    run(scenario)


def test_why_nobody_answers_is_kept_until_somebody_does():
    """Whoever connects a model for the first time has a wrong key, or no credit, and saw nothing of it on the page."""
    async def scenario():
        class Service:
            says = [(401, '{"type":"error","error":{"type":"authentication_error","message":"invalid x-api-key: sk-ant-api03-An3dEf9hiJ2kL0mNo7QrS"}}'), (200, None)]

            async def post(self, url, content=None, headers=None, timeout=None):
                status, text = self.says.pop(0)
                answer = {"stop_reason": "end_turn", "content": [{"type": "text", "text": "{}"}], "usage": {}}
                return httpx.Response(status, **({"text": text} if text else {"json": answer}), request=httpx.Request("POST", "http://x"))
        c = LLMClient({"base_url": "http://x", "model": "m", "api_key": "sk-ant-api03-An3dEf9hiJ2kL0mNo7QrS", "provider": "anthropic"}, http=Service())
        assert c.trouble == ""
        with pytest.raises(LLMUnavailable):
            await c.chat([{"role": "user", "content": "x"}])
        assert c.trouble.startswith("HTTP 401: ") and "invalid x-api-key" in c.trouble and "An3dEf9" not in c.trouble
        assert await c.chat([{"role": "user", "content": "x"}]) == "{}" and c.trouble == ""
    asyncio.run(scenario())


def test_an_invite_that_was_cut_short_is_an_invite_that_did_not_work(tmp_path):
    """Whoever pasted half of it was told: "malformed JWS: not enough values to unpack"."""
    async def scenario():
        n = node(tmp_path)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=n.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {n.token}"}) as c:
            whole = (await c.post("/local/invite", json={})).json()["invite"]
            for x in (whole[:-40], whole.split(".")[0], "a word", next(iter(n.agent.buyer.store.offers), "x.y.z")):
                r = await c.post("/local/join", json={"invite": x})
                assert (r.status_code, r.json()) == (200, {"friends": False})
            # a friend by invite can be parted from on the page, on a node that looks for nobody, too
            b, told = n.agent.buyer, []
            b._push = lambda url, data: told.append((url, data["type"])) or asyncio.sleep(0)
            b.new_friend("did:key:bea", "http://127.0.0.1:1")
            assert b.social is None and (await c.post("/local/person", json={"did": "did:key:nobody", "end": True})).status_code == 409
            assert (await c.post("/local/person", json={"did": "did:key:bea", "end": True})).json() == {"ended": "did:key:bea"} and not b.friends
            assert told == [("http://127.0.0.1:1", "agora.friend.end")]
        await n.http.aclose()
    asyncio.run(scenario())
