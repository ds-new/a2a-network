"""What the eighteenth independent verification found in the repairs of the seventeenth (docs/reports/v0.8-verification-18a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

from pathlib import Path

import pytest
from test_hardening import cand, shop_of
from test_made_to_order import Reads, to_order
from test_made_when_it_is_paid import ask, stranger
from test_prosumer import RAW, goods, peer
from test_tried_out_first import HOUR, asks, person
from test_verified_v08a import jackets, on_disk
from test_verified_v08b import no_room_on_the_disk
from test_what_can_be_paid import DAY, buyer, everybody, run, two_of_each

from agora import clock
from agora.agents.infra import EscrowAgent, LogisticsAgent
from agora.agents.merchant import Listing, NotWritten
from agora.node import store as st
from agora.protocol.records import NOT_AS_DESCRIBED, NOT_WANTED, sign_instruction
from agora.protocol.schema import PHYSICAL


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def away(w, *agents):
    w.net.away = {f"127.0.0.1:{a.port}" for a in agents}


# --------------------------------------------------------------------------- an escrow that could not be reached


@pytest.mark.parametrize("carrier", ["there", "away as well"])
@pytest.mark.parametrize("gone, says, back", [(57.0, 58.0, 75.07), (70.0, 70.5, 71.95), (70.0, 70.5, 72.4)])
def test_who_says_no_while_the_escrow_is_away_is_heard_when_it_is_back(gone, says, back, carrier):
    """Her agent asked it every ten minutes by then, and the seller's every two seconds: the seller had the money before she was heard, in every case. Now the carrier is told,
    who tells the escrow when it is asked for the money; and if the carrier is away as well, there is another hour."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        alice.principal.inspect, alice.confirm_within_s = (lambda offer: None), 100 * HOUR
        w.carrier.confirm_return = lambda co: True
        if carrier != "there":
            w.escrow.quiet_s = 60.0                           # (as in a node)
        await w.up()
        asks(alice)
        t0 = clock.now()
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        eid, said = first["escrowId"], False
        while w.escrow.contracts[eid]["status"] == "funded":
            hour = (clock.now() - t0) / HOUR
            assert hour < back + 0.5
            away(w, *([w.escrow] if carrier == "there" else [w.escrow, w.carrier]) * (gone <= hour < back))
            if hour >= says and not said:
                said = True
                await alice.judge(eid, False, 1, NOT_AS_DESCRIBED)
            for a in (shop, alice):                           # (the seller comes first, and claims what it can)
                await a.step()
            # every two seconds, as in a node, from ten minutes before the escrow is back
            clock.get_clock().advance(2.0 if hour > back - 0.17 else 600.0)
        assert w.escrow.contracts[eid]["status"] == "refunded" and w.bank.balances[alice.principal_did] == 300.0
        assert (clock.now() - t0) / HOUR < back + 0.03        # (a minute or two after it is back)
    run(scenario)


def test_what_runs_out_while_nobody_could_reach_the_escrow_runs_out_an_hour_later():
    """Also after a restart: it goes by when somebody has last said something to it."""
    async def scenario(w):
        esc, now, shop = w.escrow, clock.now, shop_of(w)
        esc.quiet_s = 60.0
        await w.up()
        t0 = now()
        clock.get_clock().advance(30.0)
        await shop.is_there(shop.escrows[esc.did])
        clock.get_clock().advance(40 * 60.0)
        state = on_disk(st.snapshot_escrow(esc))
        again = EscrowAgent("escrow", port=esc.port, bank=esc.bank, carriers=esc.carriers, **w.kw)
        again.quiet_s = 60.0
        st.restore_escrow(again, state)
        assert again._silent_until(t0, 35 * 60.0) == t0 + 35 * 60.0           # (nobody has said anything yet)
        w.net.register(again.base_url, again.app)
        await shop.is_there(shop.escrows[esc.did])
        assert again._silent_until(t0, 35 * 60.0) == now() + HOUR              # it was over while nobody could reach it
        assert again._silent_until(t0, 20.0) == t0 + 20.0                      # that was over before
        assert again._silent_until(t0, 3 * HOUR) == t0 + 3 * HOUR              # and there is time enough left for that
        assert st.snapshot_escrow(again)["quiet"] == [[t0 + 30.0, now()]]
        # one that is away again and again does not hold anybody's money for ever
        for _ in range(3000):
            clock.get_clock().advance(50 * 60.0)
            await shop.is_there(shop.escrows[esc.did])
            clock.get_clock().advance(60.0)
        assert again._silent_until(t0, 35 * 60.0) <= t0 + 35 * 60.0 + 14 * DAY < now()
    run(scenario)


