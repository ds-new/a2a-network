"""What the eighth verification (docs/reports/v0.5-verification-8.md) found in the repairs after the seventh. (What it found about names and about the room that
texts take is in test_words_alone.py.)"""

import asyncio
import itertools
import json
import time

import pytest
from test_e2e import run as run_e2e
from test_hardening import shop_of
from test_prosumer import RAW, goods, run
from test_reading import Model, needs, offered, verdicts
from test_store_and_gossip import offer
from test_verified_v05b import said, talks
from test_verified_v05c import shop_with

from agora import clock
from agora.a2a.client import A2AClient
from agora.agents.base import reply
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, loads
from agora.llm import LLMClient, LLMUnavailable, extract_json
from agora.mind.reading import Reader
from agora.node.store import ObjectJournal
from agora.protocol.schema import INFORMATION, PHYSICAL, make_capability_card, make_endorsement, make_offer, verify_capability_card
from agora.protocol.store import KEEPS_ASKED_S, PER_AUTHOR, ObjectStore, parse
from agora.skills.wording import points_asked, points_had


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


# ------------------------------------------------------------------------------------------------ what is bought for a request


@pytest.mark.parametrize("ask, title, category, limit, bought", [
    ("5 g saffron", ".5 g saffron", "spices", 40.0, False), (".5 mm drill bit", "5 mm drill bit", "tools", 12.0, False), ("Looking for Alaska", "Alaska", "books", 20.0, False), ("gift card $50", "Gift card, $10", "gift-cards", 50.0, False),
    ("I want A Game of Thrones", "Game of Thrones", "books", 30.0, False), ("I want some coffee", "House blend", "coffee", 30.0, False),
    ("5 g saffron", "5 g saffron", "spices", 40.0, True), ("Looking for Alaska", "Looking for Alaska", "books", 20.0, True), ("t-shirts", "Band T-shirt", "t-shirts", 30.0, True), ("coffee-news", "Harvest", "coffee-news", 30.0, True),
    ("raw:coffee", "Beans", "raw:coffee", 30.0, True)])
def test_an_agent_that_cannot_read_buys_what_is_called_that_and_nothing_else(ask, title, category, limit, bought):
    async def scenario(w):
        def make(cat, paid, price):
            return Listing(sku="s", kind=PHYSICAL, title=title, description="as the title says", category=category, tags=[], list_price=price, cost=4.0, inventory=5, ship_regions=["SG"], quality=0.9)
        shop, alice = w.seller("shop", {category: {"kind": PHYSICAL, "unit_cost": 4.0, "base_price": 10.0}}, make), w.person("alice", [], funds=300.0, browse=False)
        alice.profile.exact_words = True
        await w.up()
        await shop.produce(category)
        need = alice.profile.add_need(text=ask, kind=PHYSICAL, category=category, max_price=limit)
        for _ in range(4):
            await alice.step()
            await shop.step()
            clock.get_clock().advance(3600)
        assert (need.status == "satisfied") is bought and (w.bank.balances[alice.principal_did] < 300.0) is bought
    run(scenario)


# ------------------------------------------------------------------------------------------------ what a thing costs the seller


def test_whatever_is_put_together_leads_to_one_number_and_that_is_not_the_cost():
    """The rules by which prices come about can be read by everybody, so two or three numbers are enough to solve for what they come from: the price on a maker's card and
    the limit of its request, at two prices; its first bid; its last price before and after its supplier raised his. All of them give the same, a little above the real cost."""
    async def scenario(w):
        maker = w.maker("roaster", stock=0)
        s, work, solved = maker.seller, 7.0, []
        farm = w.seller("farm", {RAW: {"kind": PHYSICAL, "unit_cost": 5.0, "base_price": 21.0, "min_quantity": 30}}, goods(RAW, inventory=500, min_quantity=30, cost=18.0))
        await w.up()

        def card():
            return verify_capability_card(s.capability_card())["categories"]["coffee"]["priceFrom"]
        pairs = []
        for f in (1.0, 0.95, 0.9, 1.08):                              # its price goes down and up, as prices do
            s.price_factor["coffee"] = f
            for n in maker.buyer.profile.needs:
                n.status = "expired"
            pairs.append((card(), maker.request_input(RAW).max_price))
        for (p1, l1), (p2, l2) in itertools.combinations(pairs, 2):
            assert abs((l2 - l1) - (p2 - p1) / 1.15) < 0.03           # (a straight line of slope one: no secret factor to be had from it)
        solved += [p / 1.15 - limit for p, limit in pairs]
        s.price_factor["coffee"] = 1.0
        for n in maker.buyer.profile.needs:
            n.status = "expired"
        await farm.produce(RAW)
        await w.gossip()
        heard, old = [], farm.handlers["agora.counter"]

        async def listen(ctx, data, handle):
            heard.append(data.get("price"))
            return await old(ctx, data, handle)
        farm.handlers["agora.counter"] = listen
        maker.request_input(RAW)
        await maker.buy_step()
        assert heard
        solved.append(card() / 1.15 - heard[0] / 0.75 / (1 - 3 * maker.buyer.profile.waiting_costs))     # (it opens at three quarters of its limit, less the days on the way: that can be read in the code, too)

        def least(cost):
            return s.lowest_price(Listing(sku="b", kind=PHYSICAL, title="b", description="x", category="coffee", tags=[], list_price=90.0, cost=cost, inventory=5, ship_regions=["SG"]))
        solved += [least(work + beans) / 1.15 - beans for beans in (8.0, 9.0, 12.0)]           # (its supplier knows what the beans cost)
        assert max(solved) - min(solved) < 0.03, solved
        assert work + 0.01 < min(solved) and max(solved) <= work + 0.06 * 15.0 + 0.02, solved
    run(scenario)


