"""What the seventh verification (docs/reports/v0.5-verification-7.md) found in the repairs after the sixth. (What it found about names is in test_words_alone.py, about the
counts of a store in test_exchange.py.)"""

import asyncio
import json
import time

import pytest
from starlette.responses import Response
from test_e2e import run as run_e2e
from test_hardening import shop_of
from test_news_at_the_door import beans
from test_prosumer import RAW, run
from test_reading import Model, needs, offered, verdicts
from test_store_and_gossip import DAY, card, offer, pair
from test_verified_v05b import said, talks
from test_what_is_asked_for import asked

from agora import clock, ids
from agora.agents.merchant import Listing
from agora.crypto import KeyPair, SignatureError, b64url, canonical_json, jws_verify, loads
from agora.llm import MOST_SAID, LLMClient, LLMUnavailable
from agora.mind.reading import Reader
from agora.mind.trajectory import Trajectories
from agora.protocol import packing
from agora.protocol.packing import Known, sieve, unpack
from agora.protocol.records import sign_instruction, verify_instruction
from agora.protocol.schema import INFORMATION, PHYSICAL, TYP, make_endorsement, make_intent, make_offer, verify_capability_card, verify_intent, verify_interest_card
from agora.protocol.store import KEEPS_ASKED_S, PER_AUTHOR, ObjectStore, lot_of
from agora.ranking import retrieval


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


# ------------------------------------------------------------------------------------------------ a question that takes long


@pytest.mark.parametrize("text", ["一二三四五六七八九十" * 1500, "1" * 60_000, "hi " * 20_000, "a@a." * 15_000])
def test_a_signed_question_of_a_stranger_takes_no_longer_than_another(text):
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        await w.up()
        shop.makes_to_wish = True
        await shop.produce("coffee")
        t0 = time.perf_counter()
        for i in range(3):
            q = sign_instruction(alice.key, {"type": "agora.query", "target": shop.did, "need": {"text": text[: len(text) - i], "kind": PHYSICAL, "category": "coffee", "maxPrice": 40.0, "quantity": 1}, "region": "SG"})
            await alice.send(shop.rpc_url, {"type": "agora.query", "query": q})
        assert time.perf_counter() - t0 < 1.0
    run(scenario)


# ------------------------------------------------------------------------------------------------ what was asked for stays


def shop_with(w, n):
    names = iter(["The Hobbit", *(f"The {x} {y}" for x in ("Red", "Blue", "Green", "Old", "New", "Lost") for y in ("House", "River", "Garden", "Road", "Letter"))][:n])

    def make(category, paid, price):
        t = next(names)
        return Listing(sku=t, kind=PHYSICAL, title=t, description="a novel", category="books", tags=["novel"], list_price=price, cost=10.0, inventory=3, ship_regions=["SG"], quality=0.9)
    return w.seller("shop", {"books": {"kind": PHYSICAL, "unit_cost": 10.0, "base_price": 25.0}}, make)


def test_a_shop_that_has_many_things_can_have_the_one_that_is_asked_for():
    """The seventeenth thing of a shop pushed out the first, which was what had been looked for; and the sieve then said for a day that it was here."""
    async def scenario(w):
        shop, alice = shop_with(w, 30), w.person("alice", [], funds=300.0, browse=False)
        alice.profile.exact_words, alice.profile.compare_quotes, alice.profile.use_evidence = True, False, False
        await w.up()
        for _ in range(30):
            await shop.produce("books")
            clock.get_clock().advance(60)
        assert await alice.find({"books"}, like="The Hobbit") == 20

        def there():
            return "The Hobbit" in {p["title"] for _, p in alice.store.offers.values()}
        assert there() and alice.store.count("offer") == 20
        for i in range(20):                                       # and more of the same shop comes by: of that sixteen stay
            clock.get_clock().advance(60)
            alice.store.add(offer("shop", "books", title=f"new {i}"))
            alice.store.add(make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title=f"new {i}", description="x", category="books", price=20.0, inventory=3, ship_regions=["SG"])[0])
        by_shop = alice.store.offers_by_producer[shop.did]
        assert there() and len(by_shop) == 20 + PER_AUTHOR["offer"]
        need = alice.profile.add_need(text="The Hobbit", kind=PHYSICAL, category="books", max_price=30.0)
        await alice.step()
        assert need.status == "satisfied"
        alice.store.known = lambda did: did == alice.did          # (she has bought there since: forget that)
        clock.get_clock().advance(KEEPS_ASKED_S + 60)
        alice.store.gc()
        for i in range(2):
            alice.store.add(make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title=f"later {i}", description="x", category="books", price=20.0, inventory=3, ship_regions=["SG"])[0])
        assert len(alice.store.offers_by_producer.get(shop.did, ())) <= PER_AUTHOR["offer"]
    run(scenario)


