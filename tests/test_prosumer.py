"""v0.3: an agent with both drives, and what that makes possible.

Covered here, over the in-memory transport (same A2A bytes as HTTP):
  * one identity sells and buys; a signed request is answered once by both drives; no self-dealing;
  * production consumes inputs, a shortage becomes a need, a purchase restocks (a supply chain of agents);
  * wholesale lots are neither sold nor pitched to someone who buys one;
  * a capability card lets a buyer find a producer whose shelf is empty;
  * a reviewer buys a sample, publishes a test report with proof of purchase, and earns the referral fee
    when its reader buys; staged, self-written and unproven reports are not counted;
  * the buyer asks several sellers for a price; a quote or an accept holds no stock;
  * a seller with unsold stock marks it down and offers it again instead of making more;
  * the escrow refuses an order outside the principal's mandate even if the seller waves it through.
"""

import asyncio
import random

import pytest

from agora import clock
from agora.agents import merchant as merchant_module
from agora.agents.base import Peer
from agora.agents.consumer import ConsumerAgent, Reaction
from agora.agents.infra import BankAgent, EscrowAgent, LogisticsAgent
from agora.agents.merchant import Listing, MerchantAgent
from agora.agents.prosumer import ProsumerAgent
from agora.crypto import KeyPair
from agora.mind.consumer_brain import ConsumerRuleBrain
from agora.mind.producer_brain import ProducerRuleBrain
from agora.mind.profile import UserProfile
from agora.net import MemoryNetwork
from agora.protocol.mandates import checkout_mandate
from agora.protocol.schema import (INFORMATION, PHYSICAL, ProtocolError, make_capability_card, make_offer,
                                   verify_capability_card, verify_offer)
from agora.protocol.store import ObjectStore
from agora.ranking.pipeline import Candidate
from agora.skills.market import UNTESTED_Q, evidence_view, signed_query

RAW = "raw:coffee"


class Owner:
    """A principal: a person (likes things) or a business (buys what production needs, browses nothing)."""

    def __init__(self, name, likes=(), quality=None):
        self.key, self.likes, self.quality = KeyPair.from_seed(f"principal:{name}"), set(likes), quality or {}

    def react(self, offer, visibility):
        if offer["category"] in self.likes:
            return Reaction(actions={"click", "dwell", "favorite"}, dwell_time=90.0)
        return Reaction(actions={"not_dwelled"})

    def inspect(self, offer):
        q = self.quality.get(offer["producer"], 0.75)
        return q >= 0.2, max(1, min(5, round(1 + 4 * q)))


def peer(a):
    return Peer(a.did, a.base_url, a.rpc_url, a.roles(), a.name)


def goods(category, *, inventory=20, min_quantity=1, regions=("SG",), cost=None):
    n = iter(range(10_000))

    def make(cat, paid, price):
        i = next(n)
        return Listing(sku=f"{cat}-{i}", kind=PHYSICAL, title=f"{cat} item {i}", description=f"good {cat}",
                       category=cat, tags=[cat], list_price=price, cost=price * 0.5 if cost is None else cost,
                       inventory=inventory,
                       ship_regions=list(regions), min_quantity=min_quantity)
    return make


