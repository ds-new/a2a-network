"""What the seventeenth independent verification found in v0.8 while it was being built (docs/reports/v0.8-verification-17a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import contextlib

import pytest
from test_hardening import cand, shop_of
from test_made_to_order import Reads, thing, to_order
from test_made_when_it_is_paid import ask, stranger
from test_prosumer import RAW, goods
from test_tried_out_first import HOUR, asks, person
from test_verified_v08a import jackets, on_disk
from test_what_can_be_paid import DAY, away, buyer, everybody, run, two_of_each
from test_workshop import another, on_the_shelf

from agora import clock
from agora.agents.base import reply
from agora.agents.consumer import ConsumerAgent
from agora.agents.merchant import Listing, NotWritten
from agora.mind.profile import UserProfile
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED
from agora.protocol.schema import INFORMATION, PHYSICAL, make_offer, verify_offer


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
        shop.shelf_least, shop.in_demand[thing(shop, 2, 0, 1)] = 5, [(clock.now(), 30)]
        await shop.produce("apparel", at_once=True)
        assert shop.unsold_units("apparel") == 5 and all(n == 1 for n in on_the_shelf(shop).values()) and "size L with a hood red" in on_the_shelf(shop)
    run(scenario)


def test_what_many_have_ordered_there_is_more_of():
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=200)
        await w.up()
        shop.in_demand[thing(shop, 2, 0, 1)] = [(clock.now(), 1)] * 3
        shop.in_demand[thing(shop, 0, 1, 2)] = [(clock.now(), 1), (clock.now(), 0)]
        await shop.produce("apparel", at_once=True)
        there = on_the_shelf(shop)
        assert sorted(there.values()) == [1, 1, 3] and there["size L with a hood red"] == 3 and there["size S no hood grey"] == 1
    run(scenario)


def test_what_was_put_on_offer_by_hand_and_sold_is_no_reason_to_make_something_else():
    async def scenario(w):
        shop, alice = jackets(w, shelf=True, wool=200), buyer(w, budget=300.0)
        await w.up()
        shop.selling_since["apparel"] = clock.now()
        assert shop.wanted_units("apparel") == 3
        lst = Listing(sku="old", kind=PHYSICAL, title="an old coat", description="worn once", category="apparel", tags=["apparel"], list_price=20.0, cost=0.0, inventory=9,
                      ship_regions=["SG"], least=15.0)
        await shop.put_on_offer(lst)
        for _ in range(3):
            tok = shop.offer_of_sku["old"][0]
            out = await alice.buy(cand(tok), quantity=2, reservation=40)
            assert out["status"] == "completed", out
        assert shop._per_week("apparel") == 0 and shop.sales_per_day("apparel") == 0 and shop.wanted_units("apparel") == 3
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


# --------------------------------------------------------------------------- what a question may set in motion


def test_a_question_is_free_and_makes_nothing_for_a_shelf_that_is_full():
    """A question an hour, under a new name each time, for ten pieces: forty-eight things were made for the shelf in ten days, and nobody bought one."""
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=500)
        await w.up()
        await shop.produce("apparel", at_once=True)
        for h in range(48):
            who = stranger(f"nobody{h}")
            need = {"text": "apparel", "kind": PHYSICAL, "category": "apparel", "maxPrice": 100.0, "quantity": 10}
            await shop.answer_query({"by": who.did, "target": shop.did, "need": need, "region": "SG"})
            await shop.step()
            clock.get_clock().advance(HOUR)
        assert shop.metrics.counters["units_made"] == 5 and not shop.workshop and shop.unsold_units("apparel") == 5
        # its principal can have one more batch made, whatever is there, and also if nothing is kept there as a rule
        assert await shop.produce("apparel", at_once=True, anyway=True) is not None and shop.unsold_units("apparel") == 10
        shop.keeps_a_shelf = False
        assert await shop.produce("apparel", at_once=True) is None and await shop.produce("apparel", anyway=True) == "" and shop.coming_units("apparel") == 5
    run(scenario)


# --------------------------------------------------------------------------- who does not mean what they offer


def goes_back_on_its_word(w, how):
    """The cheapest of all, with a new offer of the same thing in every round."""
    n = iter(range(10_000))

    def make(cat, paid, price):
        return Listing(sku=f"c-{next(n)}", kind=PHYSICAL, title="coffee item", description="good coffee", category=cat, tags=[cat], list_price=price, cost=1.0, inventory=5, ship_regions=["SG"])
    bad = w.seller("cheat", {"coffee": {"kind": PHYSICAL, "unit_cost": 1.0, "base_price": 20.0}}, make)
    if how == "says no":
        async def on_accept(ctx, data, handle):
            bad.signed_step(data, "agora.accept")
            bad.negotiations.pop(ctx.task["id"], None)
            await handle.reject(reply({"type": "agora.error", "error": "sold out"}))
        bad.handlers["agora.accept"] = on_accept
    else:
        bad._why_not = lambda *a: "changed my mind"
    return bad


@pytest.mark.parametrize("how", ["says no", "takes the money and gives it back"])
def test_whoever_wins_the_comparison_and_goes_back_on_its_word_keeps_nobody_from_selling(how):
    """Two honest sellers next door had been asked for a price at the same time, and were sent away in every one of forty-nine rounds."""
    async def scenario(w):
        honest = [w.seller(f"honest{i}", {"coffee": {"kind": PHYSICAL, "unit_cost": 15.0, "base_price": 30.0 + i}}, goods("coffee")) for i in range(2)]
        alice, bad = buyer(w, budget=2000.0, funds=2000.0), goes_back_on_its_word(w, how)
        alice.profile.browse = False
        await w.up()
        for h in honest:
            await h.produce("coffee")
        came = []
        for _ in range(4):
            need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
            await bad.produce("coffee")
            await alice.ingest([t for s in (*honest, bad) for t, _ in s.active_offer_tokens()])
            await alice.step()
            came.append(need.status)
            clock.get_clock().advance(HOUR)
        assert came == ["satisfied"] * 4 and 1 <= len(alice.memory.no_at_once[bad.did]) <= 4
    run(scenario)


def test_a_seller_that_delivers_is_forgiven_what_it_called_off_before():
    """After three good deliveries two orders called off counted as the third and the fourth: twelve days instead of three."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        offer = verify_offer(await shop.produce("coffee"))

        def barred():
            for d in range(200):
                if not alice.memory.done_with(offer):
                    return d
                clock.get_clock().advance(DAY / 2)
        mem = alice.memory
        mem.called_off(shop.did), mem.called_off(shop.did)
        assert barred() == 6                              # three days
        mem.called_off(shop.did)
        assert barred() == 24                             # twelve
        mem.delivered(shop.did)
        assert barred() == 0
        mem.called_off(shop.did), mem.called_off(shop.did)
        assert barred() == 6
    run(scenario)