def test_an_article_to_read_says_nothing_about_goods_of_the_same_category():
    async def scenario(w):
        shop = shop_of(w)
        text = Listing(sku="t", kind=INFORMATION, title="how to roast", description="x", category="coffee", tags=[], list_price=20.0, cost=0.0, content="...")
        beans = Listing(sku="b", kind=PHYSICAL, title="beans", description="x", category="coffee", tags=[], list_price=30.0, cost=15.0, inventory=5, ship_regions=["SG"])
        assert shop.lowest_price(text) == 10.0 and 17.25 < shop.lowest_price(beans) <= 1.06 * 17.25 + 0.01      # (half of what stands on it, which everybody can work out)
        said = [Listing(sku=f"mug {i}", kind=PHYSICAL, title="mug", description="x", category="coffee", tags=[], list_price=30.0, cost=20.0 / 1.15, least=20.0, inventory=1, ship_regions=["SG"]) for i in range(9)]
        got = [shop.lowest_price(x) for x in said]              # what its principal has set a least price for: never less, and the same for all that are to fetch as much
        assert min(got) >= 20.0 and max(got) <= 21.2 + 0.01 and len(set(got)) == 1
    run(scenario)


# ------------------------------------------------------------------------------------------------ what was asked for


def test_what_was_turned_away_for_lack_of_room_can_be_looked_for():
    """It came by with the gossip, when nobody wanted it, and its shop had sixteen newer things. For a day after that the sieve said that it was here."""
    async def scenario(w):
        shop, alice, bob = shop_with(w, 30), w.person("alice", ["books"], funds=300.0, browse=False), w.person("bob", ["books"], funds=300.0, browse=False)
        alice.profile.exact_words, alice.profile.compare_quotes, alice.profile.use_evidence = True, False, False
        await w.up()
        for _ in range(30):
            await shop.produce("books")
            clock.get_clock().advance(60)
        await w.gossip(3)

        def there():
            return "The Hobbit" in {p["title"] for _, p in alice.store.offers.values()}
        assert not there() and alice.store.count("offer") == PER_AUTHOR["offer"] and bob.store.count("offer") == PER_AUTHOR["offer"]
        assert await alice.find({"books"}, like="The Hobbit") > 0 and there()
        clock.get_clock().advance(60)
        await w.gossip(2)
        assert there()                                          # and it stays, however much else of that shop comes by
        before = sum(a.store.refused for a in w.agents)
        await alice.find({"books"}, like="The Hobbit")
        assert sum(a.store.refused for a in w.agents) == before
    run(scenario)


def test_what_we_know_something_newer_about_is_not_sent_again_when_we_look_for_something():
    s, key = ObjectStore(), KeyPair.from_seed("shop")

    def at(price):
        clock.get_clock().advance(60)
        return make_offer(key, producer_url="http://x/a2a", kind=PHYSICAL, title="t", description="d", category="books", price=price, inventory=3, ship_regions=["SG"], sku="one")[0]
    old, new = at(20.0), at(18.0)
    s.add(new)
    s.add(old)
    s.per_author["offer"] = 1
    other = offer("shop", "books", title="other")
    s.add(other)
    names = {parse(x).gid: n for n, x in (("old", old), ("new", new), ("other", other))}

    def named(**kw):
        got = s.holdings({"books"}, ("offer",), **kw)
        return {names[got[i:i + 8]] for i in range(0, len(got), 8)}
    assert named() == {"old", "new", "other"} and named(asking=True) == {"old", "other"}           # ("new" had to go for lack of room)