# --------------------------------------------------------------------------- the shelf


def test_who_takes_the_shelf_home_and_sends_it_back_has_nothing_made():
    """Seventy-five jackets in a fortnight, where three are wanted; and all of the money back."""
    async def scenario(w):
        shop = jackets(w, shelf=True, wool=3000)
        firm = buyer(w, "firm", budget=1e6, funds=20_000.0, max_order_amount=10_000.0, checkout_items=[{"kind": PHYSICAL, "maxQuantity": 40}])
        firm.principal.inspect, firm.confirm_within_s, firm.trial_s, firm.profile.browse = (lambda o: None), 1000 * HOUR, 60 * HOUR, False
        likes = buyer(w)
        likes.profile.likes["apparel"], likes.profile.price_max["apparel"], likes.profile.browse = 0.8, 60.0, False      # (somebody who likes such things, and buys nothing)
        w.carrier.confirm_return = lambda co: True
        await w.up()
        await shop.produce("apparel", at_once=True)
        out = {}
        for h in range(24 * 12):
            if h % 24 == 0:
                await shop.ingest([await likes.share_card()])
            await shop.step()
            for tok, p in shop.active_offer_tokens():
                if not p["shipping"].get("leadDays") and h < 24 * 8:
                    got = await firm.buy(cand(tok), reservation=60.0, quantity=min(40, p["inventory"]))
                    if got["status"] == "delivered":
                        out[got["escrowId"]] = h
            for eid in [e for e, at in out.items() if h - at >= 70]:
                await firm.judge(eid, False, 1, NOT_WANTED)
                del out[eid]
            clock.get_clock().advance(HOUR)
        assert w.bank.balances[firm.principal_did] == 20_000.0
        assert shop.metrics.counters["units_made"] == 10 and shop.unsold_units("apparel") == 10      # two batches, and no more
        assert shop.wanted_units("apparel") == shop.shelf_least                                      # (all of it is back)
    run(scenario)


@pytest.mark.parametrize("choices", [[["natural"]], [["natural", "dyed"]]])
def test_of_what_sells_there_is_more_before_the_last_one_is_gone(choices):
    """There was a new batch of a thing only when none of it was left, and it took three days: a shelf with nothing on it half of the time."""
    async def scenario(w):
        shop, alice = jackets(w, shelf=True, wool=3000, choices=choices), buyer(w, budget=1e6, funds=1e6)
        await w.up()
        await shop.produce("apparel", at_once=True)
        for _ in range(3):
            tok = max(shop.active_offer_tokens(), key=lambda t: shop.listings[shop.sku_of_offer[t[1]["offerId"]]].inventory)[0]
            assert (await alice.buy(cand(tok), reservation=60.0))["status"] == "completed"
        assert shop.unsold_units("apparel") == 2 and shop.wanted_units("apparel") == 3
        await shop._make_for_the_shelf("apparel")
        assert shop.coming_units("apparel") == 5
        clock.get_clock().advance(3 * DAY)
        await shop.finish_batches()
        assert shop.unsold_units("apparel") == 7
    run(scenario)


# --------------------------------------------------------------------------- sellers that go back on their word


