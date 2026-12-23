"""v0.5: what an agent does that has nothing that reads. It finds what a request may mean by its words, shows the likeliest first, and buys nothing because of them.

(The cases are from the verifications. A rule that bought when "every word and every number" of a request was there bought 2 TB for 1 TB and vitamin C for vitamin D; one that
took a polite beginning, the limit and a point off a request first, and then compared letter by letter, bought "Alaska" for "Looking for Alaska" and .5 g of saffron for 5 g.
Now nothing is taken off.)"""

import random
import time

import pytest
from test_e2e import run
from test_reading import offered

from agora import clock
from agora.crypto import KeyPair
from agora.llm import extract_json
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.profile import Need
from agora.protocol.packing import pack, unpack
from agora.protocol.schema import INFORMATION, PHYSICAL, make_offer, wording
from agora.protocol.social import plain_note
from agora.ranking.retrieval import offer_text, text_vector
from agora.skills.market import NEED_FIT_MIN, is_it, need_fit, says_more, to_read
from agora.skills.wording import asks_more, points_asked, points_had, same_name, share_of_words


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


@pytest.mark.parametrize("text, points", [
    ("SSD 1 TB", "ssd|1000 gb"), ("a USB-C cable, 2 m please", "usb|c|cable|2000 mm"), ("1 person tent", "tent|1 people"), ("vitamin D", "vitamin|d"), ("vitamin A", "vitamin|a"), ("a C++ book", "c++|book"),
    ("I need some coffee", "coffee"), ("coffee, 1 kg", "coffee|1000 g"), ("1,000 g or 1.50 kg", "1000 g|1500 g"), ("case for iPhone 15", "case|iphone|15"), ("version 1.2.3", "version|1.2.3"), ("ISBN 9781492051367", "isbn|9781492051367"),
    ("有糖酸奶", "有糖|糖酸|酸奶"), ("想买一些红的杯子", "红|杯子"), ("1米 数据线", "1000 mm|数据|据线"), ("a small, new, low table", "small|new|low|table"), ("MacBook Air ケース", "macbook|air|ケース"), ("coffee ５００ｇ", "coffee|500 g"),
    (".5 g saffron", "0.5 g|saffron"), ("想买点咖啡，30元以内，谢谢", "点咖|咖啡|30"), ("咖啡豆，500克", "咖啡|啡豆|500 g"), ("earbuds up to 40 dollars", "earbud|40")])
def test_the_points_of_a_request(text, points):
    assert points_asked(text) == set(points.split("|"))


def test_a_text_that_says_the_same_has_the_points():
    for one, other in (("coffee, 1 kg", "Kaffee / coffee 1000g"), ("500 ml bottle", "bottle of 0.5 l"), ("300克 咖啡豆", "咖啡豆 300g"), ("2 m cable", "cable (200 cm)"), ("14 inch laptop", '14" laptop')):
        assert points_asked(one) - points_asked("bottle") <= points_had(other), (one, other, points_asked(one), points_had(other))
    offer = {"title": "Jasmine pearls", "description": "tea, 150 g", "tags": []}
    assert share_of_words("I would like to buy some jasmine tea, up to 20 dollars, please", "tea", offer, 20.0, 1) == 1.0          # (the limit is no point)


MORE = [("coffee, 1 kg", "coffee"), ("vitamin A", "vitamins"), ("US keyboard", "keyboard"), ("AirPods Max", "airpods"), ("Xbox One", "xbox"), ("USB A cable", "usb cable"), ("an IT book", "book"), ("formula 1", "formula"),
        ("coffee ５００ｇ", "coffee"), ("кофе без кофеина", "coffee"), ("good coffee", "coffee"), ("coffee, no sugar", "coffee"), ("无糖酸奶", "酸奶"), ("green coffee beans", "raw:coffee"), ("coffee " * 400, "coffee"), ("?", "coffee"),
        ("gift card $50", "gift-cards"), ("话费充值100元", "话费充值"), ("I would like to buy some coffee, please", "coffee"), ("coffee under $30", "coffee"), ("2 bags of coffee", "coffee"), ("vitamin", "vitamins"), ("coffee.", "coffee"),
        ("coffee" + " " * 3000, "coffee")]
