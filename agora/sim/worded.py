"""An economy in which words matter.

In the plain simulation a need is of a category, and any offer of that category will do. Here people ask for things with properties ("a frying
pan: for an induction hob, no Teflon"), makers and authors make things with properties, both say so in words, English or Chinese (the texts
are those of agora/sim/words.py), and a person who gets something else sends it back if it can be sent back. So an agent that cannot read costs its principal
money and time, and it costs the sellers their record, though they did nothing wrong.

    python -m agora.sim.run --words                      # agents that go by category and price
    python -m agora.sim.run --words --exact-words        # ... that buy only what is called just that, and ask about what comes closest (what a node does)
    python -m agora.sim.run --words --llm                # ... that have a model that reads (agora/mind/reading.py)
    python -m agora.sim.run --words --stand-in           # ... the same with a stand-in for it, which errs as often as a real one was measured to
"""

from __future__ import annotations

import random
import statistics
from collections import Counter

from .. import clock
from ..agents.consumer import Reaction
from ..agents.merchant import Listing
from ..mind.reading import FITS, NO, OPEN, Reader
from ..protocol.records import NOT_WANTED
from ..protocol.schema import INFORMATION, PHYSICAL, days_until_there, wording
from . import words
from .world import HOUR, Principal

OF_NO_USE = 0.2          # what something is worth that is not what was asked for, and stays because it cannot go back


class WordedPrincipal(Principal):
    """A person who knows what they want."""

    def __init__(self, world, name: str, rng: random.Random):
        super().__init__(world, name, rng)
        self.asked: list[dict] = []          # what they asked for, and when they got it
        self.picked: set[str] = set()        # what they chose to buy themselves, having read what it is
        self.got: Counter = Counter()

    def maybe_need(self) -> dict | None:
        need = super().maybe_need()
        if need is None:
            return None
        rng = random.Random(f"{self.world.cfg.seed}/{self.name}/words/{self.rounds_lived}")
        zh = "en" not in self.languages or ("zh" in self.languages and rng.random() < 0.5)
        req = words.request(rng.choice(words.BY_CATEGORY[need["category"]]), rng, zh, points=(1, 2))
        self.asked.append({**req, "kind": need["kind"], "category": need["category"], "max_price": need["max_price"], "round": self.rounds_lived, "at": clock.now(), "met": None,
                           "want": self.appetite(need["kind"], need["category"])})
        return {**need, "text": req["text"]}

    # ------------------------------------------------------------ is this it?
    def _spec(self, offer: dict) -> dict | None:
        lst = self.world.truth.get(offer["offerId"])
        return lst.spec if lst is not None else None

    def _asked_for(self, offer: dict) -> dict | None:
        """The request of theirs that this meets, an open one first."""
        fit = [a for a in self.asked if a["kind"] == offer["kind"] and words.misses(a, self._spec(offer)) == 0]
        return next((a for a in fit if a["met"] is None), fit[-1] if fit else None)

    def suits(self, offer: dict) -> bool:
        return offer["offerId"] in self.picked or self._asked_for(offer) is not None

    def react(self, offer: dict, visibility: str) -> Reaction:
        ask = self._asked_for(offer)
        if ask is None or ask["met"] is not None or offer["producer"] in self.cheated_by:
            r = super().react(offer, visibility)
        elif not offer["price"]["amount"]:
            ask["met"] = clock.now()
            r = Reaction(actions={"click", "dwell", "favorite"}, dwell_time=90.0)
        else:                      # just what they asked for
            later = self.world.cfg.waiting * days_until_there(offer["shipping"]) if offer["kind"] == PHYSICAL else 0.0
            most = round(min(self.left(), self.worth_about(offer["kind"], offer["category"]) * (1.0 - later)), 2)
            r = Reaction(actions={"click", "dwell", "favorite"}, dwell_time=60.0, wants_buy=most > 1.0 and offer["price"]["amount"] <= 1.15 * most, reservation=most)
        if r.wants_buy:
            self.picked.add(offer["offerId"])
            if ask is not None and ask["met"] is None:
                self.picked_at[offer["offerId"]] = ask["at"]      # (they have waited for it since they asked)
        return r

    def inspect(self, offer: dict) -> tuple[bool, int]:
        if not self.suits(offer):
            back = offer["kind"] == PHYSICAL
            self.got["sent back: not what was asked for" if back else "read and paid for: not what was asked for"] += 1
            if back:
                self.sent_back.add(offer["offerId"])
            return not back, 1
        ok, rating = super().inspect(offer)
        if ok and (ask := self._asked_for(offer)) is not None and ask["met"] is None:
            ask["met"] = clock.now()
        return ok, rating

    def _fault(self, offer: dict) -> str:
        """What is not what they asked for says so in its text: their agent has picked the wrong thing, and its seller has done nothing wrong."""
        return super()._fault(offer) if self.suits(offer) else NOT_WANTED

    def kept(self, offer: dict, amount: float) -> None:
        if self.suits(offer):
            ask = self._asked_for(offer) if offer["offerId"] not in self.picked else None
            now = self.appetite(offer["kind"], offer["category"], coming=False)
            super().kept(offer, amount)
            if ask is not None and ask.get("got") is None:            # (the first thing that is what they asked for)
                ask["got"] = offer["offerId"]
                if self.world.cfg.needs_are_needs and 0 < now < ask["want"]:         # it is worth what it was worth then
                    self.worth[offer["offerId"]][-1] *= ask["want"] / now
                self.worth[offer["offerId"]][-1] *= self.after_waiting(ask["at"])
        else:
            self.worth[offer["offerId"]].append(OF_NO_USE * self.valuation(offer))
            self.spent.append((clock.now(), amount))


    def gave_back(self, offer: dict, amount: float) -> None:
        super().gave_back(offer, amount)
        for a in self.asked:
            if a.get("got") == offer["offerId"]:
                a["met"], a["got"] = None, None