def test_who_gives_an_order_back_in_the_same_second_rules_nobody_else_out():
    """Three free names took the order and called it off, within seconds. After that nobody would do whom she had not bought from before: not a maker that had sold to twenty
    others and answered ten minutes later, for the six days that she had been looking."""
    async def scenario(w):
        makers = []
        for i, price in enumerate((38.0, 22.0, 23.0, 24.0)):
            s = w.seller(f"m{i}", {"apparel": {"kind": PHYSICAL, "unit_cost": 1.0, "base_price": price, "lead_days": 3}}, goods("apparel"))
            to_order(s)
            s.capabilities.pop("coffee", None)
            s.capabilities["apparel"].update(unit_cost=1.0, base_price=price, lead_days=3)
            s.text_reader, s.shows, s.stock[RAW] = Reads(how=(0, [1, 0])), 1, 40
            makers.append(s)
        honest, *cheats = makers
        for s in cheats:
            s._why_not = lambda *a: "changed my mind"
        alice = buyer(w)
        await w.up()
        w.escrow.books[honest.did] = {**w.escrow._blank_row(), "sales": 20, "gmv": 700.0, "buyers": {f"did:key:c{i}": None for i in range(20)}}
        need = alice.profile.add_need(text="a winter jacket", kind=PHYSICAL, category="apparel", max_price=60.0, ttl_s=6 * DAY)
        for s in cheats:                                   # one after the other: each is the only one there is
            await s.dress_the_window()
            await alice.ingest([t for t, _ in s.active_offer_tokens()])
            await alice.step()
            clock.get_clock().advance(2.0)
        assert all(len(alice.memory.no_at_once[s.did]) == 1 for s in cheats) and need.is_open()
        assert alice.memory.times_let_down(need.need_id) == 0
        clock.get_clock().advance(600.0)
        await honest.dress_the_window()
        await alice.ingest([t for t, _ in honest.active_offer_tokens()])
        await alice.step()
        (order,) = alice.open_orders.values()
        assert order["producer"] == honest.did
        # what counts is an hour that was lost, in however many pieces
        for lost, times in ((1800.0, 0), (1700.0, 0), (200.0, 1), (3 * DAY, 2)):
            alice.memory.was_let_down("n", "somebody", lost, there=lambda: {"somebody", "somebody else"})
            assert alice.memory.times_let_down("n") == times
        kept = on_disk(st.snapshot_buyer(alice))
        assert kept["let_down"]["n"] == [2, 0.0, clock.now(), ["somebody else"]]
    run(scenario)


@pytest.mark.parametrize("how", ["there", "refuses", "away"])
def test_sold_out_once_is_counted_once(how):
    """With an escrow that was in the way the first time it was counted twice: and who does it twice gets no order for three days."""
    async def scenario(w):
        two = two_of_each(w)
        shop, alice = everybody(w, *two)
        other = shop_of(w, "other")
        other.escrows, other.carriers = dict(shop.escrows), dict(shop.carriers)
        await w.up()
        await alice.learn_terms()
        first, second = await shop.produce("coffee"), await other.produce("coffee")
        accept, yes = shop.handlers["agora.accept"], []

        async def sold_out(ctx, data, handle):
            yes.append(1)
            if len(yes) == 1 + (how != "there"):
                for lst in shop.listings.values():
                    lst.inventory = 0
            return await accept(ctx, data, handle)
        shop.handlers["agora.accept"] = sold_out
        if how == "refuses":
            def full(op, data):
                raise OSError(28, "No space left on device")
            w.escrow.note = full
        elif how == "away":
            send = alice.client.send_message

            async def nobody_there(url, msg, *a, **k):
                if url == w.escrow.rpc_url and any((p.get("data") or {}).get("type") == "agora.escrow.open" for p in msg["parts"]):
                    raise ConnectionError("nobody there")
                return await send(url, msg, *a, **k)
            alice.client.send_message = nobody_there
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        it, out = await alice.buy_best([(cand(first), 1.0), (cand(second), 0.6)], 40.0, need=need)
        assert out["status"] == "completed" and it.producer == other.did
        assert len(alice.memory.no_at_once[shop.did]) == 1 and not alice.memory.done_with(cand(first).offer)
    run(scenario)


# --------------------------------------------------------------------------- the settings, and the clock


@pytest.mark.parametrize("shelf", [False, True])
def test_what_was_taken_out_of_the_settings_is_not_made_to_order_any_more(shelf):
    """It was on offer for another week, again when the last piece of it was sold, and in the place of what is in the settings now."""
    async def scenario(w):
        shop, alice = jackets(w, shelf=shelf, wool=300, choices=[["size M", "size L"], ["with a hood", "no hood"]]), buyer(w, budget=1e4, funds=1e4)
        await w.up()
        if shelf:
            await shop.produce("apparel", at_once=True)
        await shop.dress_the_window()
        await shop.keep_offers_true()
        there = {p["description"] for _, p in shop.active_offer_tokens()}
        assert len(there) >= 3 and all("hood" in what for what in there)
        shop.lines["apparel"] = [{"makes": "a raincoat", "choices": [["long", "short"], ["green", "yellow"]]}]
        await shop.keep_offers_true()
        left = shop.active_offer_tokens()
        assert not [p for _, p in left if p["shipping"].get("leadDays")] and bool(left) == shelf             # what lies there is still to be had
        await shop.dress_the_window()
        new = [p for _, p in shop.active_offer_tokens() if p["description"].startswith(("long", "short"))]
        assert len(new) == 3
        for tok, p in left:
            assert (await alice.buy(cand(tok), reservation=60.0, quantity=p["inventory"]))["status"] == "completed"
        await shop.keep_offers_true()
        assert len(shop.active_offer_tokens()) == 3 and not any("hood" in p["description"] for _, p in shop.active_offer_tokens())
    run(scenario)


