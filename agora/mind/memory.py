"""Episodic memory of an agent's decisions and their outcomes."""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Callable

from .. import clock
from ..protocol.schema import INFORMATION, article, shelf_mark, wording


def _counter() -> defaultdict:
    return defaultdict(float)


CHEAPER = 0.95       # a price has to come down to this share of the lowest one seen before the same thing is news again
NOT_AGAIN_S = 3 * 86400.0      # what was sent back is not bought again for so long; the second time four times as long, and so on


class Recent:
    """A set that remembers its most recent members only, and since when it has them. What an agent has decided about an offer matters
    while the offer can still turn up; an agent that runs for months must not remember every offer it ever saw."""

    def __init__(self, limit: int = 20_000):
        self.limit = limit
        self._items: dict = {}

    def add(self, x, at: float | None = None) -> None:
        self._items.pop(x, None)
        self._items[x] = clock.now() if at is None else at
        if len(self._items) > self.limit:
            for old in list(self._items)[: max(1, self.limit // 10)]:
                del self._items[old]

    def discard(self, x) -> None:
        self._items.pop(x, None)

    def since(self, x) -> float:
        """When it was added last; long ago if it was not, or if nobody knows."""
        return self._items.get(x, 0.0)

    def written(self) -> dict:
        """As a node writes it down: the members, oldest first, and beside them since when."""
        return {"what": list(self._items), "since": [round(t, 3) for t in self._items.values()]}

    def update(self, items, since=()) -> None:
        """(If nobody has written down since when: until now, so that it counts for every request that is there already, and for none that is still to come.)"""
        since = list(since)
        for i, x in enumerate(items):
            self.add(x, since[i] if i < len(since) else None)

    def __ior__(self, items) -> "Recent":
        self.update(items)
        return self

    def __contains__(self, x) -> bool:
        return x in self._items

    def __iter__(self):
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)


class Memory:
    def __init__(self, maxlen: int = 400):
        self.events: deque = deque(maxlen=maxlen)
        self.producers: dict[str, defaultdict] = defaultdict(_counter)   # proposed/accepted/positive/negative/bought_ok/refunded/called_off
        self.friends: dict[str, defaultdict] = defaultdict(_counter)     # recommended/accepted/positive
        self.categories: dict[str, defaultdict] = defaultdict(_counter)  # shown/positive
        self.labs: dict[str, defaultdict] = defaultdict(_counter)        # n/err: how far a reviewer's scores were from our own experience
        self.decided = Recent()   # offers already shown or turned down (not re-shown)
        self.seen: dict[str, tuple[float, float]] = {}   # article shown to the principal -> the lowest price it was seen at, and when last
        self.no_deal: dict[str, float] = {}      # offer -> when its seller last would not give us a price for it
        self.no_use: dict[tuple[str, str], tuple[float, float | None]] = {}   # (a need, an offer) -> until when it is no answer to it, and at what price it would be
        self.passed = Recent(5_000)   # what the agent came across by itself and did not think worth showing: not looked at again
        self.bought = Recent()    # offers already bought for a request (see done_with)
        self.unsafe = Recent()    # offers turned down as unsafe/blocked/untrusted (never reconsidered)
        self.sent_back: dict[str, list[float]] = {}      # what went back (see shelf_mark) -> when, each time. And under "off:<producer>": when it had called off orders
        self.untried: dict[str, list[list[float]]] = {}  # a seller -> what this principal has of its goods, and has not had for long: [when it came, what it cost]
        self.no_at_once: dict[str, list[float]] = {}     # a seller -> when it last took back what it had agreed to, in that same moment (the last five times)
        self.lost_to: dict[str, float] = {}      # a seller ("text:" and it, for what is to be read) -> how much time went by, in pieces of less than an hour, until it called off what was paid
        # a need -> how often what was paid for it did not come and an hour had been lost; what was lost since the last time; when that was; and who had such things on offer
        # already when it happened first (but not whoever it was)
        self.let_down: dict[str, list] = {}
        self.read = Recent()      # hashes of texts the principal has: free ones they were shown, others they bought
        self.readings: dict[tuple[str, str], str] = {}   # (a need, the words of an offer) -> "fits", "open" or "no": read once, as neither changes
        self.offered = Recent()   # hashes of texts they were offered: the same one in a new offer is no news (they may still buy it)

    def keep_reading(self, need_id: str, offer: dict, verdict: str) -> None:
        """What a model that read both made of a request and an offer (agora/mind/reading.py)."""
        self.readings[need_id, wording(offer)] = verdict
        if len(self.readings) > 20_000:
            for old in list(self.readings)[:4_000]:
                del self.readings[old]

    def reading(self, need_id: str, offer: dict) -> str | None:
        return self.readings.get((need_id, wording(offer))) if self.readings else None

    def went_back(self, offer: dict, at: float | None = None) -> None:
        """Not this thing again for a while, whatever it costs tomorrow. (An offer changes with every change of its price. What
        was wrong with the thing does not. But the number on it stands for a whole batch, and it may have been this one
        piece: so not never.)"""
        self._not_again(shelf_mark(offer), at)

    def _not_again(self, mark: str, at: float | None) -> None:
        self.sent_back[mark] = [*self.sent_back.pop(mark, []), clock.now() if at is None else at][-6:]
        if len(self.sent_back) > 5_000:
            for old in list(self.sent_back)[:1_000]:
                del self.sent_back[old]

    def called_off(self, producer: str, at: float | None = None, goods: bool = True, lost_s: float = 3600.0) -> None:
        """It took an order that was paid, and gave the money back. That can happen: somebody else was quicker, or it cannot be made. Whoever does it twice running gets no
        order for a while, whatever it has on offer (longer every time, until it has delivered something): a maker that can make nothing would otherwise have the same request,
        and the money for it, for weeks, two days at a time. (That is what it costs: time. A shop of single pieces that has sold one to somebody who was quicker says so in the
        same second, and the next best is bought: that says nothing about the shop, and who came second three days running was not to buy there for weeks. Only whoever does
        it five times in a day is not asked again on that day. The eighteenth verification. And an hour is an hour in however many pieces, here as for the request.)"""
        mark = producer if goods else f"text:{producer}"
        self.lost_to[mark] = lost = self.lost_to.pop(mark, 0.0) + max(0.0, lost_s)
        while len(self.lost_to) > 1_000:
            del self.lost_to[next(iter(self.lost_to))]
        if lost < 3600.0:
            self.no_at_once[producer] = [*self.no_at_once.pop(producer, [])[-4:], clock.now() if at is None else at]
            while len(self.no_at_once) > 1_000:
                del self.no_at_once[next(iter(self.no_at_once))]
            return
        del self.lost_to[mark]
        c = self.producers[producer]
        c["called_off"] += 1
        c["goods_off"] += goods
        if c["called_off"] >= 2:
            self._not_again(f"off:{producer}", at)

    def delivered(self, producer: str, goods: bool = True) -> None:
        """Something of theirs has come and was kept: what they called off before that is forgotten. (A text for a cent does not make good what was lost waiting for a coat.)"""
        self.producers[producer].update(called_off=0, goods_off=0)
        for mark in (f"text:{producer}", *[producer] * goods):
            self.lost_to.pop(mark, None)
        self.sent_back.pop(f"off:{producer}", None)

    def kept_of(self, producer: str, after_s: float) -> tuple[float, float]:
        """What the goods of this seller cost that were kept and have been here for so long that it would have been found out if they were something else; and what those
        cost that came since. (One good jacket for thirty, and then three that are none, for sixty, a hundred and eighty and five hundred, all in one afternoon, and each
        of them paid on arrival for the one before it: the eighteenth verification.)"""
        lately, now = self.untried.get(producer, []), clock.now()
        if tried := [x for x in lately if now >= x[0] + after_s]:
            c = self.producers[producer]
            c["goods_kept"] = round(c["goods_kept"] + sum(cost for _, cost in tried), 2)
            self.untried[producer] = lately = [x for x in lately if now < x[0] + after_s]
        if not lately:
            self.untried.pop(producer, None)
        return (self.producers.get(producer) or {}).get("goods_kept", 0.0), round(sum(cost for _, cost in lately), 2)

    def was_let_down(self, need_id: str, by: str, lost_s: float, at: float | None = None, there: Callable[[], set[str]] = set) -> None:
        """What was paid for this request was called off, or never came, so many seconds after it had been ordered. (A few seconds are no loss: the next one is asked at once.)"""
        n, lost, since, others = self.let_down.pop(need_id, (0, 0.0, 0.0, []))
        lost += max(0.0, lost_s)
        if lost >= 3600.0:
            n, lost, since, others = n + 1, 0.0, clock.now() if at is None else at, others if n else sorted(there() - {by})[:500]
        self.let_down[need_id] = [n, lost, since, [x for x in others if x != by]]
        while len(self.let_down) > 500:
            del self.let_down[next(iter(self.let_down))]

    def times_let_down(self, need_id: str) -> int:
        return int(self.let_down.get(need_id, (0,))[0])

    def done_with(self, offer: dict, need=None) -> bool:
        """Not to be bought (for now), for this request or at all: unsafe, sent back lately, from somebody who does not deliver, or bought already. That holds for the request it was bought for, and
        for others that were open then; not for those that came later. An offer stands for everything that its seller has of something: who asks for coffee
        again on Friday wants another bag of it, and a maker uses up what it has bought and needs the next lot. (What there is to read is bought once.)"""
        oid = offer["offerId"]
        if oid in self.unsafe:
            return True
        if offer["kind"] == INFORMATION and offer["price"]["amount"] > 0 and offer.get("contentHash") in self.read:
            return True
        if oid in self.bought and (need is None or offer["kind"] == INFORMATION or need.purpose != "input" and need.created_at <= self.bought.since(oid)):
            return True
        if len(noes := self.no_at_once.get(offer["producer"], ())) >= 5 and clock.now() - noes[0] < 86400.0:
            return True
        return any((times := self.sent_back.get(mark)) and clock.now() < times[-1] + NOT_AGAIN_S * 4 ** (len(times) - 1)
                   for mark in ((shelf_mark(offer), f"off:{offer['producer']}") if self.sent_back else ()))

    def decided_for(self, offer: dict, need) -> bool:
        """Has it been shown, or turned down, since this was asked for? (What was shown for a request of last week can be the answer to one of today. What there is
        to read, they have read.)"""
        oid = offer["offerId"]
        return oid in self.decided and (offer["kind"] == INFORMATION or need.created_at <= self.decided.since(oid))

    def turned_down(self, offer_id: str) -> None:
        """Its seller will not give us a price for this (it is sold out, most of the time)."""
        self.no_deal.pop(offer_id, None)
        self.no_deal[offer_id] = clock.now()
        if len(self.no_deal) > 5_000:
            for old in list(self.no_deal)[:1_000]:
                del self.no_deal[old]

    def may_ask(self, offer_id: str) -> bool:
        """Is it any use to ask for a price for this? Not on the day its seller has said no, unless it comes back with it."""
        return clock.now() - self.no_deal.get(offer_id, float("-inf")) >= 86400.0

    def came_to_nothing(self, need_id: str, offer_id: str, asks: float | None = None, for_s: float = 86400.0) -> None:
        """It is just what this request asks for, and it is not to be had for it: its seller does not come down to the limit, or is not one that the rules let
        in, or is not there, or has taken the order and called it off. (Until v0.8 it went on counting as "there is something": the agent bargained over it anew in
        every round, up to the same price, asked nobody else, and the request was not broadcast. One in ten requests for goods ended that way.) ``asks``: as far as
        its seller came down: whoever may pay that asks again."""
        self.no_use.pop((need_id, offer_id), None)
        self.no_use[need_id, offer_id] = clock.now() + for_s, asks
        if len(self.no_use) > 5_000:
            for old in list(self.no_use)[:1_000]:
                del self.no_use[old]

    def of_no_use(self, need, offer_id: str) -> bool:
        until, asks = self.no_use.get((need.need_id, offer_id), (0.0, None))
        return until > clock.now() and (asks is None or need.max_price < asks)

    def saw(self, offer: dict) -> None:
        """The principal has been shown this."""
        what, price = article(offer), offer["price"]["amount"]
        if what is not None:
            self.seen[what] = (min(price, self.seen.pop(what, (price, 0.0))[0]), clock.now())
            if len(self.seen) > 20_000:
                for old in list(self.seen)[:2_000]:
                    del self.seen[old]

    def is_news(self, offer: dict) -> bool:
        """Would this be new to the principal? Every change of a price makes a new offer; that alone does not make the
        same mug news. It is again if it has become clearly cheaper than they have ever seen it, and not on the same day."""
        if offer["offerId"] in self.decided:
            return False
        before = self.seen.get(article(offer) or "")
        return before is None or 0 < offer["price"]["amount"] <= CHEAPER * before[0] and clock.now() - before[1] >= 86400.0

    def forget_strangers(self, keep, most: int = 3000) -> None:
        """Beyond ``most`` producers, those nothing ever came of are forgotten, the oldest first. ``keep(did)``
        says which must stay (someone we follow or have an order with)."""
        if len(self.producers) <= most:
            return
        for did in list(self.producers):
            c = self.producers[did]
            if not (c["bought_ok"] or c["refunded"] or c["positive"] or c["negative"] or c["called_off"] >= 2 or keep(did)):
                del self.producers[did]
                if len(self.producers) <= 0.8 * most:
                    return

    def record(self, kind: str, **data) -> None:
        self.events.append({"t": clock.now(), "kind": kind, **data})

    def trust(self, did: str) -> float:
        """Posterior mean that dealing with this producer turns out well (Beta(1,1) prior)."""
        c = self.producers.get(did)
        if not c:
            return 0.5
        good = c["positive"] + 2 * c["bought_ok"]
        bad = c["negative"] + 3 * c["refunded"] + c["called_off"]
        return (1 + good) / (2 + good + bad)

    def precision(self, did: str) -> float:
        """Share of this producer's proposals that were worth letting through."""
        c = self.producers.get(did)
        if not c:
            return 0.5
        return (1 + c["accepted"]) / (2 + c["proposed"])

    def friend_precision(self, did: str) -> float:
        c = self.friends.get(did)
        if not c:
            return 0.5
        return (1 + c["positive"]) / (2 + c["recommended"])

    def lab_weight(self, did: str, trusted: bool = False) -> float:
        """How much to rely on a reviewer's test scores.

        A reviewer the principal chose to rely on starts at 0.6; an unknown one at 0.1, because a test
        report with a real purchase behind it is cheap to stage. Either way the weight then follows how
        close the reviewer's scores were to what the agent found itself after buying: with mean absolute
        error e over n purchases the target is 1 - 2e (never under 0.05, never over 1), and the weight is
        the starting value and that target mixed 1 : n, so the first purchases move it only part of the way."""
        start = 0.6 if trusted else 0.1
        c = self.labs.get(did)
        if not c or c["n"] <= 0:
            return start
        mae = c["err"] / c["n"]
        prior = 1.0 / (1.0 + c["n"])  # the first observations move the weight only part of the way
        return prior * start + (1 - prior) * max(0.05, min(1.0, 1.0 - 2.0 * mae))

    def summary(self, n: int = 8) -> list[str]:
        out = []
        for e in list(self.events)[-n:]:
            what = {k: v for k, v in e.items() if k not in ("t", "kind")}
            out.append(f"{e['kind']}: " + ", ".join(f"{k}={v}" for k, v in what.items()))
        return out
