"""v0.5: a seller comes to somebody's door with something they do not know yet, or not at all.

What everybody can have spreads by itself, and the agents of those who might want it look for it. What only the seller knows is how far
it would go down for this one person, and that is what it comes with: a price for them alone, lower than what everybody pays, and never told to
anybody else. (With what everybody can have it came before v0.5, and 60% of that was known already.)"""

import json

import pytest
from test_hardening import rfq_as, shop_of, signed
from test_prosumer import run

from agora import clock
from agora.agents.merchant import Listing
from agora.crypto import SignatureError
from agora.mind.producer_brain import ProducerRuleBrain
from agora.protocol.schema import INFORMATION, PHYSICAL, ProtocolError, make_offer, verify_interest_card, verify_offer
from agora.protocol.store import ObjectStore
from agora.ranking.pipeline import Candidate

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def beans(price=45.0, cost=15.0, n=10, sku="b1", title="beans", **kw):
    return Listing(sku=sku, kind=PHYSICAL, title=title, description=title, category="coffee", tags=["coffee"], list_price=price, cost=cost, inventory=n, ship_regions=["SG", "US"], **kw)


def essay(price=6.0, sku="e1", category="travel"):
    return Listing(sku=sku, kind=INFORMATION, title="three days in Lisbon", description="where to go", category=category, tags=[category], list_price=price, content="First, the tram. " * 5,
                   teaser="where to go")


async def at_the_door(w, *, most=40.0, price=45.0, cost=15.0, like="coffee", listing=None, **kw):
    """A shop, and somebody whose card says what is the most they would pay. Neither finds the other by itself."""
    shop, alice = shop_of(w), w.person("alice", [like], funds=300.0)
    alice.profile.price_max, alice.profile.info_price_max = {"coffee": most}, most
    shop.capabilities.setdefault(like, {"kind": INFORMATION, "unit_cost": 0.0, "base_price": price})
    await w.up()
    await shop.ingest([await alice.share_card()])
    await shop.publish(listing or beans(price, cost))
    shop.make_listing = None
    return shop, alice


# ------------------------------------------------------------------------------------------------ to whom


def test_what_everybody_can_have_is_news_to_those_who_do_not_look():
    """Without this, nobody came to them any more: the other half of the first principle, and half as many of their wishes were met."""
    async def scenario(w):
        shop, looks, waits, never = shop_of(w), w.person("looks", ["coffee"]), w.person("waits", ["coffee"], browse=False), w.person("never", ["coffee"])
        never.brain.pull = False
        firm = w.person("firm", ["coffee"], browse=False, trade=True)           # (goes and gets what it runs out of, and has no use for anything else)
        people = [looks, waits, never, firm]
        await w.up()
        cards = [await p.share_card() for p in people]
        assert [verify_interest_card(c).get("looks") for c in cards] == [None, False, False, None]
        await shop.ingest(cards)
        await shop.publish(beans(25.0))
        shop.make_listing = None
        for _ in range(3):                                                         # (once, and not again every day)
            await shop.step()
            clock.get_clock().advance(DAY)
            await shop.ingest([await p.share_card() for p in people])
        assert [[c.offer["price"]["amount"] for c in p.queue] for p in people] == [[], [25.0], [25.0], []]
        assert shop.count("proposals") == 2 and shop.count("private_prices") == 0
        assert [s["offerId"] for s in (await waits.step())["shown"]] == [shop.active_offer_tokens()[0][1]["offerId"]]
    run(scenario)


# ------------------------------------------------------------------------------------------------ when, and at what price