def test_strangers_cannot_hold_a_request_for_months():
    """Under a new name each time: they took the order, let the money wait for three days, and called it off in the last hour. After sixty-two days the request was still open."""
    async def scenario(w):
        honest = w.seller("honest", {"apparel": {"kind": PHYSICAL, "unit_cost": 15.0, "base_price": 34.0}}, goods("apparel"))
        alice, cheats = buyer(w), []
        alice.profile.browse = False
        for i in range(8):
            s = w.seller(f"stranger{i}", {"apparel": {"kind": PHYSICAL, "unit_cost": 1.0, "base_price": 20.0, "lead_days": 3}}, goods("apparel"))
            to_order(s)
            s.capabilities.pop("coffee", None)
            s.capabilities["apparel"].update(unit_cost=1.0, base_price=20.0, lead_days=3)
            s.text_reader, s.stock[RAW] = Reads(how=(0, [1, 0])), 40
            cheats.append(s)
        await w.up()
        await honest.produce("apparel")
        need = alice.profile.add_need(text="a winter jacket", kind=PHYSICAL, category="apparel", max_price=40.0, ttl_s=2 * DAY)
        began, i = clock.now(), 0
        while need.is_open() or need.status == "pending":
            assert clock.now() < began + 20 * DAY
            offers = [t for t, _ in honest.active_offer_tokens()]
            if not alice.open_orders:
                await cheats[i].dress_the_window()
                offers += [t for t, _ in cheats[i].active_offer_tokens()]
                i += 1
            await alice.ingest(offers)
            await alice.step()
            for eid, o in list(alice.open_orders.items()):
                clock.get_clock().advance(max(HOUR, o["dueAt"] - HOUR - clock.now()))
                for s in cheats:
                    if eid in s._orders:
                        await s.cannot_make(eid)
            await alice.follow_up_orders()
            clock.get_clock().advance(HOUR)
        assert need.status == "satisfied" and i <= 2 and clock.now() < began + 4 * DAY and alice.memory.times_let_down(need.need_id) == 1
        # then somebody whom others have paid as much as this may cost, or who was there already, the next time three times as much, then nine times, or who has delivered something
        # to this principal (friends who buy something for a cent do not count: the nineteenth verification)
        offer = {"kind": PHYSICAL, "offerId": "x", "producer": "did:key:zSomebody", "shipping": {"days": 0, "leadDays": 3}}
        other = alice.profile.add_need(text="another", kind=PHYSICAL, category="apparel", max_price=40.0)
        assert not alice.no_use(other, offer)
        alice.memory.was_let_down(other.need_id, "x", 2 * DAY, there=lambda: {"did:key:zThere"})
        assert alice.no_use(other, offer) and not alice.no_use(other, {**offer, "producer": "did:key:zThere"})
        alice.store.merchant_stats = lambda did: {"buyers": 81, "gmv": 0.81}
        assert alice.no_use(other, offer)
        alice.store.merchant_stats = lambda did: {"buyers": 4, "gmv": 120.0}
        assert not alice.no_use(other, offer)
        alice.memory.was_let_down(other.need_id, "x", 2 * DAY)
        assert not alice.no_use(other, offer)
        alice.memory.was_let_down(other.need_id, "x", 2 * DAY)
        assert alice.no_use(other, offer)
        alice.memory.producers["did:key:zSomebody"]["goods_kept"] = 20.0
        assert not alice.no_use(other, offer)
    run(scenario)


