"""The social side of a personal agent: finding people its principal may like to know, and asking first.

First principle, applied to people: the agent goes looking on its own (it meets other agents whose principals
also want to be found, compares cards with what it privately knows of its principal) and it lets itself be
found. What it never does on its own is say yes. Both principals do that, each to their own agent:

    A's agent finds B's card -> asks A -> A says yes -> request to B's agent
    B's agent checks it against B's wishes -> asks B -> B says yes -> acceptance, contact details sealed for A
    A's agent opens them and sends A's, sealed for B

Whatever B's agent does with a request, A's agent hears "received". A request that found no favour looks
exactly like one nobody has read yet.

The part a person can switch on here is for adults (``SocialPrefs.adult``). Friends who know each other anyway
do not need it: they use an invite (``ConsumerAgent.invite``).
"""

from __future__ import annotations

import asyncio
import math
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache

from .. import clock
from ..crypto import SignatureError, jws_decode_unverified
from ..protocol.records import sign_instruction
from ..protocol.schema import ProtocolError
from ..protocol.social import (SEEKING, OneTimeKey, make_social_card, plain_note, request_hash, verify_social_card)
from .base import reply

RECEIVED = {"type": "agora.friend.received"}
TELL_AT_ONCE = 4              # so many acceptances that did not get through are tried again in one round, all at the same time
SAME_PERSON_A_DAY = 3         # so often somebody whom our principal wants to meet can ask in a day (their agent may have lost what it had)
FORGET_S = 30 * 86400.0       # after this long the same person may be suggested, or may ask, once more
ANSWER_WITHIN_S = 14 * 86400.0


@lru_cache(maxsize=4096)
def _once(token: str) -> tuple[str, dict]:
    """A card (verified before) and what it says: one copy for all the agents of this process that keep it."""
    return token, jws_decode_unverified(token)[1]



@dataclass
class SocialPrefs:
    """What the principal decided about meeting people. Nothing here has a default that shares anything."""
    adult: bool = False                       # the principal states that they are an adult; without it nothing happens
    seeking: tuple[str, ...] = ("friends",)
    languages: tuple[str, ...] = ("en",)
    about: str = ""                           # a sentence or two for the card, in the principal's words
    tags: tuple[str, ...] = ()                # interests that are not market categories ("climbing", "board games")
    contact: dict[str, str] = field(default_factory=dict)   # what someone gets once both have said yes
    same_region: bool = True
    min_match: float = 0.55                   # people under this are neither suggested nor let through
    suggestions_per_day: int = 3              # how many people the agent may bring up
    requests_per_day: int = 3                 # how many it may ask
    incoming_per_day: int = 5                 # how many strangers' requests the principal is willing to look at