lines = words.lines


def listing(world, meta: dict, category: str, paid: bool, price: float, *, sku: str, cost: float, quality: float, look: float, wish: dict | None = None) -> Listing:
    """What a maker or an author has to offer: something with properties, described in words. ``wish``: which one (a line of ``lines`` and a choice in each of its
    groups), if it is made for somebody who asked; else whatever comes."""
    rng, honest = world.rng, meta["honest"]
    if wish is not None and "line" in wish:
        line = wish["line"]
        g = words.goods(line["product"], rng, rng.random() < 0.3, {a: line["values"][a][c] for a, c in enumerate(wish["choice"])})
    else:
        g = words.goods(rng.choice(words.BY_CATEGORY[category]), rng, rng.random() < 0.3)
    common = dict(sku=sku, title=g["title"], description=g["description"], category=category, tags=[category], quality=quality, look=look, honest=honest, spec=g)
    if meta["kind"] == PHYSICAL:
        return Listing(kind=PHYSICAL, list_price=price, cost=cost, inventory=rng.randint(4, 10), ship_regions=meta["regions"], **common)
    body = f"{g['title']}: {g['description']} " + " ".join(str(rng.randint(0, 999)) for _ in range(20))
    if paid:
        return Listing(kind=INFORMATION, list_price=price, content=body, teaser=g["title"], bait_content="lorem ipsum " * 20, **common)
    return Listing(kind=INFORMATION, list_price=0.0, content=body, **{**common, "honest": True})


