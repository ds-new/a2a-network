"""v0.4: what a node keeps, for how long, and how agents exchange it.

  * objects go when they expire, are replaced or run into a limit; a flood pushes out the flood;
  * every signed object has its fields checked where it is verified: a signature on nonsense is still nonsense;
  * two agents compare what they hold topic by topic and send each other only what is missing;
  * cards that are not public never travel; hints about other agents are bounded and prove nothing;
  * an escrow's signed record of a seller stands in for storing everybody's purchases.
"""

import asyncio
import base64
import json

import pytest
from test_hardening import cand, shop_of
from test_prosumer import run, supplier

from agora import clock
from agora.agents.base import AgoraAgent, read_floors, read_shares, read_want
from agora.agents.infra import EscrowAgent, LabelerAgent
from agora.crypto import KeyPair
from agora.protocol.packing import Known
from agora.protocol.records import make_label, make_record, verify_record
from agora.protocol.schema import (INFORMATION, PHYSICAL, ProtocolError, endorsement_chain, make_capability_card, make_feedback,
                                   make_intent, make_interest_card, make_offer, make_signed, verify_capability_card, verify_feedback,
                                   verify_intent, verify_interest_card, verify_offer)
from agora.protocol.store import ObjectStore, label_topic, topic

DAY = 86400.0


@pytest.fixture(autouse=True)
def virtual_time():
    clock.set_clock(clock.VirtualClock())
    yield
    clock.set_clock(clock.Clock())


def offer(who, category="coffee", title="beans", ttl=48.0, price=10.0, **kw):
    return make_offer(KeyPair.from_seed(who), producer_url="http://x/a2a", kind=PHYSICAL, title=title, description="d",
                      category=category, price=price, inventory=3, ship_regions=["SG"], ttl_hours=ttl, **kw)[0]


def card(who, cats=("coffee",), disclosure="public", ttl=72.0):
    return make_interest_card(KeyPair.from_seed(who), agent_url="http://x/a2a", kinds=[PHYSICAL],
                              categories={c: 0.8 for c in cats}, avoid=[], price_max={}, max_per_day=3, region="SG",
                              disclosure=disclosure, ttl_hours=ttl)


# --------------------------------------------------------------------------- the store


def test_expired_objects_leave_the_store_and_are_not_taken_in_again():
    s = ObjectStore()
    short, long_ = offer("a", ttl=1), offer("b", ttl=100)
    assert s.add_many([short, long_, card("c", ttl=1)]) == 3
    clock.get_clock().advance(2 * 3600)
    assert s.gc() == 2 and s.count("offer") == 1 and s.count("interest") == 0 and s.interest_cards == {}
    assert ObjectStore().add(short) is None and s.add(short) is None
    assert s.tokens() == [long_] and s.topics() == ["coffee"]


def test_a_newer_card_replaces_the_older_one_everywhere():
    s = ObjectStore()
    old = card("a", ("coffee", "books"))
    assert s.add(old)
    clock.get_clock().advance(60)
    assert s.add(card("a", ("coffee",)))
    assert s.count("interest") == 1 and s.topics() == ["coffee"] and s.add(old) is None


def test_an_article_is_on_sale_at_one_price():
    """A seller that cuts a price publishes a new offer of the same article. The old one used to stay in every store
    until it expired: a third of what people were shown had a price that was no longer true."""
    dear = offer("shop", title="tea", sku="t1", price=30.0)
    clock.get_clock().advance(60)
    cheap = offer("shop", title="tea", sku="t1", price=25.0)
    a, b = ObjectStore(), ObjectStore()
    assert a.add(dear) and a.add(cheap) and b.add(cheap) and b.add(dear) is None     # whichever comes first
    for s in (a, b):
        assert [p["price"]["amount"] for _, p in s.offers.values()] == [25.0] and s.count("offer") == 1
        assert s.current(verify_offer(dear)) == (cheap, verify_offer(cheap)) and s.current(verify_offer(cheap)) is None
        assert s.on_sale(verify_offer(dear)["offerId"]) == s.on_sale(verify_offer(cheap)["offerId"]) == (cheap, verify_offer(cheap))
        assert s.missing_from(s.holdings(None, ["offer"]), None, ["offer"]) == []
    # another seller's article of that number is another article, and one without a number stands for itself
    assert a.add(offer("other", title="tea", sku="t1")) and a.add(offer("shop", title="tea")) and a.add(offer("shop", title="tea 2"))
    assert a.count("offer") == 4
    clock.get_clock().advance(5 * DAY)
    a.gc()
    assert a.count("offer") == 0 and not a._article
    for odd in (7, "", ["t1"], "x" * 201):
        with pytest.raises(ProtocolError):
            verify_offer(make_signed("offer", {**{k: v for k, v in verify_offer(cheap).items() if k != "offerId"}, "sku": odd},
                                     KeyPair.from_seed("shop"), "offerId"))


