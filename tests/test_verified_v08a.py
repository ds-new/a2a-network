"""What the sixteenth independent verification found in v0.8 while it was being built (docs/reports/v0.8-verification-16a.md).

Every test here is one of its findings: it fails on the code that the verification was made on."""

import json

import pytest
from test_hardening import cand, shop_of
from test_made_to_order import Reads, thing, to_order
from test_made_when_it_is_paid import ask, one_made, stranger
from test_prosumer import RAW, goods, peer
from test_reading import Model
from test_what_can_be_paid import DAY, away, buyer, dear_and, everybody, run, two_of_each

from agora import clock
from agora.agents.consumer import ConsumerAgent, Reaction
from agora.agents.merchant import MerchantAgent
from agora.crypto import KeyPair, jws_decode_unverified
from agora.mind.profile import UserProfile
from agora.mind.reading import Reader
from agora.node import store as st
from agora.protocol.mandates import payees_of
from agora.protocol.records import make_label
from agora.protocol.schema import PHYSICAL, make_intent, verify_intent, verify_offer

MANY = [["size S", "size M", "size L", "size XL"], ["with a hood", "no hood", "with a zip", "with buttons"], ["blue", "red", "grey"]]


@pytest.fixture(autouse=True)
def back_to_real_time():
    yield
    clock.set_clock(clock.Clock())


def on_disk(x):
    return json.loads(json.dumps(x, default=st._jsonable))


def jackets(w, *, wool=40, lead=3, choices=MANY, shelf=False, shows=3, how=(0, [2, 0, 1])):
    """A maker of jackets to order, from wool."""
    shop = shop_of(w)
    to_order(shop)
    shop.capabilities.pop("coffee")
    shop.lines["apparel"][0]["choices"] = choices
    shop.capabilities["apparel"].update(inputs={RAW: 1}, input_price={RAW: 8.0}, lead_days=lead)
    shop.stock[RAW], shop.text_reader, shop.keeps_a_shelf, shop.shows = wool, Reads(how=how), shelf, shows
    return shop


# --------------------------------------------------------------------------- money


def test_nothing_is_paid_through_an_escrow_that_has_not_said_where_its_account_is():
    """H1. The money went to the bank that comes first on the list. The escrow does not see that account: it can neither pay it out nor send it back."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two_of_each(w)
        shop = shop_of(w)
        shop.escrows = {escrow2.did: peer(escrow2)}
        alice = buyer(w, bank=[peer(w.bank), peer(bank2)], bank_of={w.escrow.did: w.bank.did}, escrows=[peer(w.escrow), peer(escrow2)])
        await w.up()
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "rejected" and w.bank.balances[alice.principal_did] == bank2.balances[alice.principal_did] == 300.0 and not escrow2.contracts
        # it is asked. Then the principal has to sign who may be paid from which account (a node sees to that in its next round)
        assert await alice.learn_terms() and alice.bank_of[escrow2.did] == bank2.did
        alice.renew_mandates(alice.principal.key)
        assert not alice.has_to_be_signed() and payees_of(alice.open_payments[bank2.did]) == [escrow2.did]
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "completed" and bank2.balances[alice.principal_did] == round(300.0 - out["amount"], 2) and w.bank.balances[alice.principal_did] == 300.0
    run(scenario)


def test_an_escrow_with_its_account_at_a_bank_that_is_not_ours_is_not_used_either():
    async def scenario(w):
        bank2, carrier2, escrow2 = two_of_each(w)
        shop = shop_of(w)
        shop.escrows = {escrow2.did: peer(escrow2)}
        alice = buyer(w, escrows=[peer(escrow2)])                 # (one bank: that an escrow has its account there goes without saying, until it says something else)
        await w.up()
        assert alice._bank_for(escrow2.did) == w.bank.did
        await alice.step()
        assert alice._bank_for(escrow2.did) is None
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] in ("cannot_pay", "no_way") and w.bank.balances[alice.principal_did] == 300.0 and not escrow2.contracts
    run(scenario)


@pytest.mark.parametrize("beside", [True, False])
def test_the_budget_is_the_same_whatever_banks_there_are(beside):
    """H2. 290 were paid of an agreed 200: a bank that is new on the list knows nothing of what was paid at the other one."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two_of_each(w)
        shop = shop_of(w)
        shop.escrows = {e.did: peer(e) for e in (w.escrow, escrow2)}
        alice = buyer(w, budget=100.0)
        await w.up()
        for _ in range(3):
            assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
        left = alice.can_pay()
        assert left < 30
        banks, escrows = [peer(w.bank), peer(bank2)] if beside else [peer(bank2)], [peer(w.escrow), peer(escrow2)] if beside else [peer(escrow2)]
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG"), budget=100.0, bank=banks, escrows=escrows,
                                                bank_of={w.escrow.did: w.bank.did, escrow2.did: bank2.did}), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, on_disk(st.snapshot_buyer(alice)))
        assert again.left_at(bank2.did) == left == again.left_in_all() and again.can_pay() == left
        # when there is more again: when what was paid is thirty days old, wherever it was paid. (And never more at one bank than its part)
        assert again.more_at(40.0) == pytest.approx(alice.paid[0][0] + 30 * DAY, abs=60) and (again.more_at(60.0) is None) == beside
    run(scenario)