def test_recommendations_that_were_asked_for_do_not_count_against_who_gave_them():
    s, friend = ObjectStore(), KeyPair.from_seed("friend")
    s.per_author["endorsement"] = 5
    first = [make_endorsement(friend, offer_token=offer(f"s{i}", ttl=200)) for i in range(4)]
    for t in first:
        clock.get_clock().advance(1)
        assert s.add(t, asked="books") is not None
    for i in range(12):
        clock.get_clock().advance(1)
        s.add(make_endorsement(friend, offer_token=offer(f"t{i}", ttl=200)))
    assert s.count("endorsement") == 9 and set(first) <= {t for t, _ in s.endorsements.values()}
    assert s.offers.keys() >= {p["offerId"] for _, p in s.endorsements.values()}                      # (with what they are about)


def test_answers_to_one_question_do_not_push_out_those_to_another(monkeypatch):
    monkeypatch.setattr("agora.protocol.store.MOST_ASKED", 30)
    s = ObjectStore()
    s.shares["tea", "sellers"] = s.shares["coffee", "sellers"] = 4
    mine = [t for t in (offer(f"a{i}", "tea") for i in range(60)) if lot_of(KeyPair.from_seed("x").did) >= 0][:10]
    for t in mine:
        s.add(t, asked="tea")
    for i in range(200):
        s.add(offer(f"junk{i}"), asked="coffee")
    assert set(mine) <= {t for t, _ in s.offers.values()} and len(s._asked) == 30


def test_what_was_asked_for_is_spared_wherever_something_has_to_go():
    s = ObjectStore()
    s.per_kind["offer"], s.lot = 40, 0
    other = [n for n in (f"y{i}" for i in range(400)) if lot_of(KeyPair.from_seed(n).did) & 1][:3]
    wish = [offer(n, ttl=200) for n in other]
    s.add(wish[0])
    assert s.add(wish[0], asked="books") is None and len(s._asked) == 1                                   # it was here already: from now on it stays
    s.add(make_endorsement(KeyPair.from_seed("fan"), offer_token=wish[1]), asked="books")                 # the offer that it is about, too
    s.add(wish[2], asked="books")
    for i in range(200):                                                                              # the table for offers overflows
        s.add(offer(f"n{i}", f"topic{i % 20}"))
    assert set(wish) <= {t for t, _ in s.offers.values()} and s.count("offer") <= 40
    s.per_topic["offer"] = 5
    for r in range(3):                                                                                # ... and so does the topic, and a share is taken
        s.add_many([offer(f"m{i}", title=f"r{r}") for i in range(60)])
        clock.get_clock().advance(12 * 3600 + 1)
        s.gc()
    assert s.shares and set(wish) <= {t for t, _ in s.offers.values()}
    s.owner = KeyPair.from_seed("me").did
    s.add(offer("me"), asked="books")
    assert len(s._asked) == 4                                                                         # (what is our own needs no such reason)


def test_what_an_answer_can_bring_when_we_look_for_something():
    """Twenty objects from each, offers and capability cards on the topics we have asked about."""
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        sent = []

        async def generous(ctx, data, handle):
            sent.append(data)
            from agora.agents.base import reply
            return reply({"type": "agora.found", "objects": [make_intent(KeyPair.from_seed("i"), consumer_url="http://x/a2a", text="x", kind="physical", category="coffee", max_price=9.0, region="SG"),
                                                             offer("t", "tea"), card("c"), *(offer(f"o{i}") for i in range(50))]})
        b.handlers["agora.find"] = generous
        assert await a.find({"coffee"}, like="x" * 1000) == 17 and a.store.count("offer") == 17 and a.store.count("intent") == a.store.count("interest") == 0
        assert len(sent[0]["like"]) == 300
    run(scenario)