def test_who_answers_does_not_say_what_the_question_was_about():
    """Twenty cards, each with another first category, were twenty subjects with one answer each; and pushed out what had been asked for about tea."""
    async def scenario(w):
        a, b = w.person("a", ["coffee"], browse=False), w.person("b", ["coffee"], browse=False)
        await w.up()
        tea, n, about = [offer(f"tea{i}", "tea", title=f"tea {i}") for i in range(10)], itertools.count(), ["tea"]
        entry = {"kind": "physical", "priceFrom": 1.0, "leadDays": 1, "madeToOrder": False, "minQuantity": 1, "advises": False, "trade": False}

        async def answers(ctx, data, handle):
            cards = [make_capability_card(KeyPair.from_seed(f"j{i}"), agent_url="http://x/a2a", categories={f"aa{i:06d}": dict(entry), "coffee": dict(entry)}, regions=["SG"]) for i in itertools.islice(n, 20)]
            return reply({"type": "agora.found", "objects": tea if about[0] == "tea" else cards})
        b.handlers["agora.find"] = answers
        a.peers = {k: p for k, p in a.peers.items() if k == b.did}
        a.store.shares["tea", "sellers"] = 4
        assert await a.find({"tea"}, like="tea") == 10
        about[0] = "coffee"
        for _ in range(25):
            clock.get_clock().advance(60)
            await a.find({"coffee"}, like="coffee")
            a.store.gc()
        assert sum(p["category"] == "tea" for _, p in a.store.offers.values()) == 10 and len(a.store.asked_for()) == 400
    run(scenario)


def test_what_was_asked_for_is_still_kept_after_a_restart(tmp_path):
    s, key, journal = ObjectStore(), KeyPair.from_seed("bigshop"), ObjectJournal(tmp_path)
    tokens = []
    for i in range(30):
        tokens.append(offer("bigshop", "books", title=f"book {i}", ttl=100))
        clock.get_clock().advance(60)
    for i, t in enumerate(tokens):
        if s.add(t, asked="books" if i == 0 else None) is not None:
            journal.append(t)
    journal.close()
    saved = json.loads(json.dumps(s.asked_for()))
    again, without = ObjectStore(), ObjectStore()
    ObjectJournal(tmp_path).replay(without)
    assert tokens[0] in s.tokens() and tokens[0] not in without.tokens() and key.did in s.offers_by_producer
    (tmp_path / "objects.jsonl").write_text("".join(json.dumps(t) + "\n" for t in tokens))
    ObjectJournal(tmp_path).replay(again, saved)
    assert tokens[0] in again.tokens() and again.asked_for() == saved and again.count("offer") == 17
    clock.get_clock().advance(KEEPS_ASKED_S + 60)
    again.gc()
    again.add(offer("bigshop", "books", title="one more"))
    assert again.asked_for() == {} and tokens[0] not in again.tokens()


def test_a_node_writes_down_what_it_has_asked_for_and_reads_first_whom_it_knows(tmp_path):
    import httpx
    from test_node import IDENT, doc, fake_services

    from agora.node.config import parse_config
    from agora.node.runtime import Node

    async def scenario():
        cfg = parse_config(doc("consumer"), base_dir=tmp_path)
        first = Node(cfg, http=httpx.AsyncClient())
        first.open(IDENT, fake_services())
        a, shop = first.agent, "bigshop"
        a.subscriptions[KeyPair.from_seed(shop).did] = "http://x/a2a"
        for i in range(40):                      # more than anybody could have of a stranger
            clock.get_clock().advance(60)
            await a.ingest([offer(shop, "books", title=f"b{i}", ttl=100)])
        await a.ingest([wish := offer("another", "books", title="wish", ttl=100)], asked="books")
        assert a.store.count("offer") == 41
        first.snapshot()
        first.journal.close()
        second = Node(cfg, http=httpx.AsyncClient())
        second.open(IDENT, fake_services())
        assert second.agent.store.count("offer") == 41 and list(second.agent.store.asked_for()) == [parse(wish).gid.hex()]
    asyncio.run(scenario())


def test_a_recommendation_that_was_here_already_is_kept_with_what_it_is_about():
    s, wish = ObjectStore(), offer("shop", "books", title="The Hobbit")
    told = make_endorsement(KeyPair.from_seed("friend"), offer_token=wish)
    s.add(told)
    assert s.add(told, asked="books") is None and len(s.asked_for()) == 2
    for i in range(20):
        clock.get_clock().advance(1)
        s.add(offer("shop", "books", title=f"other {i}"))
    assert wish in s.tokens() and told in s.tokens()


