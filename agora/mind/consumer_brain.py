"""Rule brain of the buy drive: deliberate, explainable, no LLM required.

Each tick it
  1. goes looking for what open needs require (local search -> producers -> friends -> broadcast intent),
     and, before buying goods, asks those who test that kind of goods what they found,
  2. rejects what must not reach the principal (blocked, unsafe, disliked, unshippable, untrusted),
  3. buys for each need from the seller that is worth most for the money (fit, trust, tested quality),
     naming up to two other sellers to get a price from as well,
  4. picks what the principal will see within their attention budget, keeping one
     slot to explore categories the principal never mentioned,
  5. manages relationships (subscribe to producers that keep delivering, block those that waste attention).

X's ranking stack is optional: if the agent has the ``x_rank`` skill it is used to
order what competes for scarce attention and to pick the exploration item; if
not, the agent orders by its own utility. Eligibility always comes from the
principal's profile, never from engagement predictions.
"""

from __future__ import annotations

from collections import Counter

from ..protocol.schema import PHYSICAL, days_until_there
from ..skills.market import NEED_FIT_MIN, UNTESTED_Q, need_fit
from .brain import Decision

EXPLAIN = {
    "blocked": "producer is blocked", "unsafe": "a subscribed labeler warns of the seller, or too many of its orders were paid back",
    "disliked-category": "the principal said they don't want this category", "not-shippable": "does not ship to the principal",
    "low-trust": "producer has a bad verified record", "off-topic": "does not match what the principal likes",
    "too-expensive": "above the principal's price ceiling", "attention-budget": "relevant, but attention for this tick is used up",
    "duplicate": "already decided", "min-quantity": "sold only in lots larger than the principal buys",
}
# sources of what no friend has sent, no seller we follow, and nobody in answer to a request
UNASKED = ("cold", "search", "x_retrieve", "feed")
# when the same offer arrives by several routes, the route kept is the one that carries the most
# (an endorsement chain, an intent it answers); "review" = endorsed by a reviewer the agent asked
SOURCE_RANK = {"friend": 0, "review": 1, "intent": 2, "subscribed": 3, "producer-query": 4, "cold": 5,
               "x_retrieve": 6, "search": 7}


