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


@pytest.mark.parametrize("text, price, pieces, points", [
    ("SSD 1 TB", 90.0, 1, "ssd|1000 gb"), ("a USB-C cable, 2 m please", 10.0, 1, "usb|c|cable|2000 mm"), ("1 person tent", 30.0, 1, "tent|1 people"), ("vitamin D", 30.0, 1, "vitamin|d"),
    ("I need some good coffee under 40", 40.0, 1, "coffee"), ("coffee under $40", 40.0, 1, "coffee"), ("2 bags of coffee", 40.0, 2, "coffee"), ("coffee, 2 bags", 40.0, 3, "coffee|2"),
    ("coffee, 1 kg", 1.0, 1, "coffee|1000 g"), ("1,000 g or 1.5 kg", 40.0, 1, "1000 g|1500 g"), ("case for iPhone 15", 30.0, 1, "case|iphone|15"), ("version 1.2.3", 30.0, 1, "version|1.2.3"),
    ("有糖酸奶", 30.0, 1, "有糖|糖酸|酸奶"), ("想买一些红的杯子，两个，30元以内", 30.0, 2, "红|杯子"), ("1米 数据线", 30.0, 1, "1000 mm|数据|据线"), ("a small, new, low table", 30.0, 1, "small|new|low|table"),
])
def test_the_points_of_a_request(text, price, pieces, points):
    assert points_asked(text, price, pieces) == set(points.split("|"))


def test_a_text_that_says_the_same_has_the_points():
    for one, other in (("coffee, 1 kg", "Kaffee / coffee 1000g"), ("500 ml bottle", "bottle of 0.5 l"), ("300克 咖啡豆", "咖啡豆 300g"), ("2 m cable", "cable (200 cm)"), ("14 inch laptop", '14" laptop')):
        assert points_asked(one) - points_asked("bottle") <= points_had(other), (one, other, points_asked(one), points_had(other))


def test_what_says_more_than_its_category_is_worth_reading():
    """Also if that is only a number or a letter: else "vitamin D" is any vitamin."""
    for text, category, more in (("coffee", "coffee", False), ("I would like to buy some coffee, please", "coffee", False), ("coffee, 1 kg", "coffee", True), ("vitamin D", "vitamins", True),
                                 ("买一些咖啡", "咖啡", False), ("无糖酸奶", "酸奶", True), ("a small table", "tables", True), ("green coffee beans", "raw:coffee", True)):
        assert asks_more(text, category, 30.0, 1) is more, text


ELSE = [("SSD 1 TB", "SSD 2 TB", "SSD 1 TB"), ("USB-C cable 2 m", "USB-C cable 1 m, pack of 2", "USB-C cable, 2 metres"), ("1 person tent", "Tent for 4 persons", "Tent for 1 person"),
        ("vitamin D capsules", "Vitamin C capsules", "Vitamin D capsules"), ("case for iPhone 15", "Case for iPhone 14", "Case for iPhone 15"), ("有糖酸奶", "无糖酸奶", "全脂有糖酸奶"),
        ("1米 数据线", "3米 数据线", "数据线 1米"), ("cast iron pan 28 cm", "cast iron pan 20 cm", "cast iron pan 28 cm"), ("frying pan 28 cm", "lid for a pan of 24 cm", "frying pan, 28 cm")]


def test_nothing_is_bought_for_having_the_words_and_the_likeliest_is_shown_first():
    async def scenario(w):
        alice, shop = w["alice"], w["shop"]
        alice.profile.exact_words = True
        alice.brain = ConsumerRuleBrain(explore_rate=0.0, pull=False)
        traps = [("frying pan 28 cm", "Spatula for a frying pan of 28 cm"), ("pan for induction", "Pan, not for induction"), ("入耳式耳机", "非入耳式耳机")]          # (every point is there)
        alice.profile.compare_quotes = False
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


@pytest.mark.parametrize("text, title, same", [
    ("harvest report", "Harvest report", True), ("I would like the harvest report, please, under 5 dollars", "Harvest reports", True), ("SSD 1 TB", "SSD, 1000 GB", True), ("想买有糖酸奶", "有糖酸奶", True),
    ("USB-C cable 2 m", "USB-C cable, 2 metres", True), ("chocolate milk", "Milk chocolate", False), ("a lid for a pan", "Pan for a lid", False), ("pan with a lid", "Pan without a lid", False), ("tent", "1 person tent", False),
    ("1 person tent", "Tent", False), ("oolong tea again", "Oolong tea", False), ("please", "Nice", False), ("new phone", "Phone", False), ("入耳式耳机", "非入耳式耳机", False)])
def test_a_thing_that_is_called_just_what_was_asked_for(text, title, same):
    assert same_name(text, title, 5.0, 1) is same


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
        "open objects": '{"a":', "lists": "[", "quotes": '"', "backslashes": "\\", "letters": "a ", "Chinese": "不", "Chinese words": "咖啡 ", "addresses": "a.", "at": "a@a.", "links": "www.", "not": "n't no ", "line ends": "\n\n", "references": "\x011\x02"}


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
    looks = {"pack": lambda: pack([big, big]), "unpack": lambda: unpack(pack([big])), "points": lambda: (points_asked(text), points_had(text)), "share": lambda: share_of_words(text[:2000], "coffee", said),
             "all": lambda: says_it_all(text[:2000], "coffee", said), "vector": lambda: text_vector(offer_text(said)), "wording": lambda: wording(said), "note": lambda: plain_note(text), "model": model}
    for what, look in looks.items():
        t0 = time.perf_counter()
        look()
        assert time.perf_counter() - t0 < 1.0, (what, name, time.perf_counter() - t0)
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