NO_MORE = [("coffee", "coffee"), ("Coffee", "coffee"), (" coffee ", "coffee"), ("咖啡", "咖啡"), ("coffee news", "coffee-news"), ("coffee-news", "coffee-news"), ("raw:coffee", "raw:coffee"), ("RAW COFFEE", "raw:coffee"), ("t-shirts", "t-shirts"), ("T shirts", "t-shirts"),
           ("", "coffee"), ("  ", "coffee")]


def test_a_request_is_for_a_category_only_if_it_says_that_and_nothing_else():
    """Whatever else it says, if only a letter, a number or a sign, is worth reading: else "vitamin A" is any vitamin, and a gift card of $50 one of $10."""
    for text, category in MORE:
        assert asks_more(text, category), text
    for text, category in NO_MORE:
        assert not asks_more(text, category), text


ELSE = [("SSD 1 TB", "SSD 2 TB", "SSD 1 TB"), ("USB-C cable 2 m", "USB-C cable 1 m, pack of 2", "USB-C cable, 2 metres"), ("1 person tent", "Tent for 4 persons", "Tent for 1 person"),
        ("vitamin D capsules", "Vitamin C capsules", "Vitamin D capsules"), ("case for iPhone 15", "Case for iPhone 14", "Case for iPhone 15"), ("有糖酸奶", "无糖酸奶", "全脂有糖酸奶"),
        ("1米 数据线", "3米 数据线", "数据线 1米"), ("cast iron pan 28 cm", "cast iron pan 20 cm", "cast iron pan 28 cm"), ("frying pan 28 cm", "lid for a pan of 24 cm", "frying pan, 28 cm")]


def test_nothing_is_bought_for_having_the_words_and_the_likeliest_is_shown_first():
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        alice.profile.exact_words = True
        alice.brain = ConsumerRuleBrain(explore_rate=0.0, pull=False)
        traps = [("frying pan 28 cm", "Spatula for a frying pan of 28 cm"), ("pan for induction", "Pan, not for induction"), ("入耳式耳机", "非入耳式耳机")]          # (every point is there)
        for i, (ask, *titles) in enumerate(ELSE + traps):
            need = alice.profile.add_need(text=ask, kind=PHYSICAL, category="things", max_price=30.0)
            items = [offered(shop, t, category="things", sku=f"w{i}{j}") for j, t in enumerate([*titles, ask])]
            fits = [need_fit(alice, it, need) for it in items]
            assert says_more(need) and 0.25 < fits[0] < NEED_FIT_MIN < fits[-1] and (len(titles) == 1 or fits[0] < fits[1]), (ask, fits)
            for it, fit in zip(items, fits):
                (d,) = [d for d in await alice.brain.decide(alice, {"now": clock.now(), "items": [it], "exclude": set()}) if d.target == it.offer_id]
                called_that = same_name(ask, it.offer["title"])
                assert (fit >= NEED_FIT_MIN) is called_that is (d.action == "buy") and d.args["need"] == need.need_id and bool(d.args.get("near")) is not called_that, (ask, it.offer["title"])
            need.status = "expired"
    run(scenario)


SAME = [("Harvest report", "Harvest report"), (" iPhone 15  Pro Max ", "iPhone 15 Pro Max"), ("Moulin Rouge!", "Moulin Rouge!"), ("Looking for Alaska", "Looking for Alaska"), ("5 g saffron", "5 g saffron"), ("三体", "三体"), ("cafe\u0301", "caf\u00e9"),
        ("A Game of Thrones", "A Game of Thrones"), ("buy me", "buy me")]
