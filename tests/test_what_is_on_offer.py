"""What is on offer is to be had, and what is made is what somebody wants (v0.8).

Until v0.7 a thing that was sold out went on being offered for a week, by everybody who had heard of it, and whoever wanted it asked in vain. And a maker that makes
to order filled its shelf all the same, with whatever came next, and more of it the more was asked for. Here: who sells the last piece says so, or offers to make it
again; a maker to order shows a few things that it could make; and its shelf is refilled at the rate at which people take things from it.
"""

import json

import pytest
from test_e2e import run
from test_hardening import cand
from test_made_to_order import Reads, thing, to_order
from test_made_when_it_is_paid import ask, buys, one_made, stranger
from test_prosumer import RAW

from agora import clock
from agora.agents.merchant import Listing
from agora.node import store as st
from agora.protocol.schema import PHYSICAL, article, make_offer, to_be_had, verify_offer
from agora.skills.market import could_be, need_fit, search_local

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def maker(shop, *, stock=40, days=3, one_off=4.0):
    made = to_order(shop)
    shop.capabilities["apparel"].update(inputs={RAW: 1}, input_price={RAW: 8.0}, lead_days=days, one_off=one_off)
    shop.stock[RAW], shop.text_reader = stock, Reads()
    return made


def on_offer(shop, category="apparel"):
    return [p for _, p in shop.active_offer_tokens() if p["category"] == category]


# --------------------------------------------------------------------------- sold out


def test_who_sells_the_last_piece_says_so_and_nobody_asks_for_it_any_more():
    async def scenario(w):
        shop, alice, bob = w["shop"], w["alice"], w["bob"]
        tok = await shop.publish(Listing(sku="one", kind=PHYSICAL, title="a grinder", description="the only one", category="coffee", tags=["coffee"], list_price=30.0, cost=12.0,
                                         inventory=1, ship_regions=["SG"]))
        await bob.ingest([tok])
        need = bob.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        assert need_fit(bob, cand(tok), need) > 0.5 and [c.offer_id for c in await search_local(bob, need)] == [cand(tok).offer_id]
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
        gone_token, gone = shop.offer_of_sku["one"]
        assert gone["inventory"] == 0 and not to_be_had(gone) and article(gone) == article(verify_offer(tok)) and shop.active_offer_tokens() == []
        assert shop.metrics.counters["said_to_be_gone"] == 1 and await shop.keep_offers_true() == 0       # (said once)
        # whoever hears of it does not look at it any more, for a request or otherwise
        await bob.ingest([gone_token])
        assert bob.store.offers.get(cand(tok).offer_id) is None and await search_local(bob, need) == [] and await search_local(bob, None) == []
        assert not could_be(bob, cand(gone_token), need) and need_fit(bob, cand(gone_token), need) == 0.0
    run(scenario)


def test_whoever_asks_for_it_all_the_same_is_told_what_is_true_today():
    async def scenario(w):
        shop, alice, bob = w["shop"], w["alice"], w["bob"]
        tok = await shop.publish(Listing(sku="one", kind=PHYSICAL, title="a grinder", description="the only one", category="coffee", tags=["coffee"], list_price=30.0, cost=12.0,
                                         inventory=1, ship_regions=["SG"]))
        await bob.ingest([tok])
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
        assert (await bob.buy(cand(tok), reservation=40))["status"] == "rejected"
        assert not to_be_had(bob.store.current(verify_offer(tok))[1])                    # (it came along with the no: he does not have to hear of it from others)
        # sent back by whoever had it, it is there again, and that is said as well
        shop.listings["one"].inventory = 1
        assert await shop.keep_offers_true() == 1 and on_offer(shop, "coffee")[0]["inventory"] == 1 and shop.metrics.counters["there_again"] == 1
        await bob.ingest([shop.offer_of_sku["one"][0]])
        bob.memory.no_deal.clear()
        assert (await bob.buy(cand(shop.offer_of_sku["one"][0]), reservation=40))["status"] == "completed"
    run(scenario)