def test_a_clock_that_was_set_back_puts_nothing_off():
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        for _ in range(20):
            alice.its_turn("x"), clock.get_clock().advance(10.0)
        away(w, w.carrier)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        for _ in range(20):
            await shop.follow_up_orders(), await alice.follow_up_orders()
            clock.get_clock().advance(10.0)
        away(w)
        clock.get_clock().advance(-DAY)
        assert alice.its_turn("x")
        for _ in range(3):
            await shop.follow_up_orders(), await alice.follow_up_orders()
            clock.get_clock().advance(2.0)
        assert w.escrow.contracts[out["escrowId"]]["delivered_at"] is not None and alice.open_orders[out["escrowId"]].get("looksGood")
    run(scenario)


# --------------------------------------------------------------------------- small things


def test_goods_that_never_come_do_not_hold_a_request_either():
    """The goods were said to be there. Just before the escrow's day was over it was told that they were about to be sent; and then the next stranger came. Sixty days, thirty-one names."""
    async def scenario(w):
        def seller(name, cost, price):
            return w.seller(name, {"coffee": {"kind": PHYSICAL, "unit_cost": cost, "base_price": price}}, goods("coffee", cost=cost, inventory=100))
        honest, alice = seller("honest", 15.0, 34.0), buyer(w)
        alice.profile.browse = False
        strangers = [seller(f"stranger{i}", 1.0, 20.0) for i in range(6)]

        async def nothing(ctx, data, handle):
            return None
        for s in strangers:
            s.handlers["agora.funded"] = nothing
        await w.up()
        await honest.produce("coffee")
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
        t0, i = clock.now(), 0
        while need.status != "satisfied":
            assert clock.now() < t0 + 7 * DAY
            offers = [t for t, _ in honest.active_offer_tokens()]
            if not alice.open_orders:
                await strangers[i].produce("coffee")
                offers += [t for t, _ in strangers[i].active_offer_tokens()]
                i += 1
            await alice.ingest(offers)
            await alice.step()
            for eid, o in list(alice.open_orders.items()):
                (s,) = [s for s in (honest, *strangers) if s.did == o["producer"]]
                if s is not honest:
                    clock.get_clock().advance(23.5 * HOUR)
                    await s.send(w.escrow.rpc_url, {"type": "agora.escrow.lock", "instruction": sign_instruction(s.key, {"type": "agora.lock", "escrowId": eid})})
                    clock.get_clock().advance(25 * HOUR)
            await alice.settle_waiting()
            clock.get_clock().advance(HOUR)
        assert i <= 2 and w.escrow.books[honest.did]["sales"] >= 1
    run(scenario)


def test_what_cannot_be_written_down_changes_no_price_and_uses_up_no_allowance():
    async def scenario(w):
        shop = shop_of(w, inventory=5)
        await w.up()
        await shop.produce("coffee")
        (lst,), was = shop.listings.values(), [x.list_price for x in shop.listings.values()]
        with no_room_on_the_disk(shop):
            with pytest.raises(NotWritten):
                await shop.markdown("coffee")
        assert [x.list_price for x in shop.listings.values()] == was
        lst.inventory = 0
        await shop.keep_offers_true()

        def q(k):
            return {"by": stranger(f"s{k}").did, "target": shop.did, "need": {"text": "coffee", "kind": PHYSICAL, "category": "coffee", "maxPrice": 100.0, "quantity": 1}, "region": "SG"}
        with no_room_on_the_disk(shop):
            for k in range(8):
                with pytest.raises(NotWritten):
                    await shop.answer_query(q(k))
        assert len(await shop.answer_query(q(0))) == 1           # (the same one may ask again as well)
    run(scenario)