# ------------------------------------------------------------------------------------------------ the model and its server


@pytest.mark.parametrize("key", ["sk-no-key-required", "no-key-required", "sk-placeholder", "EMPTY", "not-needed"])
def test_a_good_answer_is_not_thrown_away_for_a_word_that_is_in_a_dummy_key(key):
    async def scenario():
        good = "a lock, no key required; no separate adapter is required, not needed; a placeholder; EMPTY"
        assert await talks(lambda h: said(good), key=key).chat([{"role": "user", "content": "?"}]) == good
    asyncio.run(scenario())


@pytest.mark.parametrize("key", ["hunter2pass", "Zq83kLmP20xvB7Q9", "sk-made-up03-Ab3/d+Ef9_hiJ2-kL0mNo/7Q"])
@pytest.mark.parametrize("status", [200, 401])
def test_no_piece_of_a_key_is_repeated_from_its_beginning_or_in_another_spelling(key, status):
    from urllib.parse import quote

    from starlette.responses import Response

    async def scenario():
        for quoted in (key, key[:-1], key[:15], quote(key, safe=""), "-".join(key[i:i + 4] for i in range(0, len(key), 4)), key.upper()):
            text = f"invalid key {quoted} given"
            c = talks(lambda h, text=text: Response(json.dumps(said(text)) if status == 200 else text, status_code=status, media_type="application/json"), key=key)
            try:
                heard = await c.chat([{"role": "user", "content": "?"}])
            except LLMUnavailable as exc:
                heard = str(exc)
            assert "[key]" in heard or "(it quotes the key)" in heard, (quoted, heard)
    asyncio.run(scenario())


def test_half_a_character_in_the_json_of_a_model_is_not_kept():
    got = extract_json('{"requests": [{"id": "n1", "why": "a good one \\ud83d", "fits": []}], "\\udc00": "\\ud83d\\ude00 whole"}')
    assert got["requests"][0]["why"] == "a good one ?" and got["?"] == "😀 whole"

    async def scenario(w):
        alice = w["alice"]
        alice.take_reader(Reader(Model(lambda obs, n: '{"requests": [{"id": "%s", "why": "good \\ud83d", "fits": [], "open": []}], "steers": []}' % obs["requests"][0]["id"])))
        need, = needs(alice, "pan for induction")
        await alice.text_reader.read(alice, [offered(w["shop"], "wok")], [need])
        json.dumps([need.found, alice.memory.summary(6)], ensure_ascii=False).encode("utf-8")
        assert need.found["why"] == "good ?"
    run_e2e(scenario)


def test_a_question_that_cannot_be_written_down_as_it_is_is_asked_all_the_same():
    async def scenario():
        c = talks(lambda h: said("yes"))
        assert await c.chat([{"role": "user", "content": "half \ud83d"}]) == "yes" and c.failures == 0
    asyncio.run(scenario())


