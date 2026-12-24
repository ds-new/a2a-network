"""What the seventeenth independent verification found in v0.8 while it was being built (docs/reports/v0.8-verification-17a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import contextlib

import pytest
from test_hardening import cand, shop_of
from test_made_when_it_is_paid import ask, stranger
from test_prosumer import RAW
from test_tried_out_first import HOUR, asks, person
from test_verified_v08a import jackets, on_disk
from test_what_can_be_paid import DAY, away, buyer, everybody, run, two_of_each
from test_workshop import on_the_shelf

from agora import clock
from agora.agents.consumer import ConsumerAgent
from agora.agents.merchant import NotWritten
from agora.mind.profile import UserProfile
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED
from agora.protocol.schema import INFORMATION, PHYSICAL


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


@contextlib.contextmanager
def no_room_on_the_disk(agent):
    def full(op, data):
        raise OSError(28, "No space left on device")
    was = agent.__dict__.get("note")
    agent.note = full
    try:
        yield
    finally:
        if was is None:
            del agent.note
        else:
            agent.note = was


# --------------------------------------------------------------------------- a disk that is full for a moment


def test_what_cannot_be_written_down_has_not_been_begun():
    """The wool was gone, a piece in every round, and nothing was being made of it."""
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=40)
        await w.up()
        for by_the_piece in (True, False):
            shop.by_the_piece = by_the_piece
            before = dict(shop.stock), dict(shop.batches), shop.metrics.counters.get("units_made", 0), shop.metrics.counters.get("made_at_cost", 0.0)
            with no_room_on_the_disk(shop):
                for _ in range(5):
                    with pytest.raises(NotWritten):
                        await shop.produce("apparel")
            assert (dict(shop.stock), dict(shop.batches), shop.metrics.counters.get("units_made", 0), shop.metrics.counters.get("made_at_cost", 0.0)) == before
            assert not shop.workshop and not shop.listings
        shop.by_the_piece = True
        await shop.produce("apparel")
        assert shop.stock[RAW] == 35 and shop.coming_units("apparel") == 5
    run(scenario)


def test_what_is_ready_and_cannot_be_written_down_is_not_on_offer_twice():
    """It stayed in the workshop and was on offer as well: two pieces were sent, and one had been made."""
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=40, shows=1)
        await w.up()
        await shop.dress_the_window()
        (shown,) = shop.listings.values()
        shop.in_demand[shop.recipes[shown.sku]] = [(clock.now(), 1)]                 # (one of the five is what is on show already)
        await shop.produce("apparel")
        clock.get_clock().advance(3 * DAY + 60)
        was = shown.written(), shown.to_order, shown.inventory
        with no_room_on_the_disk(shop):
            for bid in list(shop.workshop):
                with pytest.raises(NotWritten):
                    await shop._batch_ready(bid)
        assert shop.coming_units("apparel") == 5 and not on_the_shelf(shop) and len(shop.listings) == 1 and (shown.written(), shown.to_order, shown.inventory) == was
        assert await shop.finish_batches() == 5 and not shop.workshop and sorted(on_the_shelf(shop).values()) == [1] * 5
        assert shop.metrics.counters["units_made"] == 5 and shop.stock[RAW] == 35
    run(scenario)


def test_an_offer_that_could_not_be_written_down_is_what_it_was():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        await shop.produce("coffee")
        (lst,) = shop.listings.values()
        said = shop.offer_of_sku[lst.sku]
        with no_room_on_the_disk(shop), pytest.raises(NotWritten):
            await shop._publish_as(lst, list_price=99.0, inventory=1)
        assert shop.offer_of_sku[lst.sku] == said and lst.list_price != 99.0 and lst.inventory != 1 and set(shop.sku_of_offer) == {said[1]["offerId"]}
        assert (await alice.buy(cand(said[0]), reservation=40))["status"] == "completed"
    run(scenario)


# --------------------------------------------------------------------------- how long the shelf is


def test_an_order_for_thirty_is_one_customer_and_no_reason_for_thirty_more():
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=200)
        await w.up()
        shop.shelf_least = 5
        thing = ("apparel", 0, (2, 0, 1))
        shop.in_demand[thing] = [(clock.now(), 30)]
        await shop.produce("apparel", at_once=True)
        assert shop.unsold_units("apparel") == 5 and all(n == 1 for n in on_the_shelf(shop).values()) and "size L with a hood red" in on_the_shelf(shop)
    run(scenario)


def test_what_many_have_ordered_is_made_in_a_batch_if_the_shelf_has_room_for_one():
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=200)
        await w.up()
        shop.shelf_least, shop.in_demand[("apparel", 0, (2, 0, 1))] = 8, [(clock.now(), 1)] * 7
        shop.selling_since["apparel"] = clock.now()
        await shop.produce("apparel", at_once=True)
        assert on_the_shelf(shop)["size L with a hood red"] == 7 and shop.unsold_units("apparel") == 8
        shop.listings.clear(), shop.offer_of_sku.clear()
        shop.shelf_least = 3
        await shop.produce("apparel", at_once=True)
        assert shop.unsold_units("apparel") == 3 and set(on_the_shelf(shop).values()) == {1}
    run(scenario)


def test_what_was_put_on_offer_by_hand_and_sold_is_no_reason_to_make_something_else():
    async def scenario(w):
        from agora.agents.merchant import Listing  # noqa: PLC0415
        shop, alice = jackets(w, shelf=True, wool=200), buyer(w, budget=300.0)
        await w.up()
        shop.selling_since["apparel"] = clock.now()
        assert shop.wanted_units("apparel") == 2
        lst = Listing(sku="old", kind=PHYSICAL, title="an old coat", description="worn once", category="apparel", tags=["apparel"], list_price=20.0, cost=0.0, inventory=9,
                      ship_regions=["SG"], least=15.0)
        await shop.put_on_offer(lst)
        for _ in range(3):
            tok = shop.offer_of_sku["old"][0]
            out = await alice.buy(cand(tok), quantity=2, reservation=40)
            assert out["status"] == "completed", out
        assert shop._sold_from_the_shelf("apparel") == 0 and shop.sales_per_day("apparel") == 0 and shop.wanted_units("apparel") == 2
    run(scenario)


# --------------------------------------------------------------------------- "I cannot make it"


def shown_to(shop, *names):
    return {p["description"]: p["inventory"] for _, p in shop.active_offer_tokens() if p["shipping"].get("leadDays")}


def test_what_cannot_be_made_is_not_on_offer_under_another_number_either():
    """Three had asked for the same thing, and each had been made an offer of it. The maker said that it could not, and the other two could order it all the same."""
    async def scenario(w):
        shop, alice, bob = jackets(w, shows=0), buyer(w), buyer(w, "bob")
        await w.up()
        await shop.ingest([ask(stranger(f"s{i}"), text=f"a winter jacket: with a hood, in L, red, number {i}") for i in range(3)])
        assert await shop.make_to_order() == 3
        first, *others = [tok for tok, p in shop.active_offer_tokens()]
        out = await alice.buy(cand(first), reservation=60)
        assert out["status"] == "being_made" and await shop.cannot_make(out["escrowId"])
        assert not any(shown_to(shop).values())
        for tok in others:
            assert (await bob.buy(cand(tok), reservation=60))["status"] == "rejected"
        assert w.bank.balances[bob.principal_did] == 300.0 and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


@pytest.mark.parametrize("who", ["carrier", "escrow"])
def test_what_cannot_be_made_is_not_on_offer_while_somebody_is_away(who):
    """The article itself went on being offered until its order had been settled, which nobody could do."""
    async def scenario(w):
        shop, alice, bob = jackets(w, shows=1), buyer(w), buyer(w, "bob")
        await w.up()
        await shop.dress_the_window()
        ((tok, offer),) = shop.active_offer_tokens()
        out = await alice.buy(cand(tok), reservation=60)
        assert out["status"] == "being_made"
        away(w, getattr(w, who))
        assert await shop.cannot_make(out["escrowId"])
        assert not shown_to(shop).get(offer["description"])
        assert (await bob.buy(cand(tok), reservation=60))["status"] != "being_made" and shop._orders.keys() <= {out["escrowId"]}
        await shop.dress_the_window()
        assert not shown_to(shop).get(offer["description"])                        # (nor put on show again)
    run(scenario)


# --------------------------------------------------------------------------- the trial


def test_a_text_for_a_cent_does_not_make_a_seller_known():
    """It had sold her a text for 0.01 before. The coat was paid out the moment it arrived."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        alice.memory.producers[shop.did]["bought_ok"] = 3                          # (texts: she has kept no goods of theirs)
        await alice.ingest([await shop.produce("coffee")])
        asks(alice)
        (first,) = (await alice.step())["purchases"]
        assert first["status"] == "delivered" and w.escrow.contracts[first["escrowId"]]["status"] == "funded"
        clock.get_clock().advance(61 * HOUR)
        await alice.step()
        assert w.escrow.contracts[first["escrowId"]]["status"] == "released"
        kept = alice.memory.producers[shop.did]["goods_kept"]
        assert kept == first["amount"]
        # known for so much, and up to twice of it
        o, order = {"kind": PHYSICAL}, {"producer": shop.did, "ctx": {}}
        assert not alice._on_trial({**order, "amount": 2 * kept}, o) and alice._on_trial({**order, "amount": 2 * kept + 0.01}, o)
        assert not alice._on_trial({**order, "amount": 500.0}, {"kind": INFORMATION})
        # and that is on the disk
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG")), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, on_disk(st.snapshot_buyer(alice)))
        assert again.memory.producers[shop.did]["goods_kept"] == kept
    run(scenario)