class Net:
    def __init__(self):
        clock.set_clock(clock.VirtualClock())
        self.net = MemoryNetwork()
        self.kw = {"http": self.net.client()}
        self.port = iter(range(32000, 32200))
        self.bank = BankAgent("bank", port=next(self.port), **self.kw)
        self.carrier = LogisticsAgent("carrier", port=next(self.port), **self.kw)
        self.escrow = EscrowAgent("escrow", port=next(self.port), fee_bps=100, bank=peer(self.bank),
                                  carriers={self.carrier.did}, **self.kw)
        self.trusted = {self.escrow.did}
        self.agents = [self.bank, self.carrier, self.escrow]

    def _base(self):
        return dict(port=next(self.port), trusted_escrows=self.trusted, **self.kw)

    def _sell(self, caps, **extra):
        return {**dict(escrows=[peer(self.escrow)], logistics=peer(self.carrier), referral_bps=500,
                       capabilities=caps, brain=ProducerRuleBrain(seed=1), regions=["SG"]), **extra}

    def _buy(self, owner, profile, **extra):
        return {**dict(principal=owner, principal_key=owner.key, profile=profile, bank=peer(self.bank),
                       escrows=[peer(self.escrow)], logistics=peer(self.carrier), labelers=set(),
                       brain=ConsumerRuleBrain(explore_rate=0.0)), **extra}

    def seller(self, name, caps, factory, **extra):
        m = MerchantAgent(name, **self._sell(caps, **extra), **self._base())
        m.make_listing = factory
        self.agents.append(m)
        return m

    def person(self, name, likes=(), funds=300.0, reviewers=(), **prof_kw):
        owner = Owner(name, likes)
        prof = UserProfile(likes={c: 0.8 for c in likes}, stated_likes=set(likes), price_max={"coffee": 40.0},
                           region="SG", attention_per_tick=4, **prof_kw)
        c = ConsumerAgent(name, **self._buy(owner, prof, reviewers=set(reviewers)), **self._base())
        self.bank.open_account(c.principal_did, funds)
        self.agents.append(c)
        return c

    def maker(self, name, *, stock=0, funds=2000.0, quality=None):
        """Sells coffee; each unit takes one unit of RAW, which it has to buy."""
        owner = Owner(name, quality=quality)
        prof = UserProfile(likes={RAW: 0.9}, stated_likes={RAW}, price_max={RAW: 12.0}, region="SG", max_quantity=60,
                           explore=False, use_evidence=False, attention_per_tick=2)
        caps = {"coffee": {"kind": PHYSICAL, "unit_cost": 7.0, "base_price": 30.0, "inputs": {RAW: 1},
                           "input_price": {RAW: 8.0}}}
        node = ProsumerAgent(
            name, sell=self._sell(caps),
            buy=self._buy(owner, prof, max_item_price=20.0, max_order_amount=800.0, budget=5000.0,
                          checkout_items=[{"kind": PHYSICAL, "category": RAW, "maxQuantity": 60}]),
            inputs={RAW: {"kind": PHYSICAL, "lot": 40, "reorder_point": 10, "text": "green coffee beans"}},
            **self._base())
        node.seller.make_listing = goods("coffee")
        node.seller.stock[RAW] = stock
        self.bank.open_account(node.buyer.principal_did, funds)
        self.agents.append(node)
        return node

    def lab(self, name, scores, funds=500.0):
        """Buys samples and publishes what it measured (``scores``: producer DID -> score)."""
        owner = Owner(name)
        prof = UserProfile(region="SG", explore=False, use_evidence=False, compare_quotes=False, attention_per_tick=0,
                           disclosure="private")
        caps = {"coffee": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 0.0, "advises": True}}

        async def write_report(node, candidate, outcome, need):
            if need.purpose == "sample" and outcome["status"] == "completed":
                await node.seller.publish_report(sample=candidate.offer, score=scores[candidate.producer],
                                                 settlement=outcome["settlement"])

        node = ProsumerAgent(name, sell=self._sell(caps, brain=ProducerRuleBrain(seed=2, make=False)),
                             buy=self._buy(owner, prof), purchase_hook=write_report, **self._base())
        self.bank.open_account(node.buyer.principal_did, funds)
        self.agents.append(node)
        return node

    async def up(self):
        for a in self.agents:
            self.net.register(a.base_url, a.app)
        for a in self.agents:
            await a.bootstrap([x.base_url for x in self.agents if x is not a])

    async def gossip(self, rounds=2):
        for _ in range(rounds):
            for a in self.agents:
                await a.gossip_round(fanout=len(self.agents))


def run(scenario):
    async def wrapper():
        try:
            await scenario(Net())
        finally:
            clock.set_clock(clock.Clock())
    asyncio.run(wrapper())


class Dice(random.Random):
    """A brain's dice with the chance taken out: every coin toss says yes, every estimate is its mean."""

    def random(self):
        return 0.0

    def betavariate(self, alpha, beta):
        return alpha / (alpha + beta)


def supplier(w, name="farm", price=8.0):
    return w.seller(name, {RAW: {"kind": PHYSICAL, "unit_cost": price * 0.6, "base_price": price, "min_quantity": 30}},
                    goods(RAW, inventory=500, min_quantity=30))


# --------------------------------------------------------------------------- one identity, two drives