def test_a_server_that_keeps_the_line_open_is_not_waited_for():
    async def scenario():
        async def one(r, w):
            await r.readuntil(b"\r\n\r\n")
            w.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nConnection: close\r\n\r\n")
            try:
                while True:
                    w.write(b"\n")
                    await w.drain()
                    await asyncio.sleep(0.05)
            except (ConnectionError, asyncio.CancelledError):
                pass
        server = await asyncio.start_server(one, "127.0.0.1", 0)
        c = LLMClient({"provider": "openai", "base_url": f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}", "model": "m", "api_key": ""}, retries=0, timeout=0.4)
        t0 = time.monotonic()
        with pytest.raises(LLMUnavailable, match="no answer within 0.4 s"):
            async with asyncio.timeout(10):
                await c.chat([{"role": "user", "content": "?"}])
        assert time.monotonic() - t0 < 3 and c.failures == 1
        await c.aclose()
        server.close()
    asyncio.run(scenario())


def test_after_a_rest_one_request_finds_out_and_the_others_wait_for_what_it_says():
    async def scenario():
        there, asked = [False], [0]

        class Server:
            async def post(self, *a, **kw):
                asked[0] += 1
                await asyncio.sleep(0.01)
                if not there[0]:
                    raise OSError("nobody there")
                return type("R", (), {"status_code": 200, "json": lambda self: said("fine"), "headers": {}})()
        c = LLMClient({"provider": "openai", "base_url": "http://x", "model": "m", "api_key": ""}, http=Server(), retries=2, trip_after=2, rest_s=0.05, backoff_s=0.001)

        async def many(n):
            return await asyncio.gather(*(c.chat([{"role": "user", "content": "?"}]) for _ in range(n)), return_exceptions=True)
        await many(2)
        assert c.down
        await asyncio.sleep(0.06)
        asked[0] = 0
        assert all(isinstance(x, LLMUnavailable) for x in await many(20)) and asked[0] == 1 and c.down
        await asyncio.sleep(0.06)
        there[0], asked[0] = True, 0
        assert await many(20) == ["fine"] * 20 and asked[0] == 20 and not c.unsure
    asyncio.run(scenario())


def test_somebody_who_has_sold_once_does_not_get_all_the_places_for_those_who_have_sold():
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        need, = needs(alice, "pan induction steel")
        one, crowd = KeyPair.from_seed("one sale, to itself"), [KeyPair.from_seed(f"junk {i}") for i in range(4)]
        sold = {shop.did: 25, one.did: 1}
        alice.store.merchant_stats = lambda did: {"buyers": sold.get(did, 0), "sales": sold.get(did, 0), "refunds": 0, "complaints": 0}
        alice.take_reader(Reader(m := Model(verdicts())))
        honest = offered(shop, "skillet for every hob, made of iron")

        def junk(k, i):
            t, o = make_offer(k, producer_url="http://x/a2a", kind=PHYSICAL, title=f"pan induction steel {i}", description="x", category="kitchen", price=20.0, inventory=5, ship_regions=["SG"], sku=f"s{i}")
            return type(honest)(o["offerId"], t, o, "producer-query")
        await alice.text_reader.read(alice, [*(junk(k, 16 * j + i) for j, k in enumerate([one, *crowd]) for i in range(16)), honest], [need])
        assert len(m.asked[0]["offers"]) == 24 and any("skillet" in o["title"] for o in m.asked[0]["offers"])
    run_e2e(scenario)


# ------------------------------------------------------------------------------------------------ small things


def test_the_first_question_for_something_takes_no_time_that_anybody_would_notice():
    """Six thousand characters each, sixteen of each of ten sellers: it is three hundred characters of each that are looked at."""
    async def scenario(w):
        a, b = w.person("a", ["coffee"], browse=False), w.person("b", ["coffee"], browse=False)
        await w.up()
        for i in range(160):
            text = "".join(chr(0x4e00 + (i * 7919 + j * 104729) % 20000) for j in range(3000))
            tok, _ = make_offer(KeyPair.from_seed(f"s{i // 16}"), producer_url="http://x/a2a", kind=PHYSICAL, title=text[:200], description=text[:300], category="coffee", tags=[text[300 + 80 * k: 380 + 80 * k] for k in range(30)],
                                price=10.0, inventory=3, ship_regions=["SG"])
            assert b.store.add(tok, whoever=True) is not None
        t0 = time.process_time()
        await a.send(b.rpc_url, {"type": "agora.find", "topics": ["coffee"], "packs": 1, "like": "a mug"})
        assert time.process_time() - t0 < 0.6
    run(scenario)


def test_a_mark_in_front_of_json_that_says_which_way_round_the_bytes_are_is_no_reason_to_turn_it_away():
    assert loads(b'\xef\xbb\xbf{"a": 1}') == loads('\ufeff{"a": 1}') == {"a": 1}
    for half in ('{"a": "\ud83d"}', b'{"a": "\\ud83d"}', b'\xef\xbb\xbf{"a": "\\uD83D"}'):
        with pytest.raises(ValueError):
            loads(half)


@pytest.mark.parametrize("charset, half", [("utf-8", b"\\ud83d"), ("utf-7", b"+2D0-"), ("unicode_escape", b"\\ud83d")])
def test_a_stream_brings_no_halves_of_characters_whatever_it_says_it_is_written_in(charset, half):
    async def scenario():
        async def one(r, w):
            await r.readuntil(b"\r\n\r\n")
            w.write(f"HTTP/1.1 200 OK\r\nContent-Type: text/event-stream; charset={charset}\r\nConnection: close\r\n\r\n".encode() + b'data: {"jsonrpc": "2.0", "id": 1, "result": {"note": "' + half + b'"}}\n\n')
            await w.drain()
            w.close()
        server = await asyncio.start_server(one, "127.0.0.1", 0)
        c, got = A2AClient(), []
        try:
            got = [x async for x in c.stream_message(f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}/", {"messageId": "m", "role": "ROLE_USER", "parts": []})]
        except ValueError:
            pass
        json.dumps(got, ensure_ascii=False).encode("utf-8")
        assert charset != "utf-7" or got == [{"note": "+2D0-"}]
        await c.aclose()
        server.close()
    asyncio.run(scenario())


def test_the_room_for_what_strangers_write_is_small():
    assert points_asked.room + points_had.room <= 32_000_000 and points_asked.used <= points_asked.room