@pytest.mark.parametrize("most, price, cost, asks", [
    (40.0, 45.0, 15.0, (28.62, 29.49)),   # too dear for them, and there is room: halfway between 17.25, or a little more, and 40
    (40.0, 30.0, 15.0, None),             # everybody can have it for less than they would pay: nothing to tell
    (16.0, 45.0, 15.0, None),             # not at a price that leaves something for the seller
    (44.0, 45.0, 40.0, None),             # hardly cheaper than what everybody pays (and under cost plus margin)
])
def test_a_price_for_one_is_halfway_between_what_both_can_live_with(most, price, cost, asks):
    async def scenario(w):
        shop, alice = await at_the_door(w, most=most, price=price, cost=cost)
        await shop.step()
        got = [c.offer for c in alice.queue]
        assert len(got) == (asks is not None) and all(asks[0] <= o["price"]["amount"] <= asks[1] for o in got)
        assert shop.count("private_prices") == shop.count("proposals") == len(got)
        for o in got:
            assert o["for"] == alice.did and o["insteadOf"] == shop.active_offer_tokens()[0][1]["offerId"] and o["referral"]["bps"] == 0
            assert o["expiresAt"] - o["createdAt"] <= 2 * DAY
    run(scenario)


def test_a_price_for_one_does_not_tell_them_what_is_the_least_the_seller_would_take():
    """Halfway between the floor and what they said they would pay: that would be one equation with one unknown."""
    async def scenario(w):
        shop, alice = await at_the_door(w)
        offer, floor = shop.active_offer_tokens()[0][1], 17.25
        said = [2 * shop.private_price(offer, m) - m for m in (40.0, 40.0, 35.0, 30.0, 25.0)]            # asked again, and with another limit
        assert max(said) - min(said) < 0.05 and floor < said[0] <= 1.06 * floor + 0.02
        await shop.publish(beans(42.0, 15.0, sku="another"))                                            # ... and about another article that costs as much
        other = next(p for _, p in shop.active_offer_tokens() if p["offerId"] != offer["offerId"])
        assert abs(2 * shop.private_price(other, 40.0) - 40.0 - said[0]) < 0.05
        many = [shop_of(w, f"rival{i}").lowest_price(beans(45.0, 15.0)) for i in range(40)]             # each seller has a margin of its own
        assert min(many) >= floor and max(many) <= 1.06 * floor + 0.01 and len(set(many)) > 25
        assert shop._secret.hex() not in json.dumps(shop.capabilities)
    run(scenario)


def test_the_last_price_of_a_bargain_and_of_a_sale_tell_no_more_than_that():
    """The same margin on every way there is: two different ones would be two equations."""
    async def scenario(w):
        shop, alice = await at_the_door(w)
        (lst,), (tok, _) = shop.listings.values(), shop.active_offer_tokens()[0]
        least, floor = shop.lowest_price(lst), round(1.15 * lst.cost, 2)
        assert floor < least <= 1.06 * floor + 0.01
        for _ in range(3):
            task, _quote = await rfq_as(alice, alice.key, shop, tok, escrows=[e.did for e in shop.escrows.values()])
            for _ in range(4):
                res = await alice.send(shop.rpc_url, {"type": "agora.counter", "price": 1.0, "signed": signed(alice.key, shop.did, "agora.counter", task["id"], price=1.0)}, task_id=task["id"])
            quote = alice.status_data(res, "agora.quote")
            assert quote["final"] and quote["unitPrice"] == least                 # as low as it goes, every time
        for _ in range(40):                                                       # and as low as it goes for everybody, when it does not sell
            shop.last_markdown.clear()
            await shop.markdown(lst.category)
        assert lst.list_price == least == shop.active_offer_tokens()[0][1]["price"]["amount"]
        assert shop.private_price(shop.active_offer_tokens()[0][1], 40.0) == least
    run(scenario)


def test_nobody_is_asked_twice_for_the_same_price_and_a_new_one_is_a_reason_to_come_back():
    async def scenario(w):
        shop, alice = await at_the_door(w)
        for _ in range(5):
            await shop.step()
            clock.get_clock().advance(DAY / 2)
            await shop.ingest([await alice.share_card()])
        assert shop.count("proposals") == 1
        await shop.publish(beans(42.0, 12.0))                    # it costs less now, everybody
        await shop.step()
        assert shop.count("proposals") == 2 and len(alice.queue) == 2
    run(scenario)


