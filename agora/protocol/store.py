"""Each agent's local, verified view of the network's signed objects.

There is no shared database: agents learn objects from direct exchanges and gossip, verify every
signature on intake, and derive their own statistics (popularity, sales, refund rates) from what they
can verify.

v0.4: a node keeps what is of use to it, and only as long as it is.

* Every object belongs to one or more *topics*: the category it is about, ``trade/<category>`` for inputs
  of someone's production, ``labels:<labeler>`` for moderation labels. Agents exchange objects topic by
  topic (see agents/base.py), so what a node stores and verifies grows with what it is interested in, not
  with the size of the network.
* Objects go when they expire, when their author replaces them (a card by a newer card, an offer by a newer offer
  of the same article: a seller that cuts a price says so once), or when a limit is reached: per
  author, per topic, and per kind. Nothing here grows for ever. A full topic keeps its newest objects, so
  agents that carry the same topic end up holding much the same ones, and tell each other from which date on
  they still take more (``floors``).
* Where more is offered on a topic than a full shelf holds for two days, an agent takes a share of it: the sellers whose number falls to it, half
  of them, a quarter, a sixteenth at the least (``shares``); and the same with buyers and what they ask for, by itself. Each agent has a number of its own, so
  what one does not carry another does. So what goes to one agent does not grow with the network. Whoever needs something that is not in its share asks
  for it (``agora.find``), and what an agent has asked for it keeps for two days, whoever's it is and however full the shelf (``asked``).
* What an escrow says about a seller (``add_record``) can stand in for the settlements themselves: a buyer
  asks for it when it is about to deal with that seller, instead of storing everyone's purchases.
"""

from __future__ import annotations

import hashlib
import heapq
import math
import weakref
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Callable, Iterable

from .. import clock
from ..crypto import SeenGood, SignatureError, jws_decode_unverified
from .packing import Known
from .records import not_wanted, verify_label, verify_record, verify_review, verify_settlement
from .schema import (TYP, ProtocolError, article, card_is_for, endorsement_chain, verify_capability_card, verify_intent,
                     verify_interest_card, verify_offer)

_KIND_BY_TYP = {v: k for k, v in TYP.items()}
GOSSIP_KINDS = ("offer", "endorsement", "settlement", "review", "label", "intent", "interest", "capability")
CORE_KINDS = frozenset({"offer", "label", "intent", "interest", "capability"})   # what every node carries for its topics
EVIDENCE_KINDS = frozenset({"endorsement", "settlement", "review"})              # ... and what graph-based reputation needs on top
MAX_TOKEN = 256 * 1024                      # characters in one object ...
MAX_OF_KIND = {"interest": 16_000, "intent": 16_000, "capability": 32_000, "offer": 128 * 1024}   # ... and in some there is less to say
KEEP_EVIDENCE_S = 90 * 86400.0              # settlements and reviews older than this no longer count
# How many live objects of a kind one author can have in a store, and how many of a kind there can be.
# An author over its limit loses its oldest one. A full table loses what comes from authors nobody here knows.
PER_AUTHOR = {"offer": 16, "endorsement": 40, "settlement": 100_000, "review": 100, "label": 5_000, "intent": 12,
              "interest": 1, "capability": 1}
PER_KIND = {"offer": 12_000, "endorsement": 6_000, "settlement": 30_000, "review": 30_000, "label": 5_000,
            "intent": 6_000, "interest": 12_000, "capability": 3_000}
# How many objects of a class are kept on one topic. ("report": information about someone else's goods.)
# Buyers care about supply and pass on supply; sellers care about demand and pass on demand (see DEMAND_SIDE).
PER_TOPIC = {"offer": 240, "report": 100, "endorsement": 120, "settlement": 400, "review": 300, "label": 2_000,
             "intent": 60, "interest": 60, "capability": 120}
DEMAND_SIDE = {**PER_TOPIC, "offer": 60, "report": 30, "intent": 1_000, "interest": 4_000}


def topic(category: str, trade: bool = False) -> str:
    """The topic a category belongs to. Inputs for someone's production are a trade of their own."""
    return f"trade/{category}" if trade else category


def label_topic(labeler: str) -> str:
    return f"labels:{labeler}"


@dataclass(frozen=True)
class Parsed:
    """One verified object, as any node would read it. Shared between stores in one process: never changed."""
    kind: str
    key: str                 # what it is known by among its kind: its content id, or "<contract>:<outcome>"
    token: str
    payload: dict
    author: str
    topics: tuple[str, ...]
    issued: float
    expires: float
    gid: bytes               # its name when two agents compare what they hold
    embedded: tuple[str, ...] = ()   # the offer inside an endorsement, the settlement inside a review
    digest: bytes = b""      # of the token
    lot: int = 0             # the number of the seller (or buyer) it is about: who takes a share of a topic takes some of them
    # the keys it goes by in every store that has it: made once, not once in each of a thousand stores
    name: tuple[str, str] = field(init=False)              # (kind, key)
    by: tuple[str, str] = field(init=False)                # (kind, author)
    age: tuple[float, bytes] = field(init=False)           # (issued, gid)
    end: tuple[float, str, str] = field(init=False)        # (expires, kind, key)
    version: tuple[float, str] = field(init=False)         # (issued, key)
    entry: tuple[str, dict] = field(init=False)            # (token, payload)
    cls: str = field(init=False)                           # its kind; "report" for an offer that is about somebody else's goods

    def __post_init__(self):
        for k, v in (("name", (self.kind, self.key)), ("by", (self.kind, self.author)), ("age", (self.issued, self.gid)),
                     ("end", (self.expires, self.kind, self.key)), ("version", (self.issued, self.key)), ("entry", (self.token, self.payload)),
                     ("cls", "report" if self.kind == "offer" and self.payload.get("about") else self.kind)):
            object.__setattr__(self, k, v)