def test_a_state_that_v07_has_written_says_what_has_been_paid_all_the_same():
    """M3. The ledger began at nought after an update: the agent thought that it had 400 left where the bank counted 10."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=100.0)
        await w.up()
        deals = []
        for _ in range(2):
            out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
            deals.append({"t": clock.now(), "status": out["status"], "amount": out["amount"], "escrowId": out["escrowId"]})
        deals += [{"t": clock.now(), "status": "refunded", "amount": 20.0, "escrowId": "x"}, {"t": clock.now(), "status": "walked", "amount": None, "escrowId": None}]
        old = on_disk(st.snapshot_buyer(alice))
        del old["paid"]
        again = ConsumerAgent("alice", **w._buy(alice.principal, UserProfile(region="SG"), budget=100.0), **{**w._base(), "port": alice.port})
        st.restore_buyer(again, old)
        assert again.can_pay() == 100.0
        st.paid_by_the_list(again, deals)
        assert again.can_pay() == alice.can_pay() == round(100.0 - 2 * out["amount"], 2)
    run(scenario)


def test_a_seller_does_not_choose_an_escrow_or_a_carrier_that_was_not_named():
    """M8. The agent went along, against its own books: the bank said no 169 times, and the honest seller next door was not asked."""
    async def scenario(w):
        two = bank2, carrier2, escrow2 = two_of_each(w)
        shop, alice = everybody(w, *two, budget=200.0)
        await w.up()
        alice.paid.append((clock.now(), 100.0, bank2.did))                 # her part at the second bank is used up
        quote = shop._quote

        def names_the_other(neg, price, **kw):
            neg["escrow"] = shop.escrows[escrow2.did]
            return quote(neg, price, **kw)
        shop._quote = names_the_other
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert (out["status"], out["reason"]) == ("walked", "checkout terms changed") and not escrow2.contracts
        shop._quote = quote
        assert (await alice.buy(cand(await shop.produce("coffee")), reservation=40))["status"] == "completed"
    run(scenario)


# --------------------------------------------------------------------------- what is looked for


def test_up_to_40_is_40():
    """M1. A thing that costs what the person has said was not bought, and they were told that it costs more than they said: the days until it is there were taken off the limit."""
    async def scenario(w):
        lst = goods("coffee", cost=10.0, inventory=5)
        shop = w.seller("shop", {"coffee": {"kind": PHYSICAL, "unit_cost": 36.0, "base_price": 40.0}}, lst)
        alice = buyer(w)
        await w.up()
        token = await shop.produce("coffee")
        listing = next(iter(shop.listings.values()))
        listing.list_price = listing.least = 40.0
        shop.margin_nobody_knows = 0.0
        token = await shop.publish(listing)
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        await alice.ingest([token])
        report = await alice.step()
        assert verify_offer(token)["price"]["amount"] == 40.0 and [p["status"] for p in report["purchases"]] == ["completed"] and need.status == "satisfied"
    run(scenario)


def test_up_to_150_does_not_mean_that_it_costs_150():
    """M5. With 55 left it was not looked for at all, though the very thing was in the agent's own store for 24."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w, budget=400.0)
        await w.up()
        alice.paid.append((clock.now(), 345.0, w.bank.did))
        await alice.ingest([await shop.produce("coffee")])
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=150.0)
        assert alice.within_means(need) and alice.short_for(need) is None
        # who hears of the request is told how far it goes now, and not to the cent what is left
        assert verify_intent(await alice.publish_intent(need))["maxPrice"] == 50.0
        report = await alice.step()
        assert [p["status"] for p in report["purchases"]] == ["completed"]
        # with next to nothing left there is nothing to go looking with
        alice.paid.append((clock.now(), alice.can_pay() - 2.0, w.bank.did))
        more = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=30.0)
        assert alice.can_pay() == 2.0 and not alice.within_means(more) and alice.short_for(more) == "nothing"
        assert alice.within_means(alice.profile.add_need(text="a coffee sticker", kind=PHYSICAL, category="coffee", max_price=1.5))
    run(scenario)