class StandIn(Reader):
    """Reads by what is true, and errs as often as a real model was measured to (agora/sim/words.py). For experiments too large to
    ask one: that the two come to the same is checked by running some of them with the real one."""

    def __init__(self, person: WordedPrincipal, *, seed: int, takes_wrong: float = 0.0, overlooks: float = 0.0, asks: float = 0.0, **kw):
        super().__init__(None, **kw)       # type: ignore[arg-type]
        self.person, self.rng = person, random.Random(seed)
        self.takes_wrong, self.overlooks, self.asks = takes_wrong, overlooks, asks

    async def read(self, agent, items: list, needs: list | None = None) -> None:
        needs, items = self.unread(agent, agent.profile.open_needs() if needs is None else needs, items)
        if not items:
            return
        for n in needs:
            ask = next(a for a in reversed(self.person.asked) if a["text"] == n.text)
            for it in items:
                if it.kind == n.kind and it.offer["category"] == n.category:
                    miss, u = words.misses(ask, self.person._spec(it.offer)), self.rng.random()
                    v = (NO if u < self.overlooks else OPEN if u < self.overlooks + self.asks else FITS) if miss == 0 else FITS if miss == 1 and u < self.takes_wrong else NO
                    agent.memory.keep_reading(n.need_id, it.offer, v)
        agent.metrics.inc("llm_calls")
        agent.metrics.inc("texts_read", len(items))


class StandInSeller(Reader):
    """The same for who answers requests: it knows what it has, and what is asked for."""

    def __init__(self, world, *, seed: int, takes_wrong: float = 0.0, overlooks: float = 0.0, asks: float = 0.0, **kw):
        super().__init__(None, **kw)       # type: ignore[arg-type]
        self.world, self.rng, self.takes_wrong, self.overlooks = world, random.Random(seed), takes_wrong, overlooks

    async def read_requests(self, agent, requests: list[dict], offers: list[dict]) -> None:
        asked = {}
        for r in requests:
            person = self.world.principals.get(r["consumer"])
            ask = next((a for a in reversed(getattr(person, "asked", ())) if a["text"] == r["text"]), None)
            for o in offers if ask is not None else ():
                at = (r["intentId"], wording(o))
                if self._may_answer(r, o) and at not in agent.answers:
                    miss, u = words.misses(ask, self.world.truth[o["offerId"]].spec), self.rng.random()
                    agent.answers[at] = asked[at] = (NO if u < self.overlooks else FITS) if miss == 0 else FITS if miss == 1 and u < self.takes_wrong else NO
        if asked:
            agent.metrics.inc("llm_calls")
            agent.metrics.inc("texts_read", len({w for _, w in asked}))

    async def configure(self, agent, requests: list[dict], lines: list[dict]) -> dict:
        """What can be made here for whom, by what is true: the line of that kind of thing, and of each group a choice that is what they ask for (where they ask for
        nothing, the first). It errs as a model was measured to: says that something cannot be made that can (``overlooks``), and makes what misses one point,
        instead of that, or of saying that it cannot be made (``takes_wrong``)."""
        out: dict = {}
        self.said_nothing_about = set()
        for r in requests:           # (whoever asks in the same words asks for the same)
            ask = next((a for p in self.world.principals.values() for a in reversed(getattr(p, "asked", ())) if a["text"] == r["text"]), None)
            for k, line in enumerate(lines) if ask is not None else ():
                if line["product"] != ask["product"] or (line["kind"], line["category"]) != (r["kind"], r["category"]):
                    continue
                fine = [[c for c, v in enumerate(vs) if a not in ask["asks"] or v in ask["asks"][a][0]] for a, vs in enumerate(line["values"])]
                wrong = [[c for c in range(len(vs)) if c not in ok] for vs, ok in zip(line["values"], fine)]
                u, can = self.rng.random(), all(fine)
                if (can and u < self.overlooks) or (not can and u >= self.takes_wrong):
                    continue
                choice = [ok[0] if ok else 0 for ok in fine]
                if can and u < self.overlooks + self.takes_wrong and any(wrong):
                    a = self.rng.choice([a for a, w in enumerate(wrong) if w])
                    choice[a] = wrong[a][0]
                out[r["id"]] = (k, choice)
        if requests:
            agent.metrics.inc("llm_calls")
            agent.metrics.inc("asked_what_to_make", len(requests))
        return out