# --------------------------------------------------------------------------- what others can work out


def test_the_bids_do_not_say_what_is_left():
    """The first bid was three quarters of what she had left, to the cent."""
    async def scenario(w):
        shop, alice = w.seller("dear", {"coffee": {"kind": PHYSICAL, "unit_cost": 150.0, "base_price": 260.0}}, goods("coffee", cost=150.0)), \
            buyer(w, budget=400.0, funds=900.0, max_item_price=1000.0, max_order_amount=1000.0)
        await w.up()
        heard = []
        on = shop.handlers["agora.counter"]

        async def listens(ctx, data, handle):
            heard.append(data["price"])
            return await on(ctx, data, handle)
        shop.handlers["agora.counter"] = listens
        for spent in (150.57, 191.41):
            alice.paid.clear()
            alice.paid.append((clock.now(), spent, w.bank.did))
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=300.0))["status"] == "completed"
        assert heard[0] == 0.75 * 200.0 and heard.count(heard[0]) == 2 and len(set(heard)) == len(heard) / 2          # (249.43 and 208.59 were left: both are "200")
    run(scenario)


def test_what_costs_a_little_more_than_the_round_number_is_bought_all_the_same():
    async def scenario(w):
        shop, alice = w.seller("firm", {"coffee": {"kind": PHYSICAL, "unit_cost": 205.0, "base_price": 240.0}}, goods("coffee", cost=205.0)), \
            buyer(w, budget=400.0, funds=900.0, max_item_price=1000.0, max_order_amount=1000.0)
        await w.up()
        for spent, status in ((150.57, "completed"), (191.41, "walked")):                    # (249.43 are left, and then 208.59; it does not go below 225)
            alice.paid.clear()
            alice.paid.append((clock.now(), spent, w.bank.did))
            out = await alice.buy(cand(await shop.produce("coffee")), reservation=300.0)
            assert out["status"] == status and 208.6 < (out.get("amount") or out["lastQuote"]) < 249.43, out
    run(scenario)