def test_one_identity_sells_and_buys_and_never_deals_with_itself():
    async def scenario(w):
        farm, roaster, alice = supplier(w), w.maker("roaster", stock=40), w.person("alice", ["coffee"])
        await w.up()
        assert roaster.seller.did == roaster.buyer.did == roaster.did            # one identity
        assert roaster.roles() == ["producer", "consumer"] and peer(roaster).rpc_url == roaster.buyer.rpc_url
        assert roaster.seller.store is roaster.buyer.store is roaster.store      # one view of the network

        # the same endpoint takes an order (sell drive) and a proposal (buy drive)
        tok = await roaster.seller.produce("coffee")
        offer = verify_offer(tok)
        deal = await alice.buy(Candidate(offer["offerId"], tok, offer, "search"), reservation=40)
        assert deal["status"] == "completed"
        lot = await farm.produce(RAW)
        await farm.ingest([await roaster.buyer.share_card()])
        await farm.propose(roaster.did, roaster.rpc_url, lot, verify_offer(lot), pitch="beans")
        assert [c.offer["category"] for c in roaster.buyer.queue] == [RAW]

        # its own card and its own offers are in its store, yet it neither pitches to itself nor shops with itself
        await roaster.buyer.share_card()
        roaster.seller.capabilities[RAW] = {"kind": PHYSICAL, "unit_cost": 1.0, "base_price": 5.0}
        demand = await roaster.seller.skills.call(roaster.seller, "demand_scan")
        assert roaster.did not in demand[RAW]["audience"]
        need = roaster.buyer.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        found = await roaster.buyer.skills.call(roaster.buyer, "search_local", need=need)
        assert found == []
        own = await roaster.buyer.buy(Candidate(offer["offerId"], tok, offer, "search"), reservation=40)
        assert own["status"] == "skipped"

        # sales are paid into the principal's account, the one purchases are paid from; the agent's own stays empty
        assert w.bank.balances[roaster.buyer.principal_did] > 2000.0 and w.bank.balances[roaster.did] == 0
    run(scenario)


def test_a_signed_query_is_checked_once_and_answered_by_both_drives():
    async def scenario(w):
        roaster, alice, mallory = w.maker("roaster", stock=40), w.person("alice", ["coffee"]), w.person("mallory")
        await w.up()
        await roaster.seller.produce("coffee")
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        asked = signed_query(alice, roaster.did, need, region="SG")
        res = alice.status_data(await alice.send(roaster.rpc_url, asked))
        assert res["type"] == "agora.query.reply" and len(res["items"]) == 1       # the sell drive answered
        replay = mallory.status_data(await mallory.send(roaster.rpc_url, asked))
        assert replay["type"] == "agora.error" and roaster.count("forged_or_replayed") == 1
        misaddressed = signed_query(alice, mallory.did, need, region="SG")
        assert alice.status_data(await alice.send(roaster.rpc_url, misaddressed))["type"] == "agora.error"
    run(scenario)


# --------------------------------------------------------------------------- derived demand: a supply chain


def test_a_shortage_becomes_a_need_and_the_purchase_restocks_production():
    async def scenario(w):
        farm, roaster = supplier(w), w.maker("roaster", stock=0)
        await w.up()
        await farm.produce(RAW)
        await w.gossip()

        assert await roaster.seller.produce("coffee") is None                   # no beans, no coffee
        assert roaster.seller.metrics.counters["production_blocked"] == 1
        needs = [n for n in roaster.buyer.profile.open_needs() if n.purpose == "input"]
        assert len(needs) == 1 and needs[0].category == RAW and needs[0].quantity == 40
        assert await roaster.seller.produce("coffee") is None and roaster.replenish() == 1
        assert len(roaster.buyer.profile.open_needs()) == 1                     # asked twice, ordered once
        # the ceiling leaves the coffee its margin: (30 / 1.15 - 7 processing, and a little more, which is nobody's business) per unit of beans
        assert needs[0].max_price == pytest.approx(30 / 1.15 - 7 - roaster.seller.nobody_knows("coffee"), abs=0.01)

        report = await roaster.buy_step()                                       # the buy drive goes and gets it
        deal = report["purchases"][0]
        assert deal["status"] == "completed" and deal["quantity"] == 40 and deal["purpose"] == "input"
        assert deal["amount"] == pytest.approx(40 * deal["unitPrice"]) and deal["unitPrice"] <= needs[0].max_price
        assert roaster.seller.stock[RAW] == 40 and roaster.buyer.profile.open_needs() == []
        assert roaster.seller.unit_cost("coffee") == pytest.approx(7.0 + deal["unitPrice"])

        tok = await roaster.seller.produce("coffee")                            # now it can make coffee
        assert verify_offer(tok)["inventory"] == 20 and roaster.seller.stock[RAW] == 20
        # that was its usual batch. Once it has looked at demand it makes what is missing on the shelf: nothing has
        # sold yet, so that is the smallest batch, and nothing at all if the brain is asked
        await roaster.seller.skills.call(roaster.seller, "demand_scan")
        for left in (15, 10, 5):
            assert verify_offer(await roaster.seller.produce("coffee"))["inventory"] == 5
            assert roaster.seller.stock[RAW] == left
        assert not [d for d in await roaster.seller.brain.decide(roaster.seller, {"phase": "produce"}) if d.action == "produce"]
        assert roaster.replenish() == 1                                         # under the reorder point: reorder
        assert w.bank.balances[farm.did] == pytest.approx(deal["amount"] * 0.99)  # the farm was paid, less the escrow fee
    run(scenario)