def test_a_price_that_was_cut_while_the_first_offer_waited():
    """Both offers were sent; the person sees the one that holds, and the other does not count against the seller."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=300.0)
        shop.brain.news_only = False
        await w.up()
        await alice.share_card()
        await w.gossip()
        await shop.produce("coffee")
        await shop.step()
        clock.get_clock().advance(60)
        assert len(alice.queue) == 1 and await shop.markdown("coffee") == 1
        await shop.step()                                            # (it does not knock twice on one day with the same thing)
        assert len(alice.queue) == 1
        tok, cheap = next(iter(shop.offer_of_sku.values()))
        assert await shop.propose(alice.did, alice.rpc_url, tok, cheap)          # another seller might
        waiting = [c.offer["price"]["amount"] for c in alice.queue]
        assert len(waiting) == 2 and waiting[1] < waiting[0]
        rep = await alice.step()
        assert [s["offer"]["price"]["amount"] for s in rep["shown"]] == waiting[1:]
        assert alice.memory.producers[shop.did]["proposed"] == 1 == alice.memory.producers[shop.did]["accepted"]
    run(scenario)


def test_a_recommendation_is_of_an_article_and_not_of_its_price():
    """Ann recommends it at 30, it is cut twice on the way through Bob to Cat. She sees and pays today's price, and
    the seller thanks both who passed it on. After a restart the seller still knows what its earlier offers were for."""
    async def scenario(w):
        shop, (ann, bob, cat) = shop_of(w), [w.person(n, ["coffee"], funds=300.0) for n in ("ann", "bob", "cat")]
        await w.up()
        for a, b in ((ann, bob), (bob, cat)):
            assert await b.accept_invite(a.invite())
            await b.share_card()
        old = await shop.produce("coffee")
        first = verify_offer(old)
        assert await ann.forward(cand(shop.offer_of_sku[first["sku"]][0], "friend")) == 1

        async def cut():
            clock.get_clock().advance(9 * 3600)
            assert await shop.markdown("coffee") == 1
            tok, o = shop.offer_of_sku[first["sku"]]
            for p in (ann, bob, cat):
                p.store.add(tok)
            return o
        second = await cut()
        (got,) = [bob.as_on_sale_now(c) for c in bob.queue]
        assert got.offer == second and got.endorsers == [ann.did] and got.source == "friend"
        assert bob.as_on_sale_now(got) is got and await bob.forward(got) == 1
        third = await cut()
        assert verify_offer(cat.queue[0].token) == first and third["price"]["amount"] < second["price"]["amount"] < first["price"]["amount"]
        cat.profile.add_need(text="coffee", kind=PHYSICAL, category="coffee", max_price=40.0)
        shop.sku_of_offer.clear()                                           # (as after a restart from an older snapshot)
        shop.sku_of_offer[third["offerId"]] = first["sku"]
        rep = await cat.step()
        (deal,) = rep["purchases"]
        assert deal["status"] == "completed" and deal["offerId"] == third["offerId"] and deal["amount"] <= third["price"]["amount"]
        assert deal["referrers"] == 2 and w.bank.balances[ann.did] > 0 and w.bank.balances[bob.did] > 0
        # somebody who has not heard of the cuts asks for the first offer, and gets it at today's price
        rep = await bob.buy(cand(old), reservation=40.0)
        assert rep["status"] == "completed" and rep["amount"] <= third["price"]["amount"]
        # and what ann liked is recommended to a friend who asks as what it is now
        ann.memory.record("reaction", offerId=first["offerId"], signal=0.9)
        (item,) = ann.answer_friend_query({"by": bob.did, "need": {"category": "coffee", "kind": PHYSICAL}})
        assert endorsement_chain(item["endorsement"])["offer"] == third
    run(scenario)


def test_one_author_cannot_fill_the_store_and_a_flood_pushes_out_the_flood():
    s = ObjectStore()
    s.per_author["offer"], s.per_topic["offer"], s.per_kind["offer"] = 3, 10, 25
    friend = KeyPair.from_seed("friend").did
    s.known = lambda did: did == friend
    mine = [offer("friend", title=f"kept {i}") for i in range(5)]
    assert s.add_many(mine) == 5                              # an author this agent deals with is not cut short
    for i in range(6):
        clock.get_clock().advance(1)
        s.add(offer("shop", title=f"n{i}"))
    assert [s.offers[k][1]["title"] for k in s.offers_by_producer[KeyPair.from_seed("shop").did]] == ["n3", "n4", "n5"]
    for i in range(60):                                       # sixty invented sellers
        clock.get_clock().advance(1)
        s.add(offer(f"sybil{i}", title="junk"))
    assert s.count("offer") <= 10 + 5 and all(verify_offer(t)["offerId"] in s.offers for t in mine)
    # what is full says from which date on it takes more; older things are not even considered
    floor = s.floors[("coffee", "offer")]
    assert floor > 0 and s.add(offer("sybil99")) is not None
    late = ObjectStore()
    late.per_topic["offer"] = 2
    toks = []
    for i in range(4):
        clock.get_clock().advance(1)
        toks.append(offer(f"m{i}"))
    assert late.add_many(reversed(toks)) == 2 and len(late.offers) == 2       # newest first: the older ones find it full
    for i in range(30):                                       # across topics the table as a whole is bounded too
        s.add(offer(f"wide{i}", category=f"c{i}"))
    assert s.count("offer") <= 25 and all(verify_offer(t)["offerId"] in s.offers for t in mine)


NOW = 1_790_000_000.0
BAD = {
    "intent": (lambda **kw: {"type": "agora.intent", "consumer": KeyPair.from_seed("m").did, "consumerUrl": "http://x", "text": "t",
                             "kind": PHYSICAL, "category": "coffee", "maxPrice": 5.0, "quantity": 1, "region": "SG",
                             "createdAt": NOW, "expiresAt": NOW + 3600, **kw}, "intentId", verify_intent,
               [{"maxPrice": "cheap"}, {"maxPrice": -1}, {"expiresAt": "never"}, {"expiresAt": NOW + 400 * DAY},
                {"createdAt": NOW + DAY}, {"category": ["coffee"]}, {"quantity": 0}, {"quantity": 1.5}, {"text": "x" * 5000},
                {"region": 7}, {"consumerUrl": None}]),
    "interest": (lambda **kw: {"type": "agora.interest", "agent": KeyPair.from_seed("m").did, "agentUrl": "http://x",
                               "kinds": [PHYSICAL], "categories": {"coffee": 0.8}, "avoid": [], "priceMax": {}, "maxPerDay": 3,
                               "region": None, "disclosure": "public", "maxQuantity": 1, "issuedAt": NOW, "expiresAt": NOW + 3600,
                               **kw}, "cardId", verify_interest_card,
                 [{"categories": ["coffee"]}, {"categories": {"coffee": "much"}}, {"categories": {"coffee": 7}},
                  {"categories": {f"c{i}": 0.5 for i in range(99)}}, {"avoid": None}, {"priceMax": {"coffee": None}},
                  {"maxPerDay": -1}, {"disclosure": "secret"}, {"infoPriceMax": "x"}, {"kinds": "physical"}]),
    "capability": (lambda **kw: {"type": "agora.capability", "agent": KeyPair.from_seed("m").did, "agentUrl": "http://x",
                                 "categories": {"coffee": {"kind": PHYSICAL, "priceFrom": 1.0, "leadDays": 3, "madeToOrder": True,
                                                           "minQuantity": 1}}, "regions": [], "issuedAt": NOW,
                                 "expiresAt": NOW + 3600, **kw}, "capId", verify_capability_card,
                   [{"categories": {"coffee": None}}, {"categories": {"coffee": {"kind": "magic", "priceFrom": 1.0, "minQuantity": 1}}},
                    {"categories": {"coffee": {"kind": PHYSICAL, "priceFrom": "1", "minQuantity": 1}}}, {"regions": "SG"},
                    {"issuedAt": None}]),
}


@pytest.mark.parametrize("kind", sorted(BAD))
def test_a_signature_on_nonsense_is_still_nonsense(kind):
    """One field of the wrong type, compared with a number, would end the reader's whole tick, every tick."""
    make, id_field, verify, wrong = BAD[kind]
    key = KeyPair.from_seed("m")
    assert verify(make_signed(kind, make(), key, id_field)) and ObjectStore().add(make_signed(kind, make(), key, id_field))
    for kw in wrong:
        token = make_signed(kind, make(**kw), key, id_field)
        with pytest.raises(ProtocolError):
            verify(token)
        s = ObjectStore()
        assert s.add(token) is None and s.refused == 1