def test_looking_for_something_among_long_texts_does_not_take_long():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        long_ = "这是一段很长的说明文字，" * 1500
        for i in range(200):
            b.store.add(make_offer(KeyPair.from_seed(f"s{i}"), producer_url="http://x/a2a", kind=PHYSICAL, title=f"thing {i}", description=f"{i} {long_}", category="coffee", price=10.0, inventory=3, ship_regions=["SG"])[0])
        t0 = time.perf_counter()
        assert await a.find({"coffee"}, like="一段说明") > 0 and time.perf_counter() - t0 < 1.5
    run(scenario)


# ------------------------------------------------------------------------------------------------ half a character


def by_hand(key, payload, typ):
    """Signed like any other object, but in its JSON stands \\ud83d, as six ordinary letters."""
    head = b64url(canonical_json({"alg": "EdDSA", "kid": key.did, "typ": typ}))
    body = b64url(canonical_json(payload).replace(b"HALF", b"\\ud83d"))
    return f"{head}.{body}." + b64url(key.sign(f"{head}.{body}".encode()))


def test_half_a_character_is_turned_away_where_it_comes_in():
    assert loads('{"a": "\\ud83d\\ude00 \\u4e2d"}') == {"a": "😀 中"} == loads('{"a": "😀 中"}'.encode())
    for bad in ('{"a": "\\ud83d"}', '{"a": "\\uDE00 x"}', b'{"a": "\xed\xa0\xbd"}', b'{"\\ud83d": 1}', "[" * 100_000, "[" * 5_000 + '"\\ud83d"' + "]" * 5_000, b"\xff"):
        with pytest.raises(ValueError):
            loads(bad)
    key = KeyPair.from_seed("x")
    token = by_hand(key, {"type": "agora.query", "text": "HALF", "by": key.did, "at": clock.now(), "nonce": ids.new_id()}, TYP["instruction"])
    with pytest.raises(SignatureError):
        jws_verify(token)
    with pytest.raises(Exception, match="malformed"):
        verify_instruction(token, "agora.query")


def test_a_pitch_with_half_a_character_does_not_reach_anybody():
    async def scenario(w):
        alice, bob = w["alice"], w["bob"]
        grounds = await alice.share_card()
        k = KeyPair.from_seed("stranger")
        tok, o = make_offer(k, producer_url=bob.rpc_url, kind=PHYSICAL, title="coffee", description="beans", category="coffee", price=20.0, inventory=3, ship_regions=["SG"])
        what = {"type": "agora.proposal", "target": alice.did, "offerId": o["offerId"], "pitch": "good HALF", "grounds": {"type": "card", "id": verify_interest_card(grounds)["cardId"]}, "by": k.did, "at": clock.now(), "nonce": ids.new_id()}
        res = await bob.send(alice.rpc_url, {"type": "agora.proposal", "offer": tok, "proposal": by_hand(k, what, TYP["instruction"]), "grounds": grounds})
        assert alice.queue == [] and (bob.status_data(res, "agora.proposal.ack") or {}).get("queued") is not True
        r = await bob.client.http.post(alice.rpc_url, content=b'{"jsonrpc": "2.0", "id": 1, "method": "SendMessage", "params": {"note": "\\ud83d"}}', headers={"Content-Type": "application/json", "A2A-Version": "1.0"})
        assert r.json()["error"]["code"] == -32700                                                     # nor does one that is not signed
    run_e2e(scenario)


def test_what_a_model_was_shown_can_be_written_down_whatever_it_is(tmp_path):
    log = Trajectories(path=tmp_path / "t.jsonl")
    log.add(agent="did:x", drive="read", phase=None, messages=[{"role": "user", "content": "half \ud83d"}], decisions=[], kept=set(), calls=1, fallback=False)
    assert log.flush() == 1 and "half ?" in (tmp_path / "t.jsonl").read_text(encoding="utf-8")


# ------------------------------------------------------------------------------------------------ what a thing costs the seller


def test_what_a_seller_publishes_does_not_say_what_it_costs():
    """Its card says from what price on it sells; and that was the bare floor once enough strangers had called it too expensive."""
    async def scenario(w):
        shops = [shop_of(w, f"shop{i}") for i in range(8)]
        for s in shops:
            s.price_factor["coffee"] = 0.01
            floor = s.unit_cost("coffee") * (1 + s.min_margin)
            says = verify_capability_card(s.capability_card())["categories"]["coffee"]["priceFrom"]
            assert floor < says <= 1.06 * floor + 0.01 and says == s.price_for("coffee")
            assert s.lowest_price(Listing(sku="x", kind=PHYSICAL, title="x", description="x", category="coffee", tags=[], list_price=99.0, cost=s.unit_cost("coffee"), inventory=1, ship_regions=["SG"])) == says      # one number, on every way
        assert len({s.nobody_knows("coffee") for s in shops}) == 8 and len({shops[0]._a_little(c) for c in ("coffee", "tea", "books")}) == 3
    run(scenario)


