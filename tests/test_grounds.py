"""v0.4: a producer approaches an agent only on grounds that agent signed itself, and learns to leave a busy one alone.

  * without an interest card, an intent or a subscription of the receiver's to point to, a proposal gets no
    further than the door; three attempts, and the sender's messages are not read any more;
  * what others got the attention for is not held against the one who lost out;
  * a seller that hears "no attention left" stays away for a while, longer each time;
  * looking at a second seller's price does not hide that seller's offer from the principal;
  * goods that come back go back on the shelf.
"""

import pytest
from test_hardening import cand, shelf, shop_of
from test_prosumer import Net, Owner, run, supplier  # noqa: F401  (Net: the fixture behind run)

from agora import clock
from agora.agents.consumer import MAX_STRIKES, TOO_DEAR
from agora.crypto import KeyPair
from agora.protocol.records import sign_instruction
from agora.protocol.schema import PHYSICAL, make_intent, make_interest_card, verify_intent, verify_interest_card, verify_offer

DAY = 86400.0


async def push(shop, person, tok, grounds, evidence=None):
    """One proposal with whatever the sender claims as its grounds; returns the acknowledgement."""
    data = {"type": "agora.proposal", "offer": tok, "proposal": sign_instruction(shop.key, {
        "type": "agora.proposal", "target": person.did, "offerId": verify_offer(tok)["offerId"], "grounds": grounds})}
    if evidence is not None:
        data["grounds"] = evidence
    return shop.status_data(await shop.send(person.rpc_url, data))


def turned_away(person, why):
    return person.metrics.counters.get(f"rejected_on_arrival_{why}", 0)


def test_a_card_opens_the_door_for_what_is_on_it_and_nothing_else():
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"]), w.person("bob", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        card, bobs = await alice.share_card(), await bob.share_card()
        cid = verify_interest_card(card)["cardId"]
        forged = make_interest_card(KeyPair.from_seed("mallory"), agent_url=alice.rpc_url, kinds=[PHYSICAL],
                                    categories={"coffee": 1.0}, avoid=[], price_max={}, max_per_day=9, region="SG")
        for grounds, evidence in ((None, None), ({"type": "card", "id": cid}, None),              # names a card, does not show it
                                  ({"type": "card", "id": verify_interest_card(bobs)["cardId"]}, bobs)):   # somebody else's
            assert (await push(shop, alice, tok, grounds, evidence))["queued"] is False
        assert alice.queue == [] and alice._strikes[shop.did] == MAX_STRIKES
        # three strikes: not read any more, even with good grounds
        assert (await push(shop, alice, tok, {"type": "card", "id": cid}, card)) == {"type": "agora.proposal.ack", "queued": False}
        assert alice.metrics.counters["proposals_unread"] == 1
        other = shop_of(w, "other")
        w.net.register(other.base_url, other.app)
        assert not (await push(other, alice, tok, {"type": "card", "id": cid}, card)).get("queued")   # not its offer
        tok2 = await other.produce("coffee")
        assert not (await push(other, alice, tok2, {"type": "card", "id": verify_interest_card(forged)["cardId"]}, forged))["queued"]
        assert (await push(other, alice, tok2, {"type": "card", "id": cid}, card))["queued"] is True
        assert alice.memory.producers[other.did]["proposed"] == 1 and alice.memory.producers[shop.did]["proposed"] == 0
    run(scenario)


def test_what_a_card_says_about_price_region_and_lots_is_checked_on_arrival():
    async def scenario(w):
        alice = w.person("alice", ["coffee"])     # ceiling 40, region SG, two at most
        dear = w.seller("dear", {"coffee": {"kind": PHYSICAL, "unit_cost": 40.0, "base_price": 60.0}}, None)
        dear.make_listing = shop_of(w, "tmp").make_listing
        await w.up()
        await dear.ingest([await alice.share_card()])
        tok = await dear.produce("coffee")
        assert not await dear.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        assert turned_away(alice, "too-expensive") == 1 and dear.feedback_stats["coffee"]["too-expensive"] == 1
        assert alice._strikes == {} and alice.memory.producers[dear.did]["proposed"] == 0    # an honest miss is no strike
        alice.profile.dislikes.add("coffee")      # changed her mind since the card was issued
        shop = shop_of(w, "shop")
        w.net.register(shop.base_url, shop.app)
        await shop.ingest(alice.store.recent_tokens("interest", 5))
        t2 = await shop.produce("coffee")
        assert not await shop.propose(alice.did, alice.rpc_url, t2, verify_offer(t2))
        assert turned_away(alice, "disliked-category") == 1
        clock.get_clock().advance(4 * DAY)        # the card has expired: true once, not any more
        t3 = await shop.produce("coffee")
        shop.store.gc = lambda *a: 0
        alice.profile.dislikes.clear()
        assert not await shop.propose(alice.did, alice.rpc_url, t3, verify_offer(t3))
        assert turned_away(alice, "unsolicited") == 1 and alice._strikes == {}
    run(scenario)