class SocialLife:
    """One person's social drive. Lives next to the buy drive of a ConsumerAgent and shares its identity."""

    def __init__(self, agent, prefs: SocialPrefs):
        if not prefs.adult:
            raise ValueError("meeting people through agents is for adults: the principal has to state that they are one")
        if not prefs.seeking or not set(prefs.seeking) <= set(SEEKING) or not prefs.languages:
            raise ValueError(f"seeking must be among {SEEKING}, and at least one language is needed")
        self.agent, self.prefs = agent, prefs
        self.card: str | None = None
        self._card_until = 0.0
        self.people: dict[str, tuple[str, dict]] = {}   # DID -> social card (token, payload) of others, a few hundred at most
        self.suggestions: dict[str, dict] = {}   # DID -> someone the agent found, waiting for its own principal
        self.incoming: dict[str, dict] = {}      # request hash -> someone who asks, waiting for its own principal
        self.outgoing: dict[str, dict] = {}      # request hash -> someone its principal wants to meet, not answered yet
        self.granted: dict[str, dict] = {}       # request hash -> accepted by us, and not heard back yet
        self._on_its_way: set[str] = set()       # ... and just now being told to them
        self.settled: dict[str, dict] = {}       # request hash -> accepted by them: what we answered (in case they ask again)
        self.contacts: dict[str, dict] = {}      # DID -> what they shared
        self.made: dict[str, float] = {}         # DID -> when the two became friends this way
        self.asked: dict[str, float] = {}        # DID -> when they were last suggested or asked us
        self.blocked: set[str] = set()
        self.today: Counter = Counter()          # (what, day) or (what, who, day) -> how often
        agent.handlers.update({"agora.social.meet": self.on_meet, "agora.friend.request": self.on_request,
                               "agora.friend.accept": self.on_accept})

    # ------------------------------------------------------------ being found
    def topic(self) -> str:
        """The topic that tells others this agent's principal is open to meeting people (carried in gossip)."""
        return f"social/{self.agent.region if self.prefs.same_region else 'anywhere'}"

    def my_card(self) -> str:
        now = clock.now()
        if self.card is None or now > self._card_until:
            topics = dict(sorted(self.agent.profile.card_categories().items(), key=lambda kv: -kv[1])[:5])
            topics.update({t: 0.8 for t in self.prefs.tags[:5]})
            self.card = make_social_card(self.agent.key, agent_url=self.agent.rpc_url, topics=topics,
                                         languages=list(self.prefs.languages), region=self.agent.region,
                                         seeking=list(self.prefs.seeking), about=self.prefs.about)
            self._card_until = now + 3 * 86400.0
        return self.card

    def _day(self) -> int:
        return int(clock.now() // 86400)

    def _once_more(self, what, limit: int) -> bool:
        """Count one more of these today, unless the limit is reached."""
        key = (what, self._day())
        if self.today[key] >= limit:
            return False
        if len(self.today) > 4096:
            self.today = Counter({k: n for k, n in self.today.items() if k[1] == self._day()})
        self.today[key] += 1
        return True

    def _keep(self, token: str) -> dict | None:
        try:
            card = verify_social_card(token)
        except (ProtocolError, SignatureError, KeyError, TypeError, ValueError):
            return None
        did = card["agent"]
        cur = self.people.get(did)
        if did == self.agent.did or did in self.blocked or card["expiresAt"] < clock.now():
            return None
        if cur is None or cur[1]["issuedAt"] < card["issuedAt"]:
            self.people.pop(did, None)
            self.people[did] = _once(token)
            if len(self.people) > 400:
                del self.people[next(iter(self.people))]
        return card

    async def on_meet(self, ctx, data, handle):
        """Another agent shows its principal's card and asks whom we know. Only against a card, signed by the
        asker itself, and only a few times a day: these are people, not a catalogue."""
        ask = self.agent._addressed(data["meet"], "agora.social.meet")
        try:
            card = verify_social_card(ask.get("card"))
        except (ProtocolError, SignatureError, KeyError, TypeError, ValueError):
            card = None
        if card is None or card["agent"] != ask["by"] or card["expiresAt"] < clock.now() or not self._once_more(("meet", ask["by"]), 4):
            return reply({"type": "agora.social.people", "cards": []})
        self._keep(ask["card"])      # (not if they are blocked; they are answered like anyone else, or they would know)
        fits = [tok for did, (tok, p) in self.people.items() if did != ask["by"] and p["expiresAt"] >= clock.now()
                and (p["region"] == card["region"] or not self.prefs.same_region)]
        self.agent.net_rng.shuffle(fits)
        return reply({"type": "agora.social.people", "cards": [self.my_card(), *fits[:15]]})

    async def look_around(self, ask: int = 2) -> int:
        """Meet a few agents whose principals are open to it too, and see whom they know."""
        a = self.agent
        urls = {p.rpc_url: p.did for p in a.peers.values() if p.topics and self.topic() in p.topics}
        urls.update({c["agentUrl"]: did for did, (_, c) in self.people.items()})
        pool = [(u, d) for u, d in urls.items() if d not in self.blocked and self.today[(("met", d), self._day())] < 1]
        a.net_rng.shuffle(pool)
        new = 0
        for url, did in pool[:ask]:
            self.today[(("met", did), self._day())] += 1
            meet = sign_instruction(a.key, {"type": "agora.social.meet", "target": did, "card": self.my_card()})
            d = a.status_data(await a._push(url, {"type": "agora.social.meet", "meet": meet}) or {"message": {"parts": []}},
                              "agora.social.people") or {}
            before = len(self.people)
            for tok in d.get("cards", [])[:20] if isinstance(d.get("cards"), list) else []:
                self._keep(tok)
            new += len(self.people) - before
        return new

    # ------------------------------------------------------------ would they get along?
    def match(self, card: dict) -> tuple[float, list[str]]:
        """How well a card fits what the agent knows of its principal, all of it, not only what the principal's
        own card says. (score in 0..1, the interests they share). Computed here and told to nobody."""
        prof = self.agent.profile
        if not set(card["languages"]) & set(self.prefs.languages) or not set(card["seeking"]) & set(self.prefs.seeking):
            return 0.0, []
        if self.prefs.same_region and card["region"] != self.agent.region:
            return 0.0, []
        mine = {**{c: w for c, w in prof.likes.items() if c not in prof.dislikes}, **{t: 0.8 for t in self.prefs.tags}}
        theirs = card["topics"]
        top = sorted(mine.values(), reverse=True)[: max(1, len(theirs))]
        norm = math.sqrt(sum(w * w for w in top)) * math.sqrt(sum(w * w for w in theirs.values()))
        dot = sum(mine.get(t, 0.0) * w for t, w in theirs.items())
        clash = sum(1 for t in theirs if t in prof.dislikes)
        score = (dot / norm if norm else 0.0) - 0.1 * clash
        return round(max(0.0, min(1.0, score)), 3), sorted(t for t in theirs if mine.get(t, 0.0) >= 0.4)

    # ------------------------------------------------------------ one tick
    async def step(self) -> dict:
        now, report = clock.now(), Counter()
        for did in [d for d, (_, c) in self.people.items() if c["expiresAt"] < now]:
            del self.people[did]
        for table in (self.outgoing, self.incoming, self.granted):   # silence is an answer nobody has to give
            for h in [h for h, x in table.items() if now - x["at"] > ANSWER_WITHIN_S]:
                del table[h]
        for did in [d for d, t in self.asked.items() if now - t > FORGET_S]:
            del self.asked[did]
        # acceptances that did not get through are tried again: those whose turn was longest ago, and at the same time, so that
        # however many of them do not answer, a round takes no longer than one answer may
        waiting = sorted(self.granted, key=lambda h: self.granted[h].get("tried", 0.0))[:TELL_AT_ONCE]
        report["friends"] += sum(await asyncio.gather(*(self._try_again(h) for h in waiting)))
        report["new_people"] = await self.look_around()
        self._suggest(now)
        for did, s in list(self.suggestions.items()):
            verdict = self._ask_principal(s["card"], "", s["match"], s["shared"])
            if verdict is not None:
                report["requests"] += await self.answer_suggestion(did, verdict)
        for h, r in list(self.incoming.items()):
            verdict = self._ask_principal(r["card"], r["note"], r["match"], r["shared"])
            if verdict is not None:
                report["accepted"] += await self.answer_request(h, verdict)
        return dict(report)

    async def _try_again(self, h: str) -> bool:
        self.granted[h]["tried"] = clock.now()
        try:
            return await self._send_acceptance(h)
        except Exception:  # noqa: BLE001  one that cannot be sent keeps nobody else waiting, and nothing will come of it
            self.granted.pop(h, None)
            self._keep_note()
            self.agent.metrics.inc("social_errors")
            return False

    def _suggest(self, now: float) -> None:
        busy = {r["from"] for r in self.incoming.values()} | {o["to"] for o in self.outgoing.values()}
        ranked = []
        for did, (_, card) in self.people.items():
            if did in self.agent.friends or did in self.asked or did in self.suggestions or did in busy:
                continue
            score, shared = self.match(card)
            if score >= self.prefs.min_match and shared:
                ranked.append((score, did, card, shared))
        ranked.sort(key=lambda x: (-x[0], x[1]))
        for score, did, card, shared in ranked:
            if not self._once_more("suggest", self.prefs.suggestions_per_day):
                break
            self.asked[did] = now
            self.suggestions[did] = {"card": card, "match": score, "shared": shared, "at": now}
            self.agent.metrics.inc("people_suggested")

    def _ask_principal(self, card: dict, note: str, match: float, shared: list[str]) -> bool | None:
        """The person decides. None: has not looked yet (a node shows it on the principal's own page)."""
        ask = getattr(self.agent.principal, "meet_person", None)
        return ask(card, note, match, shared) if ask is not None else None

    # ------------------------------------------------------------ our principal's answers
    async def answer_suggestion(self, did: str, yes: bool, note: str = "") -> bool:
        """Our principal looked at someone we found. Yes: ask that person's agent."""
        s = self.suggestions.pop(did, None)
        if s is None or not yes:
            return False
        if not self._once_more("request", self.prefs.requests_per_day):
            self.suggestions[did] = s   # tomorrow
            return False
        a, key = self.agent, OneTimeKey()
        token = sign_instruction(a.key, {"type": "agora.friend.request", "target": did, "card": self.my_card(),
                                         "note": plain_note(note), "key": key.public})
        self.outgoing[request_hash(token)] = {"to": did, "url": s["card"]["agentUrl"], "key": key.dump(),
                                              "at": clock.now()}
        self._keep_note()
        a.metrics.inc("friend_requests_sent")
        await a._push(s["card"]["agentUrl"], {"type": "agora.friend.request", "request": token})
        return True

    async def on_request(self, ctx, data, handle):
        """Someone would like to meet our principal. The answer is always the same one word."""
        token = data["request"]
        r = self.agent._addressed(token, "agora.friend.request")
        who, now = r["by"], clock.now()
        self.agent.metrics.inc("friend_requests_received")
        card = self._keep(r.get("card"))
        mutual = next((h for h, o in self.outgoing.items() if o["to"] == who), None)
        if (card is None or card["agent"] != who or who in self.blocked or who in self.agent.friends
                or not OneTimeKey.usable(r.get("key")) or len(self.incoming) >= 50
                or (mutual is None and who in self.asked and who not in self.suggestions)
                or (mutual is not None and not self._once_more(("asks", who), SAME_PERSON_A_DAY))):
            return reply(RECEIVED)
        score, shared = self.match(card)
        entry = {"from": who, "url": card["agentUrl"], "card": card, "note": plain_note(r.get("note")), "key": r["key"],
                 "match": score, "shared": shared, "at": now}
        h = request_hash(token)
        self.suggestions.pop(who, None)          # they were faster than we were
        if mutual is not None:                    # our principal has asked to meet this very person: both have said yes
            self.incoming[h] = entry
            await self.answer_request(h, True)
        elif score >= self.prefs.min_match and self._once_more("incoming", self.prefs.incoming_per_day):
            self.asked[who] = now
            self.incoming[h] = entry
            self._keep_note()
            self.agent.metrics.inc("friend_requests_shown")
        else:
            self.agent.metrics.inc("friend_requests_filtered")
        return reply(RECEIVED)

    async def answer_request(self, h: str, yes: bool) -> bool:
        """Our principal looked at a request. A no stays here: nothing is sent."""
        r = self.incoming.pop(h, None)
        if r is None or not yes:
            return False
        for old in [o for o, g in self.granted.items() if g["to"] == r["from"]]:      # (they ask anew: that is the one they wait for)
            del self.granted[old]
        self.granted[h] = {"to": r["from"], "url": r["url"], "key": OneTimeKey().dump(), "their_key": r["key"],
                           "at": clock.now()}
        self._keep_note()
        await self._send_acceptance(h)
        return True

    async def _send_acceptance(self, h: str) -> bool:
        a, g = self.agent, self.granted.get(h)
        if g is None or h in self._on_its_way:       # (a round that begins before the answer to the first one is here)
            return False
        key = OneTimeKey.load(g["key"])
        token = sign_instruction(a.key, {
            "type": "agora.friend.accept", "target": g["to"], "request": h, "key": key.public,
            "contact": key.seal(self.prefs.contact, g["their_key"], request=h, sender=a.did)})
        self._on_its_way.add(h)
        try:
            res = await a._push(g["url"], {"type": "agora.friend.accept", "accept": token, "card": a.card_for(g["to"])})
        finally:
            self._on_its_way.discard(h)
        if res is None or h not in self.granted:
            return False                 # not reachable just now: tried again at the next tick. (Or our principal has blocked them
                                         # meanwhile, or they have asked anew, and that is answered by itself)
        del self.granted[h]
        d = a.status_data(res, "agora.friend.ok")
        if d is None:
            return False                 # they are no longer waiting for it: nothing has come of it
        try:
            c = a._addressed(d["confirm"], "agora.friend.confirm", signer=g["to"])
            if c.get("request") != h:
                raise ProtocolError("confirmation of another request")
            self.contacts[g["to"]] = key.open(c["contact"], g["their_key"], request=h, sender=g["to"])
        except (ProtocolError, SignatureError, KeyError, TypeError, ValueError):
            self.contacts[g["to"]] = {}  # they took our details and sent none that can be read: the principal sees that
        self._now_friends(g["to"], g["url"], d.get("card"))
        return True

    # ------------------------------------------------------------ the other side said yes
    async def on_accept(self, ctx, data, handle):
        a = self.agent
        ok = a._addressed(data["accept"], "agora.friend.accept")
        h = ok.get("request")
        o = (self.outgoing.get(h) or self.settled.get(h)) if isinstance(h, str) else None
        if o is None or ok["by"] != o["to"] or ok["by"] in self.blocked:
            raise ProtocolError("no request of ours is waiting for this answer")
        key = OneTimeKey.load(o["key"])
        if h in self.outgoing:
            self.contacts[ok["by"]] = key.open(ok["contact"], ok["key"], request=h, sender=ok["by"])
            self.settled[h] = self.outgoing.pop(h)
            if len(self.settled) > 200:
                del self.settled[next(iter(self.settled))]
            self._now_friends(ok["by"], o["url"], data.get("card"))
        # (else: they did not hear our answer the first time and ask again)
        confirm = sign_instruction(a.key, {
            "type": "agora.friend.confirm", "target": ok["by"], "request": h,
            "contact": key.seal(self.prefs.contact, ok["key"], request=h, sender=a.did)})
        return reply({"type": "agora.friend.ok", "confirm": confirm, "card": a.card_for(ok["by"])})

    def _now_friends(self, did: str, url: str, card) -> None:
        self.agent.metrics.inc("friends_made")
        self.made[did] = self.asked[did] = clock.now()
        self.agent.new_friend(did, url, card)
        self._keep_note()

    # ------------------------------------------------------------ what a node keeps across a restart
    STATE = ("suggestions", "incoming", "outgoing", "granted", "settled", "contacts", "made", "asked")

    def _keep_note(self) -> None:
        """What two people have agreed, or are in the middle of, must not be lost with the process."""
        self.agent.note("social", {"set": {k: dict(getattr(self, k)) for k in self.STATE}})

    def catch_up(self, tables: dict) -> None:
        for k in self.STATE:
            if k in tables:
                getattr(self, k).clear()
                getattr(self, k).update(tables[k])

    def state(self) -> dict:
        """Everything that is waiting for someone, with its one-time keys: a secret, like the agent's own key."""
        return {**{k: dict(getattr(self, k)) for k in self.STATE}, "blocked": sorted(self.blocked),
                "people": [t for t, _ in self.people.values()], "card": self.card, "card_until": self._card_until,
                "today": [[list(what) if isinstance(what, tuple) else what, day, n] for (what, day), n in self.today.items()]}

    def restore(self, s: dict) -> None:
        for k in self.STATE:
            getattr(self, k).update(s.get(k) or {})
        self.blocked |= set(s.get("blocked", []))
        self.card, self._card_until = s.get("card"), float(s.get("card_until") or 0.0)
        for t in s.get("people", []):
            self._keep(t)
        for what, day, n in s.get("today", []):
            self.today[(tuple(what) if isinstance(what, list) else what, int(day))] = int(n)

    # ------------------------------------------------------------ leaving
    def block(self, did: str) -> None:
        """Never again, and without telling them."""
        self.blocked.add(did)
        self.people.pop(did, None)
        self.suggestions.pop(did, None)
        self.contacts.pop(did, None)
        for table, who in ((self.incoming, "from"), (self.outgoing, "to"), (self.granted, "to"), (self.settled, "to")):
            for h in [h for h, x in table.items() if x[who] == did]:
                del table[h]


__all__ = ["SocialPrefs", "SocialLife"]