def test_what_a_maker_asks_for_does_not_say_what_its_work_costs():
    async def scenario(w):
        roaster = w.maker("roaster", stock=0)
        await w.up()
        s = roaster.seller
        work = s.capabilities["coffee"]["unit_cost"]
        exact = round(s.price_for("coffee") / (1 + s.min_margin) - work, 2)
        need = roaster.request_input(RAW)
        assert exact - 0.06 * s.unit_cost("coffee") - 0.01 <= need.max_price < exact
        it = verify_intent(await roaster.buyer.publish_intent(need))
        assert it["maxPrice"] == need.brief()["maxPrice"] == need.max_price                            # (one number, for itself and for everybody)
        mine = roaster.buyer.profile.add_need(text="a mug", kind=PHYSICAL, category="home", max_price=9.0)
        assert mine.brief()["maxPrice"] == 9.0                                                         # (a person's limit says nothing but itself)
    run(scenario)


def test_the_smallest_limit_that_is_answered_is_not_the_floor():
    async def scenario(w):
        shop, alice, need = await asked(w, "coffee", things=("beans",))
        (lst,) = shop.listings.values()
        least, floor = shop.lowest_price(lst), round(1.15 * lst.cost, 2)

        def answered(most):
            return bool(shop.could_answer({"kind": PHYSICAL, "category": "coffee", "maxPrice": most, "quantity": 1, "region": "SG"}))
        assert floor < least and answered(least) and not answered(round(least - 0.01, 2)) and not answered(floor)
    run(scenario)


# ------------------------------------------------------------------------------------------------ the key, again


ODD_KEY = "sk-Made/Up+Key=0123456789&abcdef"
WAYS = {"as it is": lambda k: k, "in capitals": str.upper, "/ as \\/": lambda k: k.replace("/", "\\/"), "%2F": lambda k: k.replace("/", "%2F").replace("+", "%2B").replace("=", "%3D").replace("&", "%26"),
        "&amp;": lambda k: k.replace("&", "&amp;"), "\\u002B": lambda k: k.replace("+", "\\u002B").replace("&", "\\u0026"), "cut off": lambda k: k[:20], "its end": lambda k: "..." + k[-9:]}


@pytest.mark.parametrize("way", WAYS)
@pytest.mark.parametrize("status", [200, 401, 500, 418])
def test_the_key_is_repeated_in_no_spelling(way, status):
    quote = f"invalid key {WAYS[way](ODD_KEY)} given"

    async def scenario(w):
        alice = w["alice"]
        answer = Response(json.dumps(said(quote)) if status == 200 else quote, status_code=status, media_type="application/json")
        c = talks(lambda h: answer, key=ODD_KEY)
        try:
            heard = await c.chat([{"role": "user", "content": "?"}])
        except LLMUnavailable as exc:
            heard = str(exc)
        alice.take_reader(Reader(c))
        need, = needs(alice, "pan for induction")
        await alice.text_reader.read(alice, [offered(w["shop"], "wok")], [need])
        kept = heard + json.dumps([alice.memory.summary(20), list(alice.memory.events)], default=str)
        assert not [i for i in range(8, len(ODD_KEY) - 7) if ODD_KEY[i:i + 8].lower() in kept.lower()], kept[:300]
    run_e2e(scenario)


def test_what_stands_where_no_key_is_needed_is_no_secret():
    async def scenario():
        for key in ("", "none", "EMPTY", "x"):
            assert await talks(lambda h: said("none of them, x EMPTY"), key=key).chat([{"role": "user", "content": "?"}]) == "none of them, x EMPTY"
    asyncio.run(scenario())


def test_an_error_on_the_way_is_told_without_the_key():
    class Broken:
        async def post(self, *a, **kw):
            raise OSError(f"cannot send {ODD_KEY}")

    async def scenario():
        c = LLMClient({"provider": "openai", "base_url": "http://x", "model": "m", "api_key": ODD_KEY}, http=Broken(), retries=0)
        with pytest.raises(LLMUnavailable, match=r"OSError: cannot send \[key\]"):
            await c.chat([{"role": "user", "content": "?"}])
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ whatever a server answers, again