def test_a_maker_makes_what_sells_and_what_is_asked_for():
    async def scenario(w):
        roaster, alice = w.maker("roaster", stock=300), w.person("alice", ["coffee"])
        await w.up()
        s = roaster.seller
        await s.ingest([await alice.share_card()])
        await s.skills.call(s, "demand_scan")
        assert s.wanted_units("coffee") == s.min_batch == 5                     # a few to show
        await s.produce("coffee")
        assert s.unsold_units("coffee") == 5 and s.batch_size("coffee") == 5
        day = 86400.0

        def sell(n, at):   # what an order leaves behind
            s._orders[f"o{len(s._orders)}"] = {"category": "coffee", "qty": n, "at": at, "sku": "x", "fulfil": {}, "buyer": "b"}
        clock.get_clock().advance(2 * day)
        sell(8, clock.now() - day)
        assert s.sales_per_day("coffee") == 4.0                                  # 8 units in the two days it has been selling
        assert s.wanted_units("coffee") == 6 + 5 and s.batch_size("coffee") == 6 # a day and a half of that, and a few to show
        assert not s.overstocked("coffee")
        s._orders["o0"]["back"] = True                                           # they were sent back: no sale after all
        assert s.sales_per_day("coffee") == 0.0
        s._orders["o0"]["back"] = False
        clock.get_clock().advance(4 * day)                                       # nothing since
        assert s.sales_per_day("coffee") == 0.0 and s.overstocked("coffee")      # so what is there gets cheaper
        # a request on the network counts at once, before anything has been sold for it
        need = alice.profile.add_need(text="coffee for the office", kind=PHYSICAL, category="coffee", max_price=40.0, quantity=9)
        await alice.publish_intent(need)
        await w.gossip()
        await s.skills.call(s, "demand_scan")
        assert s.wanted_units("coffee") == 9 + 5 and s.batch_size("coffee") == 9
    run(scenario)


def test_wholesale_lots_are_neither_sold_nor_pitched_to_someone_who_buys_one():
    async def scenario(w):
        farm, roaster, alice = supplier(w), w.maker("roaster"), w.person("alice", [RAW])
        await w.up()
        lot = await farm.produce(RAW)
        offer = verify_offer(lot)
        assert offer["minQuantity"] == 30
        one = await alice.buy(Candidate(offer["offerId"], lot, offer, "search"), reservation=20, quantity=1)
        assert one["status"] == "rejected"                                      # below the minimum order
        # alice even lists the category, but her card says she buys two at most: the farm does not approach her
        await farm.ingest([await alice.share_card(), await roaster.buyer.share_card()])
        audience = (await farm.skills.call(farm, "demand_scan"))[RAW]["audience"]
        assert set(audience) == {roaster.did}
        # and if a lot is pushed at her anyway, her agent turns it down with a reason the seller can read
        assert not await farm.propose(alice.did, alice.rpc_url, lot, offer)
        assert alice.queue == [] and farm.feedback_stats[RAW]["min-quantity"] == 1
    run(scenario)


