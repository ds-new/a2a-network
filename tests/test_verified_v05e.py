"""What the ninth verification (docs/reports/v0.5-verification-9.md) found in the repairs after the eighth."""

import asyncio
import itertools
import json
import time

import httpx
import pytest
from test_e2e import run as run_e2e
from test_hardening import shop_of
from test_node import IDENT, doc, fake_services
from test_prosumer import RAW, run
from test_reading import Model, needs, offered, verdicts
from test_store_and_gossip import offer
from test_verified_v05b import said, talks

from agora import clock
from agora.agents.base import reply
from agora.agents.merchant import Listing
from agora.crypto import KeyPair
from agora.llm import LLMClient, LLMUnavailable
from agora.mind.reading import Reader
from agora.node import store as st
from agora.node.config import ConfigError, parse_config
from agora.node.localnet import LocalNet
from agora.node.runtime import Node
from agora.protocol.schema import PHYSICAL, make_offer
from agora.protocol.store import ObjectStore, parse
from agora.skills.wording import OF_A_REQUEST, points_asked


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


# ------------------------------------------------------------------------------------------------ what is written down


def node_of(tmp_path, role="prosumer"):
    return Node(parse_config(doc(role), base_dir=tmp_path), http=httpx.AsyncClient())


async def lived(tmp_path):
    """The state directory of a maker that has beans, a shelf, an order of its own that is paid into escrow, and something in the log that is in no snapshot."""
    n = node_of(tmp_path)
    n.open(IDENT, fake_services())
    n.agent.seller.stock["raw:coffee"] = 25
    await n.agent.seller.produce("coffee")
    need = n.agent.buyer.profile.add_need(text="a grinder", kind=PHYSICAL, category="grinder", max_price=50.0)
    n.snapshot()
    tok = offer("shop", "grinder", title="a grinder", price=30.0)
    n.agent.buyer._record_order("escrow-1", {"offer": tok, "source": "search", "kind": PHYSICAL, "producer": KeyPair.from_seed("shop").did, "checkout": "x", "escrow": fake_services().escrows[0].did, "receipt": "paid", "amount": 30.0,
                                             "currency": "USD", "at": clock.now(), "reclaimableAt": clock.now() + 86400, "unitPrice": 30.0, "listPrice": 30.0, "quantity": 1, "firstSeen": "search"}, need)
    n.journal.close()
    n.ahead.close()
    return {p.name: p.read_bytes() for p in n.state_dir.iterdir() if p.is_file()}


def test_a_field_that_this_version_does_not_know_is_no_reason_not_to_start(tmp_path):
    """The version before wrote one more thing down about every need, and no node that had bought anything started any more."""
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        s = json.loads((d / st.STATE).read_text())
        for x in (*s["buy"]["needs"], *s["sell"]["listings"].values()):
            x["of a version to come"] = 1
        (d / st.STATE).write_text(json.dumps(s))
        log = [json.loads(x) for x in (d / st.AHEAD).read_text().splitlines()]
        assert any((e.get("need") or {}).get("need_id") for e in log)
        (d / st.AHEAD).write_text("".join(json.dumps({**e, **({"need": {**e["need"], "of a version to come": 1}} if e.get("need") else {})}) + "\n" for e in log))
        n = node_of(tmp_path)
        assert n.open(IDENT, fake_services())[0] is False and n.opened
        assert n.agent.seller.stock["raw:coffee"] == 15 and sum(x.inventory for x in n.agent.seller.listings.values()) == 10
        assert list(n.agent.buyer.open_orders) == ["escrow-1"] and [x.text for x in n.agent.buyer.profile.needs] == ["a grinder"]
        await n.close()
        assert list(json.loads((d / st.STATE).read_text())["buy"]["open_orders"]) == ["escrow-1"]
    asyncio.run(scenario())


