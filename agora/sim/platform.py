"""The baseline: the same persons, sellers and goods, with a central platform in between.

What stays exactly the same: who the people are and what they secretly like, who makes what and how good it is,
the prices on the labels, budgets, the bank, the escrows, the carrier, reviewers, the counterfeit seller and its
habits, and the supply chain behind the makers. What changes is who does the matching.

    agent network                                   platform
    each agent knows what it came across            the platform knows every offer, purchase, return, review
                                                    and test report, at once
    each agent learns from its own principal        one model learns from everybody's reactions
    sellers approach agents that would let them in  sellers list; the platform decides who sees what
    agents ask several sellers and bargain          the price on the label is the price
    a referral goes to whoever passed it on         the platform takes a commission on every sale

It is a generous platform. It ranks by what is good for the person, with the same code as the best equipped
personal agent (stated and learned taste, trust, test reports, X's ranking stack), never by what it earns; its
search goes through everything on sale and shows only what is in stock and within the price limit; it sells no
advertising; it tells every seller for free how many people like which category, and what was asked for and not
to be had; it has no costs. A real one does less well by its users than this. So where the network does worse
than this baseline, the difference is an upper bound on what doing without a platform costs; where it does
better, that is because of bargaining, the missing commission, or sellers finding people the platform did not
show them to.

Which of these it is can be told apart with two more baselines: ``platform_bargain`` lets the agents on the
platform ask several sellers for a price and bargain with them, exactly as in the network, and with
``platform_commission_bps=0`` as well the platform takes nothing. What is then left between that and the network is one
place that knows everything (who likes what, what is still in stock, what everybody was shown) against agents that
know what they came across; and what comes with it: here everybody has X's skills and the strict labeler, in the
network half and three in five do; there, friends pass things on. A network in which everybody has the platform's
tools (``x_fraction=1, strict_fraction=1``) shows how much of the difference is tools.
"""

from __future__ import annotations

from ..agents.consumer import ConsumerAgent
from ..agents.merchant import MerchantAgent
from ..crypto import KeyPair
from ..mind.brain import Decision
from ..mind.consumer_brain import ConsumerRuleBrain
from ..protocol.schema import INFORMATION, make_endorsement, make_feedback, verify_intent
from ..protocol.store import ObjectStore
from ..ranking.phoenix_lite import PhoenixLite
from ..ranking.pipeline import Candidate
from ..skills.market import search_local
from ..skills.x_stack import consumer_x_skills, x_retrieve