def test_production_inputs_are_not_shown_to_someone_who_buys_for_their_own_use():
    async def scenario(w):
        vendor = w.seller("vendor", {"data:markets": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 1.2,
                                                      "trade": True}}, None)
        vendor.make_listing = lambda cat, paid, price: Listing(
            sku="d1", kind=INFORMATION, title="[data] markets", description="tick data", category=cat, tags=["data"],
            list_price=price, content="1 2 3", teaser="ticks")
        alice = w.person("alice", ["markets"])
        await w.up()
        tok = await vendor.produce("data:markets")
        assert verify_offer(tok)["trade"] is True
        await w.gossip()
        # a dataset is an input for someone's production: her agent neither explores it nor lets a pitch through
        assert await alice.skills.call(alice, "search_local", explore=True) == []
        alice.profile.likes["data:markets"] = 0.9   # even if she listed the category, her card says she is not in the trade
        await vendor.ingest([await alice.share_card()])
        assert (await vendor.skills.call(vendor, "demand_scan"))["data:markets"]["audience"] == {}
        assert not await vendor.propose(alice.did, alice.rpc_url, tok, verify_offer(tok))
        assert vendor.feedback_stats["data:markets"]["unsolicited"] == 1 and (await alice.step())["received"] == 0
        # but if she asks for exactly that, she can have it
        alice.profile.add_need(text="markets tick data", kind=INFORMATION, category="data:markets", max_price=3.0)
        assert (await alice.step())["purchases"][0]["status"] == "completed"
    run(scenario)


# --------------------------------------------------------------------------- standing supply


def test_a_capability_card_lets_a_buyer_find_a_producer_with_an_empty_shelf():
    async def scenario(w):
        shop = w.seller("shop", {"coffee": {"kind": PHYSICAL, "unit_cost": 15.0, "base_price": 30.0}}, goods("coffee"))
        alice = w.person("alice", ["coffee"], compare_quotes=False)
        await w.up()
        need = alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        assert await alice.skills.call(alice, "query_producers", need=need) == []   # nothing on any shelf, nobody known
        card = await shop.publish_capabilities()
        assert verify_capability_card(card)["categories"]["coffee"]["madeToOrder"] is True
        await w.gossip()
        found = await alice.skills.call(alice, "query_producers", need=need)        # found by what it can make
        assert [c.producer for c in found] == [shop.did] and shop.metrics.counters["made_to_order"] == 1
        again = signed_query(alice, shop.did, alice.profile.add_need(
            text="tea", kind=PHYSICAL, category="tea", max_price=40.0))
        assert alice.status_data(await alice.send(shop.rpc_url, again))["items"] == []  # only what it said it makes
    run(scenario)


def test_a_capability_card_that_claims_everything_is_refused():
    key = KeyPair.from_seed("sprawl")
    cats = {f"cat{i}": {"kind": PHYSICAL, "priceFrom": 1.0} for i in range(13)}
    token = make_capability_card(key, agent_url="http://x/a2a", categories=cats)
    with pytest.raises(ProtocolError):
        verify_capability_card(token)
    assert ObjectStore().add(token) is None
    forever = make_capability_card(key, agent_url="http://x/a2a", categories={"a": {"kind": PHYSICAL}}, ttl_hours=24 * 30)
    assert ObjectStore().add(forever) is None
    ok = make_capability_card(key, agent_url="http://x/a2a", categories={"a": {"kind": PHYSICAL}})
    store = ObjectStore()
    assert store.add(ok) is not None and len(store.capabilities(clock.now())) == 1


def test_what_was_read_already_does_not_stand_in_the_way_of_a_request():
    """A free note that the person has seen fits the request best of all, and reading it again meets nothing. In
    v0.3 it was picked every time, and the request was never met. (Found by counting why requests stay open.)"""
    async def scenario(w):
        def media(name, price):
            return w.seller(name, {"news": {"kind": INFORMATION, "unit_cost": 0.0, "base_price": 3.0}}, lambda cat, paid, p: Listing(
                sku=f"{name}-1", kind=INFORMATION, title=f"harvest news by {name}", description="the harvest this week", category=cat,
                tags=["harvest"], list_price=price, content=f"what {name} knows", teaser="how much rain fell", min_quantity=1))
        free, paid = media("free", 0.0), media("paid", 3.0)
        alice = w.person("alice", ["news"], info_price_max=5.0)
        await w.up()
        note = verify_offer(await free.produce("news"))
        await w.gossip()
        alice.profile.add_need(text="harvest news", kind=INFORMATION, category="news", max_price=4.0)
        await alice.step()
        assert alice.profile.needs[0].satisfied_by == note["offerId"]                    # read, for nothing
        await paid.produce("news", paid=True)
        await w.gossip()
        alice.profile.add_need(text="harvest news", kind=INFORMATION, category="news", max_price=4.0)
        clock.get_clock().advance(8 * 3600)
        rep = await alice.step()
        assert [o["status"] for o in rep["purchases"]] == ["completed"] and alice.profile.needs[1].status == "satisfied"
    run(scenario)