def test_an_intent_is_good_for_as_long_as_the_need_is_open():
    async def scenario(w):
        shop, late = shop_of(w), shop_of(w, "late")
        alice = w.person("alice", disclosure="private")     # no card at all: only an intent of hers opens the door
        await w.up()
        assert await alice.share_card() is None
        tok, tok2 = await shop.produce("coffee"), await late.produce("coffee")
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        intent = await alice.publish_intent(need)
        iid = verify_intent(intent)["intentId"]
        for s in (shop, late):
            s.make_listing = None                          # nothing answers by itself in this test
            s.store.add(intent)
        assert await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok), intent_id=iid)
        assert [c.source for c in alice.queue] == ["intent"]
        # an intent for something else, or one she never signed, is no grounds
        theirs = make_intent(KeyPair.from_seed("x"), consumer_url=alice.rpc_url, text="t", kind=PHYSICAL, category="coffee", max_price=9)
        assert not (await push(late, alice, tok2, {"type": "intent", "id": verify_intent(theirs)["intentId"]}, theirs))["queued"]
        await alice.step()
        assert need.status == "satisfied"
        # too late is not held against the seller, on either side
        assert not await late.propose(alice.did, alice.rpc_url, tok2, verify_offer(tok2), intent_id=iid)
        assert turned_away(alice, "need-closed") == 1 and alice._strikes[late.did] == 1      # the strike is the forged one
        assert late.feedback_stats["coffee"]["n"] == 0 and late.metrics.counters["feedback_too_late"] == 1
    run(scenario)


def test_a_card_for_subscribers_is_no_grounds_for_anyone_else():
    async def scenario(w):
        shop, stranger = shop_of(w), shop_of(w, "stranger")
        alice = w.person("alice", ["coffee"], disclosure="subscribers")
        await w.up()
        alice.producer_urls[shop.did] = shop.rpc_url
        assert await alice.subscribe(shop.did)
        card = await alice.share_card()
        tok, leaked = await shop.produce("coffee"), await stranger.produce("coffee")
        assert await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))          # it follows the shop
        assert [c.source for c in alice.queue] == ["subscribed"]
        assert not (await push(stranger, alice, leaked, {"type": "card", "id": verify_interest_card(card)["cardId"]}, card))["queued"]
        assert alice._strikes == {stranger.did: 1}
        # and a producer she stopped following hears so once, and stops
        alice.subscriptions.clear()
        tok2 = await shop.produce("coffee")
        assert not await shop.propose(alice.did, alice.rpc_url, tok2, verify_offer(tok2))
        assert alice.did not in shop.subscribers and shop.did not in alice._strikes
    run(scenario)


def test_honest_agents_do_not_approach_without_grounds():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        sent = shop.metrics.counters.get("a2a_sent", 0)
        assert not await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        assert shop.metrics.counters["a2a_sent"] == sent and shop.metrics.counters["not_approached_no_grounds"] == 1
        assert not await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok), anyway=True)   # a spammer would
        assert turned_away(alice, "unsolicited") == 1
    run(scenario)


def test_losing_out_on_attention_is_not_a_fault_and_makes_the_seller_step_back():
    async def scenario(w):
        shops = [shop_of(w, f"shop{i}") for i in range(3)]
        alice = w.person("alice", ["coffee"])
        alice.profile.attention_per_tick, alice.brain.hold_ticks = 1, 0
        await w.up()
        card = await alice.share_card()
        for _ in range(9):          # three relevant offers a tick, attention for one of them
            for s in shops:
                await s.ingest([card])
                tok = await s.produce("coffee")
                await s.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
            await alice.step()
            clock.get_clock().advance(DAY / 3)
            card = await alice.share_card()
        assert alice.metrics.counters.get("rejected_on_arrival_rate-limit") is None
        crowded = sum(alice.memory.producers[s.did]["crowded"] for s in shops)
        assert crowded >= 12 and alice.blocked == set()          # in v0.3 the least lucky of them was blocked by now
        assert all(s.consumer_stats[(alice.did, "coffee")]["reject"] == 0 for s in shops)
        # each time in a row the seller stays away longer; one acceptance and it is back
        s = shops[0]
        s.crowded.clear()
        s.tick_no, waits = 100, []
        for n in range(5):
            fake = {"from": alice.did}
            k = min(4, s.crowded.get(fake["from"], (0, 0))[0] + 1)
            s.crowded[alice.did] = (k, s.tick_no + min(6, 2 ** (k - 1)))
            away = 0
            while s.leave_alone(alice.did):
                s.tick_no += 1
                away += 1
            waits.append(away)
        assert waits == [2, 3, 5, 7, 7]
    run(scenario)