class Platform:
    """One operator with one database, one model and one account."""

    def __init__(self, trusted_escrows: set[str], seed: int):
        self.key = KeyPair.from_seed("agora:platform")
        self.did = self.key.did
        self.store = ObjectStore(trusted_escrows)
        for limits in (self.store.per_author, self.store.per_kind, self.store.per_topic):
            limits.update(dict.fromkeys(limits, 10 ** 9))      # it can afford to keep everything
        self.model = PhoenixLite(seed=seed)
        self.users: list[ConsumerAgent] = []
        self.shops: dict[str, MerchantAgent] = {}
        self._endorsed: dict[str, str] = {}
        self._trained_on = 0

    def in_stock(self, offer: dict, quantity: int = 1) -> bool:
        """It knows what is left on every shelf, and at which price it is offered now. (An agent in the network finds out
        by asking.)"""
        m = self.shops.get(offer["producer"])
        sku = m.sku_of_offer.get(offer["offerId"], "") if m is not None else ""
        lst = m.listings.get(sku) if sku else None
        return (lst is not None and m.offer_of_sku[sku][1]["offerId"] == offer["offerId"]
                and (offer["kind"] == INFORMATION or m.can_be_had(lst) >= quantity))

    def through_us(self, c: Candidate) -> Candidate:
        """Everything bought here is bought through the platform, which is how it gets its commission: as the
        one and only referrer, paid by the escrow like any other."""
        tok = self._endorsed.get(c.offer_id)
        if tok is None:
            tok = self._endorsed[c.offer_id] = make_endorsement(self.key, offer_token=c.token)
        c.endorsers, c.endorsement_token = [self.did], tok
        return c

    def train(self, window: int = 1500) -> float | None:
        """One model for everybody, from everybody's reactions."""
        rows = [e for u in self.users for e in u.examples[-max(1, window // max(1, len(self.users))):]]
        self._trained_on = sum(u._examples_seen for u in self.users)
        return self.model.train(rows, epochs=2, seed=self._trained_on) if rows else None


class PlatformBrain(ConsumerRuleBrain):
    """The platform's software, run for one of its users: a feed out of everything on sale, and a search box that
    goes through everything on sale (what comes out on top is decided by the same rules as in the network)."""

    def __init__(self, platform: Platform, feed: int = 60, **kw):
        super().__init__(**kw)
        self.platform, self.feed = platform, feed

    async def gather(self, agent, obs: dict) -> list[Decision]:
        """The search box, for every open request. What nobody has goes on a list that every seller can read."""
        if obs.get("gathered"):
            return []
        obs["gathered"] = True
        known, unmet = {c.offer_id for c in obs["items"]}, []
        for need in self._open(agent, obs):
            for c in await search_local(agent, need, k=10 ** 6):
                if c.offer_id not in known and self.platform.in_stock(c.offer, need.quantity):
                    known.add(c.offer_id)
                    obs["items"].append(c)
            if not any(self._would_do(agent, c, need) for c in obs["items"]):
                need.attempts += 1
                if not agent.is_asked_for(need):
                    unmet.append(Decision("intent", need.need_id, reason="nobody has it: on the list of things asked for"))
        return unmet

    def _can_have(self, agent, c: Candidate) -> bool:
        """Is this something new to this person that they could buy? What is not does not take up a place in the feed."""
        p, o = agent.profile, c.offer
        return (agent.memory.is_news(o) and self.platform.in_stock(o) and c.producer not in agent.blocked
                and o["category"] not in p.dislikes and (p.trade or not o.get("trade"))
                and (c.kind == INFORMATION or p.region in o["shipping"]["regions"]) and o.get("minQuantity", 1) <= p.max_quantity
                and o["price"]["amount"] <= p.price_ceiling(c.kind, o["category"]))

    async def decide(self, agent, obs: dict):
        everything = 10 ** 6
        found = []
        for ranked in (await x_retrieve(agent, None, k=everything, explore=True), await search_local(agent, None, k=everything)):
            found += [c for c in ranked if self._can_have(agent, c)][:self.feed]
        known = {c.offer_id for c in obs["items"]}
        for c in found:
            if c.offer_id not in known:
                known.add(c.offer_id)
                c.source = "feed"
                obs["items"].append(self.platform.through_us(c))
        out = await super().decide(agent, obs)
        for c in obs["items"]:
            if not c.endorsers:       # what the search box found for a need
                self.platform.through_us(c)
        # what is not shown today can be shown tomorrow: only what the person has seen is out of the running
        return [d for d in out if d.action not in ("reject", "hold")]


def centralize(world) -> Platform:
    """Turn a world whose agents have been built, and not started yet, into one that trades on a platform."""
    cfg = world.cfg
    platform = Platform({e.did for e in world.escrows}, seed=cfg.seed)
    for c in world.consumers:
        node = next((n for n in world.both if n.did == c.did), c)
        for part in {id(x): x for x in (node, c, getattr(node, "seller", None)) if x is not None}.values():
            part.store = platform.store
            part.carry = set()                                  # no gossip: everything is in one place
        c._model = platform.model
        c.brain = PlatformBrain(platform, pull=True)
        c.haggle = cfg.platform_bargain
        c.profile.compare_quotes = cfg.platform_bargain and cfg.compare_quotes
        c.profile.forward_to_friends = False
        c.profile.disclosure = "public"                         # the platform knows what you told it anyway
        c.labelers = {world.labelers[0].did}
        c.social = None
        c.feedback_sources = set()                              # sellers hear how people reacted from the platform (end_of_round)
        c.refresh_records = _nothing                            # the platform looks sellers up once for everybody
        c.skills.add(*consumer_x_skills())
        for name in ("ask_reviewers", "ask_peers", "query_producers", "find_sellers"):
            c.skills.remove(name)
        platform.users.append(c)
    for m in world.sellers:
        adopt(world, platform, m)
    return platform


def adopt(world, platform: Platform, m: MerchantAgent) -> None:
    """A seller to the public lists on the platform and approaches nobody. Trade between businesses goes on as before."""
    if world.meta[m.did]["role"] in ("supplier", "data"):
        return
    platform.shops[m.did] = m
    m.referral_bps = world.cfg.platform_commission_bps
    getattr(m.brain, "fallback", m.brain).push = False
    m.anyones_feedback = True                                   # the platform vouches for who saw what


async def _nothing(dids) -> None:
    return None


async def open_doors(world, platform: Platform) -> None:
    """Everyone signs up: the platform learns what people say they like, and tells the sellers how much demand
    there is in each category."""
    for c in world.consumers:
        card = await c.share_card()
        for m in world.sellers:
            m.store.add(card)


async def end_of_round(world, platform: Platform, shown: list[tuple[ConsumerAgent, dict]]) -> None:
    """What the operator does once a round: tell sellers how what was shown went down and what was asked for in
    vain, read the books of the escrows, take over the labels."""
    by_did = {m.did: m for m in world.sellers}
    for c, s in shown:
        offer, m = s["offer"], by_did.get(s["producer"])
        if m is None:
            continue
        liked = s["signal"] >= 0.5
        dear = offer["price"]["amount"] > 1.05 * c.profile.price_ceiling(offer["kind"], offer["category"])
        m._record_feedback(make_feedback(c.key, to=m.did, offer_id=s["offerId"], decision="accept" if liked else "reject",
                                         reasons=["relevant"] if liked else ["too-expensive"] if dear else ["off-topic"]))
    for c in world.consumers:
        for n in c.profile.needs:
            if n.intent_token is not None:
                wanted = verify_intent(n.intent_token)
                for m in platform.shops.values():
                    if n.is_open() and wanted["category"] in m.capabilities:
                        m.store.add(n.intent_token)
                    else:                                   # they have it by now, or gave up: nobody needs to make it
                        m.answered_intents.add(wanted["intentId"])
    sellers = sorted({d["seller"] for d in world.deals})
    for e in world.escrows:
        for i in range(0, len(sellers), 100):
            res = await e.on_record(None, {"sellers": sellers[i:i + 100]}, None)
            platform.store.add_record(res["parts"][0]["data"]["record"], e.did)
    for tok in world.labelers[0].store.recent_tokens("label", 1000):
        platform.store.add(tok)
    for c in world.consumers:                                   # new tastes show in the demand figures (and nobody's card runs out)
        if c.card_stale():
            await c.share_card()
        card = platform.store.interest_cards.get(c.did)
        for m in world.sellers if card is not None else ():
            if m.store.interest_cards.get(c.did) != card:
                m.store.add(card[0])
    platform.store.gc()


__all__ = ["Platform", "PlatformBrain", "centralize", "adopt", "open_doors", "end_of_round"]