async def look(w, alice, need, *hear):
    """Rounds, an hour each, until the request is over: what came of every attempt. What she broadcasts gets round to ``hear``."""
    seen = []
    while need.is_open():
        seen += [p["status"] for p in (await alice.step())["purchases"]]
        for s in hear:
            await s.ingest([t for t, p in alice.store.intents.values() if p["consumer"] == alice.did])
        clock.get_clock().advance(3600)
    return seen


@pytest.mark.parametrize("why", ["switched off", "too dear now", "escrow does not take it"])
def test_what_is_not_to_be_had_does_not_stand_in_the_way_whatever_the_reason(why):
    """H8. "There is something suitable" was true for a week: a dead address was knocked at 145 times, nobody else was asked, and nothing was broadcast."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two_of_each(w)
        first = shop_of(w, "first") if why != "too dear now" else dear_and(w, "first", 100.0, 180.0)
        other = shop_of(w, "other")
        alice = buyer(w, budget=400.0, funds=1000.0, max_item_price=300.0, logistics=[peer(w.carrier), peer(carrier2)])
        alice.profile.likes.clear()
        alice.profile.stated_likes.clear()
        await w.up()
        await alice.ingest([await first.produce("coffee")])        # she has heard of this one, and not of the other: that one answers what is broadcast
        await other.produce("coffee")
        if why == "switched off":
            away(w, first)
        elif why == "too dear now":
            alice.paid.append((clock.now(), 300.0, w.bank.did))
        else:                                                       # (it takes the word of nobody that she knows)
            terms = w.escrow.on_open
            asked = []

            async def refuses(ctx, data, handle):
                asked.append(jws_decode_unverified(data["checkout"])[1]["merchant"])
                if asked[-1] == first.did:
                    raise ValueError("no")
                return await terms(ctx, data, handle)
            w.escrow.handlers["agora.escrow.open"] = refuses
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=200.0, ttl_s=6 * DAY)
        began = clock.now()
        seen = await look(w, alice, need, other)
        assert need.status == "satisfied" and seen[-1] == "completed" and len(seen) <= 2 and clock.now() - began < DAY / 2, (why, seen)
    run(scenario)


def test_the_carriers_that_are_named_are_those_whose_word_the_escrow_takes():
    """H8, too: buyer and seller agreed on their second carrier, because the first was away, and the escrow knows the first alone. It says so, and nobody listened."""
    async def scenario(w):
        bank2, carrier2, escrow2 = two_of_each(w)
        both = [peer(w.carrier), peer(carrier2)]
        w.escrow.carriers = {w.carrier.did}
        alice = buyer(w, bank=[peer(w.bank), peer(bank2)], bank_of={w.escrow.did: w.bank.did, escrow2.did: bank2.did}, escrows=[peer(w.escrow), peer(escrow2)], logistics=both)
        await w.up()
        await alice.learn_terms()
        e1, e2, c1, c2 = w.escrow.did, escrow2.did, w.carrier.did, carrier2.did
        assert alice._ways_to_send([e1, e2]) == ([e1, e2], [c1])           # (both take the first)
        alice.silent[c1] = clock.now()
        assert alice._ways_to_send([e1, e2]) == ([e2], [c2])               # the first is away: only the second escrow takes the word of the second carrier
        assert alice._ways_to_send([e1]) == ([e1], [c1])                   # (there is no other: what is ordered is sent when it is back)
        alice.goes_by[e1] = {"somebody else"}
        assert alice._ways_to_send([e1]) == ([], [])
    run(scenario)


def test_two_days_of_looking_are_two_days():
    """H7. Every order that came to nothing moved the deadline to a day from now: a seller that takes the money and cancels, at no cost to itself, was paid 480 times in twenty days."""
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        shop._why_not = lambda *a: "changed my mind"
        await alice.ingest([await shop.produce("coffee")])
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
        deadline = need.deadline
        seen = await look(w, alice, need)
        assert need.status == "expired" or not need.is_open()
        assert seen.count("cancelled") <= 3 and need.deadline == pytest.approx(deadline, abs=60)              # (once a day)
        # what was waited for does not count: nobody was looking
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0, ttl_s=2 * DAY)
        since, deadline = clock.now(), need.deadline
        need.status = "pending"
        clock.get_clock().advance(5 * DAY)
        alice._reopen_need(need.need_id, since)
        assert need.is_open() and need.deadline == deadline + 5 * DAY
    run(scenario)


def test_who_calls_off_every_order_gets_no_more_of_them_for_a_while():
    async def scenario(w):
        shop, alice = shop_of(w), buyer(w)
        await w.up()
        offer = verify_offer(await shop.produce("coffee"))
        alice.memory.called_off(shop.did)
        assert not alice.memory.done_with(offer) and alice.memory.trust(shop.did) < 0.5          # once can happen
        alice.memory.called_off(shop.did)
        assert alice.memory.done_with(offer)
        clock.get_clock().advance(3 * DAY + 60)
        assert not alice.memory.done_with(offer)
        alice.memory.called_off(shop.did)
        clock.get_clock().advance(10 * DAY)
        assert alice.memory.done_with(offer)                       # (longer every time)
        clock.get_clock().advance(3 * DAY)
        out = await alice.buy(cand(await shop.produce("coffee")), reservation=40)
        assert out["status"] == "completed" and alice.memory.producers[shop.did]["called_off"] == 0
    run(scenario)


# --------------------------------------------------------------------------- what a person is shown


def test_what_costs_a_little_more_is_shown_once_and_not_if_its_seller_is_warned_of():
    """M7. Shown again every day after a "no", and also when the rules had turned its seller away as unsafe in that very round."""
    async def scenario(w):
        near = dear_and(w, "near", 40.0, 47.0)
        alice, lab = buyer(w), KeyPair.from_seed("labeler")
        alice.labelers.add(lab.did)
        await w.up()
        alice.principal.looks, alice.principal.react = True, lambda offer, visibility: None
        await near.produce("coffee")
        await w.gossip()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=44.0, ttl_s=10 * DAY)
        shown = []
        for hour in range(24 * 5):
            await alice.step()
            for oid in list(alice.unseen):
                shown.append(hour)
                await alice.reacted(oid, Reaction({"not_interested"}))
            clock.get_clock().advance(3600)
        assert shown == [0]
        alice._shown_dear.clear()
        await alice.ingest([make_label(lab, subject=near.did, subject_type="agent", label="fraud", severity=0.9, evidence=["x"])])
        for hour in range(24 * 2):
            await alice.step()
            assert not alice.unseen
            clock.get_clock().advance(3600)
        assert need.is_open()
    run(scenario)


# --------------------------------------------------------------------------- what is made to order


def test_a_maker_whose_inputs_have_run_out_goes_on_showing_what_it_showed():
    """H3. Three more offers of nothing in every round, without end: signed, written to disk, and given to whoever gossips."""
    async def scenario(w):
        shop = jackets(w)
        await w.up()
        await shop.step()
        window = {s for s, x in shop.listings.items() if x.to_order}
        assert len(window) == 3
        shop.stock[RAW] = 0
        for _ in range(12):
            await shop.step()
            clock.get_clock().advance(3600)
        assert set(shop.listings) == window and {shop.offer_of_sku[s][1]["inventory"] for s in window} == {0}
        said = shop.metrics.counters["published"]
        shop.input_arrived(RAW, 40, 8.0)
        await shop.step()
        assert set(shop.listings) == window and len(shop.active_offer_tokens()) == 3 and shop.metrics.counters["published"] == said + 3
        # and who has never had any has nothing to show
        empty = jackets(w, wool=0)
        await empty.step()
        assert not empty.listings
    run(scenario)


def test_what_cannot_be_made_is_not_offered_again():
    """H4. The same jacket was in the window again one round later, because it had been "ordered lately"; and who had wanted it paid for it again, fourteen times in a month."""
    async def scenario(w):
        shop, alice = jackets(w, choices=[["size M", "size L"], ["with a hood"], ["red"]], shows=2, how=(0, [1, 0, 0])), buyer(w)
        await w.up()
        log = []
        shop.note = lambda op, data: log.append({"op": op, "t": clock.now(), **on_disk(data)})
        before = on_disk(st.snapshot_seller(shop))
        await shop.step()
        large = next(x for x in shop.listings.values() if "size L" in x.description)
        out = await alice.buy(cand(shop.offer_of_sku[large.sku][0]), reservation=60.0)
        assert out["status"] == "being_made" and await shop.cannot_make(out["escrowId"])
        words = ("apparel", shop.lines["apparel"][0]["makes"], ("size L", "with a hood", "red"))
        assert set(shop.not_made) == {words}

        def on_offer(s):
            return {p["description"] for _, p in s.active_offer_tokens()}
        for _ in range(5):
            await shop.step()
        assert on_offer(shop) == {"size M with a hood red"}
        # nor is it made for whoever asks for just that, nor for the shelf
        request = ask(stranger("s"), text="a winter jacket: with a hood, in L, red")
        await shop.ingest([request])
        await shop.step()
        assert verify_intent(request)["intentId"] not in shop.made_for and shop.metrics.counters["asked_for_what_cannot_be_made"] == 1
        assert not shop.still_makes(thing(shop, 1, 0, 0)) and shop._something_else("apparel", {thing(shop, 0, 0, 0)}) is None
        # it is remembered: in the snapshot, and out of the log after a crash
        for state, entries in ((on_disk(st.snapshot_seller(shop)), []), (before, log)):
            again = MerchantAgent("shop", **w._sell(dict(shop.capabilities)), **{**w._base(), "port": shop.port})
            again.lines, again.make_listing, again.text_reader, again.keeps_a_shelf, again.shows = shop.lines, shop.make_listing, shop.text_reader, False, 2
            st.restore_seller(again, state)
            for e in entries:
                st.seller_catches_up(again, e)
            assert again.not_made == shop.not_made
        # (what one could not make last month one may be able to make today. In the settings it can be taken off the list for good)
        clock.get_clock().advance(31 * DAY)
        for _ in range(3):
            await shop.step()
        assert "size L with a hood red" in on_offer(shop)
    run(scenario)


def test_a_line_is_known_by_what_it_says():
    """(Beside H4: what was made for a request was noted under the first line of its category, whichever line it came from.)"""
    async def scenario(w):
        shop = jackets(w)
        shop.lines["apparel"].insert(0, {"makes": "a scarf", "choices": [["blue", "red"]]})
        shop.capabilities["tea"], shop.lines["tea"] = {"kind": PHYSICAL, "unit_cost": 5.0, "base_price": 10.0}, [{"makes": "a pot", "choices": [["big", "small"]]}]
        copy = {**shop.lines["apparel"][1], "category": "apparel", "kind": PHYSICAL}
        jacket = ("apparel", copy["makes"], ("size L", "with a hood", "red"))
        assert shop.recipe_of("apparel", copy, [2, 0, 1]) == thing(shop, 2, 0, 1, line=1) == jacket and shop._wish(jacket) == {"line": shop.lines["apparel"][1], "choice": [2, 0, 1]}
        assert shop.still_makes(jacket) and not shop.still_makes(("apparel", "a scarf", ("grey",))) and not shop.still_makes(("apparel", "a hat", ()))
        shop.make_listing = lambda *a: goods("apparel", cost=20.0)(*a)
        await w.up()
        await shop.produce("apparel", units=1, wish={"line": copy, "choice": [2, 0, 1]})
        assert set(shop.recipes.values()) == {thing(shop, 2, 0, 1, line=1)}
    run(scenario)


def test_the_second_quote_for_the_last_piece_is_not_an_order_to_make_one():
    """H5. It says nothing of any lead time, and it was taken for an order that is ready in two weeks: the money was kept, and an honest maker had a refund on its record."""
    async def scenario(w):
        shop, alice, bob = jackets(w, lead=14), buyer(w), buyer(w, "bob")
        await w.up()
        token = await shop._put_on_the_shelf(thing(shop, 1, 0, 0), 1, at_once=True)
        first, second = await alice._negotiate(cand(token), 60.0), await bob._negotiate(cand(token), 60.0)
        third = await bob._negotiate(cand(token), 60.0)
        co = second["co"]
        assert (await alice._settle(first))["status"] == "completed" and shop.listings[verify_offer(token)["sku"]].to_order
        assert (await bob._settle(second))["status"] == "rejected" and len(w.escrow.contracts) == 1 and shop.stock[RAW] == 39
        # and if the money is there already: it goes back at once
        listing = shop.listings[verify_offer(token)["sku"]]
        assert shop._takes_longer(listing, co, 1) and shop._why_not(None, third["checkout"], co, {}, "e") is not None
        listing.made_already = 1
        assert not shop._takes_longer(listing, co, 1)
        listing.made_already = 0
        # what is on offer now says how long it takes, and is an order like any other
        out = await bob.buy(cand(shop.offer_of_sku[listing.sku][0]), reservation=60.0)
        assert out["status"] == "being_made" and w.escrow.books[shop.did]["refunds"] == 0
    run(scenario)


def test_asking_for_forty_by_tomorrow_puts_nothing_more_on_the_shelf():
    """H6. Free of charge, under a name made up on the spot, from an address where nobody is: the maker made forty at its own cost."""
    async def made(w, *asks):
        shop, alice = jackets(w, wool=500, shelf=True), buyer(w, budget=2000.0, funds=2000.0)
        await w.up()
        alice.profile.likes["apparel"], alice.profile.price_max["apparel"] = 0.8, 60.0
        await shop.ingest([await alice.share_card()])
        await shop.produce("apparel", at_once=True)
        for i, n in enumerate(asks):
            await shop.ingest([make_intent(stranger(f"nobody{i}"), consumer_url="http://127.0.0.1:9/a2a", text="a winter jacket: with a hood, in L, red", kind=PHYSICAL,
                                           category="apparel", max_price=60.0, quantity=n, region="SG", needed_by=clock.now() + DAY)])
        for h in range(24 * 6):
            await shop.step()
            if h in (12, 36, 60, 84):
                token = next(t for t, p in shop.active_offer_tokens() if not p["shipping"].get("leadDays"))
                assert (await alice.buy(cand(token), reservation=60.0))["status"] == "completed"
            clock.get_clock().advance(3600)
        return shop

    async def scenario(w):
        shop = await made(w)
        flooded = await made(type(w)(), 40, 40, 2, 2, 2)
        for s in (shop, flooded):
            assert 5 < s.metrics.counters["units_made"] == shop.metrics.counters["units_made"] <= 15
            assert max(x.inventory for x in s.listings.values() if not x.to_order) == 1
        # what is asked for says which thing comes next, after what was paid for: and not how many
        flooded.in_demand = {thing(flooded, 2, 0, 1): [(clock.now(), 0)] * 5, thing(flooded, 0, 1, 2): [(clock.now(), 1)]}
        first = flooded._something_to_make("apparel", set())
        assert first == thing(flooded, 0, 1, 2) and flooded._something_to_make("apparel", {first}) == thing(flooded, 2, 0, 1)
    run(scenario)


def test_what_came_back_is_there_at_once_and_after_a_crash_too():
    """M4, and one of its remarks. A piece that was made to order and sent back was offered with the full lead time, though it lies on the shelf; and after a crash it was made a second time."""
    async def scenario(w):
        shop, alice, bob = jackets(w, wool=1, shows=1), buyer(w), buyer(w, "bob")
        alice.principal.quality = {shop.did: 0.0}                       # she sends it back
        await w.up()
        log, before = [], on_disk(st.snapshot_seller(shop))
        shop.note = lambda op, data: log.append({"op": op, "t": clock.now(), **on_disk(data)})
        await shop.dress_the_window()
        lst = one_made(shop)
        assert (await alice.buy(cand(shop.offer_of_sku[lst.sku][0]), reservation=60.0))["status"] == "being_made"
        clock.get_clock().advance(3 * DAY + 60)
        await shop.follow_up_orders()
        assert [o["status"] for _, o in await alice.follow_up_orders()] == ["refunded"]
        await shop.follow_up_orders()
        assert lst.made_already == 1
        half = list(log)                                                # (dying right here, and a round later)
        await shop.keep_offers_true()
        offer = shop.offer_of_sku[lst.sku][1]
        assert not lst.to_order and offer["inventory"] == 1 and not offer["shipping"].get("leadDays") and shop.unsold_units("apparel") == 1
        for entries in (half, log):
            again = MerchantAgent("shop", **w._sell(dict(shop.capabilities)), **{**w._base(), "port": shop.port})
            again.lines, again.make_listing, again.text_reader, again.keeps_a_shelf, again.shows = shop.lines, shop.make_listing, shop.text_reader, False, 1
            st.restore_seller(again, before)
            for e in entries:
                st.seller_catches_up(again, e)
            await again.keep_offers_true()
            assert again.unsold_units("apparel") == 1 and again.stock[RAW] == 0
        w.net.register(again.base_url, again.app)
        again.stock[RAW] = 5
        out = await bob.buy(cand(again.offer_of_sku[lst.sku][0]), reservation=60.0)
        assert out["status"] == "completed" and again.stock[RAW] == 5             # he has it at once, and no wool was used
        # with that one sold it is made to order again
        assert again.listings[lst.sku].to_order and again.offer_of_sku[lst.sku][1]["shipping"]["leadDays"] == 3
    run(scenario)


@pytest.mark.parametrize("off_days", [0.5, 2, 4.5])
def test_the_day_on_the_makers_page_is_the_day_that_was_agreed(off_days):
    """M6. A maker that was off when the money came counted the days from when it heard of it: its principal read a day on which the buyer had the money back already."""
    async def scenario(w):
        shop, alice = jackets(w, lead=5, shows=1), buyer(w)
        await w.up()
        await shop.dress_the_window()
        lst, paid_at = one_made(shop), clock.now()
        neg = await alice._negotiate(cand(shop.offer_of_sku[lst.sku][0]), 60.0)
        tell = alice._tell_funded

        async def off(*a, **k):
            away(w, shop)
            return await tell(*a, **k)
        alice._tell_funded = off
        out = await alice._settle(neg)
        alice._tell_funded = tell
        clock.get_clock().advance(off_days * DAY)
        away(w)
        await alice.follow_up_orders()
        if off_days < 4:
            assert shop._orders[out["escrowId"]]["readyAt"] == pytest.approx(paid_at + 5 * DAY, abs=1) == alice.open_orders[out["escrowId"]]["dueAt"]
        else:                                # half a day is left of five: nobody makes it in that, and the money goes back at once
            assert out["escrowId"] not in shop._orders and w.escrow.contracts[out["escrowId"]]["status"] == "cancelled" and shop.stock[RAW] == 40
    run(scenario)


def test_an_offer_for_three_is_made_again_when_somebody_else_has_taken_one_of_them():
    """M9. The repair of v0.7 held as long as whoever asked had not been told of the offer; in the ordinary case they have."""
    async def scenario(w):
        shop, alice, bob = jackets(w, choices=[["size M", "size L"], ["with a hood", "no hood"]], how=(0, [1, 0]), shows=0), buyer(w, funds=1000.0), buyer(w, "bob", funds=1000.0)
        for who in (alice, bob):
            who.profile.max_quantity = 5
        await w.up()
        need = alice.profile.add_need(text="a winter jacket: with a hood, in L", kind=PHYSICAL, category="apparel", max_price=60.0, quantity=3, ttl_s=5 * DAY)
        request = await alice.publish_intent(need)
        await shop.ingest([request])
        await shop.step()
        rid = verify_intent(request)["intentId"]
        first = shop.made_for[rid]
        assert rid in shop.answered_intents and shop.can_be_had(shop.listings[first]) == 3
        assert (await bob.buy(cand(shop.offer_of_sku[first][0]), reservation=60.0))["status"] == "being_made"
        await shop.step()
        await shop.step()
        assert shop.made_for[rid] != first and shop.can_be_had(shop.listings[shop.made_for[rid]]) >= 3
        # but not if it was they who have ordered it
        alice.queue.clear()
        second = shop.made_for[rid]
        shop._orders["x"] = {"sku": second, "buyer": alice.did, "qty": 3, "fulfil": None, "escrow": "", "at": clock.now(), "checkout": shop.offer_of_sku[second][0]}
        shop.listings[second].inventory = 0
        assert shop.made_for_it(rid, 3) == second and rid in shop.answered_intents
    run(scenario)


@pytest.mark.parametrize("calls", [4, 5, 7])
def test_a_shop_that_may_ask_four_questions_a_day_makes_something_to_order(calls):
    """M10. One was kept for "what shall I make"; and none for "is it one of the things that are there already", which has to be answered first."""
    def answers(obs, n):
        if "lines" in obs:
            return {"requests": [{"id": r["id"], "why": "because", "line": "L1", "choose": ["c2", "c3", "c5"]} for r in obs["requests"]]}
        return {"requests": [{"id": r["id"], "why": "because", "fits": [], "open": []} for r in obs["requests"]], "steers": []}

    async def scenario(w):
        shop = jackets(w, choices=[["size M", "size L"], ["with a hood", "stand-up collar, no hood"], ["blue", "red", "grey"]])
        make = shop.make_listing
        shop.make_listing = lambda *a: make(*a) if "line" in (shop.wish or {}) else None
        model = Model(answers)
        shop.text_reader = Reader(model, calls_per_day=calls)
        await w.up()
        clock.get_clock().advance(DAY - clock.now() % DAY)
        for day in range(3):
            await shop.ingest([ask(stranger(f"s{day}"), text=f"a winter jacket: with a hood, in L, blue, for person {day}", hours=24.0)])
            for _ in range(24):
                await shop.step()
                clock.get_clock().advance(3600)
            assert shop.metrics.counters["made_as_asked"] == day + 1
        assert len(model.asked) <= 3 * calls
    run(scenario)