# --------------------------------------------------------------------------- small things, continued


def test_nothing_is_ordered_through_an_escrow_before_the_principal_has_signed_that_it_may_be_paid():
    """It had just said where its account is. The order was made in the same round, the bank refused it, and for twelve hours half as much was thought to be there."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two = two_of_each(w)
        shop, alice = everybody(w, *two)
        await w.up()
        alice.bank_of.pop(w.escrow.did)
        alice.open_payments = alice._payments_from(alice.principal.key)
        assert await alice.learn_terms()                      # (there is something to be signed)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "completed" and len(escrow2.contracts) == 1 and not w.escrow.contracts and not alice.short
        alice.renew_mandates(alice.principal.key)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "completed" and len(w.escrow.contracts) == 1
    run(scenario)


def test_the_clock_of_a_request_is_the_same_after_a_crash():
    """The parcel was on its way back, which takes days: the request had run out after a restart, and was open for four days more without one."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        need = asks(alice, ttl_s=2 * DAY)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        state, log = on_disk(st.snapshot_buyer(alice)), []
        alice.note = lambda op, data: log.append(on_disk({"op": op, "t": clock.now(), **data}))
        clock.get_clock().advance(50 * HOUR)
        w.carrier.confirm_return = lambda co: False
        await alice.judge(first["escrowId"], False, 1, NOT_AS_DESCRIBED)
        assert need.status == "open" and need.deadline == pytest.approx(need.created_at + 98 * HOUR, abs=5)
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG")), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, state)
        st.catch_up(again, log)
        (n,) = again.profile.needs
        assert n.status == "open" and n.deadline == pytest.approx(need.deadline, abs=5)
    run(scenario)


def test_a_line_added_on_top_changes_nothing_of_what_is_known(tmp_path):
    """The articles were known by the number of their line. With raincoats on top of the list the jacket that could not be made was a raincoat, and the jacket was on offer again."""
    async def scenario(w):
        shop, alice = jackets(w, shows=2, shelf=True), buyer(w)
        await w.up()
        await shop.dress_the_window()
        await shop.produce("apparel")
        ((tok, p), *_) = shop.active_offer_tokens()
        words = shop.recipes[p["sku"]]
        out = await alice.buy(cand(tok), reservation=60)
        again = another(w, shop, on_disk(st.snapshot_seller(shop)))
        again.lines = {"apparel": [{"makes": "a raincoat", "choices": [["long", "short"], ["green", "yellow"]]}, *shop.lines["apparel"]]}
        assert again.recipes == {s: r for s, r in shop.recipes.items() if s in shop.listings} and {b["recipe"] for b in again.workshop.values()} == {b["recipe"] for b in shop.workshop.values()}
        w.net.register(again.base_url, again.app)
        assert await again.cannot_make(out["escrowId"])
        assert set(again.not_made) == {words} and words[1] == "a winter jacket" and not again.still_makes(words)
        for _ in range(12):
            await again.step()
            clock.get_clock().advance(HOUR)
        assert not any(q["inventory"] and again.recipes.get(q["sku"]) == words for _, q in again.active_offer_tokens())
        # and what was taken off the list is not made any more, whoever has asked for it
        again.lines = {"apparel": again.lines["apparel"][:1]}
        assert not any(again.still_makes(r) for r in again.in_demand) and again._something_to_make("apparel", set())[1] == "a raincoat"
    run(scenario)