def test_offers_labels_and_feedback_have_their_fields_checked_too():
    key = KeyPair.from_seed("m")
    good = {"type": "agora.offer", "producer": key.did, "producerUrl": "http://x", "kind": PHYSICAL, "title": "t",
            "description": "", "category": "coffee", "tags": [], "price": {"amount": 1.0, "currency": "USD"},
            "referral": {"bps": 0, "maxDepth": 0}, "createdAt": NOW, "expiresAt": NOW + 60, "inventory": 1,
            "shipping": {"regions": ["SG"], "days": 3}}
    verify_offer(make_signed("offer", good, key, "offerId"))
    for kw in ({"category": 3}, {"title": None}, {"tags": "a"}, {"shipping": {}}, {"shipping": None}, {"producerUrl": ""},
               {"createdAt": NOW + DAY, "expiresAt": NOW + 2 * DAY}, {"expiresAt": NOW + 4000 * DAY}, {"about": "me"}):
        with pytest.raises(ProtocolError):
            verify_offer(make_signed("offer", {**good, **kw}, key, "offerId"))
    lab = make_label(key, subject="x", subject_type="agent", label="fraud", severity=0.9, evidence=[])
    assert ObjectStore().add(lab)
    for kw in ({"severity": 9}, {"severity": "high"}, {"subject": None}, {"exp": NOW + 9999 * DAY}):
        bad = {"type": "agora.label", "labeler": key.did, "subject": "x", "subjectType": "agent", "label": "fraud", "severity": 0.9,
               "evidence": [], "at": NOW, "exp": NOW + DAY, **kw}
        assert ObjectStore().add(make_signed("label", bad, key, "labelId")) is None
    fb = {"type": "agora.feedback", "from": key.did, "to": "me", "offerId": "o", "decision": "reject", "reasons": ["off-topic"], "at": NOW}
    verify_feedback(make_signed("feedback", fb, key), to="me")
    for kw in ({"reasons": "off-topic"}, {"reasons": ["because"]}, {"decision": "maybe"}, {"offerId": None}):
        with pytest.raises(ProtocolError):
            verify_feedback(make_signed("feedback", {**fb, **kw}, key), to="me")
    make_feedback(key, to="me", offer_id="o", decision="reject", reasons=["need-closed"])


