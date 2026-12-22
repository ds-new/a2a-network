"""Episodic memory of an agent's decisions and their outcomes."""

from __future__ import annotations

from collections import defaultdict, deque

from .. import clock


def _counter() -> defaultdict:
    return defaultdict(float)


class Recent:
    """A set that remembers its most recent members only. What an agent has decided about an offer matters
    while the offer can still turn up; an agent that runs for months must not remember every offer it ever saw."""

    def __init__(self, limit: int = 20_000):
        self.limit = limit
        self._items: dict = {}

    def add(self, x) -> None:
        self._items.pop(x, None)
        self._items[x] = None
        if len(self._items) > self.limit:
            for old in list(self._items)[: max(1, self.limit // 10)]:
                del self._items[old]

    def update(self, items) -> None:
        for x in items:
            self.add(x)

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
        self.producers: dict[str, defaultdict] = defaultdict(_counter)   # proposed/accepted/positive/negative/bought_ok/refunded
        self.friends: dict[str, defaultdict] = defaultdict(_counter)     # recommended/accepted/positive
        self.categories: dict[str, defaultdict] = defaultdict(_counter)  # shown/positive
        self.labs: dict[str, defaultdict] = defaultdict(_counter)        # n/err: how far a reviewer's scores were from our own experience
        self.decided = Recent()   # offers already shown or turned down (not re-shown)
        self.bought = Recent()    # offers already bought (never bought twice)
        self.unsafe = Recent()    # offers turned down as unsafe/blocked/untrusted (never reconsidered)
        self.read = Recent()      # hashes of texts the principal has: free ones they were shown, others they bought
        self.offered = Recent()   # hashes of texts they were offered: the same one in a new offer is no news (they may still buy it)

    def forget_strangers(self, keep, most: int = 3000) -> None:
        """Beyond ``most`` producers, those nothing ever came of are forgotten, the oldest first. ``keep(did)``
        says which must stay (someone we follow or have an order with)."""
        if len(self.producers) <= most:
            return
        for did in list(self.producers):
            c = self.producers[did]
            if not (c["bought_ok"] or c["refunded"] or c["positive"] or c["negative"] or keep(did)):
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
        bad = c["negative"] + 3 * c["refunded"]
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