class _Shared:
    """Objects already verified by some store in this process: the last few thousand, and all that some store still
    holds. One agent alone gains little from it; a simulation of a thousand agents verifies, parses and
    keeps every object once instead of a thousand times. What is remembered depends on the token alone;
    anything that depends on who asks or when is decided again by each store."""

    def __init__(self, limit: int = 5_000):
        self.limit = limit
        self._items: dict[bytes, Parsed] = {}
        self._held: weakref.WeakValueDictionary[bytes, Parsed] = weakref.WeakValueDictionary()

    def get(self, digest: bytes) -> Parsed | None:
        return self._items.get(digest) or self._held.get(digest)

    def put(self, digest: bytes, obj: Parsed) -> None:
        if len(self._items) >= self.limit:
            for old in list(self._items)[: max(1, self.limit // 4)]:
                del self._items[old]
        self._items[digest] = self._held[digest] = obj


SHARED = _Shared()


def lot_of(did: str) -> int:
    return int.from_bytes(hashlib.blake2b(did.encode(), digest_size=4).digest(), "big")


def _without(p: dict, *names: str) -> dict:
    return {k: v for k, v in p.items() if k not in names}


def parse(token: str, digest: bytes | None = None) -> Parsed | None:
    """Verify one signed object and say what it is. None if it is not a valid object of a kind stores keep."""
    digest = digest or SeenGood.digest(token)
    hit = SHARED.get(digest)
    if hit is not None:
        return hit
    try:
        kind = _KIND_BY_TYP.get(jws_decode_unverified(token)[0].get("typ", ""))
        embedded: tuple[str, ...] = ()
        if kind == "offer":
            p = verify_offer(token)
            key, author, topics = p["offerId"], p["producer"], (topic(p["category"], bool(p.get("trade"))),)
            issued, expires = p["createdAt"], p["expiresAt"]
        elif kind == "endorsement":
            chain, ep = endorsement_chain(token), jws_decode_unverified(token)[1]
            offer = chain["offer"]
            p = {**_without(ep, "offer", "parent"), "endorsers": chain["endorsers"], "producer": offer["producer"]}
            key, author, topics = p["endorsementId"], p["endorser"], (topic(offer["category"], bool(offer.get("trade"))),)
            issued, expires, embedded = p["at"], offer["expiresAt"], (chain["offerToken"],)
        elif kind == "settlement":
            p = _without(verify_settlement(token), "checkout")
            key, author, topics = f"{p['escrowId']}:{p['status']}", p["escrow"], (p["category"], topic(p["category"], True))
            issued, expires = p["at"], p["at"] + KEEP_EVIDENCE_S
        elif kind == "review":
            full = verify_review(token)
            st = jws_decode_unverified(full["settlement"])[1]
            p = {**_without(full, "settlement"), "escrowId": st["escrowId"], "category": st["category"]}
            key, author, topics = p["reviewId"], p["reviewer"], (st["category"], topic(st["category"], True))
            issued, expires, embedded = p["at"], p["at"] + KEEP_EVIDENCE_S, (full["settlement"],)
        elif kind == "label":      # (a warning is for everybody)
            p = verify_label(token)
            key, author, topics, issued, expires = p["labelId"], p["labeler"], (label_topic(p["labeler"]),), p["at"], p["exp"]
        elif kind == "intent":
            p = verify_intent(token)
            key, author, topics = p["intentId"], p["consumer"], (topic(p["category"], bool(p.get("trade"))),)
            issued, expires = p["createdAt"], p["expiresAt"]
        elif kind == "interest":
            p = verify_interest_card(token)
            key, author, topics = p["cardId"], p["agent"], tuple(topic(c, bool(p.get("trade"))) for c in p["categories"])
            issued, expires = p["issuedAt"], p["expiresAt"]
        elif kind == "capability":
            p = verify_capability_card(token)
            key, author = p["capId"], p["agent"]
            topics = tuple(topic(c, bool(v.get("trade"))) for c, v in p["categories"].items())
            issued, expires = p["issuedAt"], p["expiresAt"]
        else:
            return None
    except (ProtocolError, SignatureError, KeyError, TypeError, ValueError, AttributeError, RecursionError):
        return None
    about = {"offer": (p.get("about") or {}).get("producer"), "endorsement": p.get("producer"), "settlement": p.get("merchant"), "review": p.get("subject")}
    obj = Parsed(kind, key, token, p, author, topics, float(issued), float(expires),
                 hashlib.blake2b(f"{kind}:{key}".encode(), digest_size=8).digest(), embedded, digest, lot_of(about.get(kind) or author))
    SHARED.put(digest, obj)
    return obj


COVERS_S = 48 * 3600.0       # a full topic should reach back at least so far ...
SHARES_CHANGE_S = 12 * 3600.0       # ... and whether it does is seen some time after the share has been changed
SMALLEST_SHARE = 4           # one in 2**4. (Everybody can see which sellers fall to an agent, so somebody with many names can crowd its shelf: but not make it look away from the rest)
KEEPS_ASKED_S, MOST_ASKED = 48 * 3600.0, 400     # how long something is kept because it was asked for, and how much of that


def side(cls: str) -> str:
    """Shares are taken of sellers and of buyers apart: too many offers are no reason to miss what people ask for."""
    return "buyers" if cls in ("intent", "interest") else "sellers"


def _names(holdings: bytes) -> set[bytes]:
    return {holdings[i:i + 8] for i in range(0, len(holdings) - 7, 8)}


class ObjectStore:
    def __init__(self, trusted_escrows: set[str] | None = None):
        self.trusted_escrows = set(trusted_escrows or ())
        self.offers: dict[str, tuple[str, dict]] = {}
        self.offers_by_producer: dict[str, list[str]] = defaultdict(list)
        self.endorsements: dict[str, tuple[str, dict]] = {}
        self.endorsements_by_offer: dict[str, list[str]] = defaultdict(list)
        self.settlements: dict[str, tuple[str, dict]] = {}
        self.settlements_by_merchant: dict[str, list[str]] = defaultdict(list)
        self.purchases_by_offer: dict[str, int] = defaultdict(int)
        self.reviews: dict[str, tuple[str, dict]] = {}
        self.reviews_by_subject: dict[str, list[str]] = defaultdict(list)
        self.labels: dict[str, tuple[str, dict]] = {}
        self.labels_by_subject: dict[str, list[str]] = defaultdict(list)
        self.intents: dict[str, tuple[str, dict]] = {}
        self.interest_cards: dict[str, tuple[str, dict]] = {}    # agent DID -> its latest card
        self.capability_cards: dict[str, tuple[str, dict]] = {}  # agent DID -> its latest capability card
        self.records: dict[str, dict[str, dict]] = {}            # seller DID -> escrow DID -> what that escrow says of it
        self.known: Callable[[str], bool] = lambda did: False    # authors this agent has a reason to keep (set by the agent)
        self.owner: str | None = None                            # whose store this is: its own objects are not counted
        self.per_author, self.per_kind, self.per_topic = dict(PER_AUTHOR), dict(PER_KIND), dict(PER_TOPIC)
        self.version = 0
        self.refused = 0             # tokens that were not valid objects
        self._objects: dict[tuple[str, str], Parsed] = {}                       # (kind, key) -> object
        self._topics: dict[str, dict[bytes, Parsed]] = defaultdict(dict)        # topic -> gossip id -> object
        self._ages: dict[tuple[str, str], list[tuple[float, bytes]]] = defaultdict(list)   # (topic, class) -> heap, oldest first
        self._held: dict[tuple[str, str], int] = defaultdict(int)               # (topic, class) -> how many
        self.floors: dict[tuple[str, str], float] = {}   # full (topic, class) -> objects issued before this are not taken
        self.shares: dict[tuple[str, str], int] = {}         # (topic, side) on which there is too much -> k: one seller (buyer) in 2**k is carried ...
        self.lot = 0                             # ... those whose number ends like this one
        self._shared_at: dict[tuple[str, str], float] = {}   # when that was last changed
        self._asked: dict[bytes, tuple[float, str, Parsed]] = {}  # what this agent has asked for -> (until when it is kept for that, about what it asked whom)
        self._by_author: dict[tuple[str, str], int] = defaultdict(int)     # (kind, author) -> how many (cards: one)
        self._crowds: dict[tuple[str, str], list] = {}     # ... which ones, oldest first, for those who have sent more than their share
        self._nth = 1 << 40
        self._article: dict[str, Parsed] = {}     # article (see schema.article) -> the newest offer of it
        self._latest: dict[str, tuple[float, str]] = {}   # ... and which one was the newest, when that is not here (any more)
        self._was: dict[str, str] = {}            # offer that was replaced -> the article it was for
        self._turned: dict[bytes, tuple[float, str, tuple[str, ...], bool]] = {}   # what is out there and not kept here (see _turn_down)
        self._uncounted: dict[tuple[str, str], set[bytes]] = defaultdict(set)   # on a topic past its limit: from those we deal with
        self._count: dict[str, int] = defaultdict(int)
        self._expiry: list[tuple[float, str, str]] = []
        # digests of tokens looked at since yesterday, and not here: no good, or gone again. Not looked at twice (and those of the day before)
        self._seen: set[bytes] = set()
        self._seen_before: frozenset[bytes] = frozenset()
        self._seen_since = clock.now()
        self._max_seen = 60_000

    # ------------------------------------------------------------------ intake
    def add(self, token: str, wanted: Callable[[str, tuple[str, ...]], bool] | None = None, *, whoever: bool = False, asked: str | None = None,
            until: float | None = None) -> tuple[str, dict] | None:
        """Verify and insert; returns (kind, payload) if it was new, else None. ``wanted(kind, topics)``: take
        it only if this says so (used for what other agents send along without being asked). ``whoever``: also if it is of somebody who does not
        fall to us (it was brought to our door). ``asked``: this agent has asked for it (a name for what about, and whom), and keeps it for a while (``until``), however full the shelf is."""
        if not isinstance(token, str) or len(token) > MAX_TOKEN:
            return None
        digest = SeenGood.digest(token)
        if not (asked is not None or whoever) and (digest in self._seen or digest in self._seen_before):        # (it can have been turned away for whose it is)
            return None
        obj = parse(token, digest)
        if obj is not None and self._objects.get(obj.name) is obj:
            if asked is not None:
                self._keep_asked(obj, asked, until)
                for inside in obj.embedded:         # (the offer that it speaks for: that is what we want)
                    self.add(inside, whoever=whoever, asked=asked, until=until)
            return None
        if obj is None:
            self.refused += 1
            self._remember(digest)
            return None
        if wanted is not None and not wanted(obj.kind, obj.topics):
            return None
        digest = obj.digest         # (the same bytes for everybody who has it)
        if len(token) > MAX_OF_KIND.get(obj.kind, MAX_TOKEN) or (
                obj.kind == "interest" and obj.author != self.owner and not card_is_for(obj.payload, self.owner)):
            # (an interest card that is not public was given to somebody. It is not theirs to pass on, and whoever
            # acts on it approaches people who have not asked for that)
            self.refused += 1
            self._remember(digest)
            return None
        if self._insert(obj, whoever, asked, until):
            return obj.kind, obj.payload
        self._remember(digest)
        return None

    def add_many(self, tokens: Iterable[str]) -> int:
        return sum(1 for t in tokens if self.add(t) is not None)

    def _remember(self, digest: bytes) -> None:
        if len(self._seen) >= self._max_seen // 2:
            self._seen_before, self._seen, self._seen_since = frozenset(self._seen), set(), clock.now()
        self._seen.add(digest)

    def _turn_down(self, o: Parsed, no_room: bool = False) -> None:
        """Another agent has this and we do not want it, for a reason of our own (we know something newer, its author has more
        than enough here). Our list of what we have names it as well, for a day: else whoever has it sends it with every
        exchange, and enough of that keeps everything else from getting through. ``no_room``: there was nothing else against it, and when we look
        for something it may be just that (see ``holdings``)."""
        if len(self._turned) >= 4000:
            for k in list(self._turned)[:1000]:
                del self._turned[k]
        self._turned[o.gid] = (min(o.expires, clock.now() + 86400.0), o.kind, o.topics, no_room)

    def _replaced(self, o: Parsed, what: str) -> None:
        self._turn_down(o)
        if len(self._was) >= 5000:
            for k in list(self._was)[:2500]:
                del self._was[k]
        self._was[o.key] = what

    def _insert(self, o: Parsed, whoever: bool = False, asked: str | None = None, until: float | None = None) -> bool:
        now = clock.now()
        if o.issued > now + 300 or o.name in self._objects or "for" in o.payload:      # (a price for one agent is between two)
            return False
        what = article(o.payload) if o.kind == "offer" else None
        if what is not None:
            # what its seller said last about an article counts, also when that has run out: what it said before does not
            # come back then (it may still be going round)
            cur = self._article.get(what)
            last = cur.version if cur is not None else self._latest.get(what)
            if last is not None and o.version < last:
                self._replaced(o, what)
                return False
            if cur is not None:
                if asked is None and cur.gid in self._asked:         # (what we asked for has another price now: it is still what we asked for)
                    until, asked, _ = self._asked.pop(cur.gid)
                self._replaced(cur, what)
                self._remove(cur)
            self._was_latest(what, o.version)       # (until it is in)
        if o.expires < now:
            return False
        if o.kind == "settlement" and self.trusted_escrows and o.author not in self.trusted_escrows:
            self._turn_down(o)
            return False   # the word of an escrow this agent does not trust proves nothing to it
        if o.kind in ("interest", "capability"):   # one card per agent: the newest
            held = (self.interest_cards if o.kind == "interest" else self.capability_cards).get(o.author)
            if held is not None:
                cur = self._objects[(o.kind, held[1]["cardId" if o.kind == "interest" else "capId"])]
                self._turn_down(o if cur.issued >= o.issued else cur)
                if cur.issued >= o.issued:
                    return False
                self._remove(cur)
        mine = asked is not None or self.known(o.author)
        cls = o.cls
        topics = [t for t in o.topics if mine or o.issued > self.floors.get((t, cls), 0.0) and (whoever or not self.shares or self._falls_to_us(o, t))]
        if not topics:   # older than anything still kept on its topics, or of somebody else's share
            return False
        entry, p = o.entry, o.payload
        if o.kind == "offer":
            self.offers[o.key] = entry
            self.offers_by_producer[o.author].append(o.key)
            if what is not None:
                self._article[what] = o
                self._latest.pop(what, None)
        elif o.kind == "endorsement":
            self.endorsements[o.key] = entry
            self.endorsements_by_offer[p["offerId"]].append(o.key)
        elif o.kind == "settlement":
            self.settlements[o.key] = entry
            self.settlements_by_merchant[p["merchant"]].append(o.key)
            if p["status"] == "released":
                for oid in p["offerIds"]:
                    self.purchases_by_offer[oid] += 1
        elif o.kind == "review":
            self.reviews[o.key] = entry
            self.reviews_by_subject[p["subject"]].append(o.key)
        elif o.kind == "label":
            self.labels[o.key] = entry
            self.labels_by_subject[p["subject"]].append(o.key)
        elif o.kind == "intent":
            self.intents[o.key] = entry
        elif o.kind == "interest":
            self.interest_cards[o.author] = entry
        elif o.kind == "capability":
            self.capability_cards[o.author] = entry
        self._objects[o.name] = o
        self._turned.pop(o.gid, None)
        for t in topics:
            self._topics[t][o.gid] = o
            self._held[(t, cls)] += 1
            heapq.heappush(self._ages[(t, cls)], o.age)
        self._by_author[o.by] += 1
        if (crowd := self._crowds.get(o.by)) is not None:
            self._nth += 1
            heapq.heappush(crowd, (o.issued, self._nth, o))
        self._count[o.kind] += 1
        if math.isfinite(o.expires):
            heapq.heappush(self._expiry, o.end)
        self.version += 1
        self._keep_asked(o, asked, until)
        for token in o.embedded:
            self.add(token, whoever=whoever, asked=asked, until=until)
        self._keep_within_limits(o)
        return o.name in self._objects   # (older than everything kept on a full topic, it went straight out again)

    # ------------------------------------------------------------- what this agent has asked for
    def _keep_asked(self, o: Parsed, asked: str | None, until: float | None = None) -> None:
        if asked is not None and o.author != self.owner:
            self._asked.pop(o.gid, None)
            self._asked[o.gid] = (clock.now() + KEEPS_ASKED_S if until is None else until, asked, o)
            while len(self._asked) > MOST_ASKED:        # (the oldest of what we have most of: neither the answers to another question push something out, nor another one's answers to the same)
                most = Counter(on for _, on, _ in self._asked.values()).most_common(1)[0][0]
                self._let_go(next(gid for gid, (_, on, _) in self._asked.items() if on == most))

    def asked_for(self) -> dict[str, list]:
        """What is kept because this agent has asked for it: name -> [until when, about what it asked whom]. A node writes it down: see ``add``."""
        return {gid.hex(): [until, on] for gid, (until, on, _) in self._asked.items()}

    def _let_go(self, gid: bytes) -> None:
        """It is no longer kept because it was asked for. It stays if it would have been taken anyway."""
        _, _, o = self._asked.pop(gid)
        if self._objects.get(o.name) is not o or self.known(o.author):
            return
        for t in o.topics:
            apart = self._uncounted.get((t, o.cls), set())
            if not self._falls_to_us(o, t) or o.issued <= self.floors.get((t, o.cls), 0.0):
                self._drop_from_topic(o, t)
            elif o.gid in apart:
                apart.discard(o.gid)
                self._held[(t, o.cls)] += 1
                heapq.heappush(self._ages[(t, o.cls)], o.age)
                self._keep_shelf(t, o.cls)

    def _stays(self, o: Parsed) -> bool:
        """Is there a reason to keep this when there is too much?"""
        return o.gid in self._asked or o.author == self.owner or self.known(o.author)

    # ------------------------------------------------------------- shares
    def _falls_to_us(self, o: Parsed, t: str, k: int | None = None) -> bool:
        k = self.shares.get((t, side(o.cls)), 0) if k is None else k
        return not k or o.kind == "label" or not (o.lot ^ self.lot) & ((1 << k) - 1)

    def share_out(self, now: float) -> None:
        """Does more come in on a topic than can be kept for two days? Then take half as many sellers (buyers) from now on, if that takes something
        off: if all that comes is from those who fall to us anyway, it does not. And twice as many when little has come in for two days.
        (Once in a while, not at every tick: a change takes its time to show.) With a new share it begins anew what is too old: things
        of ours that there was no room for before may come back, and only what overflows from now on says that the share is still too large."""
        fast = {(t, side(cls)) for (t, cls), since in self.floors.items() if cls != "label" and now - since < COVERS_S}
        for at in fast:
            t, k = at[0], self.shares.get(at, 0) + 1
            if now - self._shared_at.get(at, 0.0) < SHARES_CHANGE_S or k > SMALLEST_SHARE:
                continue
            there = [o for o in self._topics.get(t, {}).values() if o.kind != "label" and side(o.cls) == at[1]]
            others = [o for o in there if not self._falls_to_us(o, t, k)]
            if there and len(others) >= len(there) / 4:
                self._take_share(at, k, now)
                for o in others:
                    if not self._stays(o):
                        self._drop_from_topic(o, t)
        for at in [at for at in self.shares if at not in fast and now - self._shared_at.get(at, 0.0) >= SHARES_CHANGE_S]:
            lately = Counter(o.cls for o in self._topics.get(at[0], {}).values() if o.issued > now - COVERS_S)
            if all(n < 0.35 * self.per_topic[cls] for cls, n in lately.items() if cls != "label" and side(cls) == at[1]):
                self._take_share(at, self.shares[at] - 1, now)

    def _take_share(self, at: tuple[str, str], k: int, now: float) -> None:
        self.shares[at], self._shared_at[at] = k, now
        if not k:
            del self.shares[at]
        for x in [(t, cls) for t, cls in self.floors if t == at[0] and side(cls) == at[1] and cls != "label"]:
            del self.floors[x]
        self._seen, self._seen_before = set(), frozenset()      # (what had to go for lack of room is among it, and is welcome again)

    def _was_latest(self, what: str, version: tuple[float, str]) -> None:
        self._latest.pop(what, None)
        self._latest[what] = version
        if len(self._latest) > 5000:
            for k in list(self._latest)[:1000]:
                del self._latest[k]

    def _keep_within_limits(self, newest: Parsed) -> None:
        n, most = self._by_author[newest.by], self.per_author[newest.kind]
        if n > most and newest.author != self.owner and n > (most := 10 * most if self.known(newest.author) else most):
            # (what was asked for does not count, and has a limit of its own: a shop that has forty things can have the one we want)
            for _ in range(n - most - sum(1 for _, _, o in self._asked.values() if o.by == newest.by)):
                oldest = (min((o for k in self.offers_by_producer[newest.author] if (o := self._objects[("offer", k)]).gid not in self._asked), key=lambda o: o.issued)
                          if newest.kind == "offer" else self._oldest_of(newest.by))
                self._turn_down(oldest, no_room=True)
                self._remove(oldest)
        for t in newest.topics:
            self._keep_shelf(t, newest.cls)
        if self._count[newest.kind] > self.per_kind[newest.kind]:
            # full: out goes the oldest object of an author this agent has no reason to keep. A flood from
            # invented identities pushes out the flood, not the sellers this agent deals with.
            of_kind = [o for (k, _), o in self._objects.items() if k == newest.kind]
            drop = max(1, len(of_kind) // 20)     # some room at once, so this is not done for every object
            strangers = [o for o in of_kind if not self._stays(o)]
            for o in (strangers or of_kind)[:drop]:
                self._turn_down(o, no_room=True)
                self._remove(o)

    def _keep_shelf(self, t: str, cls: str) -> None:
        """No more of a class on a topic than there is room for: the oldest go."""
        while self._held[(t, cls)] > self.per_topic[cls] and self._ages[(t, cls)]:
            issued, gid = heapq.heappop(self._ages[(t, cls)])
            o = self._topics.get(t, {}).get(gid)
            if o is None or gid in self._uncounted.get((t, cls), ()):       # gone already, or an entry from before it was
                continue
            if self._stays(o):                      # of someone this agent deals with, or asked for: does not count towards the limit any more
                self._held[(t, cls)] -= 1
                self._uncounted[(t, cls)].add(gid)
                continue
            self.floors[(t, cls)] = max(self.floors.get((t, cls), 0.0), issued)
            self._drop_from_topic(o, t)

    def _oldest_of(self, by: tuple[str, str]) -> Parsed:
        """The oldest object of an author that has more here than its share. A list for every author would be one for thousands
        with a single object each; but whoever goes past its share once is likely to do it again, and with every one more we
        would look through all there is."""
        crowd = self._crowds.get(by)
        if crowd is None:
            if len(self._crowds) >= 2000:
                del self._crowds[next(iter(self._crowds))]
            crowd = self._crowds[by] = [(o.issued, n, o) for n, o in enumerate(x for x in self._objects.values() if x.by == by)]
            heapq.heapify(crowd)
        aside = []
        while self._objects.get((o := crowd[0][2]).name) is not o or o.gid in self._asked:       # (gone already; or it was asked for, and stays)
            top = heapq.heappop(crowd)
            aside += [top] if self._objects.get(o.name) is o else []
        for top in aside:
            heapq.heappush(crowd, top)
        return o

    def _remove(self, o: Parsed) -> None:
        if self._objects.pop(o.name, None) is None:
            return
        p = o.payload
        if o.expires >= clock.now():       # (what has run out is turned away as it is)
            self._remember(o.digest)

        def unlist(index: dict[str, list[str]], at: str) -> None:
            keys = index.get(at)
            if keys and o.key in keys:
                keys.remove(o.key)
                if not keys:
                    del index[at]

        if o.kind == "offer":
            self.offers.pop(o.key, None)
            unlist(self.offers_by_producer, o.author)
            if (what := article(p)) is not None and self._article.get(what) is o:
                del self._article[what]
                self._was_latest(what, o.version)
        elif o.kind == "endorsement":
            self.endorsements.pop(o.key, None)
            unlist(self.endorsements_by_offer, p["offerId"])
        elif o.kind == "settlement":
            self.settlements.pop(o.key, None)
            unlist(self.settlements_by_merchant, p["merchant"])
            if p["status"] == "released":
                for oid in p["offerIds"]:
                    self.purchases_by_offer[oid] -= 1
                    if self.purchases_by_offer[oid] <= 0:
                        del self.purchases_by_offer[oid]
        elif o.kind == "review":
            self.reviews.pop(o.key, None)
            unlist(self.reviews_by_subject, p["subject"])
        elif o.kind == "label":
            self.labels.pop(o.key, None)
            unlist(self.labels_by_subject, p["subject"])
        elif o.kind == "intent":
            self.intents.pop(o.key, None)
        elif o.kind == "interest":
            self.interest_cards.pop(o.author, None)
        elif o.kind == "capability":
            self.capability_cards.pop(o.author, None)
        for t in o.topics:
            self._drop_from_topic(o, t, whole=True)
        self._by_author[o.by] -= 1
        if self._by_author[o.by] <= 0:
            del self._by_author[o.by]
            self._crowds.pop(o.by, None)
        self._count[o.kind] -= 1
        self.version += 1

    def _drop_from_topic(self, o: Parsed, t: str, whole: bool = False) -> None:
        """An object leaves one of its topics; when it has left the last one it leaves the store."""
        held = self._topics.get(t)
        if held is None or held.pop(o.gid, None) is None:
            return
        if o.gid in self._uncounted.get((t, o.cls), ()):
            self._uncounted[(t, o.cls)].discard(o.gid)
        else:
            self._held[(t, o.cls)] = max(0, self._held[(t, o.cls)] - 1)
        if self._held[(t, o.cls)] < 0.8 * self.per_topic[o.cls]:
            self.floors.pop((t, o.cls), None)   # room again: take older ones too
        if not held:
            del self._topics[t]
        if not whole and not any(o.gid in self._topics.get(x, ()) for x in o.topics):
            self._remove(o)

    def gc(self, now: float | None = None) -> int:
        """Forget what has expired. Cheap: only expired objects are touched. Returns how many went."""
        now, gone = clock.now() if now is None else now, 0
        if now - self._seen_since > 86400.0:
            self._seen_before, self._seen, self._seen_since = frozenset(self._seen), set(), now      # (packed: it does not grow any more)
        while self._expiry and self._expiry[0][0] < now:
            _, kind, key = heapq.heappop(self._expiry)
            o = self._objects.get((kind, key))
            if o is not None and o.expires < now:
                self._remove(o)
                gone += 1
        for gid in [g for g, (until, _, o) in self._asked.items() if until < now or self._objects.get(o.name) is not o]:
            self._let_go(gid)
        self.share_out(now)
        for did in [d for d, by in self.records.items() if all(r["at"] < now - KEEP_EVIDENCE_S for r in by.values())]:
            del self.records[did]
        for at in [k for k in self._ages if not self._held.get(k)]:
            del self._ages[at]
            self._held.pop(at, None)
        for at in [k for k, gids in self._uncounted.items() if not gids]:
            del self._uncounted[at]
        for gid in [g for g, (until, *_) in self._turned.items() if until < now]:
            del self._turned[gid]
        for at, heap in self._ages.items():
            if len(heap) > 2 * self._held[at] + 30:   # mostly entries of objects that are gone
                live = self._topics.get(at[0], {})
                self._ages[at] = [e for e in heap if e[1] in live]
                heapq.heapify(self._ages[at])
        for by in [k for k, crowd in self._crowds.items() if len(crowd) > 2 * self._by_author[k] + 30]:
            del self._crowds[by]       # (the same: made anew when it is needed again)
        return gone

    # ------------------------------------------------------------- comparing what two agents hold
    def _shareable(self, o: Parsed) -> bool:
        # an interest card travels further only if its owner chose "public" disclosure
        return o.kind != "interest" or o.payload.get("disclosure") == "public"

    def _of(self, topics: Iterable[str] | None, kinds: Iterable[str]) -> Iterable[Parsed]:
        kinds = set(kinds)
        # (sorted: a set of names has another order in every process, and what is sent first is answered first)
        names = list(self._topics) if topics is None else sorted(t for t in topics if t in self._topics)
        seen: set[bytes] = set()
        for t in names:
            for gid, o in self._topics[t].items():
                if o.kind in kinds and gid not in seen:
                    seen.add(gid)
                    yield o

    def holdings(self, topics: Iterable[str] | None, kinds: Iterable[str], limit: int = 20_000, *, asking: bool = False) -> bytes:
        """Names (8 bytes each) of the objects held on these topics, for the other side to leave out; and of those that were
        turned down here lately, which it need not send either. ``asking``: we look for something, and then what there was no room for is welcome."""
        now, kinds, about = clock.now(), set(kinds), None if topics is None else set(topics)
        names = [g for g, (until, kind, on, no_room) in self._turned.items()
                 if until >= now and kind in kinds and not (asking and no_room) and (about is None or not about.isdisjoint(on))]
        return b"".join((names + [o.gid for o in self._of(topics, kinds)])[-limit:])

    def missing_from(self, theirs: Known | bytes, topics: Iterable[str] | None, kinds: Iterable[str], *,
                     limit: int = 150, max_chars: int = 400_000, floors: dict[tuple[str, str], float] | None = None,
                     shares: dict[tuple[str, str], tuple[int, int]] | None = None, first: Callable[[Parsed], float] | None = None) -> list[str]:
        """What the other side asked for and does not hold, newest first, within a size limit. If there is more than fits, half
        of the room is for the newest and the other half for the smallest: a few big objects, or a steady stream of new
        ones, then cannot keep the rest from getting through. ``floors``: from which date on it still takes objects of a
        class on a topic (see ``floors``); ``shares``: whose, where it does not take everybody's. ``first``: what it is looking for, by a number
        that is the higher the closer something comes to it: then that goes first, and of what is equally close the newest."""
        now, none = clock.now(), (0, 0)

        def takes(o: Parsed, t: str) -> bool:
            k, lot = shares.get((t, side(o.cls)), none) if shares and o.kind != "label" else none
            return o.issued > (floors or {}).get((t, o.cls), 0.0) and not (o.lot ^ lot) & ((1 << k) - 1)
        new = [o for o in self._of(topics, kinds) if o.expires >= now and self._shareable(o)
               and (not (floors or shares) or any(takes(o, t) for t in o.topics if topics is None or t in topics))]
        if new and theirs:
            named = None if isinstance(theirs, Known) else _names(theirs)
            known = theirs.among([o.gid for o in new]) if named is None else [o.gid in named for o in new]
            new = [o for o, k in zip(new, known) if not k]
        # an endorsement carries its offer and a review its settlement: neither is sent a second time by itself
        offers = {o.payload["offerId"] for o in new if o.kind == "endorsement"}
        deals = {o.payload["escrowId"] for o in new if o.kind == "review"}
        if offers or deals:
            new = [o for o in new if not (o.kind == "offer" and o.key in offers)
                   and not (o.kind == "settlement" and o.payload["escrowId"] in deals)]
        new.sort(key=(lambda o: -o.issued) if first is None else (lambda o: (-first(o), -o.issued)))
        if first is None and (len(new) > limit or sum(len(o.token) for o in new) > max_chars):
            n, room = 1, max_chars // 2 - len(new[0].token)
            while n < min(limit // 2, len(new)) and room >= len(new[n].token):
                room -= len(new[n].token)
                n += 1
            new[n:] = sorted(new[n:], key=lambda o: len(o.token))
        out, chars = [], 0
        for o in new[:limit]:
            chars += len(o.token)
            if chars > max_chars and out:
                break
            out.append(o.token)
        return out

    def current(self, offer: dict) -> tuple[str, dict] | None:
        """The offer its seller has put in the place of this one since (at another price, most of the time), if any. A price for one
        agent alone holds against that, as long as everybody else pays more."""
        cur = self._article.get(article(offer) or "")
        if cur is None:
            return None
        holds = cur.payload["price"]["amount"] > offer["price"]["amount"] if "for" in offer else (cur.issued, cur.key) <= (offer["createdAt"], offer["offerId"])
        return None if holds else cur.entry

    def on_sale(self, offer_id: str) -> tuple[str, dict] | None:
        """The offer of this name; if it has been replaced, what is in its place."""
        got = self.offers.get(offer_id)
        if got is None and (cur := self._article.get(self._was.get(offer_id, ""))) is not None:
            got = (cur.token, cur.payload)
        return got

    def topics(self) -> list[str]:
        return list(self._topics)

    def count(self, kind: str) -> int:
        return self._count[kind]

    def tokens(self) -> list[str]:
        """Every object held, oldest first (what a node writes to disk)."""
        return [o.token for o in self._objects.values()]

    def recent_tokens(self, kind: str, limit: int) -> list[str]:
        return [o.token for (k, _), o in self._objects.items() if k == kind and self._shareable(o)][-limit:]

    def cards(self, now: float) -> list[dict]:
        """Latest unexpired interest card of every agent we know."""
        return [p for _, p in self.interest_cards.values() if p["expiresAt"] >= now]

    def capabilities(self, now: float) -> list[dict]:
        """Latest unexpired capability card of every agent we know."""
        return [p for _, p in self.capability_cards.values() if p["expiresAt"] >= now]

    # ------------------------------------------------------------- what is known about a seller
    def _trusted(self, p: dict) -> bool:
        return not self.trusted_escrows or p["escrow"] in self.trusted_escrows

    def add_record(self, token: str, escrow: str | None = None) -> bool:
        """An escrow's signed summary of what it settled for some sellers. Taken from trusted escrows only."""
        try:
            r = verify_record(token)
        except (ProtocolError, SignatureError, KeyError, TypeError, ValueError):
            return False
        if (escrow is not None and r["escrow"] != escrow) or not self._trusted(r):
            return False
        for did, row in r["sellers"].items():
            cur = self.records.setdefault(did, {}).get(r["escrow"])
            if cur is None or cur["at"] <= r["at"]:
                self.records[did][r["escrow"]] = {**row, "at": r["at"]}
        self.version += 1
        return True

    def record_age(self, did: str, escrow: str, now: float) -> float:
        r = (self.records.get(did) or {}).get(escrow)
        return math.inf if r is None else now - r["at"]

    def settlements_for_merchant(self, did: str) -> list[dict]:
        return [self.settlements[k][1] for k in self.settlements_by_merchant.get(did, ())]

    def merchant_stats(self, did: str) -> dict:
        """Sales, distinct buyers and refunds of a seller: per escrow, that escrow's own summary if we have
        one, otherwise what its settlements in this store add up to."""
        by_escrow: dict[str, dict] = {}
        for p in self.settlements_for_merchant(did):
            if not self._trusted(p):
                continue
            row = by_escrow.setdefault(p["escrow"], {"sales": 0, "refunds": 0, "unwanted": 0, "gmv": 0.0, "who": set()})
            if p["status"] == "released":
                row["sales"] += 1
                row["gmv"] += p["amount"]
                row["who"].add(p["buyer"])
            elif p["status"] == "refunded":
                row["refunds"] += 1
                row["unwanted"] += not_wanted(p)
        sales = refunds = unwanted = buyers = complaints = 0
        gmv = 0.0
        told = self.records.get(did) or {}
        for esc in set(by_escrow) | set(told):
            here, says = by_escrow.get(esc), told.get(esc)
            if says is not None and (here is None or says["sales"] + says["refunds"] >= here["sales"] + here["refunds"]):
                sales, refunds, unwanted = sales + says["sales"], refunds + says["refunds"], unwanted + says.get("notWanted", 0)
                buyers, gmv = buyers + says["buyers"], gmv + says["gmv"]
                complaints += says["complaints"]
            elif here is not None:
                sales, refunds, unwanted = sales + here["sales"], refunds + here["refunds"], unwanted + here["unwanted"]
                buyers, gmv = buyers + len(here["who"]), gmv + here["gmv"]
        newest: dict[str, dict] = {}   # one review per order counts: the latest (a buyer may find out later)
        for k in self.reviews_by_subject.get(did, ()):
            r = self.reviews[k][1]
            if r["escrowId"] not in newest or r["at"] >= newest[r["escrowId"]]["at"]:
                newest[r["escrowId"]] = r
        ratings = [r["rating"] for r in newest.values()]
        # "buyers": distinct paying buyers. Trust is built on this, not on "sales": one partner buying
        # again and again (or a second identity of the seller) must not look like a crowd.
        # "complaints": buyers who confirmed an order and found out later; only the escrow's record has them.
        # "refunds": all orders that were paid back, "unwanted": those of them that were as described, by the word of who sent them back.
        # These say nothing about the seller, for or against, so "settled" and "refund_rate" leave them out.
        settled = sales + refunds - unwanted
        return {"sales": sales, "buyers": buyers, "refunds": refunds, "unwanted": unwanted, "complaints": complaints, "gmv": round(gmv, 2),
                "settled": settled, "refund_rate": min(1.0, (refunds - unwanted + complaints) / max(1, settled)),
                "rating": sum(ratings) / len(ratings) if ratings else None, "n_ratings": len(ratings)}

    def offer_popularity(self, offer_id: str) -> dict:
        return {"endorsements": len(self.endorsements_by_offer.get(offer_id, ())),
                "purchases": self.purchases_by_offer.get(offer_id, 0)}

    def labels_for(self, subject: str, labelers: set[str] | None, now: float) -> list[dict]:
        out = []
        for k in self.labels_by_subject.get(subject, ()):
            p = self.labels[k][1]
            if p["exp"] >= now and (labelers is None or p["labeler"] in labelers):
                out.append(p)
        return out