def test_information_is_cheaper_for_who_would_not_have_bought_it():
    async def scenario(w):
        shop, alice = await at_the_door(w, most=4.0, price=6.0, like="travel", listing=essay(6.0))
        need = alice.profile.add_need(text="travel", kind=INFORMATION, category="travel", max_price=4.0)
        await shop.step()
        (c,) = alice.queue
        paid = c.offer["price"]["amount"]
        assert 3.5 <= paid <= 3.65 and "content" not in c.offer                        # between half its price and what is the most for her
        rep = await alice.step()
        assert need.status == "satisfied" and rep["purchases"][0]["unitPrice"] == paid
        assert shop.active_offer_tokens()[0][1]["price"]["amount"] == 6.0
    run(scenario)


def test_too_much_on_the_shelf_is_a_reason_to_go_lower_for_those_who_may_want_it():
    async def scenario(w):
        shop, alice = await at_the_door(w, most=60.0, price=30.0)
        shop.brain.rng.seed(3)
        await shop.step()
        assert not alice.queue
        shop.selling_since["coffee"] = clock.now()
        clock.get_clock().advance(1.5 * DAY)
        await shop.ingest([await alice.share_card()])
        assert shop.overstocked("coffee")
        shop.last_markdown["coffee"] = clock.now()               # (the price for everybody stays for now)
        await shop.step()
        (c,) = alice.queue
        assert c.offer["price"]["amount"] == 27.0 and c.offer["for"] == alice.did
    run(scenario)


# ------------------------------------------------------------------------------------------------ it stays between the two


def test_a_price_for_one_is_not_passed_on_and_not_kept_by_anybody():
    async def scenario(w):
        shop, alice = await at_the_door(w)
        await shop.step()
        token, public = alice.queue[0].token, shop.active_offer_tokens()[0][0]
        for s in (ObjectStore(), alice.store, shop.store):
            assert s.add(token) is None and all("for" not in p for _, p in s.offers.values())
        assert not any(token in str(a.store.tokens()) for a in w.agents)
        assert alice.store.offers[verify_offer(public)["offerId"]][1]["price"]["amount"] == 45.0         # what everybody pays came along
    run(scenario)


def test_nobody_else_can_use_it():
    async def scenario(w):
        shop, alice = await at_the_door(w)
        bob = w.person("bob", ["coffee"], funds=300.0)
        await bob.bootstrap([a.base_url for a in w.agents if a is not bob])
        w.net.register(bob.base_url, bob.app)
        await shop.step()
        c = alice.queue[0]
        bob.producer_urls[shop.did] = shop.rpc_url
        deal = await bob.buy(Candidate(c.offer_id, c.token, c.offer, "search"), reservation=60.0)
        assert deal["status"] == "rejected" and bob.count("bought") == 0
        deal = await alice.buy(c, reservation=60.0)
        assert deal["status"] == "completed" and deal["unitPrice"] <= c.offer["price"]["amount"] < 29.5
        # it is not taken from somebody it is not for, either: bob gets it handed on as if it were for him
        shop.proposed.clear()
        with pytest.raises(Exception, match="somebody else"):
            await shop_sends(shop, bob, c.token, c.offer, shop.active_offer_tokens()[0][0])
    run(scenario)


async def shop_sends(shop, to, token, offer, public=None):
    """What a seller sends that does not keep to the rules: whatever comes back, as it is."""
    from agora.protocol.records import sign_instruction  # noqa: PLC0415
    sig = {"type": "agora.proposal", "target": to.did, "offerId": offer["offerId"], "pitch": "", "grounds": {"type": "follow"}}
    data = {"type": "agora.proposal", "offer": token, "proposal": sign_instruction(shop.key, sig), **({"public": public} if public else {})}
    return await to.on_proposal(None, data, None)


def private(shop, to, price, public, **kw):
    lst = shop.listings[public["sku"]]
    return make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title=kw.pop("title", lst.title), description=lst.description, category="coffee", tags=lst.tags, price=price, inventory=5,
                      ship_regions=lst.ship_regions, ship_days=3, sku=lst.sku, for_agent=to.did, instead_of=public["offerId"], **kw)