def test_what_v07_calls_undelivered_and_is_not_open_any_more_has_come_back():
    """v0.7 never told its own list of an order that was called off. After the update the agent thought that it had spent the money."""
    async def scenario(w):
        alice = buyer(w)
        rows = [{"t": clock.now() - DAY, "amount": 24.0, "escrowId": f"e{i}", "status": s} for i, s in enumerate(("completed", "undelivered", "unsettled", "refunded", "undelivered"))]
        alice.open_orders["e4"] = {"at": clock.now(), "amount": 24.0, "offer": "", "checkout": ""}
        st.paid_by_the_list(alice, rows)
        assert [x for _, x, _ in alice.paid] == [24.0]
    run(scenario)


def test_who_has_said_no_has_not_got_what_they_asked_for_whatever_becomes_of_the_money():
    """The escrow was away when she said so, and the seller was first to ask it when it was back. The money was gone, and the request counted as met: nobody looked any more."""
    async def scenario(w):
        shop, other, alice = shop_of(w), shop_of(w, "other"), person(w)
        await w.up()
        need = asks(alice, ttl_s=2 * DAY)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        assert need.status == "satisfied" and alice.principal.had
        clock.get_clock().advance(58 * HOUR)
        away(w, w.escrow, w.carrier)                         # (else the carrier would tell the escrow)
        await alice.judge(first["escrowId"], False, 1, NOT_AS_DESCRIBED)
        assert need.status == "pending" and not alice.principal.had
        clock.get_clock().advance(17 * HOUR)
        w.net.away = set()
        await shop.step()                                    # (it claims what it can)
        assert w.escrow.contracts[first["escrowId"]]["status"] == "released"
        await other.produce("coffee")
        for _ in range(4):
            await alice.ingest([tok for tok, _ in other.active_offer_tokens()])
            await alice.step()
            clock.get_clock().advance(HOUR)
        assert need.status == "satisfied" and need.satisfied_by in other.sku_of_offer and not alice.open_orders.get(first["escrowId"])
    run(scenario)


def test_a_text_for_a_cent_does_not_make_good_that_a_coat_never_came():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        mem, tok = alice.memory, await shop.produce("coffee")
        mem.called_off(shop.did)
        order = {"producer": shop.did, "amount": 0.01, "at": clock.now(), "bank": w.bank.did, "ctx": {}}
        text = make_offer(shop.key, producer_url=shop.rpc_url, kind=INFORMATION, title="a text", description="short", category="coffee", tags=["coffee"], price=0.01, paid_content="x", teaser="x")[0]
        alice.order_ended({**order, "offer": text}, "completed")
        assert mem.producers[shop.did]["called_off"] == 1
        alice.order_ended({**order, "offer": tok, "amount": 20.0}, "completed")
        assert mem.producers[shop.did]["called_off"] == 0
        mem.called_off(shop.did, goods=False)                # (whoever only sells texts makes it good with a text)
        alice.order_ended({**order, "offer": text}, "completed")
        assert mem.producers[shop.did]["called_off"] == 0
    run(scenario)


def test_what_was_begun_counts_as_begun_after_a_crash_as_well():
    """The opening was forgotten: a maker that had just begun its first five things wanted another five."""
    async def scenario(w):
        shop = jackets(w, shelf=True)
        await w.up()
        before, log = on_disk(st.snapshot_seller(shop)), []
        shop.note = lambda op, data: log.append(on_disk({"op": op, "t": clock.now(), **data}))
        await shop.produce("apparel")
        clock.get_clock().advance(HOUR)
        again = another(w, shop, before, *log)
        assert again.selling_since == shop.selling_since and dict(again.batches) == dict(shop.batches) and again.wanted_units("apparel") == shop.wanted_units("apparel") == 3
        assert await again.produce("apparel") is None and again.coming_units("apparel") == 5
    run(scenario)