def test_what_another_agent_says_it_wants_is_read_with_care():
    assert read_want("junk") == read_want({"topics": 7}) == (frozenset(), read_want({})[1])
    assert read_want({"topics": "*"})[0] is None
    assert read_want({"topics": ["a", 3, "x" * 999], "kinds": ["offer", "secrets"]}) == (frozenset({"a"}), frozenset({"offer"}))
    assert read_floors({"since": [["a", "offer", 5], ["a", "offer"], "x", ["b", 3, 4]]}) == {("a", "offer"): 5.0}
    assert read_shares({"shares": [["a", "sellers", 2, 3], ["b", "sellers", 0, 0], ["c", "buyers", 99, 1], ["d", "buyers", True, 0], "x", ["e", 1]]}) == {("a", "sellers"): (2, 3)} and read_shares({"shares": 7}) == read_shares(None) == {}
    for junk in ({"have": "%%%"}, {}, {"have": None}, {"sieve": 5}, {"sieve": {"salt": "x", "bits": "AAAA"}}, {"sieve": {"salt": 1, "bits": ""}}, {"sieve": {"salt": -1, "bits": "AAAA"}}):
        assert not Known(junk).among([b"12345678"]).any()


# --------------------------------------------------------------------------- the exchange


class Carrier(AgoraAgent):
    """An agent that only carries certain topics."""

    def __init__(self, name, topics, **kw):
        super().__init__(name, **kw)
        self.carry = topics


def pair(w, a=("coffee",), b=("coffee",)):
    out = []
    for name, topics in (("a", a), ("b", b)):
        n = Carrier(name, None if topics is None else set(topics), port=next(w.port), **w.kw)
        w.agents.append(n)
        out.append(n)
    return out


