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
personal agent (stated and learned taste, trust, test reports, X's ranking stack), never by what it earns; it
sells no advertising; it tells every seller for free how many people like which category; it has no costs. A
real one does less well by its users than this. So where the network does worse than this baseline, the
difference is an upper bound on what doing without a platform costs; where it does better, that is because of
bargaining, the missing commission, or sellers finding people the platform did not show them to.
"""

from __future__ import annotations

from ..agents.consumer import ConsumerAgent
from ..agents.merchant import MerchantAgent
from ..crypto import KeyPair
from ..mind.consumer_brain import ConsumerRuleBrain
from ..protocol.schema import make_endorsement, make_feedback
from ..protocol.store import ObjectStore
from ..ranking.phoenix_lite import PhoenixLite
from ..ranking.pipeline import Candidate
from ..skills.market import search_local
from ..skills.x_stack import consumer_x_skills, x_retrieve

COMMISSION_BPS = 1500     # what the large marketplaces charge in most categories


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
        self._endorsed: dict[str, str] = {}
        self._trained_on = 0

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
    """The platform's software, run for one of its users: a feed out of everything on sale, and a search box."""

    def __init__(self, platform: Platform, feed: int = 60, **kw):
        super().__init__(**kw)
        self.platform, self.feed = platform, feed

    async def decide(self, agent, obs: dict):
        seen = agent.memory.decided
        found = [c for c in await x_retrieve(agent, None, k=self.feed) + await search_local(agent, None, k=self.feed)
                 if c.offer_id not in seen]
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
        c.haggle = False
        c.profile.compare_quotes = c.profile.forward_to_friends = False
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
    m.referral_bps = COMMISSION_BPS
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
    """What the operator does once a round: tell sellers how what was shown went down, read the books of the
    escrows, take over the labels."""
    by_did = {m.did: m for m in world.sellers}
    for c, s in shown:
        offer, m = s["offer"], by_did.get(s["producer"])
        if m is None:
            continue
        liked = s["signal"] >= 0.5
        dear = offer["price"]["amount"] > 1.05 * c.profile.price_ceiling(offer["kind"], offer["category"])
        m._record_feedback(make_feedback(c.key, to=m.did, offer_id=s["offerId"], decision="accept" if liked else "reject",
                                         reasons=["relevant"] if liked else ["too-expensive"] if dear else ["off-topic"]))
    sellers = sorted({d["seller"] for d in world.deals})
    for e in world.escrows:
        for i in range(0, len(sellers), 100):
            res = await e.on_record(None, {"sellers": sellers[i:i + 100]}, None)
            platform.store.add_record(res["parts"][0]["data"]["record"], e.did)
    for tok in world.labelers[0].store.recent_tokens("label", 1000):
        platform.store.add(tok)
    for c in world.consumers:                                   # new tastes show in the demand figures
        if c.card_stale():
            card = await c.share_card()
            for m in world.sellers:
                m.store.add(card)
    platform.store.gc()


__all__ = ["Platform", "PlatformBrain", "centralize", "adopt", "open_doors", "end_of_round", "COMMISSION_BPS"]
