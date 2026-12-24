"""Rule brains of producer agents.

ProducerRuleBrain decides from demand, not from a broadcast list:
  phase "produce": which category to make next (Thompson sampling over observed
                   acceptance, weighted by how many agents declared interest and
                   how many open intents exist) and how much of it: what sold lately and
                   what is asked for, not what might sell; how to reprice from feedback;
                   and, when goods do not sell, to mark them down and offer them again;
  phase "target":  which consumer agents to approach with which offer, if there is something
                   to tell them that they do not know yet: an answer to their request, a price
                   for them alone (``news_only``);
                   sampling P(accept) per (consumer, category) from a Beta posterior
                   seeded by the weight on their interest card and updated by their
                   signed accept/reject feedback. SimClusters (x_audience) can add
                   look-alike signal if the agent has that skill.

SpamBrain is the adversary used in the simulation: it sends every offer to every
agent it can reach and ignores feedback.
"""

from __future__ import annotations

import random

from ..protocol.schema import INFORMATION, PHYSICAL
from .brain import Decision


class ProducerRuleBrain:
    def __init__(self, send_budget: int = 20, min_p: float = 0.15, seed: int = 0, learn: bool = True,
                 make: bool = True):
        self.send_budget, self.min_p, self.learn = send_budget, min_p, learn  # learn=False: ablation, cards only
        self.make = make  # False: never decides to produce (a reviewer writes when a sample arrives, not on a cadence)
        self.push = True  # False: ablation "no active selling": publishes and answers, never approaches anyone
        self.news_only = True      # False: also with what everybody can have (as before v0.5)
        self.rng = random.Random(seed)

    async def decide(self, agent, obs: dict) -> list[Decision]:
        exclude = obs.get("exclude", set())
        if obs.get("phase") == "target":
            return [d for d in await self._target(agent, obs.get("offers", [])) if d.target not in exclude]
        await self.gather(agent, obs)
        return [d for d in await self._produce(agent) if d.target not in exclude]

    async def gather(self, agent, obs: dict) -> list[Decision]:
        """Look at what the network wants (once per tick)."""
        if obs.get("phase") != "target" and not obs.get("gathered"):
            obs["gathered"] = True
            await agent.skills.call(agent, "demand_scan")
        return []

    async def _produce(self, agent) -> list[Decision]:
        demand = agent.last_demand or {}
        out: list[Decision] = []
        if not self.make:
            return out
        for cat, d in demand.items():
            if not self.learn:
                break
            if d["n_feedback"] >= 4 and d["too_expensive"] > 0.3:
                out.append(Decision("reprice", cat, {"factor": 0.92},
                                    reason=f"{d['too_expensive']:.0%} of feedback on {cat} said too expensive"))
            elif d["n_feedback"] >= 4 and d["accept_rate"] > 0.6:
                out.append(Decision("reprice", cat, {"factor": 1.03}, reason=f"{d['accept_rate']:.0%} acceptance on {cat}"))
        for cat in demand:  # more on the shelf than sales justify: promote it at a lower price, do not make more
            if agent.capabilities[cat]["kind"] == PHYSICAL and agent.overstocked(cat) and agent.may_mark_down(cat):
                out.append(Decision("markdown", cat, {"factor": 0.92},
                                    reason=f"{agent.unsold_units(cat)} units of {cat} unsold against "
                                           f"{int(agent.sold_units[cat])} sold: marking the shelf down 8%"))
        scores, unreached = {}, {}
        live = agent.active_offer_tokens()
        for cat, d in demand.items():
            fb = agent.feedback_stats[cat] if self.learn else {"accept": 0, "n": 0}
            p = self.rng.betavariate(1 + fb["accept"], 2 + fb["n"] - fb["accept"])
            # interested agents that none of our live offers in this category has reached yet
            ids = [o["offerId"] for _, o in live if o["category"] == cat]
            unreached[cat] = [did for did in d["audience"] if not any((did, oid) in agent.proposed for oid in ids)]
            reach = sum(d["audience"][did]["weight"] for did in unreached[cat]) + 0.2 * len(d["audience"])
            margin = max(0.3, agent.price_for(cat) - agent.unit_cost(cat))
            scores[cat] = (reach * p + 2.0 * len(d["intents"])) * margin
        # media publish on a cadence; a shop makes something when its shelf holds less than sales and open requests
        # justify: every unit costs money before it earns any
        for cat in list(scores):
            cap = agent.capabilities[cat]
            if agent.only_by_hand(cat):
                del scores[cat]
            elif cap["kind"] == PHYSICAL and int(cap.get("min_quantity", 1)) == 1:
                if agent.unsold_units(cat) + agent.coming_units(cat) >= agent.wanted_units(cat) and agent.wished_for(cat) is None:
                    del scores[cat]
            elif agent.has_it_all(cat):
                del scores[cat]
        for cat in sorted((c for c in scores if scores[c] > 0), key=lambda c: -scores[c]):       # one batch in a round, of what promises most
            d, cap = demand[cat], agent.capabilities[cat]
            info = cap["kind"] == INFORMATION
            by_the_lot = not info and int(cap.get("min_quantity", 1)) > 1
            if by_the_lot and not (agent.wants_another_lot(cat) or (not unreached[cat] and agent.active_count(cat) < agent.most_lots and self.rng.random() < 0.5)):
                continue
            paid = info and (bool(d["intents"]) or self.rng.random() < 0.35)
            out.append(Decision("produce", cat, {"paid": paid},
                                reason=f"{len(d['audience'])} agents interested in {cat}, "
                                       f"{len(unreached[cat])} not reached yet, {len(d['intents'])} open intents, "
                                       f"acceptance so far {d['accept_rate']:.0%}"))
            if agent.can_make(cat) or info and not paid:
                break             # (what cannot be made for want of inputs is tried all the same, so that they are ordered; and does not keep the next from being made)
        return out

    async def _target(self, agent, offers: list[tuple[str, dict]]) -> list[Decision]:
        if not self.push:
            return []
        demand = agent.last_demand or await agent.skills.call(agent, "demand_scan")
        boost = await agent.skills.call(agent, "x_audience") if agent.skills.has("x_audience") else {}
        scored = []
        for did, a, offer, price in await self.openings(agent, offers, demand):
            st = agent.consumer_stats[(did, offer["category"])] if self.learn else {"accept": 0, "reject": 0}
            w = float(a["weight"])
            p = self.rng.betavariate(1 + 2 * w + st["accept"], 1 + 2 * (1 - w) + st["reject"])
            ceiling = (a.get("priceMax") or {}).get(offer["kind"])
            if ceiling is not None and price > 1.1 * ceiling:
                p *= 0.3
            if a["source"] == "intent":
                p += 0.5 - 0.6 * agent.was_not_there(a["intentId"])        # (whoever is there comes before those who were not when they were told last)
            p += 0.2 * boost.get(did, 0.0)
            scored.append((p, did, a, offer, price))
        scored.sort(key=lambda x: -x[0])
        out, this_tick = [], set()
        for p, did, a, offer, price in scored:
            if len(out) >= self.send_budget or p < self.min_p:
                break
            if did in this_tick:
                continue
            this_tick.add(did)
            less = {"price": price} if price < offer["price"]["amount"] else {}
            out.append(Decision("propose", offer["offerId"], {"to": did, "url": a["url"], "intentId": a.get("intentId"), **less},
                                reason=f"est. P(accept) {p:.2f} (card weight {a['weight']}, source {a['source']})"))
        return out


    async def openings(self, agent, offers: list[tuple[str, dict]], demand: dict) -> list[tuple[str, dict, dict, float]]:
        """Every door that may be knocked on, and with what: (whose, why they can be approached, the offer, its price for them). Which of them are knocked on
        is another question (``_target`` asks the rules; a model that decides is shown this list and nothing else, see ``MerchantAgent.llm_observation``)."""
        await agent.read_requests()
        answer = {it["intentId"]: found[1]["offerId"] for d in demand.values() for it in d["intents"] if (found := agent.answer_to(it)) is not None} if self.news_only else None
        out = []
        for _, offer in offers:
            cat = offer["category"]
            for did, a in ((did, a) for did, first in demand.get(cat, {}).get("audience", {}).items() for a in (first, *first.get("more", ()))):
                if a["source"] != "intent" and ((did, offer["offerId"]) in agent.proposed or agent.sent_today(did) >= a["maxPerDay"]):
                    continue           # (an answer to a request is given once for each request, whatever they have had from us before)
                if offer["kind"] == PHYSICAL and a.get("region") and a["region"] not in offer["shipping"]["regions"]:
                    continue
                if offer.get("about") and offer["about"]["producer"] == did:
                    continue  # a test report is not pitched to the producer it rates
                if a["source"] == "intent" and answer is not None and answer.get(a["intentId"]) != offer["offerId"]:
                    continue  # they have asked for something, and this is not it (or something else we have is it more)
                if not self.news_only:
                    price = offer["price"]["amount"]
                elif a["source"] == "intent":
                    price = agent.price_for_request(agent.store.intents[a["intentId"]][1], offer)
                else:
                    price = agent.private_price(offer, (a.get("priceMax") or {}).get(offer["kind"]))
                if self.news_only and a["source"] != "intent" and price == offer["price"]["amount"] and not a.get("waits"):
                    continue           # their agent has it from the network, or can look it up: that is no reason to ring the bell. (Unless it does not look: then it is news)
                if a["source"] != "intent" and (agent.leave_alone(did) or agent.sent_lately(did, offer) or agent.too_much_for(did, offer, price)):
                    continue
                out.append((did, a, offer, price))
        return out