def test_an_exchange_sends_only_what_is_wanted_and_missing_both_ways():
    async def scenario(w):
        a, b = pair(w, ("coffee", "books"), ("coffee",))
        await w.up()
        shared = offer("s")
        await a.ingest([shared, offer("a1"), offer("a2", "books")])
        await b.ingest([shared, offer("b1"), offer("b2"), offer("b3", "tea")])
        peer_b = a.peers[b.did]
        assert await a.compare_notes(peer_b) == 2                       # b1, b2: not the shared one, not tea
        assert b.store.count("offer") == 5 and all(p["category"] != "books" for _, p in b.store.offers.values())
        sent = a.client.bytes_sent + a.client.bytes_received
        assert await a.compare_notes(peer_b) == 0                       # nothing new: nothing but names goes over
        assert a.client.bytes_sent + a.client.bytes_received - sent < 4000
        # what is pushed at an agent without being on its topics is not kept
        assert await b.take_gossip([offer("x", "books"), offer("y")]) == 1
        everything, _ = pair(w, None, ())
        w.net.register(everything.base_url, everything.app)
        await everything.bootstrap([a.base_url, b.base_url])
        for p in list(everything.peers.values()):
            await everything.compare_notes(p)
        assert everything.store.count("offer") == 7                     # all there is, on every topic
    run(scenario)


def test_cards_that_are_not_public_do_not_travel():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        await a.ingest([card("open"), card("closed", disclosure="subscribers")])
        await b.compare_notes(b.peers[a.did])
        assert [p["agent"] for p in b.store.cards(clock.now())] == [KeyPair.from_seed("open").did]
        got = b.status_data(await b.send(a.rpc_url, {"type": "agora.find", "topics": ["coffee"]}), "agora.found")
        assert "objects" not in got and "packed" not in got             # find: offers and capability cards, nothing about people
    run(scenario)


def test_a_full_topic_takes_only_what_is_newer():
    async def scenario(w):
        a, b = pair(w)
        a.store.per_topic["offer"] = 5
        await w.up()
        for i in range(12):
            clock.get_clock().advance(1)
            await b.ingest([offer(f"m{i}")])
        await a.compare_notes(a.peers[b.did])
        assert a.store.count("offer") == 5
        received = a.count("gossip_objects_received")
        await a.compare_notes(a.peers[b.did])
        assert a.count("gossip_objects_received") == received           # b does not send the older ones again and again
        clock.get_clock().advance(1)
        await b.ingest([offer("new")])
        assert await a.compare_notes(a.peers[b.did]) == 1
    run(scenario)


def test_a_peer_that_hands_on_invalid_objects_or_cannot_be_reached_is_dropped():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        b.store.missing_from = lambda *x, **k: ["junk1", "junk2", "junk3"]
        await a.compare_notes(a.peers[b.did])
        assert b.did not in a.peers and a.metrics.counters["peers_dropped_invalid"] == 1
        c, _ = pair(w)
        w.net.register(c.base_url, c.app)
        await a.bootstrap([c.base_url])
        del w.net._apps[c.base_url.removeprefix("http://")]
        for _ in range(3):
            assert await a.compare_notes(a.peers[c.did]) == 0
        assert c.did not in a.peers and w.bank.did in a.peers
    run(scenario)


def test_introductions_are_hints_and_neither_peers_nor_hints_grow_without_limit():
    async def scenario(w):
        a, b = pair(w)
        await w.up()
        a.hear_of([{"base": f"http://nowhere:{i}", "topics": "*"} for i in range(40)] + ["junk", None, {"base": 5}])
        assert len(a.hints) <= 40 and all(p.base_url in {x.base_url for x in w.agents} for p in a.peers.values())
        await a.meet()                                                  # reads the cards of two of them: nobody there
        assert len(a.hints) <= 38 and len(a.peers) == len(w.agents) - 1
        for i in range(3000):
            a.hear_of([{"base": f"http://h{i}:1", "topics": ["coffee"]}])
        assert len(a.hints) <= 2000
        # an unsigned message cannot change what we know of a peer from our own exchanges with it
        await a.compare_notes(a.peers[b.did])
        await a.on_gossip(None, {"from": b.did, "base": "http://evil:1", "want": {"topics": []}}, None)
        assert a.peers[b.did].topics == frozenset({"coffee"})
        a.max_peers = 3
        for n in range(8):
            c = Carrier(f"c{n}", {"coffee"} if n % 2 else {"tea"}, port=next(w.port), **w.kw)
            w.net.register(c.base_url, c.app)
            await a.bootstrap([c.base_url])
        assert sum(1 for p in a.peers.values() if not p.pinned) <= 3
    run(scenario)


