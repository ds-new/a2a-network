"""Made to order by what a request says (v0.6): a maker's agent reads what others ask for and nothing on its shelf answers, and says which of the things it can
make is it: which line, and which choice of each group. What it does not say in full is not made."""

import asyncio
import json

import pytest
from test_e2e import run
from test_reading import Model, errs

from agora import clock
from agora.agents.merchant import Listing
from agora.mind.reading import Reader
from agora.protocol.schema import PHYSICAL, verify_offer, wording
from agora.sim import words
from agora.sim.mock_llm import MockLLM
from agora.sim.run import run_world
from agora.sim.world import SimConfig


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


JACKETS = {"category": "apparel", "kind": PHYSICAL, "makes": "a winter jacket", "choices": [["size M", "size L"], ["with a hood", "stand-up collar, no hood"]]}
SOCKS = {"category": "apparel", "kind": PHYSICAL, "makes": "socks", "choices": [["wool", "cotton"]]}
ASK = {"id": "need-0000000001", "text": "a winter jacket: something for my head when it rains, in L", "kind": PHYSICAL, "category": "apparel", "quantity": 1}


def thing(shop, *choice, line=0, category="apparel"):
    """What a maker knows a thing by that it makes from a line: (category, what it is, which choices)."""
    return shop.recipe_of(category, shop.lines[category][line], choice)


def says(**answer):
    """A model that gives the same answer about every request."""
    return Model(lambda obs, _: {"requests": [{"id": r["id"], "why": "because", **answer} for r in obs["requests"]]})


def configure(model, requests=(ASK,), lines=(JACKETS, SOCKS)):
    maker = words._Maker(1)
    return asyncio.run(Reader(model).configure(maker, list(requests), list(lines))), maker.metrics.counters


def test_the_question_names_every_choice_once_and_an_answer_says_which_line_and_one_of_each_group():
    model = says(line="L1", choose=["c2", "c3"])
    how, counted = configure(model)
    assert how == {ASK["id"]: (0, [1, 0])} and counted["asked_what_to_make"] == 1 and counted["llm_calls"] == 1
    (q,) = model.asked
    assert q["requests"] == [{"id": "n1", "asks": ASK["text"], "category": "apparel"}]           # (the long id is not for the model)
    assert q["lines"] == [{"id": "L1", "category": "apparel", "makes": "a winter jacket", "choices": [{"c1": "size M", "c2": "size L"}, {"c3": "with a hood", "c4": "stand-up collar, no hood"}]},
                          {"id": "L2", "category": "apparel", "makes": "socks", "choices": [{"c5": "wool", "c6": "cotton"}]}]


@pytest.mark.parametrize("answer", [
    {"line": "", "choose": []},                       # it cannot be made here
    {"line": "L1", "choose": ["c2"]},                 # half an answer: what about the hood?
    {"line": "L1", "choose": ["c1", "c2", "c3"]},     # two sizes
    {"line": "L1", "choose": ["c2", "c5"]},           # a choice of another line
    {"line": "L1", "choose": ["c2", "c9"]},           # a choice that is not there
    {"line": "L7", "choose": ["c2", "c3"]},           # a line that is not there
    {"line": "the first", "choose": ["c2", "c3"]},
])
def test_what_is_not_said_in_full_is_not_made(answer):
    how, _ = configure(says(**answer))
    assert how == {}


def test_a_line_of_another_kind_of_thing_is_no_answer_and_requests_it_does_not_name_are_not_made():
    files = {**JACKETS, "category": "books", "kind": "information"}
    assert configure(says(line="L1", choose=["c2", "c3"]), lines=[files])[0] == {}
    other = {**ASK, "id": "need-0000000002"}
    model = Model(lambda obs, _: {"requests": [{"id": "n2", "why": "", "line": "L1", "choose": ["c1", "c4"]}, {"id": "n9", "why": "", "line": "L1", "choose": ["c1", "c4"]}]})
    assert configure(model, requests=[ASK, other])[0] == {other["id"]: (0, [0, 1])}


def test_without_an_answer_nothing_is_made_and_it_is_asked_again_later():
    how, counted = configure(Model(lambda obs, n: "I would make the jacket."))
    assert how is None and counted["llm_calls"] == 2 and counted["reader_failed"] == 1 and not counted.get("asked_what_to_make")
    how, _ = configure(Model(lambda obs, n: "no JSON here" if n == 1 else {"requests": [{"id": "n1", "why": "", "line": "L1", "choose": ["c2", "c3"]}]}))
    assert how == {ASK["id"]: (0, [1, 0])}
    assert configure(says(line="L1", choose=["c2", "c3"]), requests=[])[0] == {} and configure(says(line="L1", choose=["c2", "c3"]), lines=[])[0] == {}


