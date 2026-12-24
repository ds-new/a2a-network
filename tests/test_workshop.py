"""What is made for the shelf takes time (v0.8).

Before, a batch was there in the moment in which its maker had decided on it. In the simulated market somebody who needed a thing by tomorrow got one that nobody could have
made by then; and a real maker to order with ``shelf = true`` would have offered five things as lying on its shelf that nobody had made yet."""

import asyncio
import json

import httpx
import pytest
from test_hardening import cand, shop_of
from test_made_when_it_is_paid import one_made
from test_node import IDENT, SERVICES
from test_prosumer import RAW, Net, peer
from test_verified_v08a import jackets, on_disk
from test_what_can_be_paid import DAY, buyer, run

from agora import clock
from agora.agents.merchant import BEGUN, MerchantAgent
from agora.node import store as st
from agora.node.config import parse_config
from agora.node.runtime import Node, Services, sell_face
from agora.protocol.schema import verify_offer
from agora.sim.world import SimConfig, World


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def on_the_shelf(shop):
    return {p["description"]: p["inventory"] for _, p in shop.active_offer_tokens() if not p["shipping"].get("leadDays")}


def another(w, shop, state, *entries):
    """The same shop, from what is on its disk."""
    again = MerchantAgent("shop", **w._sell(dict(shop.capabilities)), **{**w._base(), "port": shop.port})
    again.lines, again.make_listing, again.text_reader, again.keeps_a_shelf, again.shows = shop.lines, shop.make_listing, shop.text_reader, shop.keeps_a_shelf, shop.shows
    st.restore_seller(again, state)
    for e in entries:
        st.seller_catches_up(again, e)
    return again


def test_what_is_begun_for_the_shelf_is_there_when_it_is_ready():
    async def scenario(w):
        shop = jackets(w, shelf=True, shows=0, wool=40)
        shop.shows = 3
        await w.up()
        assert shop.takes_days("apparel") == 3.0 and await shop.produce("apparel") == BEGUN
        # five different things are being made: the wool is used, the work is paid for, and there is nothing to buy yet
        things = {b["listing"].description for b in shop.workshop.values()}
        assert len(things) == 5 == shop.coming_units("apparel") and shop.stock[RAW] == 35 and shop.metrics.counters["units_made"] == 5
        assert shop.unsold_units("apparel") == 0 and not on_the_shelf(shop) and not shop.listings
        assert shop.batch_size("apparel") is None or shop.batch_size("apparel") <= shop.min_batch
        for _ in range(3):                                   # nothing more is begun because of that
            await shop.step()
            clock.get_clock().advance(DAY - 60)
        assert not on_the_shelf(shop) and shop.coming_units("apparel") == 5
        clock.get_clock().advance(200)
        await shop.step()
        assert on_the_shelf(shop) == dict.fromkeys(things, 1) and not shop.workshop and shop.unsold_units("apparel") == 5
        assert shop.metrics.counters["units_made"] == 5
    run(scenario)


def test_what_was_on_show_meanwhile_is_the_very_thing_that_is_there_then():
    async def scenario(w):
        shop, alice = jackets(w, shelf=True, shows=1), buyer(w)
        await w.up()
        await shop.dress_the_window()
        lst = one_made(shop)
        recipe = shop.recipes[lst.sku]
        assert await shop._put_on_the_shelf(recipe, 1) == BEGUN
        # it can be ordered while one is being made: then another one is made, for whoever has ordered it
        assert lst.to_order and shop.offer_of_sku[lst.sku][1]["shipping"]["leadDays"] == 3
        out = await alice.buy(cand(shop.offer_of_sku[lst.sku][0]), reservation=60.0)
        assert out["status"] == "being_made" and shop.stock[RAW] == 38
        clock.get_clock().advance(3 * DAY + 60)
        await shop.finish_batches()
        assert not lst.to_order and lst.inventory == 1 and shop.listings[lst.sku] is lst and on_the_shelf(shop) == {lst.description: 1}
        await shop.follow_up_orders()
        assert [o["status"] for _, o in await alice.follow_up_orders()] == ["completed"]
        assert lst.inventory == 1 and shop.metrics.counters["units_made"] == 2
    run(scenario)