def test_what_was_made_from_a_line_can_be_made_again_and_is_the_same_thing():
    async def scenario(w):
        shop, alice, bob = w["shop"], w["alice"], w["bob"]
        maker(shop)
        shop.by_the_piece = False
        assert await shop.produce("apparel", at_once=True) is not None                   # a batch, for the shelf
        (lst,) = shop.listings.values()
        assert not lst.to_order and lst.inventory == shop.min_batch and shop.stock[RAW] == 40 - shop.min_batch and shop.recipes[lst.sku][0] == "apparel"
        before = shop.offer_of_sku[lst.sku][0]
        lst.inventory = 1
        assert (await alice.buy(cand(before), reservation=60))["status"] == "completed"
        now_token, now = shop.offer_of_sku[lst.sku]
        assert lst.to_order and now["shipping"]["leadDays"] == 3 and now["inventory"] == shop.min_batch and lst.made_yet() == 0 and shop.unsold_units("apparel") == 0
        assert article(now) == article(verify_offer(before)) and now["price"]["amount"] == shop.asked_for_one("apparel") > verify_offer(before)["price"]["amount"]
        # he has heard of the one that was there at once. That is not to be had any more, and he is told what is
        await bob.ingest([before])
        out = await bob.buy(cand(before), reservation=60)
        assert out["status"] == "rejected" and bob.store.current(verify_offer(before))[0] == now_token
        assert (await bob.buy(cand(now_token), reservation=60))["status"] == "being_made" and shop.stock[RAW] == 40 - shop.min_batch - 1
        assert lst.inventory == shop.min_batch - 1
    run(scenario)


def test_an_offer_of_nothing_is_not_put_before_anybody():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        gone = make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title="coffee", description="beans", category="coffee", tags=["coffee"], price=20.0, inventory=0,
                          ship_regions=["SG"], sku="x")[0]
        await alice.ingest([gone])
        alice.queue.append(cand(gone, "cold"))
        report = await alice.step()
        assert report["shown"] == [] and not set(report["decisions"]) - {"share_card"} and alice.queue == []
    run(scenario)


# --------------------------------------------------------------------------- what a maker to order has on show


def test_a_maker_to_order_shows_a_few_things_that_nobody_has_asked_for_and_that_have_cost_nothing():
    async def scenario(w):
        shop = w["shop"]
        maker(shop)
        shop.keeps_a_shelf = False
        await shop.step()
        shown = on_offer(shop)
        assert len(shown) == shop.shows == 3 and len({p["description"] for p in shown}) == 3 and all(p["shipping"]["leadDays"] == 3 for p in shown)
        assert shop.stock[RAW] == 40 and shop.metrics.counters.get("units_made", 0) == 0 and shop.batches["apparel"] == 0
        await shop.step()
        assert len(on_offer(shop)) == 3 and shop.metrics.counters["shown_to_order"] == 3             # (that is enough)
        # nobody has wanted them for a week: something else has its turn
        clock.get_clock().advance(7 * DAY + 60)
        await shop.step()
        assert len(on_offer(shop)) == 3 and not {p["offerId"] for p in shown} & {p["offerId"] for p in on_offer(shop)}
        shop.shows = 0
        shop.keeps_a_shelf = True
        assert shop.wanted_units("apparel") >= shop.min_batch                              # (as before v0.8)
    run(scenario)


def test_what_was_asked_for_sooner_than_it_can_be_made_is_what_is_made_next():
    async def scenario(w):
        shop = w["shop"]
        maker(shop)
        in_time = ask(stranger("a"))
        late = ask(stranger("b"), text="a winter jacket: with a hood, in L, by tomorrow")
        from agora.protocol.schema import make_intent  # noqa: PLC0415
        late = make_intent(stranger("b"), consumer_url="http://127.0.0.1:9/a2a", text="a winter jacket: with a hood, in L, by tomorrow", kind=PHYSICAL, category="apparel",
                           max_price=60.0, region="SG", needed_by=clock.now() + DAY)
        await shop.ingest([late])
        assert await shop.make_to_order() == 0 and shop.metrics.counters["asked_for_sooner"] == 1 and shop.in_demand == {thing(shop, 1, 0): [(clock.now(), 0)]}
        assert not shop.answers.get("x") and shop.made_for == {}
        # so that is what is made for the shelf first, and then it is there for whoever cannot wait
        assert await shop.produce("apparel", at_once=True) is not None
        lst = next(iter(shop.listings.values()))
        assert lst.description == "size L with a hood" and not lst.to_order and lst.inventory == 2            # (four kinds of jacket, and a batch of five)
        for x in list(shop.listings.values())[1:]:
            x.inventory = 0
        await shop.ingest([in_time])
        assert [p["description"] for _, p in shop.could_answer(next(r for r in shop.open_requests() if "neededBy" not in r))] == ["size L with a hood"]
    run(scenario)