# --------------------------------------------------------------------------- information before a purchase


def test_a_reviewer_buys_a_sample_reports_it_and_earns_the_referral_when_its_reader_buys():
    async def scenario(w):
        good, poor = w.maker("good", stock=40), w.maker("poor", stock=40)
        lab = w.lab("lab", {good.did: 0.9, poor.did: 0.3})
        alice = w.person("alice", ["coffee"], reviewers=[lab.did], compare_quotes=False)
        await w.up()
        for m in (good, poor):
            await m.seller.produce("coffee")
            await m.seller.publish_capabilities()
        await lab.seller.publish_capabilities()
        await w.gossip()

        # the reviewer needs one sample from each brand, buys them, and its sell drive publishes what it measured
        for m in (good, poor):
            lab.buyer.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0,
                                       only_producer=m.did, purpose="sample")
        report = await lab.buy_step()
        assert sorted(d["producer"] for d in report["purchases"] if d["status"] == "completed") == sorted([good.did, poor.did])
        reports = [p for _, p in lab.seller.active_offer_tokens() if p.get("about")]
        assert len(reports) == 2 and all(p["kind"] == INFORMATION and p["price"]["amount"] == 0 for p in reports)
        await w.gossip()

        # alice's agent reads the reports itself; they cost none of her attention
        view = evidence_view(alice)
        assert view[(good.did, "coffee")] == [(lab.did, 0.9)] and view[(poor.did, "coffee")] == [(lab.did, 0.3)]

        # she needs coffee: her agent asks the reviewer, weighs the test results, and buys the better brand
        alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        result = await alice.step()
        deal = result["purchases"][0]
        assert deal["status"] == "completed" and deal["producer"] == good.did
        assert deal["via"] == "review" and deal["referrers"] == 1
        # 5% of the price went to the reviewer's agent: free reports are paid for by the sales they lead to
        assert w.bank.balances[lab.did] == pytest.approx(0.05 * deal["amount"], abs=0.01)
        assert lab.seller.metrics.counters["evidence_queries"] == 1
        # alice's own experience then calibrates how much she relies on this reviewer
        assert alice.memory.labs[lab.did]["n"] == 1 and alice.memory.lab_weight(lab.did, True) > 0.6
    run(scenario)


def test_staged_self_written_and_unproven_reports_are_not_evidence():
    async def scenario(w):
        brand = w.maker("brand", stock=40)
        lab = w.lab("lab", {brand.did: 0.95})
        alice = w.person("alice", ["coffee"])
        await w.up()
        tok = await brand.seller.produce("coffee")
        offer = verify_offer(tok)
        await w.gossip()

        def report(key, url, **about):
            return make_offer(key, producer_url=url, kind=INFORMATION, title="[test] coffee", description="great",
                              category="coffee", content="x", about={"producer": brand.did, "category": "coffee",
                                                                     "score": 0.95, **about})[0]

        # 1) no proof of purchase at all
        await alice.ingest([report(lab.key, lab.rpc_url)])
        assert evidence_view(alice) == {}
        # 2) the brand rates itself, with a real settlement of someone else's purchase attached
        deal = await alice.buy(Candidate(offer["offerId"], tok, offer, "search"), reservation=40)
        await alice.ingest([report(brand.key, brand.rpc_url, settlement=deal["settlement"])])
        assert evidence_view(alice) == {}
        # 3) a third party attaches a settlement of a purchase it did not make
        await alice.ingest([report(lab.key, lab.rpc_url, settlement=deal["settlement"])])
        assert evidence_view(alice) == {}

        # 4) a report with a real purchase behind it counts, but an unknown reviewer counts for little:
        #    staging one costs only an escrow fee, so it must not move a buyer much
        lab.buyer.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0,
                                   only_producer=brand.did, purpose="sample")
        await lab.buy_step()
        await w.gossip()
        assert evidence_view(alice) == {(brand.did, "coffee"): [(lab.did, 0.95)]}
        cand = [Candidate(offer["offerId"], tok, offer, "search")]
        unknown = (await alice.skills.call(alice, "evidence", items=cand))[offer["offerId"]]["q"]
        alice.reviewers.add(lab.did)
        trusted = (await alice.skills.call(alice, "evidence", items=cand))[offer["offerId"]]["q"]
        assert UNTESTED_Q < unknown < 0.58 < 0.74 < trusted
        # 5) and a reviewer whose scores turn out far from the buyer's own experience loses its weight
        alice.memory.labs[lab.did].update(n=3, err=3 * 0.8)
        assert alice.memory.lab_weight(lab.did, True) < 0.2
    run(scenario)