# --------------------------------------------------------------------------- dying while something goes back


@pytest.mark.parametrize("dies_after", [1, 2, 3])
def test_after_a_crash_in_the_middle_of_sending_it_back_the_request_is_open_and_the_seller_is_not(dies_after):
    """It stayed "satisfied" with a thing that was on its way back, for good, and its seller could sell her the next one."""
    class Dead(BaseException):
        pass

    async def scenario(w):
        shop, other, alice = shop_of(w), shop_of(w, "other"), person(w)
        await w.up()
        need = asks(alice, ttl_s=4 * DAY)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        clock.get_clock().advance(20 * HOUR)
        await alice.step()
        assert need.status == "satisfied"
        state, log = on_disk(st.snapshot_buyer(alice)), []

        def note(op, data):
            log.append(on_disk({"op": op, "t": clock.now(), **data}))
            if len(log) == dies_after:
                raise Dead
        alice.note = note
        with contextlib.suppress(Dead):
            await alice.judge(first["escrowId"], False, 1, NOT_AS_DESCRIBED)
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG", likes={"coffee": 0.8}, price_max={"coffee": 40.0})), **{**w._base(), "port": alice.port})
        again.trial_s = alice.trial_s
        st.restore_buyer(again, state)
        st.catch_up(again, log)
        w.net.register(again.base_url, again.app)
        assert shop.did in again.blocked
        await other.produce("coffee")
        for _ in range(30):
            await again.ingest([tok for tok, _ in other.active_offer_tokens()])
            await again.step()
            clock.get_clock().advance(3 * HOUR)
        (n,) = again.profile.needs
        assert n.status == "satisfied" and n.satisfied_by in {p["offerId"] for _, p in other.active_offer_tokens()} | set(other.sku_of_offer)
        assert w.escrow.contracts[first["escrowId"]]["status"] == "refunded"
    run(scenario)