MANY = [["size S", "size M", "size L", "size XL"], ["with a hood", "no hood", "with a zip", "with buttons"], ["blue", "red", "grey"]]


def test_the_shelf_holds_one_each_of_several_things_and_is_as_long_as_it_sells():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        maker(shop)
        shop.lines["apparel"][0]["choices"], shop.shelf_days = MANY, 21.0
        assert shop.wanted_units("apparel") == shop.min_batch                                # it opens with a few things
        await shop.produce("apparel", at_once=True)
        shelf = [lst for lst in shop.listings.values() if lst.category == "apparel" and not lst.to_order]
        # (one line, made in one go: a batch, and what a piece of a batch costs)
        assert len(shelf) == 5 == len({x.description for x in shelf}) and all(x.inventory == 1 and x.cost == shop.unit_cost("apparel") for x in shelf)
        assert all(x.list_price == shop.price_for("apparel") for x in shelf) and shop.metrics.counters["units_made"] == 5 and shop.stock[RAW] == 35
        assert shop.unsold_units("apparel") == 5 and shop.wanted_units("apparel") == 3         # (as many as it finds out by that nobody wants them)
        # requests alone are no reason for more
        await shop.ingest([ask(stranger(f"s{i}"), text=f"a winter jacket: with a hood, in L, number {i}") for i in range(4)])
        await shop.skills.call(shop, "demand_scan")
        assert shop.wanted_units("apparel") == 3
        for lst in shelf[:2]:
            assert (await buys(alice, shop.offer_of_sku[lst.sku][0]))["status"] == "completed"
        assert sum(n for *_, n in shop._taken("apparel")) == 2 and shop.wanted_units("apparel") == 6 > shop.unsold_units("apparel") == 3       # two in a week: six in three
        await shop.produce("apparel", at_once=True)
        assert shop.unsold_units("apparel") == 8 and shop.metrics.counters["units_made"] == 10          # (a batch of it)
        assert await shop.produce("apparel", at_once=True) is None                              # that is enough, whoever asks
        assert await shop.produce("apparel", at_once=True, anyway=True) is not None and shop.unsold_units("apparel") == 13             # ... but its principal
        # that is window enough: things to order are shown where there is less on the shelf
        assert await shop.dress_the_window() == 0
        shop.shows = 15
        assert await shop.dress_the_window() == 2
        # what is made to order does not count: it is no reason to have more of anything lying there
        jacket = one_made(shop)
        assert (await alice.buy(cand(shop.offer_of_sku[jacket.sku][0]), reservation=60.0))["status"] == "being_made" and sum(n for *_, n in shop._taken("apparel")) == 2
        clock.get_clock().advance(15 * DAY)
        assert shop.wanted_units("apparel") == 3                                               # nothing sold for two weeks: the shelf is made shorter
    run(scenario)


def test_what_as_many_have_ordered_as_a_batch_holds_is_a_batch():
    async def scenario(w):
        shop = w["shop"]
        maker(shop)
        shop.lines["apparel"][0]["choices"] = MANY
        shop.in_demand[thing(shop, 2, 0, 1)] = [(clock.now(), 1)] * 7
        shop.in_demand[thing(shop, 1, 0, 1)] = [(clock.now(), 30)]                       # (one customer, and thirty of it: they have them)
        await shop.produce("apparel", at_once=True)
        (lst,) = shop.listings.values()
        assert (lst.description, lst.inventory, lst.cost, lst.list_price) == ("size L with a hood red", 5, shop.unit_cost("apparel"), shop.price_for("apparel"))
    run(scenario)