def test_what_was_put_on_offer_by_hand_takes_no_place_in_the_window():
    async def scenario(w):
        shop = jackets(w)
        await w.up()
        for i in range(3):
            await shop.publish(Listing(sku=f"hat{i}", kind=PHYSICAL, title=f"an old hat {i}", description="", category="apparel", tags=["apparel"], list_price=9.0, cost=1.0,
                                       inventory=1, ship_regions=["SG"], least=5.0))
        assert await shop.dress_the_window() == 3
    run(scenario)


def test_who_has_been_bought_from_for_years_is_no_stranger_after_the_update():
    async def scenario(w):
        shop, alice = shop_of(w, inventory=100), person(w)
        await w.up()
        alice.memory.producers[shop.did]["goods_kept"] = 100.0
        for _ in range(2):
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        kept = sum(d["amount"] for _, d in alice.store.settlements.values())
        old = on_disk(st.snapshot_buyer(alice))
        del old["let_down"], old["producers"][shop.did]["goods_kept"]                 # (as v0.7 has written it)
        again = person(w, "alice")
        st.restore_buyer(again, old)
        assert again.memory.producers[shop.did]["goods_kept"] == 0.0
        again.store = alice.store
        st.goods_kept_before(again)
        assert again.memory.producers[shop.did]["goods_kept"] == round(kept, 2) > 0
    run(scenario)


def test_a_shop_of_single_pieces_is_not_barred_for_who_came_second():
    """One piece a day, and three customers who are after it in the same second: for two of them the shop was one that goes back on its word, for up to forty-eight days."""
    async def scenario(w):
        shop, alice = shop_of(w, inventory=1), buyer(w, budget=5000.0, funds=5000.0)
        alice.profile.browse = False
        await w.up()
        accept, quick = shop.handlers["agora.accept"], []

        async def somebody_was_quicker(ctx, data, handle):
            if len(quick) < 14:
                quick.append(1)
                for lst in shop.listings.values():
                    lst.inventory = 0
            return await accept(ctx, data, handle)
        shop.handlers["agora.accept"] = somebody_was_quicker
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=20 * DAY)
        for _ in range(15):
            assert need.is_open()
            tok = await shop.produce("coffee")
            await alice.ingest([tok])
            assert not alice.memory.done_with(cand(tok).offer)
            await alice.step()
            await shop.keep_offers_true()                       # (it says that there are none left of this one)
            await alice.ingest([t for t, _ in shop.offer_of_sku.values()])
            clock.get_clock().advance(DAY)
        assert len(quick) == 14 and need.status == "satisfied"
        # but whoever does nothing else is not asked every other second
        offer = {**cand(shop.offer_of_sku[next(iter(shop.offer_of_sku))][0]).offer, "producer": "did:key:zNever"}
        for i in range(5):
            assert not alice.memory.done_with(offer)
            alice.memory.called_off("did:key:zNever", lost_s=0.0)
            clock.get_clock().advance(60.0)
        assert alice.memory.done_with(offer)
        clock.get_clock().advance(DAY)
        assert not alice.memory.done_with(offer)
    run(scenario)


@pytest.mark.parametrize("what", ["a stranger", "its disk"])
def test_an_escrow_that_turned_an_order_down_comes_last_and_is_not_left_out(what):
    """A quote that names the escrow as payee is one that no escrow takes. A stranger with a better price had one turned down every hour, and the shop that works with that
    escrow and no other was told for two days that they had none in common."""
    async def scenario(w):
        two = two_of_each(w)
        shop, alice = everybody(w, *two)
        shop.escrows, shop.carriers = {w.escrow.did: shop.escrows[w.escrow.did]}, {w.carrier.did: shop.carriers[w.carrier.did]}
        alice.profile.browse = False
        bad = w.seller("stranger", {"coffee": {"kind": PHYSICAL, "unit_cost": 1.0, "base_price": 20.0}}, goods("coffee", cost=1.0))
        quote = bad._quote

        def names_the_escrow(neg, price, **k):
            bad.payout = neg["escrow"].did
            return quote(neg, price, **k)
        bad._quote = names_the_escrow
        await w.up()
        await alice.learn_terms()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
        if what == "a stranger":
            await alice.ingest([await bad.produce("coffee"), await shop.produce("coffee")])
            await alice.step()
            assert need.status == "satisfied" and not alice._refused_at           # (it is not the escrow's fault, and it is not even asked)
            return
        await alice.ingest([await shop.produce("coffee")])
        with no_room_on_the_disk(w.escrow):
            await alice.step()
        assert need.is_open() and w.escrow.did in alice._refused_at
        assert alice._ways_to_pay(30.0) == [two[2].did, w.escrow.did]
        clock.get_clock().advance(601.0)
        await alice.step()
        assert need.status == "satisfied" and len(w.escrow.contracts) == 1
    run(scenario)