def test_someone_who_needs_a_thing_it_never_carried_finds_a_seller():
    async def scenario(w):
        shop = shop_of(w)
        others = [Carrier(f"o{i}", {"coffee"}, port=next(w.port), **w.kw) for i in range(2)]
        w.agents += others
        alice = w.person("alice", ["books"], explore=False)
        await w.up()
        tok = await shop.produce("coffee")
        for o in others:
            await o.ingest([tok])
        del alice.peers[shop.did]                                       # she has never heard of this shop
        await alice.gossip_round()
        assert alice.store.offers == {}
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        assert "coffee" in alice.topics()                               # from now on she carries it as well
        assert (await alice.step())["purchases"][0]["status"] == "completed" and need.status == "satisfied"
        assert alice.metrics.counters["finds"] == 1
    run(scenario)


def test_topics_follow_the_disclosure_level():
    async def scenario(w):
        roaster, alice = w.maker("roaster"), w.person("alice", ["coffee"])
        roaster.buyer.profile.trade = True                              # it buys for its own production
        carol, bob = w.person("carol", ["coffee"], disclosure="subscribers"), w.person("bob", ["coffee"], disclosure="private")
        await w.up()
        assert roaster.topics() == {"coffee", topic("raw:coffee", True)}
        assert bob.topics() is None                                     # everything, which says nothing
        for p in (alice, carol):
            p.known_topics.update(dict.fromkeys([f"t{i}" for i in range(20)] + ["trade/raw:coffee"]))
        assert {t for t in alice.topics() if not t.startswith("labels:")} - {"coffee"} <= {f"t{i}" for i in range(20)}
        assert len(alice.topics()) == 2                                 # coffee, and one unfamiliar category a day
        first = carol.topics()
        carol.known_topics.update(dict.fromkeys([f"new{i}" for i in range(50)]))
        clock.get_clock().advance(5 * DAY)
        later = carol.topics()
        assert len(set(carol.decoys)) == 3 and set(carol.decoys) <= first & later       # decoys that changed would show
        assert "coffee" in first & later and not any(t.startswith("trade/") for t in later)
    run(scenario)


# --------------------------------------------------------------------------- the escrow's word, and who reads settlements


def test_an_escrows_record_stands_in_for_the_settlements():
    async def scenario(w):
        shop, alice, bob = shop_of(w), w.person("alice", ["coffee"]), w.person("bob", ["coffee"])
        await w.up()
        tok = await shop.produce("coffee")
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
        assert bob.store.settlements == {} and bob.store.merchant_stats(shop.did)["buyers"] == 0
        blank = shop_of(w, "blank")
        w.net.register(blank.base_url, blank.app)
        new = await blank.produce("coffee")
        said = await bob.skills.call(bob, "trust", items=[cand(tok), cand(new)])
        t = said[shop.did]
        assert bob.store.merchant_stats(shop.did)["buyers"] == 1 and bob.store.settlements == {} and t > said[blank.did]
        asked = bob.metrics.counters["records_asked"]
        await bob.skills.call(bob, "trust", items=[cand(tok)])          # not asked again within the same few hours
        assert bob.metrics.counters["records_asked"] == asked
        alice.principal.quality[shop.did] = 0.0
        tok2 = await shop.produce("coffee")
        assert (await alice.buy(cand(tok2), reservation=40))["status"] == "refunded"
        clock.get_clock().advance(4 * 3600)
        assert (await bob.skills.call(bob, "trust", items=[cand(tok)]))[shop.did] < t    # a refund the seller cannot hide
        assert bob.store.merchant_stats(shop.did)["refunds"] == 1
    run(scenario)