class SpamBrain:
    """Adversary: makes something every tick and sends it to everyone it can reach."""

    def __init__(self, send_budget: int = 60, seed: int = 0):
        self.send_budget = send_budget
        self.push = True  # False: the "nobody approaches anybody" comparison silences the spammer too
        self.rng = random.Random(seed)

    async def decide(self, agent, obs: dict) -> list[Decision]:
        if obs.get("phase") != "target":
            for url in list(agent.hints)[-40:]:   # it collects addresses wherever it hears of one
                await agent.discover(url)
            await agent.skills.call(agent, "demand_scan")
            cat = self.rng.choice(sorted(agent.capabilities))
            return [Decision("produce", cat, {"paid": agent.capabilities[cat]["kind"] == INFORMATION}, reason="volume")]
        if not self.push:
            return []
        targets = {}
        for d in (agent.last_demand or {}).values():
            for did, a in d["audience"].items():
                targets[did] = a["url"]
        for peer in agent.peers.values():
            if "consumer" in peer.roles:
                targets.setdefault(peer.did, peer.rpc_url)
        out = []
        for _, offer in offers_newest(obs.get("offers", [])):
            for did, url in targets.items():
                if len(out) >= self.send_budget:
                    return out
                if (did, offer["offerId"]) not in agent.proposed:
                    out.append(Decision("propose", offer["offerId"], {"to": did, "url": url, "anyway": True},
                                        reason="blast"))
        return out


def offers_newest(offers):
    return sorted(offers, key=lambda x: -x[1]["createdAt"])