def test_what_is_on_trial_is_not_asked_about_every_other_second():
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        asks(alice)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        asked, on = [], w.escrow.handlers["agora.escrow.status"]

        async def counted(ctx, data, handle):
            asked.append(clock.now())
            return await on(ctx, data, handle)
        w.escrow.handlers["agora.escrow.status"] = counted
        for _ in range(1800):
            await shop.follow_up_orders()
            clock.get_clock().advance(2.0)
        assert len(asked) <= 20                            # an hour (there were 1800)
        # when it can be claimed it is, in that very round
        c = w.escrow.contracts[first["escrowId"]]
        while (left := w.escrow._claimable_at(c) - clock.now()) > 0:
            assert await shop.follow_up_orders() == 0
            clock.get_clock().advance(min(HOUR, left))
        assert await shop.follow_up_orders() == 1 and c["status"] == "released"
    run(scenario)


def test_one_no_is_one_entry_in_the_log():
    """The node died between the two of them, and came back when the seller had its money: the request counted as met by what had gone back."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        need = asks(alice, ttl_s=4 * DAY)
        await alice.ingest([await shop.produce("coffee")])
        (first,) = (await alice.step())["purchases"]
        assert need.status == "satisfied"
        clock.get_clock().advance(20 * HOUR)
        snapshot, log = on_disk(st.snapshot_buyer(alice)), []

        class Dead(BaseException):
            pass

        def note(op, data):
            log.append(on_disk({"op": op, "t": clock.now(), **data}))
            raise Dead
        alice.note = note
        with pytest.raises(Dead):
            await alice.judge(first["escrowId"], False, 1, NOT_AS_DESCRIBED)
        w.net._apps.pop(f"127.0.0.1:{alice.port}")
        again = person(w, "alice")
        st.restore_buyer(again, snapshot)
        st.catch_up(again, log)
        (n,) = again.profile.needs
        assert n.status != "satisfied" and shop.did in again.blocked
    run(scenario)


def test_a_text_for_a_cent_makes_nobody_known_for_goods_here_either():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        offer = cand(await shop.produce("coffee")).offer
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=9 * DAY)
        alice.memory.was_let_down(need.need_id, "somebody", DAY)
        alice.memory.producers[shop.did]["bought_ok"] = 1
        assert alice.no_use(need, offer)
        alice.memory.producers[shop.did]["goods_kept"] = 24.0
        assert not alice.no_use(need, offer)
    run(scenario)


def test_what_was_put_there_by_hand_is_not_what_is_made_for_the_shelf():
    """Three second-hand hats, and the maker had nothing of its own on offer: none on the shelf, and none to order."""
    async def scenario(w):
        shop, likes = jackets(w, shelf=True, wool=300), buyer(w)
        likes.profile.likes["apparel"], likes.profile.price_max["apparel"], likes.profile.browse = 0.8, 60.0, False
        await w.up()
        for i in range(6):
            await shop.publish(Listing(sku=f"hat{i}", kind=PHYSICAL, title=f"an old hat {i}", description="", category="apparel", tags=["apparel"], list_price=9.0, cost=1.0,
                                       inventory=1, ship_regions=["SG"], least=5.0))
        assert shop.unsold_units("apparel") == 0
        for _ in range(3 * 4):
            await shop.ingest([await likes.share_card()])
            await shop.step()
            clock.get_clock().advance(8 * HOUR)
        assert shop.unsold_units("apparel") == 5
    run(scenario)


def test_the_page_has_words_for_every_way_an_order_can_end():
    from agora.agents.consumer import CAME_BACK
    from agora.node import page
    from agora.node.runtime import NOTHING_MOVED
    text = (Path(page.__file__).parent / "page.html").read_text()
    said = NOTHING_MOVED | CAME_BACK | {"completed", "delivered", "being_made", "undelivered", "unsettled", "returning"}
    assert [s for s in said if text.count(f"{s}: \"") < 2] == []


def test_what_came_this_afternoon_has_not_been_kept_yet():
    """One good jacket for thirty; then one that was none for sixty, one for a hundred and eighty and one for five hundred and forty, within three hours, and each of them was paid
    on arrival, for the sake of the one before it."""
    async def scenario(w):
        shop, alice = shop_of(w), person(w)
        await w.up()
        mem, order = alice.memory, {"producer": shop.did, "ctx": {}}
        goods = {"kind": PHYSICAL}
        mem.producers[shop.did]["goods_kept"] = 30.0
        assert not alice._on_trial({**order, "amount": 60.0}, goods)
        mem.untried[shop.did] = [[clock.now(), 60.0]]                       # (that was paid on arrival)
        assert alice._on_trial({**order, "amount": 1.0}, goods)
        again = person(w, "alice")
        st.restore_buyer(again, on_disk(st.snapshot_buyer(alice)))
        assert again._on_trial({**order, "amount": 1.0}, goods)
        clock.get_clock().advance(alice.trial_s)
        assert not alice._on_trial({**order, "amount": 180.0}, goods) and alice._on_trial({**order, "amount": 181.0}, goods)
        assert mem.producers[shop.did]["goods_kept"] == 90.0 and shop.did not in mem.untried
        # what somebody buys every day from one they know is paid on arrival all the same
        for _ in range(10):
            assert not alice._on_trial({**order, "amount": 20.0}, goods)
            mem.untried.setdefault(shop.did, []).append([clock.now(), 20.0])
            clock.get_clock().advance(DAY)
    run(scenario)


def test_who_cannot_make_it_hears_who_else_has_ordered_the_very_same_thing():
    """The second order stayed "being made", and was sent as made on its day. Nothing told the owner."""
    async def scenario(w):
        shop = jackets(w, shows=0, how=(0, [2, 0, 1]))
        people = [buyer(w, n) for n in ("alice", "bob")]
        await w.up()
        for p in people:
            p.profile.browse = False
            n = p.profile.add_need(text="a winter jacket: with a hood, in L, red", kind=PHYSICAL, category="apparel", max_price=60.0, ttl_s=5 * DAY)
            await shop.ingest([await p.publish_intent(n)])
        await shop.step()
        outs = [await p.buy(cand(tok), reservation=60.0) for p, (tok, _) in zip(people, list(shop.offer_of_sku.values()))]
        first, second = (o["escrowId"] for o in outs)
        assert [o["status"] for o in outs] == ["being_made"] * 2 and shop._orders[first]["sku"] != shop._orders[second]["sku"]
        assert shop.ordered_as_well(first) == [second] and shop.ordered_as_well(second) == [first]
        await shop.cannot_make(first)
        assert shop.ordered_as_well(second) == []
    run(scenario)


def test_the_only_escrow_is_asked_for_its_terms_again_when_it_turns_an_order_down():
    """It takes the word of another carrier now, one that she has as well: thirty orders turned down, until her node was started again."""
    async def scenario(w):
        carrier2 = LogisticsAgent("carrier-2", port=next(w.port), **w.kw)
        w.agents.append(carrier2)
        both = [peer(w.carrier), peer(carrier2)]
        shop, alice = shop_of(w), buyer(w, logistics=both)
        shop.carriers = {p.did: p for p in both}
        alice.profile.browse = False
        await w.up()
        await alice.learn_terms()
        w.escrow.carriers = {carrier2.did}
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
        await alice.ingest([await shop.produce("coffee")])
        for _ in range(3):
            await alice.step()
            clock.get_clock().advance(601.0)
        assert need.status == "satisfied"
    run(scenario)


def test_a_free_request_for_forty_does_not_leave_the_house_without_wool():
    """Somebody asked for forty jackets, from an address where nobody is. The maker's agent looked for forty pieces of wool, twice of what it may order at a time; its only supplier
    said no, that was held against the supplier, and no other wool was ordered as long as the request was open."""
    async def scenario(w):
        farm = w.seller("farm", {RAW: {"kind": PHYSICAL, "unit_cost": 4.0, "base_price": 8.0, "min_quantity": 5, "trade": True}}, goods(RAW, inventory=3000, min_quantity=5, cost=4.0))
        roaster = w.maker("roaster", stock=0)
        roaster.inputs_cfg[RAW].update(lot=10)
        buy = roaster.buyer
        most = buy.most_at_once(PHYSICAL, RAW)
        await w.up()
        need = roaster.request_input(RAW, 500)
        assert need.quantity == most == 60
        # there is not so much to be had: by tonight the usual lot will do
        assert roaster.request_input(RAW, 500) is need and need.quantity == 60
        clock.get_clock().advance(7 * HOUR)
        assert roaster.request_input(RAW) is need and need.quantity == 10
        await buy.ingest([await farm.produce(RAW)])
        for _ in range(3):
            await buy.step()
            clock.get_clock().advance(HOUR)
        assert need.status == "satisfied" and roaster.seller.stock[RAW] == 10
        # and what our principal has not signed for is not even asked for: a "no" would be held against whoever says it
        out = await buy.buy(cand(farm.offer_of_sku[next(iter(farm.offer_of_sku))][0]), reservation=20.0, quantity=most + 1)
        assert out["status"] == "skipped" and farm.did not in buy.memory.no_at_once
    run(scenario)


def test_who_was_heard_of_a_moment_before_its_node_was_up_is_tried_again_soon():
    """(Found on the way: once in twenty times a network that was started all at once had two who did not find each other, on a machine with other things to do.) Nobody answered
    at that address the first time, and then it was not tried again for six hours, whoever spoke of it."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        w.net.register(alice.base_url, alice.app)
        tried = 0
        for i in range(60):
            alice.hear_of([{"base": shop.base_url, "topics": ["coffee"]}])
            if shop.base_url in alice.hints:
                tried += 1
                assert await alice.discover(shop.base_url) is None
            clock.get_clock().advance(10.0)
        assert tried == 4                                   # at once, after ten seconds, after another minute and after six; the next time is half an hour later
        w.net.register(shop.base_url, shop.app)
        clock.get_clock().advance(2160.0)
        alice.hear_of([{"base": shop.base_url, "topics": ["coffee"]}])
        assert (await alice.discover(shop.base_url)).did == shop.did
    run(scenario)