def test_a_record_counts_only_from_the_escrow_that_was_asked_and_is_trusted():
    good, other = KeyPair.from_seed("escrow"), KeyPair.from_seed("elsewhere")
    row = {"sales": 5, "buyers": 4, "refunds": 0, "complaints": 0, "gmv": 99.0}
    s = ObjectStore({good.did})
    assert not s.add_record(make_record(other, {"m": row}))             # not one this agent pays through
    assert not s.add_record(make_record(good, {"m": row}), escrow=other.did)
    assert not s.add_record("junk") and s.merchant_stats("m")["buyers"] == 0
    assert s.add_record(make_record(good, {"m": row}), escrow=good.did) and s.merchant_stats("m")["buyers"] == 4
    clock.get_clock().advance(10)
    newer = make_record(good, {"m": {**row, "refunds": 3}})
    assert s.add_record(newer) and s.merchant_stats("m")["refunds"] == 3
    for bad in ({**row, "sales": -1}, {**row, "buyers": 9}, {**row, "gmv": "much"}, {**row, "complaints": 5}, {"sales": 1}):
        with pytest.raises(ProtocolError):
            verify_record(make_record(good, {"m": bad}))


def test_a_labeler_reads_the_escrows_page_by_page_and_renews_its_labels():
    async def scenario(w):
        lab = LabelerAgent("lab", port=next(w.port), min_refunds=1, refund_rate=0.3, trusted_escrows=w.trusted, **w.kw)
        w.agents.append(lab)
        shop, alice = shop_of(w, inventory=30), w.person("alice", ["coffee"], funds=5000.0)
        alice.principal.quality[shop.did] = 0.0
        await w.up()
        tok = await shop.produce("coffee")
        for _ in range(3):
            assert (await alice.buy(cand(tok), reservation=40))["status"] == "refunded"
        assert lab.store.settlements == {}
        labels = await lab.analyze()
        assert len(labels) == 1 and len(lab.store.settlements) == 3 and lab._read_upto == {w.escrow.did: 3}
        assert await lab.analyze() == []                                # nothing new to read, nothing new to say
        page = lab.status_data(await lab.send(w.escrow.rpc_url, {"type": "agora.escrow.closed", "after": 1}))
        assert len(page["settlements"]) == 2 and page["next"] == 3 and page["more"] is False
        alice.labelers = {lab.did}
        assert label_topic(lab.did) in alice.topics() and label_topic(lab.did) in lab.topics()
        await alice.compare_notes(alice.peers[lab.did])
        assert len(alice.store.labels_for(shop.did, {lab.did}, clock.now())) == 1
        clock.get_clock().advance(21 * DAY)
        assert len(await lab.analyze()) == 1                            # a label lives a month: renewed while its reasons last
    run(scenario)


def test_an_escrow_pays_out_in_the_currency_of_the_order():
    async def scenario(w):
        orders = []

        async def send(url, data, **kw):
            orders.extend(data["orders"])
            return {"message": {"parts": [{"data": {"type": "agora.transfer.receipts", "receipts": []}}]}}
        w.escrow.send = send
        await EscrowAgent._pay(w.escrow, [("x", 5.0, "merchant")], "ref", "EUR")
        body = json.loads(base64.urlsafe_b64decode(orders[0].split(".")[1] + "=="))
        assert body["currency"] == "EUR"
    run(scenario)


# Everything in a long-running agent that grows with the strangers it meets, and where it stops.
LIMITS = {"_strikes": 4096, "sent": 500, "_seen": 60_000, "consumer_stats": 5000, "decision_log": 1000, "proposed": 2000,
          "_feedback_from": 2000, "_finished": 2000, "tasks": 2000, "listings": 700, "offer_of_sku": 700, "sku_of_offer": 1600,
          "_seen_nonces": 4097, "hints": 2000, "known_topics": 1000, "producers": 3000, "producer_urls": 6000,
          "decided": 20_000, "unsafe": 20_000, "bought": 20_000, "first_seen": 6000, "inbox": 300, "history": 1000,
          "examples": 400, "events": 400, "records": 3000, "answered_intents": 500, "shown": 8192, "needs": 300,
          "_was": 5000, "approached": 2000, "offers": 2100}   # (one per listing while it is valid; what others send has the store's own limits)