def raw(status, body, *headers):
    body = body if isinstance(body, bytes) else body.encode()
    return b"\r\n".join([f"HTTP/1.1 {status} X".encode(), b"Content-Length: " + str(len(body)).encode(), b"Connection: close", *headers]) + b"\r\n\r\n" + body


JSON = b"Content-Type: application/json"
ANSWERS = {"after ²": ("openai", raw(429, "busy", b"Retry-After: \xc2\xb2")), "after latin-1 ²": ("openai", raw(503, "busy", b"Retry-After: \xb2")), "after 1e999": ("openai", raw(503, "busy", b"Retry-After: 1e999")),
           **{f"charset {c}": ("openai", raw(400, "no", f"Content-Type: text/plain; charset={c}".encode())) for c in ("hex", "zlib", "undefined", "idna", "rot13")},
           "too many tokens": ("anthropic", raw(200, '{"content":[{"type":"text","text":"{}"}],"stop_reason":"end_turn","usage":{"input_tokens":1e999}}', JSON)),
           "half a character": ("openai", raw(200, '{"choices":[{"message":{"content":"\\ud800 I cannot say"}}]}', JSON)), "broken gzip": ("openai", raw(200, b"\x1f\x8bnonsense", JSON, b"Content-Encoding: gzip")),
           "a strange place": ("openai", raw(302, "", b"Location: http://[::1")), "nothing": ("openai", b""), "nonsense": ("openai", b"\x00\x01\r\n\r\n")}