# --------------------------------------------------------------------------- comparing prices; held stock


def test_the_buyer_asks_several_sellers_and_takes_the_better_deal():
    async def scenario(w):
        dear = w.seller("dear", {"coffee": {"kind": PHYSICAL, "unit_cost": 26.0, "base_price": 36.0}}, goods("coffee", cost=26.0))
        cheap = w.seller("cheap", {"coffee": {"kind": PHYSICAL, "unit_cost": 12.0, "base_price": 36.0}}, goods("coffee", cost=12.0))
        alice = w.person("alice", ["coffee"], use_evidence=False)
        await w.up()
        offers = {}
        for m in (dear, cheap):
            offers[m.did] = await m.produce("coffee")
        await w.gossip()
        alice.profile.add_need(text="coffee item", kind=PHYSICAL, category="coffee", max_price=40.0)
        result = await alice.step()
        deal = result["purchases"][0]
        # same list price, same trust: only bargaining with both reveals who can go lower
        assert deal["status"] == "completed" and deal["quotes"] == 2 and deal["producer"] == cheap.did
        assert deal["unitPrice"] < 30 and alice.metrics.counters["quotes_compared"] == 2
        assert dear.metrics.counters["walkaways"] == 1 and dear.negotiations == {}
        # nothing was held at the seller that only quoted
        assert verify_offer(offers[dear.did])["inventory"] == dear.listings[next(iter(dear.listings))].inventory == 20
    run(scenario)


def test_a_quote_or_an_accept_holds_no_stock_and_quotes_expire():
    async def scenario(w):
        shop = w.seller("shop", {"coffee": {"kind": PHYSICAL, "unit_cost": 15.0, "base_price": 30.0}}, goods("coffee"))
        alice = w.person("alice", ["coffee"], funds=0.0)                       # she cannot pay
        await w.up()
        tok = await shop.produce("coffee")
        offer = verify_offer(tok)
        listing = shop.listings[next(iter(shop.listings))]
        deal = await alice.buy(Candidate(offer["offerId"], tok, offer, "search"), reservation=40)
        assert deal["status"] == "payment_refused" and listing.inventory == 20
        # accepting costs a buyer nothing, so it takes nothing off the shelf, however often it is sent
        alice.short.clear()              # (since v0.8 an agent does not come back at once with what its bank has just refused to pay. This one does)
        neg = await alice._negotiate(Candidate(offer["offerId"], tok, offer, "search"), 40.0)
        for _ in range(5):
            await alice._step(neg, "agora.accept", checkoutMandate=checkout_mandate(alice.key, neg["checkout"]),
                              openCheckoutMandate=alice.open_checkout)
        assert listing.inventory == 20 and len(shop.negotiations) == 1
        # a negotiation nobody finishes is forgotten when its quote expires
        clock.get_clock().advance(3601)
        await shop.step()
        assert shop.negotiations == {} and shop.metrics.counters["negotiations_expired"] == 1
        # and one buyer cannot keep more than a few negotiations open with one seller: its newest replaces its oldest
        open_ = [await alice._negotiate(Candidate(offer["offerId"], tok, offer, "search"), 40.0) for _ in range(6)]
        assert [n["status"] for n in open_] == ["agreed"] * 6 and len(shop.negotiations) == shop.max_open_per_buyer
        assert set(shop.negotiations) == {n["tid"] for n in open_[-shop.max_open_per_buyer:]}
    run(scenario)