@pytest.mark.parametrize("broken", ["cut off", "another shape", "in the log"])
def test_a_start_that_fails_leaves_everything_as_it_is(tmp_path, broken, monkeypatch):
    """It wrote an empty state over the old one when it closed; and the second start went well, with nothing."""
    async def scenario():
        await lived(tmp_path)
        d = tmp_path / "st"
        good = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
        if broken == "cut off":
            (d / st.STATE).write_bytes(good[st.STATE][:-40])
        elif broken == "another shape":
            s = json.loads(good[st.STATE])
            s["buy"]["needs"] = [7]
            (d / st.STATE).write_text(json.dumps(s))
        else:
            monkeypatch.setattr(st, "catch_up", lambda *a, **k: 1 / 0)
        before = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
        for _ in range(2):
            n = node_of(tmp_path)
            with pytest.raises(RuntimeError, match="Nothing there has been changed"):
                n.open(IDENT, fake_services())
            await n.close()
            now = {p.name: p.read_bytes() for p in d.iterdir() if p.is_file()}
            assert not n.opened and now[st.STATE] == before[st.STATE] and now[st.AHEAD] == before[st.AHEAD] != b""
        monkeypatch.undo()
        (d / st.STATE).write_bytes(good[st.STATE])
        (d / st.AHEAD).write_bytes(good[st.AHEAD])
        n = node_of(tmp_path)
        n.open(IDENT, fake_services())
        assert list(n.agent.buyer.open_orders) == ["escrow-1"] and n.agent.seller.stock["raw:coffee"] == 15
        await n.close()
    asyncio.run(scenario())


def test_a_mistake_in_the_settings_is_still_called_that(tmp_path):
    async def scenario():
        d = doc("consumer")
        d["buy"]["need"] = [{"text": "beans", "kind": "physical", "category": "coffee", "max_price": 35.0, "quantity": 40}]
        n = Node(parse_config(d, base_dir=tmp_path), http=httpx.AsyncClient())
        with pytest.raises(ConfigError, match="at most"):
            n.open(IDENT, fake_services())
        await n.close()
        assert not (tmp_path / "st" / st.STATE).exists()          # (so the next start is still the first one)
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ prices


@pytest.mark.parametrize("base, factor, per, drift", [(18.5, 1.0, 1, 0.01), (9.0, 1.0, 0.25, 0.0), (20.0, 0.85, 1, 0.01)])
def test_a_maker_with_next_to_no_margin_goes_on_making_things(base, factor, per, drift):
    """At its lowest price what was left for the input was what that had cost last time, give or take a cent, less what is nobody's business."""
    async def scenario(w):
        for i in range(8):
            maker = w.maker(f"maker{i}", stock=0, funds=50_000.0)
            s, price = maker.seller, 8.0
            s.capabilities["coffee"].update(base_price=base, inputs={RAW: per})
            s.price_factor["coffee"] = factor
            for _ in range(10):
                limit = maker._input_price_limit(RAW)
                assert limit >= round(price, 2), (i, limit, price)
                s.input_arrived(RAW, 40, round(price, 2))
                price *= 1 + drift
            assert maker._input_price_limit(RAW) <= max(1.05 * s.input_cost[RAW], s.price_for("coffee") / 1.15 / per) + 0.01        # (and not anything at all)
    run(scenario)


def test_an_order_for_an_input_follows_the_settings_when_they_change():
    """As when a node of v0.4 goes on with this version, and its owner takes out the words that nothing is called."""
    async def scenario(w):
        maker = w.maker("maker", stock=0)
        maker.inputs_cfg[RAW]["text"] = "green coffee beans wholesale"
        need = maker.request_input(RAW)
        assert need.text == "green coffee beans wholesale"
        del maker.inputs_cfg[RAW]["text"]
        now = maker.request_input(RAW)
        assert now is not need and now.text == RAW and not need.is_open() and maker.request_input(RAW) is now
    run(scenario)