# (what one verification or another had an agent buy, or found it would take for the same)
OTHER = [("iPhone 15 Pro Max", "iPhone 15 Pro"), ("Samsung Galaxy S24+", "Samsung Galaxy S24"), ("C++ programming book", "C programming book"), ("leather jacket", "Leather-like jacket"), ("纯棉四件套", "纯棉三件套"), ("AirPods Max", "AirPods"),
         ("Disney+ gift card", "Disney gift card"), ("shoes size 38½", "shoes size 38"), ("ISBN 9781492051367", "ISBN 9781492051008"), ("iPhone 15", "iPhone 15 чехол"), ("毛呢大衣", "毛大衣"), ("AirPods Max $40", "AirPods"), ("I, Robot", "Robot"),
         ("The Office DVD", "Office DVD"), ("Need for Speed", "Speed"), ("vitamin D", "Vitamin C"), ("有糖酸奶", "无糖酸奶"), ("入耳式耳机", "非入耳式耳机"), ("a lid for a pan", "Pan for a lid"), ("tent", "1 person tent"), ("please", "Nice"), ("coffee", ""), ("", ""),
         ("5 g saffron", ".5 g saffron"), (".5 mm drill bit", "5 mm drill bit"), ("I want a .5 l bottle", "5 l bottle"), ("Looking for Alaska", "Alaska"), ("Buy Me a Coffee gift card", "coffee gift card"), ("Moulin Rouge!", "Moulin Rouge"), ("8 Mb flash", "8 MB flash"),
         ("I want A Game of Thrones", "Game of Thrones"), ("polish", "Polish"), ("coffee ５００ｇ", "coffee 500g"), ("想买三体", "三体"), ("10 m² film", "10 m2 film"), ("need a charger", "charger")]


def test_a_thing_that_is_called_just_what_was_asked_for():
    for text, title in SAME:
        assert same_name(text, title), text
    for text, title in OTHER:
        assert not same_name(text, title) and not same_name(title, text), (text, title)
    assert not same_name("x" * 3000, "x" * 3000) and not same_name("x" * 2500, "x" * 2000)          # (what is not looked at is not the same)


def test_what_a_maker_orders_is_bought_by_the_same_rule():
    """Whoever wants to have one supplier's beans every time writes down what they are called; whoever takes any, the category."""
    lot = {"category": "raw:coffee", "tags": ["raw", "wholesale"], "title": "Green arabica beans (lot)", "description": "green coffee beans, sacks of .5 kg"}
    for text, it_is in (("raw coffee", True), ("raw:coffee", True), ("Green arabica beans (lot)", True), ("green coffee beans", False), ("green coffee beans, sacks of 5 kg", False)):
        need = Need(text=text, kind=PHYSICAL, category="raw:coffee", max_price=9.0, quantity=50, purpose="input")
        assert is_it(need, lot) is it_is and to_read(need) is says_more(need), text
    sample = Need(text="Green arabica beans (lot)", kind=PHYSICAL, category="raw:coffee", max_price=9.0, purpose="sample")
    assert is_it(sample, lot) and not to_read(sample)                      # (picked out already: no question for a model)


def test_a_request_for_a_category_is_met_by_anything_of_it():
    need = Need(text="coffee", kind=PHYSICAL, category="coffee", max_price=20.0)
    assert is_it(need, {"category": "coffee", "title": "House blend", "description": "not bad", "tags": []}) and not to_read(need)
    assert share_of_words("I need coffee", "coffee", {"category": "coffee", "title": "x", "description": ""}) == 1.0


# ------------------------------------------------------------------------------------------- texts that are made to take long


LONG = {"tokens": "eyJ", "nearly tokens": "eyJa.eyJb.", "one letter": "a", "digits": "1", "numbers": "1.1,", "numbers and units": "1 g ", "thousands": "1,000,", "thoughts": "<think>", "thoughts that end": "</think>", "open": "{",
        "open objects": '{"a":', "lists": "[", "quotes": '"', "backslashes": "\\", "letters": "a ", "Chinese": "不", "Chinese words": "咖啡 ", "addresses": "a.", "at": "a@a.", "links": "www.", "not": "n't no ", "line ends": "\n\n", "references": "\x011\x02", "numerals": "一二三四五六七八九十", "counters": "两个", "polite": "please hi, ", "thanks": " thanks", "谢谢": "谢谢!", "limits": "under $1 ", "plus": "c++ ",
        "apostrophes": "'", "one that becomes eighteen": "ﷺ", "accents": "a\u0301\u0302", "kana": "ケ", "not Chinese": "Ж", "surrogate pairs": "😀"}