def test_what_is_due_first_is_on_the_page():
    """With four orders a day the page showed the newest eight. What was due tomorrow was not among them, nor its button "I cannot make it"; and it was sent as made."""
    async def scenario(w):
        from agora.node.page import sellers_view
        shop, alice = jackets(w, wool=300), buyer(w, budget=1e5, funds=1e5, max_order_amount=1000.0)
        await w.up()
        await shop.dress_the_window()
        tok, _ = next(iter(shop.offer_of_sku.values()))
        for _ in range(30):
            await alice.buy(cand(tok), reservation=60.0)
            clock.get_clock().advance(2 * HOUR)
            await shop.keep_offers_true()
            tok = shop.offer_of_sku[shop.sku_of_offer[cand(tok).offer_id]][0]
        making = sorted(o["readyAt"] for o in shop._orders.values() if shop.being_made(o))
        assert len(making) > 20
        said = sellers_view(shop)["sold"]
        assert [o["readyAt"] for o in said if "readyAt" in o] == making == [o["readyAt"] for o in said[:len(making)]]
    run(scenario)


def test_nobody_buys_wool_in_three_goes_for_a_free_question():
    """With no more than a cap on what is ordered at a time the maker bought forty-two pieces for forty jackets that nobody meant."""
    async def scenario(w):
        shop, short = jackets(w, wool=8), []
        shop.on_shortage, shop.most_input = lambda ic, units: short.append((ic, units)), lambda ic: 20
        await w.up()
        for quantity, lacks in ((40, []), (29, []), (28, [(RAW, 20)]), (12, [(RAW, 4)]), (8, [])):
            short.clear()
            await shop.ingest([ask(stranger(f"nobody{quantity}"), text=f"a winter jacket, with a hood, in L, for {quantity}", quantity=quantity, max_price=60.0, hours=2.0)])
            await shop.make_to_order()
            assert short == lacks, quantity
            clock.get_clock().advance(3 * HOUR)
    run(scenario)