def test_the_least_that_a_person_takes_cannot_be_worked_out_from_ten_things():
    async def scenario(w):
        shop = shop_of(w)

        def put_up(n, least):
            return Listing(sku=f"n{n}", kind=PHYSICAL, title=f"mug {n}", description="x", category="coffee", tags=[], list_price=40.0, cost=least / 1.15, least=least, inventory=1, ship_regions=["SG"])
        got = {shop.lowest_price(put_up(i, 20.0)) for i in range(12)}
        assert len(got) == 1 and 20.0 <= min(got) <= 21.2 + 0.01
        assert len({shop.lowest_price(put_up(i, 20.0 + i)) / (20.0 + i) for i in range(9)}) > 5             # (another least price, another share)
    run(scenario)


def test_there_is_something_that_nobody_knows_about_every_price():
    async def scenario(w):
        shops = [shop_of(w, f"shop{i}") for i in range(6)]
        for s in shops:
            old = Listing(sku="o", kind=PHYSICAL, title="o", description="x", category="made no more", tags=[], list_price=40.0, cost=15.0, inventory=1, ship_regions=["SG"])
            assert s.nobody_knows("made no more") == 0.0 and 17.25 <= s.lowest_price(old) <= 1.06 * 17.25 + 0.01
            s.capabilities["coffee"] = {"kind": PHYSICAL, "unit_cost": 0.4, "base_price": 30.0, "inputs": {RAW: 1}}         # (what its input usually costs is not said)
            assert 0.0 <= s.nobody_knows("coffee") <= 0.06 * 15.0
        assert len({s.lowest_price(old) for s in shops}) > 4 and max(s.nobody_knows("coffee") for s in shops) > 0.1
    run(scenario)


# ------------------------------------------------------------------------------------------------ what was asked for


def test_one_who_answers_everything_does_not_push_out_what_others_have_answered():
    async def scenario(w):
        a, b, c = (w.person(n, ["coffee"], browse=False) for n in "abc")
        await w.up()
        good, n, peers = [offer(f"tea{i}", "tea", title=f"tea {i}", ttl=100) for i in range(10)], itertools.count(), dict(a.peers)

        async def honest(ctx, data, handle):
            return reply({"type": "agora.found", "objects": good})

        async def junk(ctx, data, handle):
            return reply({"type": "agora.found", "objects": [offer(f"junk{i}", "tea", title=f"junk {i}", ttl=100) for i in itertools.islice(n, 20)]})
        b.handlers["agora.find"], c.handlers["agora.find"] = honest, junk
        a.peers = {k: p for k, p in a.peers.items() if k == b.did}
        a.store.shares["tea", "sellers"] = 4
        assert await a.find({"tea"}, like="tea") == 10
        a.peers = {k: p for k, p in peers.items() if k == c.did}
        for _ in range(45):
            clock.get_clock().advance(60)
            await a.find({"tea"}, like="tea")
            a.store.gc()
        assert sum(p["title"].startswith("tea ") for _, p in a.store.offers.values()) == 10 and len(a.store.asked_for()) == 400
    run(scenario)


def test_what_was_asked_for_and_has_another_price_now_is_still_what_was_asked_for():
    def at(price):
        clock.get_clock().advance(60)
        return make_offer(KeyPair.from_seed("bookshop"), producer_url="http://x/a2a", kind=PHYSICAL, title="The Hobbit", description="d", category="books", price=price, inventory=3, ship_regions=["SG"], sku="one", ttl_hours=150)[0]
    s, old = ObjectStore(), at(12.0)
    s.lot, s.shares["books", "sellers"] = ~parse(old).lot & 15, 4                # another share than this seller's
    assert s.add(old, asked="books") is not None
    (until, _), = s.asked_for().values()
    assert s.add(at(11.0)) is not None and [p["price"]["amount"] for _, p in s.offers.values()] == [11.0]
    assert list(s.asked_for().values()) == [[until, "books"]]                    # (and no longer than before)


# ------------------------------------------------------------------------------------------------ the client of a model