# ------------------------------------------------------------------------------------------ the maker


class Reads:
    """A reader for a maker: nothing it has is what they ask for, and the hooded jacket in L can be made."""
    counts, looks_on = True, False

    def __init__(self, how=(0, [1, 0])):
        self.how, self.asked = how, []

    async def read_requests(self, agent, requests, offers):
        for r in requests:
            for o in offers:
                agent.answers[r["intentId"], wording(o)] = "no"

    async def configure(self, agent, requests, lines):
        self.asked.append([r["text"] for r in requests])
        return {} if self.how is None else {r["id"]: self.how for r in requests}


def to_order(shop):
    """A shop that makes jackets, and can say how: the listing it makes is the one that was wished for."""
    made = []
    shop.capabilities["apparel"] = {"kind": PHYSICAL, "unit_cost": 20.0, "base_price": 45.0}

    def make(category, paid, price):
        wish = shop.wish or {}
        what = " ".join(wish["line"]["choices"][g][c] for g, c in enumerate(wish["choice"])) if "line" in wish else "whatever comes next"
        made.append(what)
        return Listing(sku=f"j{len(made)}", kind=PHYSICAL, title=f"jacket {len(made)}", description=what, category=category, tags=[category], list_price=price, cost=20.0,
                       inventory=5, ship_regions=["SG"])
    shop.make_listing = make
    shop.lines = {"apparel": [{k: v for k, v in JACKETS.items() if k in ("makes", "choices")}]}
    return made


def test_a_maker_makes_what_somebody_asked_for_once_in_the_number_asked_for_and_answers_with_it():
    async def scenario(w):
        shop, alice, carol = w["shop"], w["alice"], w["carol"]
        made = to_order(shop)
        shop.text_reader = reader = Reads()
        need = alice.profile.add_need(text="a winter jacket: something for my head when it rains, in L", kind=PHYSICAL, category="apparel", max_price=60.0, quantity=2)
        await shop.ingest([await alice.publish_intent(need)])
        assert shop.unanswered() and await shop.make_to_order() == 1
        (request,) = shop.open_requests()
        tok, offer = shop.answer_to(request)
        assert made == ["size L with a hood"] and offer["description"] == "size L with a hood" and verify_offer(tok)["offerId"] == offer["offerId"]
        lst = shop.listings[shop.sku_of_offer[offer["offerId"]]]
        assert lst.inventory == 2 and shop.metrics.counters["made_as_asked"] == 1 and not shop.unanswered()         # as many as asked for: nothing is made for the shelf
        assert shop.done_about(request) == "made to order for it"
        # once is enough: neither the same request nor the next round asks the model again
        assert await shop.make_to_order() == 0 and reader.asked == [[need.text]]
        # "a jacket" in the category of jackets says no more than the category: whatever is made next will do, and nobody is asked
        plain = carol.profile.add_need(text="apparel", kind=PHYSICAL, category="apparel", max_price=60.0)
        await shop.ingest([await carol.publish_intent(plain)])
        assert await shop.make_to_order() == 0 and len(reader.asked) == 1
    run(scenario)


def test_what_cannot_be_made_or_does_not_pay_is_not_made_and_a_day_has_so_many_batches():
    async def scenario(w):
        shop, alice, bob, carol = w["shop"], w["alice"], w["bob"], w["carol"]
        made = to_order(shop)
        # no model that reads: nothing is made by what a request says
        cheap = alice.profile.add_need(text="a winter jacket: with a hood, in L", kind=PHYSICAL, category="apparel", max_price=5.0)
        await shop.ingest([await alice.publish_intent(cheap)])
        assert await shop.make_to_order() == 0
        shop.text_reader = reader = Reads()
        # for less than it costs: the model is not even asked
        assert not shop.could_make_for(shop.open_requests()[0]) and await shop.make_to_order() == 0 and not reader.asked
        # the model says that it cannot be made: asked once, nothing made
        reader.how = None
        fine = bob.profile.add_need(text="a winter jacket: in XXL, with a hood", kind=PHYSICAL, category="apparel", max_price=60.0)
        await shop.ingest([await bob.publish_intent(fine)])
        assert await shop.make_to_order() == 0 and len(reader.asked) == 1 and not made
        request = next(r for r in shop.open_requests() if r["text"] == fine.text)
        assert shop.done_about(request) == "cannot be made here as asked" and await shop.make_to_order() == 0 and len(reader.asked) == 1
        # so many batches a day in a category, whoever asks
        reader.how, shop.max_made_to_order_per_day = (0, [0, 1]), 1
        for i, who in enumerate((alice, carol)):
            n = who.profile.add_need(text=f"a winter jacket: in M, no hood, number {i}", kind=PHYSICAL, category="apparel", max_price=60.0)
            await shop.ingest([await who.publish_intent(n)])
        assert await shop.make_to_order() == 1 and made == ["size M stand-up collar, no hood"]
    run(scenario)