def test_whoever_makes_it_says_when_it_is_ready_or_that_it_cannot_be_made():
    async def scenario(w):
        shop = jackets(w, shelf=True, shows=1, wool=5)
        await w.up()
        await shop.produce("apparel")
        first, second, *_ = shop.workshop
        a, b = shop.workshop[first]["listing"].description, shop.workshop[second]["listing"].description
        assert await shop.made_ready(first) and on_the_shelf(shop) == {a: 1} and not await shop.made_ready(first)
        assert await shop.cannot_make(second) and not await shop.cannot_make(second)
        assert shop.stock[RAW] == 1 and shop.coming_units("apparel") == 3 and shop.metrics.counters["units_made"] == 4 and shop.batches["apparel"] == 4
        assert [" ".join(words) for _, _, words in shop.not_made] == [b] and on_the_shelf(shop) == {a: 1}
        # (and what cannot be made for somebody who has ordered it is not made for the shelf either)
        shop.shows = 0
        third = next(iter(shop.workshop))
        recipe, lst = shop.workshop[third]["recipe"], shop.workshop[third]["listing"]
        await shop.produce("apparel", units=1, wish=shop._wish(recipe))
        ordered, alice = next(s for s, r in shop.recipes.items() if r == recipe and s in shop.listings), buyer(w)
        out = await alice.buy(cand(shop.offer_of_sku[ordered][0]), reservation=60.0)
        assert out["status"] == "being_made" and shop.coming_units("apparel") == 3 and shop.stock[RAW] == 0
        assert await shop.cannot_make(out["escrowId"]) and third not in shop.workshop and shop.coming_units("apparel") == 2 and shop.stock[RAW] == 2 and lst.sku not in shop.recipes
        shop.stock[RAW], shop.shows = 1, 1
        for _ in range(8):
            clock.get_clock().advance(DAY)
            await shop.step()
        assert lst.description not in {p["description"] for _, p in shop.active_offer_tokens()}
        assert b not in {p["description"] for _, p in shop.active_offer_tokens()} and len(on_the_shelf(shop)) == 3
    run(scenario)


def test_a_crash_makes_nothing_twice_and_loses_nothing():
    async def scenario(w):
        shop = jackets(w, shelf=True, shows=0, wool=7)
        shop.shows = 3
        await w.up()
        log, before = [], on_disk(st.snapshot_seller(shop))
        shop.note = lambda op, data: log.append({"op": op, "t": clock.now(), **on_disk(data)})
        await shop.produce("apparel")
        things = {b["listing"].description for b in shop.workshop.values()}
        ready = {bid: b["readyAt"] for bid, b in shop.workshop.items()}
        for again in (another(w, shop, before, *log), another(w, shop, on_disk(st.snapshot_seller(shop)))):
            assert {bid: b["readyAt"] for bid, b in again.workshop.items()} == ready and again.stock[RAW] == 2 and not again.listings
            assert {b["listing"].description for b in again.workshop.values()} == things
        await shop.made_ready(next(iter(ready)))
        await shop.cannot_make(list(ready)[1])
        for again in (another(w, shop, before, *log), another(w, shop, on_disk(st.snapshot_seller(shop)))):
            assert set(again.workshop) == set(list(ready)[2:]) and len(on_the_shelf(again)) == 1 and again.stock[RAW] == 3 and again.not_made == shop.not_made
            clock.get_clock().advance(3 * DAY)
            await again.finish_batches()
            assert sum(on_the_shelf(again).values()) == 4 == again.unsold_units("apparel") and not again.workshop
            clock.get_clock().advance(-3 * DAY)
    run(scenario)


def test_what_cannot_be_written_down_has_not_happened():
    async def scenario(w):
        shop = jackets(w, shelf=True, shows=1)
        await w.up()
        await shop.dress_the_window()
        lst = one_made(shop)
        await shop._put_on_the_shelf(shop.recipes[lst.sku], 2)
        (bid,) = shop.workshop
        note = shop.note

        def full(op, data):
            raise OSError("no space left on device")
        shop.note = full
        with pytest.raises(OSError):
            await shop.made_ready(bid)
        assert lst.to_order and lst.lead_days == 3 and lst.inventory == shop.min_batch and set(shop.workshop) == {bid}
        shop.note = note
        assert await shop.made_ready(bid) and not lst.to_order and lst.inventory == 2 and not shop.workshop
    run(scenario)


def test_what_is_listed_in_the_settings_is_there_as_before():
    async def scenario(w):
        shop = shop_of(w)
        await w.up()
        assert shop.takes_days("coffee") == 0.0 and verify_offer(await shop.produce("coffee"))["inventory"] > 0 and not shop.workshop
    run(scenario)