def test_what_can_grow_stops_at_its_limit():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        await shop.produce("coffee")
        live = next(iter(shop.sku_of_offer))
        for i in range(9000):
            did = f"did:{i}"
            alice._strike(did)
            alice.memory.producers[did]["proposed"] += 1
            alice.producer_urls[did] = "u"
            alice.history.append(([], "click"))
            shop.proposed.add((did, live if i == 0 else f"o{i}"))
            shop._feedback_from.add((did, f"o{i}", "reject"))
            shop.consumer_stats[(did, "coffee")]["accept"] += 1
            shop.sent[(did, i)] += 1
            shop.answered_intents.add(f"i{i}")
            shop.sku_of_offer[f"o{i}"] = "gone"
            if i < 700:
                alice.profile.add_need(text="t", kind=PHYSICAL, category="tea", max_price=1.0).status = "satisfied"
        alice.memory.producers["did:7"]["bought_ok"] = 1
        for i in range(25_000):
            alice.memory.decided.add(f"o{i}")
        shop.housekeeping()
        alice.housekeeping()
        assert len(alice._strikes) <= 4096 and len(alice.memory.producers) <= 3000 and len(alice.producer_urls) <= 6000
        assert len(alice.history) == 1000 and len(alice.memory.decided) <= 20_000 and "o24999" in alice.memory.decided
        assert len(alice.profile.needs) <= 300 and alice.memory.producers["did:7"]["bought_ok"] == 1
        assert shop.proposed == {("did:0", live)} and shop._feedback_from == set() and shop.answered_intents == set()
        assert len(shop.consumer_stats) == 0 and len(shop.sent) <= 1 and set(shop.sku_of_offer) == {live}
    run(scenario)


def test_goods_that_did_not_sell_in_a_week_are_offered_again():
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"])
        await w.up()
        first = verify_offer(await shop.produce("coffee"))
        shop.brain.make = False
        clock.get_clock().advance(7 * DAY + 60)
        assert shop.active_offer_tokens() == []                         # v0.3 left twenty units on the shelf for ever
        await shop.step()
        (tok, again), = shop.active_offer_tokens()
        assert again["offerId"] != first["offerId"] and again["sku"] == first["sku"]
        assert (await alice.buy(cand(tok), reservation=40))["status"] == "completed"
        assert shop.unsold_units("coffee") == 19
    run(scenario)


def test_an_agent_that_runs_for_months_does_not_grow():
    """A year of ticks with a churn of strangers: what a node holds levels off."""
    async def scenario(w):
        shop, alice = shop_of(w), w.person("alice", ["coffee"], funds=1e6)
        await w.up()
        sizes = []
        for week in range(52):
            for k in range(4):
                who = f"w{week}k{k}"
                await shop.ingest([card(who), make_intent(KeyPair.from_seed(who), consumer_url="http://127.0.0.1:1/a2a", text="t",
                                                          kind=INFORMATION, category="coffee", max_price=1.0)])
                await alice.ingest([offer(who, title=f"beans {week}/{k}"), make_capability_card(
                    KeyPair.from_seed(who), agent_url="http://127.0.0.1:1/a2a", categories={"coffee": {"kind": PHYSICAL, "priceFrom": 1.0}})])
                alice._strike(f"did:{who}")
            await shop.publish_capabilities()
            await alice.share_card()
            if week % 4 == 0:
                shop.make_listing and await shop.produce("coffee")
            await shop.step()
            await alice.step()
            clock.get_clock().advance(7 * DAY)
            sizes.append({f"{a.name}.{where}.{k}": len(v) for a in (shop, alice) for where, o in (
                ("agent", a), ("store", a.store), ("server", a.server), ("memory", a.memory), ("client", a.client))
                for k, v in vars(o).items() if hasattr(v, "__len__") and not isinstance(v, (str, bytes))})
        # what still grows after half a year grows for ever, unless it has a limit it has not reached yet
        grown = {k.split(".", 2)[2] for k in sizes[51] if sizes[51][k] > 1.3 * sizes[25][k] + 5}
        assert grown <= set(LIMITS), grown - set(LIMITS)
    run(scenario)


def test_supplies_for_makers_travel_among_makers():
    async def scenario(w):
        farm, roaster, alice = supplier(w), w.maker("roaster"), w.person("alice", ["coffee"], explore=False)
        roaster.buyer.profile.trade = True
        await w.up()
        farm.capabilities["raw:coffee"]["trade"] = True
        await farm.produce("raw:coffee")
        await farm.publish_capabilities()
        await w.gossip()
        assert roaster.store.count("offer") == 1 and roaster.store.count("capability") == 1
        assert alice.store.count("offer") == 0 and alice.store.count("capability") == 0
    run(scenario)


if __name__ == "__main__":
    asyncio.run(asyncio.sleep(0))