def test_without_what_it_is_made_from_nothing_is_made_and_what_was_on_show_stays_what_it_was():
    async def scenario(w):
        shop = w["shop"]
        maker(shop, stock=1)
        shop.shows, shop.min_batch = 1, 1
        asked: list = []
        shop.on_shortage = lambda what, units: asked.append((what, units))
        shop.in_demand[thing(shop, 0, 1)] = [(clock.now(), 1)]
        await shop.dress_the_window()
        lst = one_made(shop)
        was = (lst.to_order, lst.lead_days, lst.inventory, lst.list_price)
        shop.stock[RAW] = 0
        assert await shop.produce("apparel") is None and (lst.to_order, lst.lead_days, lst.inventory, lst.list_price) == was and asked == [(RAW, 1)] and not shop.workshop
        shop.stock[RAW] = 1
        assert await shop.produce("apparel", at_once=True) is not None and not lst.to_order and lst.inventory == 1 and len(shop.listings) == 1       # that very thing is there now
        assert shop.stock[RAW] == 0
    run(scenario)


def test_an_order_is_booked_at_what_the_piece_has_cost():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        maker(shop)
        shop.keeps_a_shelf = False
        await shop.step()
        lst = one_made(shop)
        done = await alice.buy(cand(shop.offer_of_sku[lst.sku][0]), reservation=60.0)
        assert shop._orders[done["escrowId"]]["unitCost"] == shop.unit_cost("apparel", alone=True) == 20.0 + 4.0 + 8.0
    run(scenario)


def test_a_node_that_goes_down_knows_what_its_things_are_made_from_and_what_was_wanted():
    async def scenario(w):
        shop, alice = w["shop"], w["alice"]
        maker(shop)
        log: list[dict] = []
        shop.note = lambda op, data: log.append({"op": op, "t": clock.now(), **json.loads(json.dumps(data, default=st._jsonable))})
        await shop.step()
        shop.in_demand[thing(shop, 0, 0)] = [(clock.now(), 2)]
        snap = json.loads(json.dumps(st.snapshot_seller(shop), default=st._jsonable))
        mark = len(log)
        done = await alice.buy(cand(shop.offer_of_sku[one_made(shop).sku][0]), reservation=60.0)
        assert done["status"] == "being_made"
        again = type(shop)("again", port=39997, escrows=list(shop.escrows.values()), logistics=shop.logistics, capabilities=dict(shop.capabilities), http=shop.client.http, seed="x")
        st.restore_seller(again, snap)
        for e in log[mark:]:
            st.seller_catches_up(again, e)
        assert again.recipes == shop.recipes and again.in_demand == shop.in_demand and again.stock == shop.stock
        assert {s: (x.to_order, x.inventory, x.lead_days) for s, x in again.listings.items()} == {s: (x.to_order, x.inventory, x.lead_days) for s, x in shop.listings.items()}
    run(scenario)


def test_what_there_is_nothing_to_make_it_from_is_not_on_offer():
    """It can be made to order, says the offer. Not while the wool is used up; and again as soon as there is some."""
    async def scenario(w):
        shop = w["shop"]
        maker(shop)
        shop.keeps_a_shelf, shop.shows, shop.stock[RAW] = False, 2, 2
        assert await shop.dress_the_window() == 2
        offers = [p for _, p in shop.active_offer_tokens()]
        assert [p["inventory"] for p in offers] == [2, 2]                                     # five a batch, and wool for two
        shop.stock[RAW] = 0
        assert await shop.keep_offers_true() == 2 and shop.active_offer_tokens() == []
        assert all(p["inventory"] == 0 and not to_be_had(p) for _, p in shop.offer_of_sku.values()) and await shop.keep_offers_true() == 0
        shop.input_arrived(RAW, 9, 8.0)
        assert await shop.keep_offers_true() == 2 and [p["inventory"] for _, p in shop.active_offer_tokens()] == [2, 2]
    run(scenario)


def test_nothing_that_an_agent_keeps_hides_something_that_it_does():
    """A list called ``wanted`` once stood in the way of the method of that name, and a seller without a buying side took in no news at all: every one of its
    exchanges failed, without a word."""
    async def scenario(w):
        await w["shop"].step()
        for name, agent in w.items():
            hidden = [k for k, v in vars(agent).items() if callable(getattr(type(agent), k, None)) and not callable(v)]
            assert not hidden, (name, hidden)
    run(scenario)