@pytest.mark.parametrize("name", LONG)
def test_no_text_of_a_stranger_or_of_a_model_takes_long_to_look_at(name):
    """Whatever looks at texts does so while everything else in the node waits. (Fifth verification: a stranger could make a node wait; sixth: so could the text of an offer.)"""
    text = (LONG[name] * 100_000)[:90_000]
    key = KeyPair.from_seed("stranger")
    paid = dict(producer_url="http://x/a2a", kind=INFORMATION, category="coffee", tags=["coffee"], price=0.0)
    big, said = make_offer(key, title="t", description=text[:20_000].strip() or "x", content=text, **paid)

    def model():
        for t in (text, "{" + text, text + '{"a": 1}'):
            try:
                extract_json(t)
            except ValueError:
                pass
    part = text[:2000]
    looks = {"pack": lambda: pack([big, big]), "unpack": lambda: unpack(pack([big])), "points": lambda: (points_asked(text), points_had(text)), "points of a part": lambda: (points_asked(part), points_had(part)),
             "share": lambda: share_of_words(part, "coffee", said, 1.0, 1), "name": lambda: (same_name(text, text), same_name(part, part), same_name("hi " + part, part[1:])),
             "more": lambda: (asks_more(text, text), asks_more(part, part[1:])), "vector": lambda: text_vector(offer_text(said)), "wording": lambda: wording(said), "note": lambda: plain_note(text), "model": model}
    for what, look in looks.items():
        t0 = time.perf_counter()
        look()
        assert time.perf_counter() - t0 < 0.5, (what, name, time.perf_counter() - t0)
    assert unpack(pack([big])) == [big] or len(big) > 256 * 1024          # (which no store takes)


def test_a_shop_that_carries_such_texts_answers_as_fast_as_any(tmp_path):
    async def scenario(w):
        shop = w["shop"]
        spam = KeyPair.from_seed("spam")
        for i in range(4):
            tok, _ = make_offer(spam, producer_url="http://x/a2a", kind=INFORMATION, category="coffee", tags=["coffee"], price=0.0, title=f"t{i}", description="d", content="eyJ" * 30_000)
            assert shop.store.add(tok) is not None
        t0 = time.perf_counter()
        for _ in range(5):
            res = await w["alice"].send(shop.rpc_url, {"type": "agora.gossip", "from": w["alice"].did, "base": w["alice"].base_url, "want": {"topics": ["coffee"], "kinds": ["offer"]}, "packs": 1})
        assert len(unpack(w["alice"].status_data(res, "agora.gossip.reply")["packed"])) >= 1 and time.perf_counter() - t0 < 2.0
    run(scenario)


def test_what_is_remembered_about_texts_takes_no_more_room_than_it_may():
    """(Eighth verification: twenty thousand questions of 2,000 characters each would have taken four gigabytes.)"""
    r = random.Random(1)
    for remembered, long in ((points_asked, 2000), (points_had, 2000), (text_vector, 5000)):
        room, before = remembered.room, dict(remembered._known)
        try:
            remembered.room = 3_000_000
            texts = ["".join(chr(r.randint(0x4e00, 0x9fa5)) for _ in range(long)) for _ in range(300)]
            for t in texts:
                remembered(t)
                assert remembered.used <= 3_000_000
            assert remembered.used == sum(size for _, size in remembered._known.values()) and 0 < len(remembered) < 300
            assert remembered(texts[-1]) is remembered(texts[-1]) and texts[0] not in remembered._known             # (the latest are there)
            oldest = next(iter(remembered._known))
            remembered(oldest)
            assert next(iter(remembered._known)) != oldest                                                          # what is used stays
            said = remembered._known[texts[-1]][0]
            real = 78 * len(said) if isinstance(said, frozenset) else said.nbytes                                   # (a point is a string of two characters)
            assert remembered.takes(said) >= real
        finally:
            remembered.room = room
            remembered._known.clear()
            remembered._known.update(before)
            remembered.used = sum(size for _, size in remembered._known.values())


def test_a_look_at_an_offer_takes_no_longer_than_its_signature_did():
    long = {"title": "t" * 200, "description": "绿" * 20_000, "category": "coffee", "tags": ["茶" * 80] * 30}
    assert len(offer_text(long, 300)) == 300 and len(offer_text(long)) == 2000
    assert offer_text({"title": "Oolong", "description": "loose leaf", "category": "tea", "tags": ["roasted"]}, 300) == "Oolong tea roasted loose leaf"