# ------------------------------------------------------------------------------------------ the test of it, and an economy


class KnowsHow:
    """Says what to make without a mistake: it has the list of what is meant."""
    cfg = {"model": "knows"}

    def __init__(self, seed, cases, at_once):
        self.meant = {}
        for first in range(0, cases, at_once):
            orders, made = words.make_orders(seed, first, min(at_once, cases - first))
            for o in orders:
                self.meant[o.request["text"], json.dumps([ln["choices"] for ln in made])] = (o.ask, made)

    async def chat(self, messages, *, schema=None, timeout=None):
        obs, out = json.loads(messages[1]["content"]), []
        shown = json.dumps([[list(g.values()) for g in ln["choices"]] for ln in obs["lines"]])
        for r in obs["requests"]:
            ask, made = self.meant[r["asks"], shown]
            for k, line in enumerate(made):
                fine = [[c for c, v in enumerate(vs) if a not in ask["asks"] or v in ask["asks"][a][0]] for a, vs in enumerate(line["values"])]
                if line["product"] == ask["product"] and all(fine):
                    out.append({"id": r["id"], "why": "", "line": obs["lines"][k]["id"], "choose": [list(obs["lines"][k]["choices"][g])[ok[0]] for g, ok in enumerate(fine)]})
        return json.dumps({"requests": out})


@pytest.mark.parametrize("at_once", [1, 4])
def test_who_reads_without_a_mistake_makes_what_was_asked_for_and_whatever_comes_next_is_seldom_it(at_once):
    blind = words.score(asyncio.run(words.makes(96, seed=7, at_once=at_once)))
    reads = asyncio.run(words.makes(96, seed=7, at_once=at_once, client=KnowsHow(7, 96, at_once)))
    s = words.score(reads)
    could = sum(r["there_was_one"] for r in reads)
    assert 30 < could < 80 and (s["right"], s["rightly nothing"], s["wrong"], s["missed"]) == (could, 96 - could, 0, 0)
    assert blind["as_it_should_be"] < 0.3 and blind["wrong"] > 60
    assert asyncio.run(words.makes(96, seed=7, at_once=at_once)) == asyncio.run(words.makes(96, seed=7, at_once=at_once))


def test_a_model_that_cannot_read_makes_the_wrong_things_and_one_that_does_not_answer_makes_none():
    class Cannot:
        cfg, trouble = {"model": "mock"}, None

        async def chat(self, messages, *, schema=None, timeout=None):
            return json.dumps(MockLLM.making(json.loads(messages[1]["content"])))
    s = words.score(asyncio.run(words.makes(48, seed=7, client=Cannot())))
    assert s["wrong"] > 10 and s["missed"] == 0

    class Silent(Cannot):
        async def chat(self, messages, *, schema=None, timeout=None):
            return "busy"
    rows = asyncio.run(words.makes(8, seed=7, client=Silent()))
    assert all(r["fallback"] and r["bought"] is None for r in rows)


def test_in_an_economy_with_words_makers_that_read_requests_meet_more_of_them(tmp_path):
    def week(name, **kw):
        return asyncio.run(run_world(SimConfig(consumers=8, rounds=12, seed=4, words=True, stand_in=errs(), batch_days=0, **kw), tmp_path / name, verbose=False))
    without, to_order, quiet = week("a"), week("b", to_order=1.0, on_the_spot=True), week("c", to_order=1.0)

    assert to_order["words"]["met"] > without["words"]["met"]                 # (eight people for four days: which share of what they ask for that is differs by chance)
    assert to_order["words"]["made_as_asked"] >= 3 and to_order["words"]["of_them_bought"] > 0 and "made_as_asked" not in without["words"]
    assert quiet["words"]["made_whatever_came_next"] < to_order["words"]["made_whatever_came_next"] and quiet["words"]["made_as_asked"] >= 3
    for rep in (without, to_order, quiet):
        assert rep["totals"]["money_conserved"]
    again = week("d", to_order=1.0)
    assert {k: v for k, v in again.items() if k != "wall_seconds"} == {k: v for k, v in quiet.items() if k != "wall_seconds"}