@pytest.mark.parametrize("away_until", [70, 75, 90])
def test_the_escrow_hears_that_it_goes_back_though_the_carrier_is_away(away_until):
    """She said at hour 58 that it was not what it seemed. Her agent asked the carrier first, which was away, and told the escrow nothing; at hour 75 the seller had its money."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        asks(alice)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        for hour in range(100):
            w.net.away = {f"127.0.0.1:{w.carrier.port}"} if 57 <= hour < away_until else set()
            if hour == 58:
                await alice.judge(first["escrowId"], False, 1, NOT_AS_DESCRIBED)
            for a in (shop, alice):                       # (the seller comes first, and claims what it can)
                await a.step()
            clock.get_clock().advance(HOUR)
        assert w.escrow.contracts[first["escrowId"]]["status"] == "refunded" and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


# --------------------------------------------------------------------------- an escrow that is there and says no


@pytest.mark.parametrize("why", ["its disk is full", "it has other carriers now"])
def test_an_escrow_that_does_not_take_the_order_is_passed_over(why):
    """Three requests in three days, forty-five orders turned down, and the second escrow was never asked."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        await alice.learn_terms()
        if why == "its disk is full":
            def full(op, data):
                raise OSError(28, "No space left on device")
            w.escrow.note = full
        else:
            w.escrow.carriers = {"did:key:somebody-new"}
        for best in (False, True):
            tok = await shop.produce("coffee")
            it = cand(tok)
            out = (await alice.buy_best([(it, 1.0)], 40.0))[1] if best else await alice.buy(it, reservation=40)
            assert out["status"] == "completed", out
        assert len(escrow2.contracts) == 2 and not w.escrow.contracts and w.bank.balances[alice.principal_did] == 300.0
        # it is asked again after an hour, and what it says about itself then is what counts
        assert w.escrow.did not in alice.goes_by and w.escrow.did not in alice.silent
        if why != "its disk is full":
            clock.get_clock().advance(3700.0)
            await alice.learn_terms()
            assert alice.goes_by[w.escrow.did] == {"did:key:somebody-new"}
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed" and len(escrow2.contracts) == 3
    run(scenario)