def test_a_question_takes_no_longer_than_it_may_however_often_it_is_tried():
    async def scenario():
        async def one(r, w):
            head = await r.readuntil(b"\r\n\r\n")
            busy = b"/busy/" in head
            try:
                if busy:
                    await asyncio.sleep(0.2)
                    w.write(b"HTTP/1.1 429 X\r\nRetry-After: 3\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
                    await w.drain()
                    w.close()
                    return
                w.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nConnection: close\r\n\r\n")
                while True:
                    w.write(b"\n")
                    await w.drain()
                    await asyncio.sleep(0.05)
            except (ConnectionError, asyncio.CancelledError):
                pass
        server = await asyncio.start_server(one, "127.0.0.1", 0)
        for path in ("busy", "open"):
            c = LLMClient({"provider": "openai", "base_url": f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}/{path}", "model": "m", "api_key": ""}, timeout=0.6)
            t0 = time.monotonic()
            with pytest.raises(LLMUnavailable, match="no answer within 0.6 s"):
                await c.chat([{"role": "user", "content": "?"}])
            assert time.monotonic() - t0 < 1.5 and c.failures == 1
            await c.aclose()
        server.close()
    asyncio.run(scenario())


def test_a_key_of_words_is_not_repeated_either_and_the_beginning_of_every_key_is_no_secret():
    async def scenario():
        async def hears(key, text):
            return await talks(lambda h: said(text), key=key).chat([{"role": "user", "content": "?"}])
        assert await hears("correct-horse-battery-staple", "you sent correct-horse-battery-staple") == "you sent [key]"
        mine = "sk-ant-api03-Ab3dEf9hiJ2kL0mNo7QrS"
        assert await hears(mine, '{"title": "sk-ant-api03 pan"}') == '{"title": "sk-ant-api03 pan"}'
        assert await hears(mine, f"you sent {mine[:22]}") == "(it quotes the key)"
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ reading


def test_whose_text_it_is_that_several_have_is_who_has_sold_most():
    """Somebody with one sale copied the text of an honest seller three times, and had fifteen new ones a round: then that text was one more of his."""
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        need, = needs(alice, "pan induction steel")
        one, crowd = KeyPair.from_seed("one sale, to itself"), KeyPair.from_seed("crowd")
        sold = {shop.did: 25, one.did: 1}
        alice.store.merchant_stats = lambda did: {"buyers": sold.get(did, 0), "sales": sold.get(did, 0), "refunds": 0, "complaints": 0}
        honest = offered(shop, "skillet for every hob, made of iron")
        h = honest.offer

        def mk(key, title, sku, desc="x"):
            t, o = make_offer(key, producer_url="http://x/a2a", kind=PHYSICAL, title=title, description=desc, category="kitchen", tags=h["tags"] if title == h["title"] else [], price=20.0, inventory=5, ship_regions=["SG"], sku=sku)
            return type(honest)(o["offerId"], t, o, "producer-query")
        rest = [mk(one, f"pan induction steel {i}", f"s{i}") for i in range(15)] + [mk(crowd, f"pan induction steel c{i}", f"c{i}") for i in range(16)]
        copies = [mk(one, h["title"], f"copy{i}", h["description"]) for i in range(3)]
        for order in ([*rest, honest, *copies], [*copies, *rest, honest], [honest, *copies, *rest]):
            alice.take_reader(Reader(m := Model(verdicts())))
            alice.memory.readings.clear()
            await alice.text_reader.read(alice, order, [need])
            assert any("skillet" in o["title"] for o in m.asked[0]["offers"])
    run_e2e(scenario)


def test_a_thousand_long_requests_do_not_hold_up_a_shop():
    texts = ["".join(chr(0x4e00 + (i * 7919 + j * 104729) % 20000) for j in range(2000)) for i in range(300)]
    t0 = time.process_time()
    for t in texts:
        points_asked(t)
    assert time.process_time() - t0 < 0.4 and all(points_asked(t) == points_asked(t[:OF_A_REQUEST] + "and so on") for t in texts[:5])


# ------------------------------------------------------------------------------------------------ the local network


def test_nobody_is_there_to_be_killed_yet(tmp_path):
    net = LocalNet(tmp_path / "net", [], ticks=1, kills=3, seed=9)
    net._stir()
    assert net.killed == [] and net.kills_left == 3