def test_a_shop_that_is_a_little_too_dear_is_not_shut_out_for_good():
    """Somebody with little to spend used to block one honest shop after another: six offers a few per cent over the
    limit, and nothing it sent was read any more, not even after it had cut its prices. (Not for ever, though: who goes on
    sending what has been called too expensive lives on our time.)"""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], browse=False)
        alice.profile.price_max["coffee"] = 27.0
        alice.brain.accept_threshold = 0.55
        await w.up()
        await shop.ingest([await alice.share_card()])
        for i in range(8):
            tok = await shop.produce("coffee")
            assert await shop.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
            rep = await alice.step()
            assert rep["reasons"] == {"too-expensive": 1}
            assert alice.memory.producers[shop.did]["proposed"] == max(0, i + 1 - TOO_DEAR)
            clock.get_clock().advance(DAY / 3)
        assert alice.blocked == set()
        # the shop has been told, and an honest one comes back when it has come down
        offer = verify_offer(tok)
        assert shop.feedback_stats["coffee"]["too-expensive"] == 8 and shop.too_much_for(alice.did, offer)
        assert not shop.too_much_for(alice.did, {**offer, "price": {"amount": 28.0, "currency": "USD"}})
        # what nobody could take for a match counts at once
        alice.memory.producers[shop.did]["proposed"] = 6
        assert [d.action for d in alice.brain._relationships(alice) if d.target == shop.did] == ["block"]
    run(scenario)


def test_the_seller_reads_no_attention_left_as_come_back_later():
    async def scenario(w):
        shop, rival = shop_of(w), shop_of(w, "rival")
        alice = w.person("alice", ["coffee"])
        alice.profile.attention_per_tick, alice.brain.hold_ticks = 1, 0     # nothing waits for a better moment
        await w.up()
        for s in (shop, rival):
            s.brain.news_only = False                        # (they come with what everybody can have)
            await s.ingest([await alice.share_card()])
            s.tick_no = 1
            tok = await s.produce("coffee")
            await s.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        await alice.step()
        loser = next(s for s in (shop, rival) if alice.did in s.crowded)
        winner = shop if loser is rival else rival
        assert loser.leave_alone(alice.did) and not winner.leave_alone(alice.did)
        await loser.produce("coffee")
        demand = await loser.skills.call(loser, "demand_scan")
        assert alice.did in demand["coffee"]["audience"]
        targets = await loser.brain.decide(loser, {"phase": "target", "offers": loser.active_offer_tokens()})
        assert targets == []                                 # it knows better than to come straight back
        loser.tick_no += 2
        assert len(await loser.brain.decide(loser, {"phase": "target", "offers": loser.active_offer_tokens()})) == 1
    run(scenario)


def test_asking_a_second_seller_for_its_price_does_not_hide_its_offer():
    async def scenario(w):
        a, b = shop_of(w, "a"), shop_of(w, "b")
        alice = w.person("alice", ["coffee"], use_evidence=False)
        await w.up()
        for s in (a, b):
            await s.ingest([await alice.share_card()])
            tok = await s.produce("coffee")
            assert await s.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        report = await alice.step()
        (deal,) = [p for p in report["purchases"] if p["why"] == "need"]
        assert deal["quotes"] == 2 and [s["producer"] for s in report["shown"]] == [({a.did, b.did} - {deal["producer"]}).pop()]
    run(scenario)


@pytest.mark.parametrize("resaleable,left", [(None, 20), (lambda listing: False, 19)])
def test_goods_that_come_back_go_back_on_the_shelf(resaleable, left):
    async def scenario(w):
        shop = shop_of(w)
        shop.resaleable = resaleable
        alice = w.person("alice", ["coffee"])
        alice.principal.quality[shop.did] = 0.0              # not what was promised: she sends it back
        await w.up()
        tok = await shop.produce("coffee")
        deal = await alice.buy(cand(tok), reservation=40)
        assert deal["status"] == "refunded" and shelf(shop).inventory == 19 and shop.sold_units["coffee"] == 1
        await shop.step()                                    # it asks the escrow how its open orders stand
        assert shelf(shop).inventory == left and shop.sold_units["coffee"] == 0 and shop.unsettled == {}
        await shop.follow_up_orders()
        assert shelf(shop).inventory == left                 # once per order
    run(scenario)
