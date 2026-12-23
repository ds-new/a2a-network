"""v0.5: what an agent does that has nothing that reads. It finds what a request may mean by its words, shows the likeliest first, and buys nothing because of them.

(The cases are from the sixth verification: a rule that bought when "every word and every number" of a request was there bought 2 TB for 1 TB and vitamin C for vitamin D.)"""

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
from agora.skills.market import NEED_FIT_MIN, is_it, need_fit, says_more
from agora.skills.wording import asks_more, points_asked, points_had, same_name, says_it_all, share_of_words


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


@pytest.mark.parametrize("text, points", [
    ("SSD 1 TB", "ssd|1000 gb"), ("a USB-C cable, 2 m please", "usb|c|cable|2000 mm"), ("1 person tent", "tent|1 people"), ("vitamin D", "vitamin|d"), ("vitamin A", "vitamin|a"), ("a C++ book", "c++|book"),
    ("I need some coffee", "coffee"), ("coffee, 1 kg", "coffee|1000 g"), ("1,000 g or 1.50 kg", "1000 g|1500 g"), ("case for iPhone 15", "case|iphone|15"), ("version 1.2.3", "version|1.2.3"), ("ISBN 9781492051367", "isbn|9781492051367"),
    ("有糖酸奶", "有糖|糖酸|酸奶"), ("想买一些红的杯子", "红|杯子"), ("1米 数据线", "1000 mm|数据|据线"), ("a small, new, low table", "small|new|low|table"), ("MacBook Air ケース", "macbook|air|ケース"), ("coffee ５００ｇ", "coffee|500 g")])
def test_the_points_of_a_request(text, points):
    assert points_asked(text) == set(points.split("|"))


def test_a_text_that_says_the_same_has_the_points():
    for one, other in (("coffee, 1 kg", "Kaffee / coffee 1000g"), ("500 ml bottle", "bottle of 0.5 l"), ("300克 咖啡豆", "咖啡豆 300g"), ("2 m cable", "cable (200 cm)"), ("14 inch laptop", '14" laptop')):
        assert points_asked(one) - points_asked("bottle") <= points_had(other), (one, other, points_asked(one), points_had(other))
    offer = {"title": "Jasmine pearls", "description": "tea, 150 g", "tags": []}
    assert share_of_words("I would like to buy some jasmine tea, up to 20 dollars, please", "tea", offer, 20.0, 1) == 1.0          # (the limit is no point)


MORE = [("coffee, 1 kg", "coffee"), ("vitamin A", "vitamins"), ("vitamin D", "vitamins"), ("US keyboard", "keyboard"), ("AirPods Max", "airpods"), ("Xbox One", "xbox"), ("USB A cable", "usb cable"), ("an IT book", "book"), ("formula 1", "formula"),
        ("coffee ５００ｇ", "coffee"), ("кофе без кофеина", "coffee"), ("good coffee", "coffee"), ("coffee, no sugar", "coffee"), ("无糖酸奶", "酸奶"), ("a small table", "tables"), ("green coffee beans", "raw:coffee"), ("coffee " * 400, "coffee"), ("?", "coffee")]
NO_MORE = [("coffee", "coffee"), ("I would like to buy some coffee, please", "coffee"), ("Need coffee, under $30.", "coffee"), ("looking for coffee up to 30 usd thanks", "coffee"), ("买一些咖啡", "咖啡"), ("想买点咖啡，30元以内，谢谢", "咖啡"), ("vitamins", "vitamin"),
           ("coffee news", "coffee-news"), ("", "coffee"), ("2 bags of coffee", "coffee"), ("２个茶", "茶"), ("RAW COFFEE", "raw:coffee")]


def test_a_request_is_for_a_category_only_if_it_says_that_and_nothing_else():
    """Whatever else it says, if only a letter, a number or a sign, is worth reading: else "vitamin A" is any vitamin, and nobody is asked."""
    for text, category in MORE:
        assert asks_more(text, category, 30.0, 1), text
    for text, category in NO_MORE:
        assert not asks_more(text, category, 30.0, 2), text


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
                called_that = same_name(ask, it.offer["title"], 30.0, 1)
                assert (fit >= NEED_FIT_MIN) is called_that is (d.action == "buy") and d.args["need"] == need.need_id and bool(d.args.get("near")) is not called_that, (ask, it.offer["title"])
            need.status = "expired"
    run(scenario)