# --------------------------------------------------------------------------- small things


def test_what_was_shown_once_at_a_higher_price_is_not_shown_again_after_a_restart():
    async def scenario(w):
        alice = buyer(w)
        alice._shown_dear["need-1", "article"] = 47.5
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG")), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, on_disk(st.snapshot_buyer(alice)))
        assert again._shown_dear == {("need-1", "article"): 47.5}
    run(scenario)


def test_what_had_to_be_there_yesterday_is_not_looked_for_any_more():
    """It was broadcast on day 3.9 that something was needed by day 3.2."""
    async def scenario(w):
        alice = buyer(w)
        await w.up()
        need = alice.profile.add_need(text="a jacket", kind=PHYSICAL, category="apparel", max_price=60.0, ttl_s=9 * DAY, by=clock.now() + 2 * DAY)
        clock.get_clock().advance(2 * DAY)
        assert need.is_open()
        clock.get_clock().advance(120.0)
        await alice.step()
        assert need.status == "expired" and need.intent_token is None
    run(scenario)


# --------------------------------------------------------------------------- how loud an agent is


async def in_ten_minutes(*agents):
    """Messages an hour from each of them, at the pace of a node: a round every two seconds."""
    before = [a.metrics.counters["a2a_sent"] for a in agents]
    for _ in range(300):
        for a in agents:
            await a.step()
        clock.get_clock().advance(2.0)
    return [6 * (a.metrics.counters["a2a_sent"] - n) for a, n in zip(agents, before)]


def test_what_nobody_has_is_not_asked_for_every_other_second_and_everybody_is_asked():
    """Seven thousand messages an hour, to the same four sellers; the fifth and the sixth were never asked."""
    async def scenario(w):
        shops = [shop_of(w, f"s{i}") for i in range(6)]
        alice = buyer(w)
        alice.profile.browse = False
        await w.up()
        for s in shops:
            await alice.ingest([await s.publish_capabilities()])
        alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=5.0, ttl_s=9 * DAY)          # (nobody sells it for that)
        for _ in range(2):
            await alice.step()
            clock.get_clock().advance(2.0)
        assert all(alice.times_asked("seller", alice.profile.needs[0].need_id, s.did) for s in shops)
        first, later = (await in_ten_minutes(alice))[0], (await in_ten_minutes(alice))[0]
        assert first <= 600 and later <= 60, (first, later)
    run(scenario)


def test_what_cannot_be_made_is_settled_in_peace_while_the_carrier_is_away():
    async def scenario(w):
        shop, alice = jackets(w, shows=1), buyer(w)
        alice.profile.browse = False
        await w.up()
        await shop.dress_the_window()
        ((tok, _),) = shop.active_offer_tokens()
        eid = (await alice.buy(cand(tok), reservation=60))["escrowId"]
        away(w, w.carrier)
        await shop.cannot_make(eid)
        hers, theirs = await in_ten_minutes(alice, shop)
        assert hers <= 60 and theirs <= 400, (hers, theirs)
        hers, theirs = await in_ten_minutes(alice, shop)
        assert hers <= 60 and theirs <= 60, (hers, theirs)
        w.net.away = set()
        clock.get_clock().advance(700.0)
        await shop.step()
        assert w.bank.balances[alice.principal_did] == 300.0 and w.escrow.contracts[eid]["status"] == "cancelled"
    run(scenario)