def test_a_seller_with_unsold_stock_marks_it_down_and_offers_it_again_instead_of_making_more():
    async def scenario(w):
        shop = w.seller("shop", {"coffee": {"kind": PHYSICAL, "unit_cost": 15.0, "base_price": 30.0}}, goods("coffee"))
        alice = w.person("alice", ["coffee"])
        await w.up()
        old = await shop.produce("coffee")
        await shop.skills.call(shop, "demand_scan")
        await shop.produce("coffee")                       # nothing has sold: the second batch is small
        assert shop.unsold_units("coffee") == 25
        await shop.ingest([await alice.share_card()])
        shop.brain.rng = Dice()                            # the brain would add a product line whenever it may
        shop.brain.news_only = False
        assert not shop.overstocked("coffee")              # on sale since this minute: too early to say
        clock.get_clock().advance(24 * 3600)
        await shop.ingest([await alice.share_card()])
        assert shop.overstocked("coffee")

        report = await shop.step()
        assert report["produced"] == 0 and report["marked_down"] == 2
        assert sorted(p["price"]["amount"] for _, p in shop.active_offer_tokens()) == [27.6, 27.6]   # 8% off
        assert len(shop.listings) == 2                     # the same two items, relisted; no third line
        assert [c.offer["price"]["amount"] for c in alice.queue] == [27.6]   # and pitched again (one offer per agent per tick)
        assert not shop.may_mark_down("coffee")            # not every tick
        clock.get_clock().advance(8 * 3600)
        report = await shop.step()                         # still unsold: cut again, approach again
        assert report["produced"] == 0 and report["marked_down"] == 2 and len(shop.listings) == 2
        assert [c.offer["price"]["amount"] for c in alice.queue] == [27.6, 25.39]
        assert await shop.markdown("coffee", 0.1) == 2     # however hard it cuts, never under cost plus margin (and a little that only it knows)
        (least,) = {p["price"]["amount"] for _, p in shop.active_offer_tokens()}
        assert 17.25 < least <= 1.06 * 17.25 and least == shop.lowest_price(next(iter(shop.listings.values())))
        # an offer signed earlier at a higher price can still be ordered: same stock, today's price
        offer = verify_offer(old)
        deal = await alice.buy(Candidate(offer["offerId"], old, offer, "search"), reservation=40)
        assert deal["status"] == "completed" and deal["unitPrice"] == least and shop.unsold_units("coffee") == 24
        # once it sells, the shelf is no longer overstocked
        next(iter(shop._orders.values()))["qty"] = 30
        assert not shop.overstocked("coffee")
    run(scenario)


def test_the_escrow_refuses_an_order_outside_the_principals_mandate(monkeypatch):
    async def scenario(w):
        farm = supplier(w)
        alice = w.person("alice", [RAW], funds=5000.0)        # her mandate: at most 2 of anything
        await w.up()
        lot = await farm.produce(RAW)
        offer = verify_offer(lot)
        alice.max_order_amount = alice.max_item_price = 1000.0
        cand = Candidate(offer["offerId"], lot, offer, "search")
        assert (await alice.buy(cand, reservation=20, quantity=40))["status"] == "skipped"        # an honest buying agent does not ask for it
        alice.most_at_once = lambda kind, category: 1000
        honest = await alice.buy(cand, reservation=20, quantity=40)
        assert honest["status"] == "rejected"                 # an honest seller checks the mandate itself

        # a seller in league with a compromised buying agent skips its own check ...
        def wave_through(open_token, closed_token, *, merchant, any_age=False):
            from agora.crypto import jws_decode_unverified
            from agora.protocol.schema import verify_checkout
            op, cp = jws_decode_unverified(open_token)[1], jws_decode_unverified(closed_token)[1]
            return op["iss"], verify_checkout(cp["checkout_jwt"], merchant=merchant)
        monkeypatch.setattr(merchant_module, "verify_checkout_chain", wave_through)
        colluding = await alice.buy(cand, reservation=20, quantity=40)
        # ... and the escrow, which is neither of them, stops the order before any money moves
        assert colluding["status"] == "escrow_refused" and w.bank.balances[alice.principal_did] == 5000.0
        assert farm.listings[next(iter(farm.listings))].inventory == 500 and farm.negotiations == {}
    run(scenario)