SAME = [("harvest report", "Harvest report"), ("I would like a harvest report, please, under 40 dollars", "Harvest report"), ("I'd like to buy some oolong tea leaves", "Oolong tea leaves"), ("want this week's report", "This week's report"),
        ("想买有糖酸奶", "有糖酸奶"), ("帮我找一本三体，40元以内，谢谢", "三体"), ("iPhone 15 Pro Max", "iPhone 15 Pro Max"), ("AirPods Max, max 40", "AirPods Max"), ("AirPods Max $40", "AirPods Max"), ("coffee ５００ｇ", "Coffee 500g"), ("need a USB-C charger!", "USB-C charger"),
        ("3 bags of coffee beans up to $40", "coffee beans"), ("Find Me", "Find Me")]
# (what the sixth and the seventh verification had an agent buy, or found it would take for the same)
OTHER = [("iPhone 15 Pro Max", "iPhone 15 Pro"), ("Samsung Galaxy S24+", "Samsung Galaxy S24"), ("C++ programming book", "C programming book"), ("leather jacket", "Leather-like jacket"), ("纯棉四件套", "纯棉三件套"), ("AirPods Max", "AirPods"),
         ("Xbox One controller", "Xbox controller"), ("Disney+ gift card", "Disney gift card"), ("shoes size 38½", "shoes size 38"), ("ISBN 9781492051367", "ISBN 9781492051008"), ("iPhone 15", "iPhone 15 чехол"), ("MacBook Air", "MacBook Air ケース"),
         ("毛呢大衣", "毛大衣"), ("十二瓶装啤酒", "六瓶装啤酒"), ("和服", "服"), ("AirPods Max $40", "AirPods"), ("AirPods Max 40", "AirPods"), ("I, Robot", "Robot"), ("The Office DVD", "Office DVD"), ("Need for Speed", "Speed"), ("SSD 1 TB", "SSD 2 TB"), ("vitamin D", "Vitamin C"),
         ("有糖酸奶", "无糖酸奶"), ("入耳式耳机", "非入耳式耳机"), ("chocolate milk", "Milk chocolate"), ("a lid for a pan", "Pan for a lid"), ("tent", "1 person tent"), ("1 person tent", "Tent"), ("new phone", "Phone"), ("oolong tea again", "Oolong tea"), ("please", "Nice"),
         ("coffee", ""), ("iPhone 15, 40 cm", "iPhone 15"), ("cable 40", "cable"), ("40 cable", "cable")]


def test_a_thing_that_is_called_just_what_was_asked_for():
    for text, title in SAME:
        assert same_name(text, title, 40.0, 3), text
    for text, title in OTHER:
        assert not same_name(text, title, 40.0, 1) and not same_name(title, text, 40.0, 1), (text, title)
    assert not same_name("x" * 3000, "x" * 3000) and not same_name("x" * 2500, "x" * 2000)          # (what is not looked at is not the same)


def test_what_a_maker_orders_goes_by_its_trade_name():
    lot = {"category": "raw:coffee", "tags": ["raw"], "title": "Green coffee beans", "description": "for coffee makers, by the lot"}
    for text, title, more, it_is in (("green coffee beans", None, "", True), ("green arabica beans", None, "", False), ("green coffee beans", "Coffee beans, not green", "", False), ("coffee beans, not green", None, "", False),
                                     ("green coffee beans", None, "Unwashed, without a certificate", False), ("green beans 60 kg", None, "sacks of 60 kg", True), ("green beans 60 kg", None, "sacks of 30 kg", False)):
        need = Need(text=text, kind=PHYSICAL, category="raw:coffee", max_price=9.0, quantity=50, purpose="input")
        offer = {**lot, "title": title or lot["title"], "description": f"{lot['description']}. {more}"}
        assert is_it(need, offer) is it_is, (text, title, more)
        assert not says_more(need)                                     # no question for a model


def test_a_request_for_a_category_is_met_by_anything_of_it():
    need = Need(text="I need coffee", kind=PHYSICAL, category="coffee", max_price=20.0)
    assert is_it(need, {"category": "coffee", "title": "House blend", "description": "not bad", "tags": []})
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
             "share": lambda: share_of_words(part, "coffee", said, 1.0, 1), "all": lambda: says_it_all(part, "coffee", said, 1.0, 1), "name": lambda: (same_name(text, text), same_name(part, part, 1.0, 1), same_name("hi " + part, part[1:], 1.0, 1)),
             "more": lambda: (asks_more(text, text), asks_more(part, part[1:], 1.0, 1)), "vector": lambda: text_vector(offer_text(said)), "wording": lambda: wording(said), "note": lambda: plain_note(text), "model": model}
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