class ConsumerRuleBrain:
    def __init__(self, accept_threshold: float = 0.22, need_fit_min: float = NEED_FIT_MIN, x_blend: float = 0.5,
                 explore_slots: int = 1, explore_rate: float = 0.35, explore_max_shows: int = 2,
                 block_after: int = 6, block_precision: float = 0.2, pull: bool = True, hold_ticks: int = 3):
        self.hold_ticks = hold_ticks   # how many ticks something relevant waits for attention before it is turned down
        self.pull = pull  # False: ablation "no active buying": never searches, asks or broadcasts; only reacts
        self.accept_threshold, self.need_fit_min, self.x_blend = accept_threshold, need_fit_min, x_blend
        self.explore_slots, self.explore_rate, self.explore_max_shows = explore_slots, explore_rate, explore_max_shows
        self.block_after, self.block_precision = block_after, block_precision

    # ------------------------------------------------------------------ main
    async def decide(self, agent, obs: dict) -> list[Decision]:
        exclude = obs.get("exclude", set())
        decisions = await self.gather(agent, obs)
        await self._read(agent, obs["items"], obs)
        items = self._dedupe([it for it in obs["items"] if it.offer_id not in exclude])
        needs = [n for n in self._open(agent, obs) if n.need_id not in exclude]
        if items:
            decisions += await self._decide_items(agent, items, needs, obs)
        return decisions + self._relationships(agent)

    @staticmethod
    def _open(agent, obs: dict) -> list:
        return [n for n in agent.profile.open_needs(obs["now"]) if not agent.awaits_look(n.need_id)]

    def _in_turn(self, agent, obs: dict) -> list:
        """What has just been asked for comes first, and of the others each has its turn to be second: a round has only so much patience, and
        what nobody has must not use it up again and again before it is the turn of something that is to be had. And what cannot be paid for now is not
        looked for, and nobody is asked to make it: its turn comes when there is money for it (v0.8)."""
        needs = [n for n in self._open(agent, obs) if agent.within_means(n)]
        old = [n for n in needs if n.attempts]
        k = int(obs["now"] // 3600) % len(old) if old else 0
        return [n for n in needs if not n.attempts] + old[k:] + old[:k]

    def _would_do(self, agent, it, need) -> bool:
        """Does it meet the need? Free reading that the principal has seen already does not: it is no news to them. Nor does what has just been tried for it,
        and came to nothing, or what costs more than there is to spend: something that does not may be had next door."""
        return need_fit(agent, it, need) >= self.need_fit_min and self._is_new(agent, it) and not agent.memory.of_no_use(need, it.offer_id) \
            and (agent.as_before or agent.memory.may_ask(it.offer_id) and not agent.memory.done_with(it.offer, need)) \
            and (it.offer["price"]["amount"] <= 0 or agent.affordable(it.offer, need.quantity))

    @staticmethod
    def _is_new(agent, it) -> bool:
        return it.offer["price"]["amount"] > 0 or it.offer_id not in agent.memory.decided

    async def _read(self, agent, items: list, obs: dict) -> None:
        """If the agent has a model that reads: what do the words say of the offers that could be what is asked for?"""
        if agent.text_reader is not None:
            await agent.skills.call(agent, "read_offers", items=items, needs=self._open(agent, obs))

    async def gather(self, agent, obs: dict) -> list[Decision]:
        """Go and get what open needs require: search, ask producers, ask friends. And with attention to spare, what
        the principal might like among all that is known here. What is found is added to obs["items"]. Once per tick,
        whoever decides about it afterwards. Returns the requests to broadcast."""
        if obs.get("gathered"):
            return []
        obs["gathered"] = True
        prof, skills, decisions = agent.profile, agent.skills, []
        items, looked = self._dedupe(obs["items"]), []
        for need in self._in_turn(agent, obs) if self.pull else []:
            # information before the purchase: once per need for goods, ask those who test this category
            if (prof.use_evidence and need.kind == PHYSICAL and need.purpose == "use" and not need.asked_reviewers
                    and skills.has("ask_reviewers")):
                need.asked_reviewers = True
                endorsed = [g for g in await skills.call(agent, "ask_reviewers", need=need)
                            if not agent.done_with(g.offer, need)]
                items = self._dedupe(items + endorsed)
                obs["items"].extend(endorsed)
            if any(self._would_do(agent, it, need) for it in items):
                continue
            if skills.has("find_sellers"):
                await skills.call(agent, "find_sellers", need=need)
            tools = ["x_retrieve" if skills.has("x_retrieve") else "search_local", "query_producers"]
            if need.attempts >= 1:
                tools.append("ask_peers")
            found = []
            for tool in [t for t in tools if skills.has(t)]:   # skills are optional: an agent looks where it can
                got = await skills.call(agent, tool, need=need)
                found += got
                if any(self._would_do(agent, g, need) for g in got):
                    break
            known = {it.offer_id for it in items}
            fresh = [g for g in found if not agent.done_with(g.offer, need) and g.offer_id not in known]
            items = self._dedupe(items + fresh)
            obs["items"].extend(fresh)
            looked.append((need, fresh))
        await self._read(agent, items, obs)
        for need, fresh in looked:
            if (not any(self._would_do(agent, g, need) for g in (fresh if agent.text_reader is None else items)) and need.attempts >= 1
                    and not agent.is_asked_for(need)):
                decisions.append(Decision("intent", need.need_id, reason="search, producers and friends had nothing "
                                          "suitable; broadcasting a signed intent so producers can come to us"))
            need.attempts += 1
        places = obs["browse"] = agent.places_to_browse(obs.get("attention_used", 0)) if self.pull else 0
        tool = next((t for t in ("x_retrieve", "search_local") if skills.has(t)), None)
        if places and tool:
            known = {it.offer_id for it in obs["items"]}
            for it in await skills.call(agent, tool, k=2 * places):   # (some of it will not pass the checks)
                if it.offer_id not in known:
                    it.source, it.meta["browsed"] = "search", True
                    obs["items"].append(it)
                    agent.browsed_at = obs["now"]
        obs["items"][:] = self._dedupe([agent.as_on_sale_now(it) for it in obs["items"]])
        return decisions

    async def _decide_items(self, agent, items, needs, obs) -> list[Decision]:
        prof, skills = agent.profile, agent.skills
        decisions: list[Decision] = []
        trust = await skills.call(agent, "trust", items=items)   # first: it asks the escrows about these sellers
        safety = await skills.call(agent, "x_safety" if skills.has("x_safety") else "labels_check", items=items)
        fits = await skills.call(agent, "match_needs", items=items)

        # 2) hard rejections (items seen before and found again for a need are dropped silently)
        ok = []
        for it in items:
            it.meta["passed"] = False
            if not agent.memory.may_ask(it.offer_id):
                continue            # its seller said today that it cannot be had
            verdict = safety.get(it.offer_id, ("ALLOW", None))[0]
            it.visibility = verdict  # the principal sees warnings the agent decided to show anyway
            if verdict == "INTERSTITIAL":
                trust[it.producer] = trust.get(it.producer, 0.5) * 0.5
            why = self._hard_reject(agent, it, verdict, trust)
            if why is None and it.offer.get("trade") and not prof.trade and fits[it.offer_id][1] < self.need_fit_min:
                why = "off-topic"   # a production input nobody here asked for
            if why:
                if why != "off-topic" and fits[it.offer_id][1] >= self.need_fit_min and not agent.as_before:
                    agent.memory.came_to_nothing(fits[it.offer_id][0].need_id, it.offer_id)          # (so that it is looked for elsewhere)
                if it.offer_id not in agent.memory.decided:
                    decisions.append(Decision("reject", it.offer_id, {"reasons": [why]}, reason=EXPLAIN[why]))
            else:
                it.meta["passed"] = True
                ok.append(it)

        # 3) needs: buy from the seller that is worth most for the money
        tested: dict = {}
        if prof.use_evidence and skills.has("evidence") and any(n.kind == PHYSICAL for n in needs):
            tested = await skills.call(agent, "evidence", items=[it for it in ok if it.kind == PHYSICAL])

        soonest = min((days_until_there(it.offer["shipping"]) for it in ok if it.kind == PHYSICAL), default=0)

        def worth(it) -> float:
            """What a unit from this seller is worth, as a share of the need's price limit: how well it fits,
            how far the seller can be trusted, and what independent tests found. Without any test result
            the last factor is 1. And who has to wait longer for it than for others has less of it (``waiting_costs``)."""
            q = tested.get(it.offer_id, {}).get("q", UNTESTED_Q)
            later = days_until_there(it.offer["shipping"]) - soonest if it.kind == PHYSICAL else 0
            return (fits[it.offer_id][1] * (0.5 + 0.5 * trust.get(it.producer, 0.5)) * (1.0 + 0.7 * (q - UNTESTED_Q))
                    * max(0.5, 1.0 - prof.waiting_costs * later))

        taken: set[str] = set()
        for need in needs:
            meets = [it for it in ok if it.offer_id not in taken and fits[it.offer_id][0] is need and fits[it.offer_id][1] >= self.need_fit_min
                     and self._is_new(agent, it) and not agent.memory.of_no_use(need, it.offer_id) and (agent.as_before or not agent.memory.done_with(it.offer, need))]
            cands = [it for it in meets if it.offer["price"]["amount"] <= 0 or agent.affordable(it.offer, need.quantity)]
            if not cands:
                for it in meets:        # just what was asked for, and nothing left to pay it with: it waits, and nobody is told no
                    taken.add(it.offer_id)
                    if it.source != "search":
                        decisions.append(Decision("hold", it.offer_id, reason=f"meets need '{need.text}'; waits until there is money for it"))
                continue
            ranked = sorted(cands, key=lambda it: worth(it) - 0.15 * it.offer["price"]["amount"] / max(1.0, need.max_price),
                            reverse=True)
            best = ranked[0]
            price = best.offer["price"]["amount"]
            if price <= 0:  # free information: show it; reading it meets the need
                decisions.append(Decision("accept", best.offer_id, {"need": need.need_id},
                                          reason=f"free and matches need '{need.text}' (fit {fits[best.offer_id][1]:.2f})"))
                taken.add(best.offer_id)
                continue
            others, sellers = [], {best.producer}
            for it in ranked[1:]:  # one offer per other seller, at most two: whose price is worth asking for
                if prof.compare_quotes and it.producer not in sellers and it.offer["price"]["amount"] > 0 and len(others) < 2:
                    sellers.add(it.producer)
                    others.append([it.offer_id, round(worth(it), 4)])
            t = tested.get(best.offer_id, {})
            asked = {best.offer_id, *(oid for oid, _ in others)}
            decisions.append(Decision("buy", best.offer_id, {"need": need.need_id, "reservation": need.max_price,
                                                             "worth": round(worth(best), 4), "alternatives": others,
                                                             "then": [it.offer_id for it in ranked if it.offer_id not in asked and it.offer["price"]["amount"] > 0][:4]},
                                      reason=f"best match for need '{need.text}': fit {fits[best.offer_id][1]:.2f}, "
                                             f"trust {trust.get(best.producer, 0.5):.2f}, list {price} vs limit {need.max_price}"
                                             + (f", tested quality {t['q']:.2f} from {t['n']} report(s)" if t.get("n") else "")
                                             + (f"; also asking {len(others)} other seller(s) for a price" if others else "")))
            taken.add(best.offer_id)   # the others were only asked for a price: they may still be shown

        # close to a need, and not by its words what was asked for: bought by nobody but the principal
        for need in needs if prof.exact_words or agent.text_reader is not None else []:
            near = [it for it in ok if it.offer_id not in taken and not agent.memory.decided_for(it.offer, need)
                    and fits[it.offer_id][0] is need and 0.25 < fits[it.offer_id][1] < self.need_fit_min
                    and it.offer["price"]["amount"] <= need.max_price]
            for it in sorted(near, key=worth, reverse=True)[:min(2, prof.attention_per_tick)]:
                taken.add(it.offer_id)
                decisions.append(Decision("accept", it.offer_id, {"need": need.need_id, "near": True},
                                          reason=f"close to '{need.text}', but its words say otherwise"))

        # 4) curation within the attention budget (only for things not decided before)
        rest = [it for it in ok if it.offer_id not in taken
                and (agent.memory.is_news(it.offer) or it.source == "intent" and it.offer_id not in agent.memory.decided)]
        util = {it.offer_id: self._utility(agent, it, trust) for it in rest}
        eligible = [it for it in rest if util[it.offer_id] >= self.accept_threshold]
        explore_pool = [it for it in rest if util[it.offer_id] < self.accept_threshold
                        and agent.memory.categories[it.offer["category"]]["shown"] < self.explore_max_shows
                        and it.offer["price"]["amount"] <= prof.price_ceiling(it.kind, it.offer["category"])]
        slots = max(0, prof.attention_per_tick - obs.get("attention_used", 0))
        exploring = prof.explore and agent.rng.random() < self.explore_rate  # epsilon-style: not every tick
        if not exploring:
            explore_pool = []
        if exploring and not explore_pool and self.explore_slots and self.pull:
            # nothing unfamiliar arrived: go and find one thing from a category the principal never mentioned
            probe = await skills.call(agent, "search_local", explore=True, k=12)
            probe = [p for p in probe if p.offer_id not in {it.offer_id for it in items}]
            if probe:
                verdicts = await skills.call(agent, "x_safety" if skills.has("x_safety") else "labels_check", items=probe)
                probe = [p for p in probe if verdicts.get(p.offer_id, ("ALLOW", None))[0] == "ALLOW"]
                obs["items"].extend(probe)
                explore_pool = probe
                for p in probe:
                    util[p.offer_id] = self._utility(agent, p, trust)
        explore = min(self.explore_slots, len(explore_pool), slots)
        xs: dict = {}
        if skills.has("x_rank") and (len(eligible) > slots - explore or explore_pool):
            xs = await skills.call(agent, "x_rank", items=eligible + explore_pool)
            obs["used_x_rank"] = True

        def order_key(it):
            u = util[it.offer_id]
            if xs:
                return (1 - self.x_blend) * u + self.x_blend * xs.get(it.offer_id, {}).get("score", 0.0)
            return u

        eligible.sort(key=order_key, reverse=True)
        accepted: set[str] = set()
        places = slots - explore
        alien = {it.offer_id for it in eligible if it.source in UNASKED and agent.is_stranger(it.producer, it.offer["price"]["amount"])}
        limited = len(eligible) > places or prof.attention_per_day is not None
        few, few_found = (agent.strangers_left(places, found=x) if limited else places for x in (False, True))
        own, today = obs.get("browse", places), Counter()       # what the agent found by itself: how much of it, and of each seller
        for round_ in (1, 2):
            for it in eligible:
                found, strange = it.meta.get("browsed", False), it.offer_id in alien
                if len(accepted) >= places or it.offer_id in accepted or (strange and few <= 0):
                    continue
                if found:
                    if own <= 0 or (strange and few_found <= 0) or today[it.producer] >= agent.finds_left(it.producer):
                        continue
                    own -= 1
                    few_found -= strange
                    today[it.producer] += 1
                few -= strange
                accepted.add(it.offer_id)
                decisions.append(Decision("accept", it.offer_id, reason=self._accept_reason(agent, it, util, xs)))
            if prof.attention_per_day is not None:
                break                 # what strangers leave free today, somebody known may need later today
            few = few_found = places  # what is not looked at in this tick is lost: strangers can have what is left
        finds = [it for it in items if it.meta.get("browsed")]
        for it in finds:              # not worth showing, and nobody waits for an answer: it is not picked up a second time
            if it.offer_id not in accepted and util.get(it.offer_id, 0.0) < self.accept_threshold:
                agent.memory.passed.add(it.offer_id)
        if finds and not obs.get("model") and not any(it.offer_id in accepted for it in finds):
            agent.browsed_at = 0.0    # there is more on the shelf: the next tick will do (with a model, each look costs a question)
        if explore:
            pick_from = sorted(explore_pool, key=lambda it: (xs.get(it.offer_id, {}).get("score", 0.0) if xs
                                                              else util[it.offer_id]), reverse=True)
            for it in pick_from[:explore]:
                accepted.add(it.offer_id)
                decisions.append(Decision("accept", it.offer_id, {"explore": True},
                                          reason=f"exploring '{it.offer['category']}', which the principal never rated"
                                                 + (" (picked by x_rank)" if xs else "")))
        room = 2 * prof.attention_per_tick   # relevant, and others came first: the best of it is looked at again next tick
        for it in eligible:
            if it.offer_id in accepted or it.source == "search":
                continue
            if room > 0 and it.meta.get("held", 0) < self.hold_ticks:
                room -= 1
                accepted.add(it.offer_id)
                decisions.append(Decision("hold", it.offer_id, reason="relevant; waits for a tick with attention to spare"))
        for it in rest:
            if it.offer_id in accepted or it.source == "search":
                continue
            price_cap = prof.price_ceiling(it.kind, it.offer["category"])
            if it.offer["price"]["amount"] > price_cap and self._appeal(agent, it, trust) >= self.accept_threshold:
                why = "too-expensive"       # that, and nothing else
            elif util[it.offer_id] < self.accept_threshold:
                why = "off-topic"
            else:
                why = "attention-budget"
            decisions.append(Decision("reject", it.offer_id, {"reasons": [why]}, reason=EXPLAIN[why]))
        return decisions

    # ------------------------------------------------------------------ parts
    @staticmethod
    def _dedupe(items):
        best = {}
        for it in items:
            cur = best.get(it.offer_id)
            if cur is None or SOURCE_RANK.get(it.source, 9) < SOURCE_RANK.get(cur.source, 9):
                best[it.offer_id] = it
        return list(best.values())

    @staticmethod
    def _hard_reject(agent, it, verdict: str, trust: dict) -> str | None:
        prof = agent.profile
        if it.producer in agent.blocked:
            return "blocked"
        if verdict == "DROP":
            return "unsafe"
        if it.offer["category"] in prof.dislikes:
            return "disliked-category"
        if it.offer.get("minQuantity", 1) > prof.max_quantity:
            return "min-quantity"
        if it.kind == PHYSICAL and prof.region not in it.offer["shipping"]["regions"]:
            return "not-shippable"
        if it.kind == PHYSICAL and int(it.offer["shipping"].get("leadDays", 0)) > prof.max_lead_days:
            return "not-shippable"      # it is not there yet, and would be made in longer than this principal will wait (v0.7)
        if trust.get(it.producer, 0.5) < prof.min_trust:
            return "low-trust"
        return None

    @staticmethod
    def _appeal(agent, it, trust: dict) -> float:
        """What it is worth to the principal to see it, if it is not too expensive."""
        social = 0.08 * agent.memory.friend_precision(it.meta.get("from", "")) if it.source == "friend" else 0.0
        return agent.profile.like(it.offer["category"]) * (0.55 + 0.45 * trust.get(it.producer, 0.5)) + social

    @classmethod
    def _utility(cls, agent, it, trust: dict) -> float:
        ceiling = agent.profile.price_ceiling(it.kind, it.offer["category"])
        over = max(0.0, it.offer["price"]["amount"] / ceiling - 1.0) if ceiling > 0 else 0.0
        return cls._appeal(agent, it, trust) - 0.6 * over

    @staticmethod
    def _accept_reason(agent, it, util, xs) -> str:
        cat = it.offer["category"]
        base = f"principal's interest in '{cat}' is {agent.profile.like(cat):.2f}; utility {util[it.offer_id]:.2f}"
        if it.source == "friend":
            base += "; recommended by a friend"
        if xs:
            base += f"; x_rank position {xs.get(it.offer_id, {}).get('rank', '-')}"
        return base

    def _relationships(self, agent) -> list[Decision]:
        out = []
        mem = agent.memory
        for did, c in list(mem.producers.items()):
            if did in agent.blocked:
                continue
            if c["proposed"] >= self.block_after and mem.precision(did) < self.block_precision:
                out.append(Decision("block", did, reason=f"only {mem.precision(did):.0%} of {int(c['proposed'])} "
                                                         "proposals were worth the principal's attention"))
            elif (did not in agent.subscriptions and did in agent.producer_urls
                  and c["positive"] + 2 * c["bought_ok"] >= 3 and mem.trust(did) >= 0.65):
                out.append(Decision("subscribe", did, reason=f"delivered well {int(c['positive'] + c['bought_ok'])} "
                                                             f"times (trust {mem.trust(did):.2f})"))
        if agent.card_stale():
            out.append(Decision("share_card", None, reason="learned interests drifted from the last interest card"))
        return out