def test_a_price_for_one_comes_with_what_everybody_pays_and_is_lower():
    async def scenario(w):
        shop, alice = await at_the_door(w)
        alice.subscriptions[shop.did] = shop.rpc_url
        public_token, public = shop.active_offer_tokens()[0]
        cheap, o = private(shop, alice, 30.0, public)
        for wrong in (None, "x.y.z", cheap):
            with pytest.raises((ProtocolError, SignatureError)):
                await shop_sends(shop, alice, cheap, o, wrong)
        other, _ = make_offer(shop.key, producer_url=shop.rpc_url, kind=PHYSICAL, title="tea", description="tea", category="coffee", price=99.0, inventory=1, ship_regions=["SG"], sku="t")
        with pytest.raises(ProtocolError, match="everybody can have"):
            await shop_sends(shop, alice, cheap, o, other)
        with pytest.raises(ProtocolError, match="everybody can have"):
            await shop_sends(shop, alice, *private(shop, alice, 30.0, public, title="other beans"), public_token)
        dear, d = private(shop, alice, 45.0, public)                     # "only for you": what everybody pays
        await shop_sends(shop, alice, dear, d, public_token)
        assert alice.queue == [] and alice.count("rejected_on_arrival_duplicate") == 1
        await shop_sends(shop, alice, cheap, o, public_token)
        assert [c.offer["price"]["amount"] for c in alice.queue] == [30.0]
        await shop.publish(beans(29.0, 12.0))                            # everybody can have it for less now
        await alice.ingest([shop.active_offer_tokens()[0][0]])
        now = alice.as_on_sale_now(alice.queue[0])
        assert now.offer["price"]["amount"] == 29.0 and "for" not in now.offer
        await shop.publish(beans(50.0, 12.0))                            # ... and now for more: what was said to her holds
        await alice.ingest([shop.active_offer_tokens()[0][0]])
        assert alice.as_on_sale_now(alice.queue[0]).offer["price"]["amount"] == 30.0
    run(scenario)


def test_what_was_promised_to_one_holds_for_two_days_and_across_a_restart():
    async def scenario(w):
        from agora.node import store as st  # noqa: PLC0415
        shop, alice = await at_the_door(w)
        await shop.step()
        c = alice.queue[0]
        again = type(shop)(shop.name, port=shop.port, **w._sell(shop.capabilities), **w.kw)
        st.restore_seller(again, json.loads(json.dumps(st.snapshot_seller(shop), default=st._jsonable)))
        w.net.register(again.base_url, again.app)
        clock.get_clock().advance(1.9 * DAY)
        deal = await alice.buy(c, reservation=60.0)
        assert deal["status"] == "completed" and deal["unitPrice"] <= c.offer["price"]["amount"]
        clock.get_clock().advance(0.2 * DAY)
        deal = await alice.buy(c, reservation=60.0)
        assert deal["status"] != "completed"
    run(scenario)


# ------------------------------------------------------------------------------------------------ and everything else


def test_an_answer_to_a_request_is_news_at_any_price():
    async def scenario(w):
        shop, alice = await at_the_door(w, most=40.0, price=30.0)
        need = alice.profile.add_need(text="coffee beans", kind=PHYSICAL, category="coffee", max_price=40.0)
        await shop.ingest([await alice.publish_intent(need)])
        await shop.step()
        assert [(c.source, c.offer["price"]["amount"], "for" in c.offer) for c in alice.queue] == [("intent", 30.0, False)]
    run(scenario)


def test_a_seller_can_still_be_told_to_come_with_everything():
    async def scenario(w):
        shop, alice = await at_the_door(w, most=60.0, price=30.0)
        shop.brain = ProducerRuleBrain(seed=1)
        shop.brain.news_only = False
        await shop.step()
        assert [c.offer["price"]["amount"] for c in alice.queue] == [30.0] and "for" not in alice.queue[0].offer
    run(scenario)