@pytest.mark.parametrize("name", ANSWERS)
def test_a_strange_answer_is_no_answer_and_nothing_worse(name):
    """Over a real connection: some of this never gets as far as the code that reads answers."""
    provider, sent = ANSWERS[name]

    async def scenario(w):
        async def one(r, wr):
            try:
                await r.readuntil(b"\r\n\r\n")
                await asyncio.sleep(0.01)
                wr.write(sent)
                await wr.drain()
            finally:
                wr.close()
        server = await asyncio.start_server(one, "127.0.0.1", 0)
        c = LLMClient({"provider": provider, "base_url": f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}", "model": "m", "api_key": ""}, retries=0, trip_after=99, timeout=5)
        try:
            alice = w["alice"]
            alice.take_reader(Reader(c))
            need, = needs(alice, "pan for induction")
            await alice.text_reader.read(alice, [offered(w["shop"], "wok")], [need])
            assert alice.count("reader_failed") == 1 and not alice.text_reader.counts
            assert (await alice.step())["purchases"] == []
        finally:
            await c.aclose()
            server.close()
    run_e2e(scenario)


def test_only_the_end_of_a_very_long_answer_is_kept():
    async def scenario():
        assert len(await talks(lambda h: said("x" * (MOST_SAID + 500) + "end")).chat([{"role": "user", "content": "?"}])) == MOST_SAID
        assert (await talks(lambda h: said("x" * (MOST_SAID + 500) + "end")).chat([{"role": "user", "content": "?"}])).endswith("end")
    asyncio.run(scenario())


# ------------------------------------------------------------------------------------------------ the day's questions, again


def strangers(shop, n, at=0):
    for i in range(at, at + n):
        shop.store.add(make_intent(KeyPair.from_seed(f"stranger-{i}"), consumer_url="http://127.0.0.1:9/a2a", text=f"something else, number {i}", kind=PHYSICAL, category="coffee", max_price=40.0, region="SG"))


def test_a_question_that_is_put_twice_across_midnight_does_not_give_strangers_the_next_day():
    async def scenario(w):
        shop, _, _ = await asked(w, "jasmine pearls")
        clock.get_clock().advance(DAY - clock.now() % DAY + 20 * 3600)

        def say(obs, n):
            if n == 5:                            # the answer is no JSON, and by the time it is asked again it is tomorrow
                clock.get_clock().advance(DAY - clock.now() % DAY + 1)
                return "I would say the second one."
            return verdicts()(obs, n)
        shop.text_reader = reader = Reader(m := Model(say), calls_per_day=40)
        for i in range(5):
            strangers(shop, 12, 12 * i)
            await shop.read_requests()
        assert len(m.asked) == 6 and reader._for_others >= 0 and reader._calls[1] == reader._for_others == 1
        for i in range(48):
            strangers(shop, 12, 100 + 12 * i)
            await shop.read_requests()
            clock.get_clock().advance(1700)
        assert reader._for_others <= 20
    run(scenario)


@pytest.mark.parametrize("n, most", [(1, 0), (2, 0), (4, 0), (8, 1), (20, 4), (200, 49)])
def test_strangers_never_get_more_than_half_of_few_questions_either(n, most):
    """Half of them is for what others ask, and since v0.7 a quarter of that half is kept for what is to be made for them (``Reader._may_call``)."""
    async def scenario(w):
        shop, _, _ = await asked(w, "jasmine pearls")
        clock.get_clock().advance(DAY - clock.now() % DAY)
        shop.text_reader = Reader(m := Model(verdicts()), calls_per_day=n)
        for i in range(240):
            strangers(shop, 12, 12 * i)
            await shop.read_requests()
            clock.get_clock().advance(DAY / 241)
        assert len(m.asked) <= n / 4 and len(m.asked) in (most, most + 1) or n < 8 and not m.asked
    run(scenario)


def test_requests_that_do_not_fit_in_one_question_are_drawn_by_lot():
    """If it were the newest, whoever asks most often would always be it."""
    async def scenario(w):
        shop, _, _ = await asked(w, "jasmine pearls")
        shop.text_reader = Reader(m := Model(verdicts()))
        strangers(shop, 60)
        newest = {r["text"] for r in shop.open_requests()[:12]}
        await shop.read_requests()
        read = {r["asks"] for r in m.asked[0]["requests"]}
        assert len(read) == 12 and read != newest and len(read & newest) < 8
    run(scenario)


def test_a_proven_seller_that_says_it_in_other_words_is_read_too():
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        need, = needs(alice, "pan induction steel")
        spam, junk = KeyPair.from_seed("spam"), []
        for i in range(60):
            token, o = make_offer(spam, producer_url="http://x/a2a", kind="physical", title=f"pan induction steel {i}", description="x", category="kitchen", price=20.0, inventory=5, ship_regions=["SG"], sku=f"s{i}")
            junk.append(type(offered(shop, "x"))(o["offerId"], token, o, "producer-query"))
        alice.store.merchant_stats = lambda did: {"buyers": 3 if did == shop.did else 0, "sales": 3, "refunds": 0, "complaints": 0}
        alice.take_reader(Reader(m := Model(verdicts())))
        proven = [offered(shop, t, sku=t) for t in ("a skillet for every hob", "wok", *(f"casserole {i}" for i in range(20)))]
        await alice.text_reader.read(alice, [*junk, *proven])
        read = [o["title"] for o in m.asked[0]["offers"]]
        assert len(read) == 24 and sum("pan induction" in t for t in read) == 16
    run_e2e(scenario)


# ------------------------------------------------------------------------------------------------ small things nobody would have noticed


def test_a_sieve_of_a_few_names_makes_no_mistakes():
    import random
    r = random.Random(3)
    wrong = 0
    for salt in range(300):
        names = [r.randbytes(8) for _ in range(40)]
        wrong += int(Known({"sieve": sieve(b"".join(names[:20]), salt)}).among(names[20:]).sum())
    assert wrong == 0 and packing.LEAST_BYTES == 128


def test_what_is_kept_about_the_words_of_strangers_has_a_limit(monkeypatch):
    monkeypatch.setattr(retrieval, "_bucket_cache", {f"w{i}": 0 for i in range(100_001)})
    retrieval.text_vector("a word nobody has said before")
    assert len(retrieval._bucket_cache) < 20
    assert len(retrieval.offer_text({"title": "t", "description": "x" * 20_000, "category": "c", "tags": []})) < 2_100


def test_the_top_of_a_pack_can_hold_anything():
    import base64
    import zlib
    for top in ('["\\ud83d"]', "5", "[" * 50_000, '[0, 5, -1, null, {"a": 1}]'):
        assert unpack(base64.b64encode((0).to_bytes(4, "big") + zlib.compress(top.encode())).decode()) == []


def test_an_article_to_read_is_never_below_what_is_said_to_be_its_least():
    async def scenario(w):
        shop = shop_of(w)
        lst = Listing(sku="e", kind=INFORMATION, title="t", description="d", category="travel", tags=[], list_price=6.0, cost=0.0, content="x")
        assert shop.lowest_price(lst) == 3.0
        cheap = beans(price=17.3, cost=15.0)
        assert shop.lowest_price(cheap) <= 17.3                                                       # never more than the price on the label
    run(scenario)