def note_answer(world, seller, to: str, offer: dict, request: str | None) -> None:
    """A seller comes to somebody's door in answer to their request. With what they asked for?"""
    if request is None or (got := seller.store.intents.get(request)) is None or (lst := world.truth.get(offer["offerId"])) is None:
        return
    ask = next((a for a in reversed(getattr(world.principals.get(to), "asked", ())) if a["text"] == got[1]["text"]), None)
    if ask is not None:
        what = "what was asked for" if words.misses(ask, lst.spec) == 0 else "something else"
        world.answered[what if world.meta[seller.did]["honest"] else f"{what}, from a cheat"] += 1


def summary(world) -> dict:
    """What became of the requests. The last three rounds' are left out: there was no time for them."""
    asked, had = [], []
    for c in world.consumers:
        p = world.principals[c.did]
        for a in p.asked:
            if a["round"] <= len(world.rounds) - 3:
                asked.append(a)
                had.append(any(t >= a["at"] - 48 * HOUR and offer["kind"] == a["kind"] and price <= 1.15 * a["max_price"] and words.misses(a, spec) == 0
                               and (a["kind"] != PHYSICAL or c.profile.region in offer["shipping"]["regions"]) for t, price, offer, spec in world.on_offer))
    met = [a for a in asked if a["met"] is not None]
    got = sum((world.principals[c.did].got for c in world.consumers), Counter())
    agents = [c.metrics.counters for c in world.consumers]
    sellers = [m.metrics.counters for m in world.sellers]
    to_order = {}
    if world.cfg.to_order is not None:
        # What makers offered by what a request said, and what came of it. Since v0.7 the thing is made when an order for it is paid, so an offer that
        # nobody took cost its maker nothing; "bought" counts the orders, and "by who asked" those by the agent whose request it was made for (an
        # offer stands for everybody, and several makers may offer the same thing for one request).
        # (whose request it was made for: by the words it was made for, which the maker keeps beside the thing. The request itself is gone from
        # everybody's store by the end of the week: it ran out)
        asked_by = {a["text"]: c.did for c in world.consumers for a in getattr(world.principals[c.did], "asked", ())}
        made = [(m, sku) for m in world.sellers for sku in m.made_for.values() if sku in m.listings]
        for_whom = {(m.did, sku): asked_by.get(m.asked_words.get(sku, "")) for m, sku in made}
        orders = [(m, sku, o) for m, sku in made for o in m._orders.values() if o.get("sku") == sku]
        to_order = {"made_as_asked": int(sum(m.get("made_as_asked", 0) for m in sellers)),
                    "of_them_bought": len({(m.did, sku) for m, sku, _ in orders}),
                    "of_them_bought_by_who_asked": len({(m.did, sku) for m, sku, o in orders
                                                        if o["buyer"] == for_whom.get((m.did, sku))}),
                    "sellers_asked_what_to_make": int(sum(m.get("asked_what_to_make", 0) for m in sellers)),
                    "made_whatever_came_next": int(sum(m.get("made_to_order", 0) for m in sellers)),
                    "made_whatever_came_next_honest": int(sum(m.metrics.counters.get("made_to_order", 0) for m in world.sellers
                                                              if world.meta[m.did]["honest"]))}
    return {"requests": len(asked), "somebody_had_it": sum(had), "met": len(met), "share_met": round(len(met) / len(asked), 3) if asked else None, **to_order,
            "share_met_of_those_somebody_had": round(sum(a["met"] is not None for a, h in zip(asked, had) if h) / max(1, sum(had)), 3),
            "hours_until_met": round(statistics.median((a["met"] - a["at"]) / HOUR for a in met), 1) if met else None, **{k.replace(": ", "_").replace(" ", "_"): v for k, v in sorted(got.items())},
            "asked_about": int(sum(m.get("asked_about", 0) for m in agents)), "questions_to_the_model": int(sum(m.get("llm_calls", 0) for m in agents)),
            "texts_read": int(sum(m.get("texts_read", 0) for m in agents)), "sellers_questions": int(sum(m.get("llm_calls", 0) for m in sellers)),
            "answers_of_sellers": dict(world.answered)}