def test_the_page_says_what_is_to_be_made_for_the_shelf(tmp_path):
    async def scenario():
        w = Net()
        clock.set_clock(clock.Clock())
        await w.up()
        d = {"agent": {"name": "x", "role": "producer", "state_dir": "x", "port": 1}, "services": SERVICES,
             "model": {"base_url": "http://127.0.0.1:9/v1", "name": "mock", "max_calls_per_day": 0},
             "sell": {"regions": ["SG"], "shelf": True, "shows": 1, "min_batch": 3,
                      "capability": [{"category": "apparel", "kind": "physical", "unit_cost": 20.0, "base_price": 45.0, "lead_days": 4}],
                      "line": [{"category": "apparel", "makes": "a winter jacket", "choices": [["size S", "size M", "size L"], ["with a hood", "no hood"]]}]}}
        d["model"].pop("max_calls_per_day")
        node = Node(parse_config(d, base_dir=tmp_path), http=w.kw["http"])
        node.token = "t" * 40
        node.open(IDENT, Services(bank=peer(w.bank), escrows=[peer(w.escrow)], logistics=peer(w.carrier)))
        s = sell_face(node.agent)
        await node.announce(opening=True)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=node.local_app()), base_url="http://127.0.0.1", headers={"Authorization": f"Bearer {node.token}"}) as c:
            state = (await c.get("/local/state")).json()
            first, second, third = state["forTheShelf"]
            assert first["title"].startswith("a winter jacket") and first["quantity"] == 1 and first["readyAt"] == pytest.approx(clock.now() + 4 * DAY, abs=60) and state["offers"] == []
            # (another start is no reason to begin all of it again)
            await node.announce(opening=True)
            assert s.coming_units("apparel") == 3
            r = await c.post("/local/ready", json={"escrowId": first["id"]})
            assert r.status_code == 200 and r.json()["onTheShelf"] is True
            r = await c.post("/local/cannot", json={"escrowId": second["id"]})
            assert r.json() == {"escrowId": second["id"], "offTheList": True, "alsoOrdered": 0}
            assert (await c.post("/local/ready", json={"escrowId": second["id"]})).status_code == 409
            state = (await c.get("/local/state")).json()
            assert [(o["inventory"], "toOrder" in o) for o in state["offers"]] == [(1, False)] and [x["id"] for x in state["forTheShelf"]] == [third["id"]]
            r = await c.post("/local/offer", json={"category": "apparel"})
            assert r.status_code == 201 and r.json()["offer"] is None and r.json()["beingMade"] == 4 and len((await c.get("/local/state")).json()["forTheShelf"]) >= 2
        await node.close()
        assert json.loads((node.state_dir / st.STATE).read_text())["sell"]["workshop"]
    asyncio.run(scenario())


def test_in_the_simulated_market_nothing_is_there_sooner_than_it_can_be_made():
    async def scenario(**kw):
        w = World(SimConfig(consumers=8, physical_producers=4, info_producers=2, suppliers=2, data_vendors=1, reviewers=2, creators=1, transport="memory", seed=3, **kw))
        begun, there = {}, []
        await w.setup()
        for m in w.sellers:
            if w.meta[m.did]["role"] == "maker" and w.meta[m.did]["honest"]:
                begin, now_there = m._begin, m._there_now

                def note(lst, begin=begin):
                    begun[id(lst)] = clock.now()
                    return begin(lst)

                async def seen(made, batch=None, now_there=now_there):
                    there.append((clock.now() - begun[id(made)]) / DAY)
                    return await now_there(made, batch)
                m._begin, m._there_now = note, seen
        try:
            for r in range(40):
                await w.run_round(r)
        finally:
            await w.close()
        makers = [n for n in w.both if w.meta[n.did]["role"] == "maker"]
        report = w.report()
        shelf = w._made_and_sold()
        assert shelf["units_made"] == shelf["units_sold"] + shelf["units_unsold"] + sum(n.seller.metrics.counters.get("units_written_off", 0) for n in makers)
        assert report["totals"]["money_conserved"] is True
        return begun, there, makers
    begun, there, makers = asyncio.run(scenario())
    assert begun and there and min(there) >= 3.0 and all(m.seller.batch_days for m in makers)
    begun, there, makers = asyncio.run(scenario(batch_days=0))
    assert not begun and all(not m.seller.workshop for m in makers)

