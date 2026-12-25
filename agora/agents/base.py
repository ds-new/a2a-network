"""Common machinery for every Agora agent.

An agent is an A2A v1.0 server plus client, with:
  * a did:key identity that also signs its Agent Card (self-certifying, no registry);
  * a local ObjectStore of verified signed objects;
  * a peer table filled by bootstrap URLs and gossip (no central directory);
  * dispatch of incoming A2A messages by the ``type`` of their first data part.
"""

from __future__ import annotations

import asyncio
import contextvars
import logging
import math
import random
import sys
from collections import OrderedDict
from dataclasses import dataclass, field
from itertools import islice
from typing import Any, Awaitable, Callable

from .. import __version__, clock
from ..a2a.card import build_agent_card, card_extension, sign_agent_card, skill, verify_agent_card
from ..a2a.client import ROUND, A2AClient
from ..a2a.egress import machine_at
from ..a2a.server import A2AServer, RequestContext, TaskHandle
from ..a2a.types import (A2AError, Role, TaskNotCancelableError, TaskState, data_part, find_data, make_message,
                         text_part)
from ..crypto import KeyPair
from ..protocol.packing import Known, pack, sieve, unpack
from ..protocol.records import sign_instruction, verify_instruction
from ..protocol.schema import (
    AGORA_EXTENSIONS,
    EXT_AGENTNET,
    EXT_GOSSIP,
    EXT_MANDATES,
    EXT_MARKET,
    ProtocolError,
    is_text,
    is_texts,
)
from ..protocol.store import CORE_KINDS, GOSSIP_KINDS, ObjectStore, lot_of
from ..ranking.retrieval import offer_text, text_vector

log = logging.getLogger("agora.agent")
Handler = Callable[[RequestContext, dict, TaskHandle], Awaitable[dict | None]]


EVERYTHING = None          # as a set of topics: all of them
MAX_OBJECTS = 400          # objects taken from one gossip message
MAX_HINTS = 2_000          # agents heard of and not contacted yet
KNOWS_ENOUGH = 60          # agents known or heard of: with so many, others need not tell us of more with every exchange


@dataclass(slots=True)
class Peer:
    did: str
    base_url: str
    rpc_url: str
    roles: list[str]
    name: str
    topics: frozenset | None = frozenset()   # what it said it carries (None: everything)
    pinned: bool = False                     # a service or someone the principal named: never dropped
    fails: int = 0                           # times in a row it could not be reached
    meets: bool = False                      # it has said that it would like to be told of other agents
    machine: str = ""                        # where its card was when we read it (it stays that: later answers can come from anywhere)

    def overlap(self, topics: set[str] | None) -> int:
        return overlap(self.topics, topics)


def overlap(theirs: frozenset | None, ours: set[str] | frozenset | None) -> int:
    """How much two agents have in common. One that says it carries everything counts as having one topic in
    common, not all of them: the claim is free, and it must not put its author first in every list."""
    if theirs is None or ours is None:
        return 1 if (theirs is None or theirs) and (ours is None or ours) else 0
    return len(theirs & ours)


def read_floors(want) -> dict[tuple[str, str], float]:
    """From which date on another agent still takes objects of a class on a topic. Hostile input."""
    rows = want.get("since") if isinstance(want, dict) else None
    return {(r[0], r[1]): float(r[2]) for r in (rows[:400] if isinstance(rows, list) else [])
            if isinstance(r, list) and len(r) == 3 and isinstance(r[0], str) and isinstance(r[1], str)
            and isinstance(r[2], (int, float))}


_same: dict[frozenset, frozenset] = {}


def read_shares(want) -> dict[tuple[str, str], tuple[int, int]]:
    """Topics on which another agent carries only some sellers' (or buyers') things: (topic, side) -> (k, what their number ends with). Hostile input."""
    said = want.get("shares") if isinstance(want, dict) else None
    return {(x[0], x[1]): (x[2], x[3]) for x in said[:400] if isinstance(x, list) and len(x) == 4 and isinstance(x[0], str) and isinstance(x[1], str)
            and all(isinstance(v, int) and not isinstance(v, bool) for v in x[2:]) and 0 < x[2] <= 32 and x[3] >= 0} if isinstance(said, list) else {}


def one_of(s: frozenset) -> frozenset:
    """The same set of topics is said by many, about many: it is kept once."""
    if len(_same) > 20_000:
        _same.clear()
    return _same.setdefault(s, s)


def read_want(want) -> tuple[frozenset | None, frozenset]:
    """What another agent says it carries: its topics (None: everything) and kinds of objects. Hostile input."""
    want = want if isinstance(want, dict) else {}
    t = want.get("topics")
    topics = EVERYTHING if t == "*" else one_of(frozenset(x for x in t[:200] if isinstance(x, str) and len(x) <= 200)) \
        if isinstance(t, list) else frozenset()
    kinds = want.get("kinds")
    kinds = one_of(frozenset(k for k in kinds if k in GOSSIP_KINDS)) if isinstance(kinds, list) else CORE_KINDS
    return topics, kinds


@dataclass
class Metrics:
    counters: dict[str, float] = field(default_factory=dict)

    def inc(self, key: str, by: float = 1.0) -> None:
        self.counters[key] = self.counters.get(key, 0.0) + by


def by_did(peers: "Peer | list[Peer] | None") -> dict[str, "Peer"]:
    """One service of a kind, or several: by name, in the order in which their user would have them."""
    return {p.did: p for p in ([peers] if isinstance(peers, Peer) else peers or ())}


def _host(url: str) -> str:
    return url.split("//", 1)[-1].split("/", 1)[0].rsplit(":", 1)[0]


class Refused(ProtocolError):
    """The other side answered, and the answer is no: nothing has happened there. (No answer, or one that
    makes no sense, is something else: then it may have happened.)"""


def reply(data: dict, text: str | None = None) -> dict:
    parts = [data_part(data)]
    if text:
        parts.append(text_part(text))
    return make_message(Role.AGENT, parts)


class AgoraAgent:
    role = "agent"
    description = "Agora agent"

    def __init__(self, name: str, *, port: int, host: str = "127.0.0.1", seed: str | None = None,
                 http=None, trusted_escrows: set[str] | None = None, rng_seed: int = 0, base_url: str | None = None):
        """``base_url``: where others reach this agent, if that is not http://host:port (TLS, a proxy in front)."""
        self.name = name
        self.key = KeyPair.from_seed(seed or f"agora:{name}")
        self.did = self.key.did
        self.base_url = (base_url or f"http://{host}:{port}").rstrip("/")
        self.rpc_url = self.base_url + "/a2a"
        self.port = port
        self.store = ObjectStore(trusted_escrows)
        self.peers: dict[str, Peer] = {}
        self.max_peers = 60                       # peers kept, beyond the pinned ones
        self.hints: OrderedDict[str, frozenset | None] = OrderedDict()   # base URL -> topics, of agents heard of
        self.nobody_there: OrderedDict[str, tuple[float, int]] = OrderedDict()       # base URL -> when nobody sensible answered there last, and how often by now
        self.known_topics: OrderedDict[str, None] = OrderedDict()        # topics heard of (to explore, and to hide among)
        self.carry: set[str] | None | str = "auto"   # topics to carry: worked out from what the agent does, or set by hand
        self.max_peers_per_host: int | None = None   # a node on the open network sets this: many names, one machine ...
        self.keep_tasks_s = 86400.0                  # how long a finished task can still be read
        self.store.known, self.store.owner, self.store.lot = self.knows, self.did, lot_of(self.did)
        self._reacting: set[asyncio.Task] = set()      # to what has come in: not while whoever brought it waits
        self.silent: dict[str, float] = {}             # a bank, an escrow or a carrier we work with that did not answer -> since when (see ``ask``)
        self.back_at: dict[str, float] = {}            # ... and one that answers again -> since when
        self.heard_at: dict[str, float] = {}           # ... and each of them -> when it answered last
        self._turns: dict[tuple, tuple[int, float]] = {}     # what is asked again and again -> how often it was, and when last (see ``its_turn``)
        self.rng = random.Random(rng_seed)
        self.net_rng = random.Random(f"{rng_seed}/net")   # whom to gossip with: must not shift the draws decisions are made with
        self.metrics = Metrics()
        self.client = A2AClient(http, extensions=AGORA_EXTENSIONS) if http is not None else A2AClient(
            extensions=AGORA_EXTENSIONS)
        self.handlers: dict[str, Handler] = {"agora.gossip": self.on_gossip, "agora.gossip.push": self.on_gossip_push,
                                             "agora.hello": self.on_hello, "agora.find": self.on_find}
        self._card = sign_agent_card(build_agent_card(
            name=f"{self.role}:{name}", description=self.description, url=self.rpc_url, version=__version__,
            provider={"organization": name, "url": self.base_url}, skills=self.card_skills(),
            extensions=[
                {"uri": EXT_MARKET, "description": "Agora market objects and negotiation", "required": False,
                 "params": {"did": self.did, "roles": self.roles()}},
                {"uri": EXT_MANDATES, "description": "AP2 v0.2 mandate chain (JWS profile)", "required": False},
                {"uri": EXT_GOSSIP, "description": "Peer exchange of cards and signed objects", "required": False},
                {"uri": EXT_AGENTNET, "description": "Interest cards, proposals, feedback, queries, recommendations",
                 "required": False},
            ],
            security_schemes={"didSignature": {"httpAuthSecurityScheme": {
                "scheme": "Bearer", "bearerFormat": "JWS",
                "description": "An agora.read instruction signed with the caller's did:key and addressed to this "
                               "agent. Only needed to read (GetTask, SubscribeToTask, ListTasks) a task that was "
                               "opened with a signed request: such a task is shown to its owner alone."}}}), self.key)
        # this server holds tasks of many callers and authenticates none of them: no listing across callers
        self.server = A2AServer(lambda: self._card, self, supported_extensions=set(AGORA_EXTENSIONS),
                                list_requires_context=True, max_tasks=2_000)
        self._cache: dict[str, tuple[int, Any]] = {}
        self._seen_nonces: dict[str, float] = {}
        self.task_owner: dict[str, str] = {}       # task id -> the agent that opened the task with a signed request
        self._checked_steps: dict[str, dict] = {}  # signed step (token) -> its payload, verified on arrival

    # ------------------------------------------------------------ card/skills
    def roles(self) -> list[str]:
        return [self.role]

    def card_skills(self) -> list[dict]:
        return [skill("agora.gossip", "Gossip", "Exchange peers and signed market objects", ["gossip", "p2p"])]

    @property
    def app(self):
        return self.server.app

    def cached(self, key: str, compute: Callable[["AgoraAgent"], Any], of: Any = None) -> Any:
        """Memoize a derived view until the object store changes, or whatever else it is worked out from (``of``)."""
        hit = self._cache.get(key)
        if hit is not None and hit[0] == (self.store.version, of):
            return hit[1]
        val = compute(self)
        self._cache[key] = ((self.store.version, of), val)
        return val

    def fresh_nonce(self, nonce: str, max_age_s: float = 3600) -> bool:
        """Replay guard for signed requests: a nonce is accepted once while its request is young enough to verify."""
        now = clock.now()
        if not isinstance(nonce, str) or not 0 < len(nonce) <= 64:       # they are kept, so they are short
            return False
        if len(self._seen_nonces) > 4096:
            # kept as long as the request could still verify: its age limit plus the clock skew allowed for
            # requests dated slightly ahead
            self._seen_nonces = {n: t for n, t in self._seen_nonces.items() if now - t <= max_age_s + 300}
        if nonce in self._seen_nonces:
            return False
        self._seen_nonces[nonce] = now
        return True

    # ------------------------------------------------------------ A2A server
    async def execute(self, ctx: RequestContext, handle: TaskHandle) -> dict | None:
        data = find_data(ctx.message)
        if data is None or "type" not in data:
            return reply({"type": "agora.error", "error": "expected a data part with a 'type'"},
                         f"{self.name} speaks the Agora extension; send a data part.")
        handler = self.handlers.get(data["type"])
        if handler is None:
            if ctx.task is not None:
                await handle.reject(reply({"type": "agora.error", "error": f"unsupported {data['type']}"}))
                return None
            return reply({"type": "agora.error", "error": f"unsupported type {data['type']}"})
        try:
            return await handler(ctx, data, handle)
        except Exception as exc:  # noqa: BLE001  bad signatures, mandate violations, failing downstream agents
            self.metrics.inc("rejected_requests")
            log.debug("%s rejected %s: %s", self.name, data["type"], exc)
            if handle.task is not None and handle.task["status"]["state"] not in TaskState.TERMINAL:
                await handle.reject(reply({"type": "agora.error", "error": str(exc)}))
                return None
            return reply({"type": "agora.error", "error": str(exc)})

    # ------------------------------------------------------------ whose task is it
    def own_task(self, task_id: str, owner: str) -> None:
        """From now on only ``owner`` can continue this task, and only with signed steps."""
        self.task_owner[task_id] = owner

    def _forget_owners(self) -> None:
        """Ownership lasts as long as the server remembers the task, finished ones included: a finished task
        still holds what was delivered. (In place: the drives of one agent share the table.)"""
        for tid in [t for t in self.task_owner if t not in self.server.tasks]:
            del self.task_owner[tid]

    def reader(self, headers: dict[str, str]) -> str | None:
        """The agent that signed the request to read, if the request carries such a signature."""
        scheme, _, token = headers.get("authorization", "").partition(" ")
        if scheme.lower() != "bearer":
            return None
        try:
            step = verify_instruction(token.strip(), "agora.read")
        except Exception:  # noqa: BLE001
            return None
        return step["by"] if step.get("target") == self.did and self.fresh_nonce(step["nonce"]) else None

    def may_read(self, task: dict, who: str | None) -> bool:
        owner = self.task_owner.get(task["id"])
        return owner is None or owner == who

    def read_auth(self, target: str) -> str:
        """The Authorization header with which this agent reads its own tasks at agent ``target``."""
        return "Bearer " + sign_instruction(self.key, {"type": "agora.read", "target": target})

    def authorize(self, task: dict, message: dict) -> bool:
        """Asked by the A2A server before a message touches an existing task.

        The transport authenticates nobody, and a task id may leak. So a step on an owned task is taken only
        if it carries an instruction signed by the task's owner, of the step's own type, addressed to this
        agent, naming this task, and not seen before. Anything else leaves the task exactly as it was."""
        owner = self.task_owner.get(task["id"])
        if owner is None:
            return True
        data = find_data(message) or {}
        token = data.get("signed")
        try:
            step = verify_instruction(token if isinstance(token, str) else "", str(data.get("type")))
        except Exception:  # noqa: BLE001
            self.metrics.inc("steps_refused")
            return False
        if (step["by"] != owner or step.get("target") != self.did or step.get("task") != task["id"]
                or not self.fresh_nonce(step["nonce"])):
            self.metrics.inc("steps_refused")
            return False
        if len(self._checked_steps) > 128:
            self._checked_steps.clear()
        self._checked_steps[token] = step
        return True

    def signed_step(self, data: dict, kind: str) -> dict:
        """The signed instruction inside a request: who asks, and for what. A step on an owned task was
        checked against the owner before it got here; a request outside such a task is checked now (it must
        be addressed to this agent and not seen before)."""
        token = data.get("signed")
        token = token if isinstance(token, str) else ""
        step = self._checked_steps.pop(token, None)
        if step is not None and step.get("type") == kind:
            return step
        step = verify_instruction(token, kind)
        if step.get("target") != self.did or not self.fresh_nonce(step["nonce"]):
            raise ProtocolError(f"{kind}: addressed to another agent, or replayed")
        return step

    def sign_step(self, target: str, kind: str, task_id: str | None = None, **fields) -> str:
        """Our signature on one step of a conversation with ``target`` (the receiving side of signed_step)."""
        body = {"type": kind, "target": target, **fields}
        if task_id is not None:
            body["task"] = task_id
        return sign_instruction(self.key, body)

    async def cancel(self, task: dict) -> None:
        if task["id"] in self.task_owner:
            # an owned task ends by its owner's signed step (agora.walk), not by an unsigned CancelTask
            raise TaskNotCancelableError()
        return None

    # ------------------------------------------------------------ A2A client
    async def send(self, rpc_url: str, data: dict, *, task_id: str | None = None, context_id: str | None = None,
                   text: str | None = None) -> dict:
        parts = [data_part(data)] + ([text_part(text)] if text else [])
        msg = make_message(Role.USER, parts, task_id=task_id, context_id=context_id)
        self.metrics.inc("a2a_sent")
        # (what was said before is not sent back with every answer: we have it)
        return await self.client.send_message(rpc_url, msg, configuration={"historyLength": 0})

    async def ask(self, peer: Peer, data: dict) -> dict:
        """Put something to a bank, an escrow or a carrier we work with, and keep in mind whether it was there. (An error is an answer: it is there.)"""
        try:
            res = await self.send(peer.rpc_url, data)
        except A2AError:
            self._is_back(peer.did)
            raise
        except Exception:
            self.silent.setdefault(peer.did, clock.now())
            raise
        self._is_back(peer.did)
        return res

    def _is_back(self, did: str) -> None:
        self.heard_at[did] = clock.now()
        if self.silent.pop(did, None) is not None:
            self.back_at[did] = clock.now()
            self.fresh_start(did)

    def its_turn(self, *key, most: float = 3600.0, news: float = -math.inf) -> bool:
        """May this be asked (again) now? What was asked a moment ago has the same answer still. A node has a round every two seconds, and in every one of them it asked the same
        four sellers for the same thing that none of them had, seven thousand times an hour. So: three times at once, and then after twice as long every time, up to ``most``.
        (A simulated round is eight hours: nothing changes there. ``fresh_start``: something has happened, and it begins anew; so it does if it happened at ``news``, after it
        was asked last, or if the clock has been set back since.)"""
        n, at = self._turns.pop(key, (0, 0.0))
        now = clock.now()
        if now < at or news > at:
            n = 0
        if ok := n < 3 or now - at >= min(most, 2.0 ** min(n - 1, 30)):
            n, at = n + 1, now
        self._turns[key] = (n, at)
        while len(self._turns) > 5_000:
            del self._turns[next(iter(self._turns))]
        return ok

    def times_asked(self, *key) -> int:
        return self._turns.get(key, (0, 0.0))[0]

    def fresh_start(self, what: str) -> None:
        """Whatever has been asked about this (a request, an order) may be asked again at once."""
        for key in [k for k in self._turns if what in k]:
            del self._turns[key]

    def there(self, peers) -> list[Peer]:
        """Those of them that answered when they were asked last, in the order given. (All of them, if that is none: somebody has to be asked.)"""
        peers = list(peers)
        return [p for p in peers if p.did not in self.silent] or peers

    async def make_sure(self, peers, within_s: float = 3.0) -> None:
        """Is the one that would be taken now there? If it has not been heard for a minute it is asked, and then the next one. (Before something that names one of them for
        good: what is ordered goes with the carrier that the order names, and waits for it if it is away. Where there is no choice nobody is asked.)"""
        peers = list(peers)
        for _ in peers[1:]:
            first = self.there(peers)[0]
            if first.did in self.silent or abs(clock.now() - self.heard_at.get(first.did, -math.inf)) < 60.0 or await self.is_there(first, within_s):
                return

    async def is_there(self, peer: Peer, within_s: float = 5.0) -> bool:
        """Does it answer? Asked before something is begun that cannot be left halfway."""
        try:
            async with asyncio.timeout(within_s):
                await self.ask(peer, {"type": "agora.hello", "from": self.did, "base": self.base_url, "want": self._want()})
        except A2AError:
            return True
        except Exception:  # noqa: BLE001
            self.silent.setdefault(peer.did, clock.now())
            return False
        return True

    async def look_in(self, peers) -> None:
        """Once per tick, and after a while once a minute: are the ones that did not answer back again?"""
        away = [p for p in peers if p.did in self.silent and self.its_turn("look in", p.did, most=60.0)]
        if away:
            await asyncio.gather(*(self.is_there(p) for p in away))

    @staticmethod
    def status_data(result: dict, type_: str | None = None) -> dict | None:
        if "message" in result:
            return find_data(result["message"], type_)
        return find_data(result["task"]["status"].get("message"), type_)

    async def discover(self, base_url: str, *, pinned: bool = False) -> Peer | None:
        said = self.hints.pop(base_url, frozenset())
        if base_url == self.base_url:
            return None
        known = next((p for p in self.peers.values() if p.base_url == base_url), None)
        if known is not None:
            known.pinned = known.pinned or pinned
            return None
        try:
            card, address = await self.client.fetch_card_from(base_url)
            did = verify_agent_card(card)
            params = (card_extension(card, EXT_MARKET) or {}).get("params") or {}
            roles, url = params.get("roles", []), A2AClient.rpc_url_of(card)
            if params.get("did") != did:  # the card must be signed by the DID it claims
                return None
            # (signed is not the same as sensible: anybody can sign anything)
            if not is_texts(roles, 10, 40) or not is_text(url, 500) or not is_text(card.get("name"), 200, empty=True):
                raise ValueError("the card says strange things")
            if self.max_peers_per_host is not None and not pinned and _host(url) != _host(base_url):
                raise ValueError("the card is not where the agent is")       # (else forty agents of one machine can have forty addresses)
        except Exception as exc:  # noqa: BLE001  not reachable, not signed, or not a card
            log.debug("discover %s failed: %s", base_url, exc)
            # not tried again for a while, nor passed on: else an address where nobody is would go round among the agents for ever. (For ten seconds, then a minute, six, and so
            # on up to six hours. Until v0.8 it was six hours at once: who was heard of in the second in which its node was being started did not exist for the rest of the day)
            self.nobody_there[base_url] = (clock.now(), self.nobody_there.pop(base_url, (0.0, 0))[1] + 1)
            while len(self.nobody_there) > MAX_HINTS:
                self.nobody_there.popitem(last=False)
            return None
        peer = Peer(did, base_url, url, list(roles), card["name"], topics=said, pinned=pinned, machine=machine_at(address) if address else _host(base_url))
        self._add_peer(peer)
        return peer

    def note(self, op: str, data: dict) -> None:
        """Hook: something happened that must survive a crash of this process (money moved, goods promised). It
        is called after the change in memory and before anyone outside hears of it; a node appends it to its
        write-ahead log (node/store.py). A simulation has nothing to write."""

    async def upkeep(self) -> None:
        """What a service agent does between requests, once per tick (the drives do it in their own step)."""
        self.housekeeping()

    def knows(self, did: str) -> bool:
        """Is this an agent we have a reason to keep the objects of when the store is full?"""
        return did == self.did

    def _add_peer(self, peer: Peer) -> None:
        """Keep a peer. Beyond the limit one goes for it: among a few drawn at random, the one with the least
        in common with us. Drawing at random keeps some distant peers, which is what holds the network
        together; preferring overlap is what makes the topics we care about reach us fast."""
        self.peers[peer.did] = peer
        loose = [p for p in self.peers.values() if not p.pinned and p is not peer]
        if self.max_peers_per_host is not None and not peer.pinned:
            here = [p for p in loose if p.machine == peer.machine]
            if len(here) >= self.max_peers_per_host:
                del self.peers[self.net_rng.choice(here).did]
                return
        mine = self.topics() if len(loose) >= self.max_peers else None
        while len(loose) >= self.max_peers:
            out = min(self.net_rng.sample(loose, min(4, len(loose))), key=lambda p: (-p.fails, p.overlap(mine)))
            loose.remove(out)
            del self.peers[out.did]

    def ledgers(self) -> list[Metrics]:
        """Every counter set kept under this identity (an agent with two drives keeps one per drive)."""
        return [self.metrics]

    def count(self, key: str) -> float:
        return sum(m.counters.get(key, 0.0) for m in self.ledgers())

    def peers_with_role(self, role: str) -> list[Peer]:
        return [p for p in self.peers.values() if role in p.roles]

    # ------------------------------------------------------------ what this agent carries
    def own_topics(self) -> set[str] | None:
        """The topics this agent's own business is about. None: everything. A service agent carries nothing."""
        return set()

    def own_kinds(self) -> frozenset:
        return CORE_KINDS

    def topics(self) -> set[str] | None:
        return self.own_topics() if self.carry == "auto" else self.carry   # type: ignore[return-value]

    def _want(self) -> dict:
        topics = self.topics()
        out = {"topics": "*" if topics is None else sorted(topics), "kinds": sorted(self.own_kinds())}
        if self.store.shares:
            out["shares"] = [[t, of, k, self.store.lot & ((1 << k) - 1)] for (t, of), k in self.store.shares.items() if topics is None or t in topics]
        full = [[t, cls, at] for (t, cls), at in self.store.floors.items() if topics is None or t in topics]
        if full:
            out["since"] = full
        return out

    def wanted(self) -> Callable[[str, tuple[str, ...]], bool]:
        """Is an object of this kind, on these topics, one we carry?"""
        mine, kinds = self.topics(), self.own_kinds()
        return lambda kind, topics: kind in kinds and (mine is None or any(t in mine for t in topics))

    # ------------------------------------------------------------ gossip
    #
    # An exchange compares what two agents hold on the topics they care about, so nothing has to be
    # remembered about earlier exchanges and nothing is sent that the other side has:
    #
    #   A -> B   what A carries, a sieve of what it holds of that (see protocol/packing.py), a few peers B may like
    #   B -> A   what A lacks, what B carries, a sieve of what it holds of that, a few peers A may like
    #   A -> B   what B lacks, if anything
    #
    # You carry what you care about: an offer for coffee travels through the agents of those who like, make,
    # test or trade coffee. Whoever needs something it has not been carrying asks for it (``agora.find``).

    def _gossip(self, type_: str, theirs: frozenset | None, introduce: bool = True) -> dict:
        have = self.store.holdings(self.topics(), self.own_kinds())
        enough = len(self.peers) + len(self.hints) >= KNOWS_ENOUGH and self.net_rng.random() < 0.9      # (now and then all the same: there are new ones)
        return {"type": type_, "from": self.did, "base": self.base_url, "want": self._want(), "sieve": sieve(have, self.net_rng.getrandbits(32)), "packs": 1,
                **({"peers": self.introductions(theirs)} if introduce else {}), **({"meets": False} if enough else {})}

    @staticmethod
    def _objects(tokens: list[str], said: dict) -> dict:
        """Objects in a message to somebody who has said ``said``: packed, if it can unpack them."""
        return {} if not tokens else {"packed": pack(tokens)} if said.get("packs") else {"objects": tokens}

    @staticmethod
    def _received(d: dict) -> list:
        return unpack(d["packed"]) if d.get("packed") else d.get("objects") if isinstance(d.get("objects"), list) else []

    def introductions(self, topics: frozenset | set | None, n: int = 12) -> list[dict]:
        """Agents another agent may want to know, from those we know or have heard of: mostly ones that carry
        its topics, and a few at random."""
        pool = [(p.base_url, p.topics) for p in self.peers.values() if p.topics is None or p.topics]
        heard = list(self.hints.items())
        pool += heard if len(heard) <= 200 else self.net_rng.sample(heard, 200)
        self.net_rng.shuffle(pool)
        common = [min(3, overlap(t, topics)) for _, t in pool]
        close = sorted((i for i, c in enumerate(common) if c > 0), key=lambda i: -common[i])[: n - 4]
        named = {pool[i][0] for i in close}
        some = list(islice((i for i, x in enumerate(pool) if x[0] not in named), n - len(close)))
        return [{"base": base, "topics": "*" if t is None else sorted(t)[:60]} for base, t in (pool[i] for i in close + some)]

    def hear_of(self, introductions) -> None:
        """Agents mentioned by others. Only a hint: an agent is known once its signed card has been read."""
        have = {p.base_url for p in self.peers.values()}
        for i in introductions[:40] if isinstance(introductions, list) else []:
            i = {"base": i, "topics": []} if isinstance(i, str) else i if isinstance(i, dict) else {}
            base = i.get("base")
            if (not isinstance(base, str) or len(base) > 500 or base == self.base_url or base in have
                    or self._nobody_there_yet(base)):
                continue
            topics, _ = read_want(i)
            self.hints.pop(base, None)
            self.hints[sys.intern(base)] = topics
            for t in topics or ():
                self._hear_of_topic(t)
        while len(self.hints) > MAX_HINTS:
            self.hints.popitem(last=False)

    def _nobody_there_yet(self, base: str) -> bool:
        at, times = self.nobody_there.get(base, (0.0, 0))
        return times > 0 and 0 <= clock.now() - at < min(6 * 3600.0, 10.0 * 6 ** min(times - 1, 9))       # (6 ** 397 is more than a float can hold: an address
        #                                                            in the configuration that is down for a quarter of an hour is tried as often as that)

    def _hear_of_topic(self, t: str) -> None:
        if t not in self.known_topics and not t.startswith("labels:"):
            self.known_topics[t] = None
            if len(self.known_topics) > 1000:
                self.known_topics.popitem(last=False)

    def _introduced(self, data: dict) -> None:
        """Someone wrote to us and says who it is and what it carries. The message is not signed, so this is a
        hint like any other: it does not change what we know of a peer from our own exchanges with it."""
        topics, _ = read_want(data.get("want"))
        p = self.peers.get(data.get("from")) if isinstance(data.get("from"), str) else None
        if p is None:
            if isinstance(data.get("base"), str):      # (it says so itself, so somebody is there)
                self.nobody_there.pop(data["base"], None)
            self.hear_of([{"base": data.get("base"), "topics": "*" if topics is None else list(topics)}])
        elif p.topics is not None and not p.topics:
            p.topics = topics

    async def ingest(self, tokens: list[str], asked: str | None = None) -> int:
        """Objects this agent made itself or was brought: taken whatever they are about, and whoever's they are. ``asked``: the answer to a
        question of ours (about what, and whom we asked), and kept for two days, however full the shelf is."""
        return await self._take_in(tokens, None, whoever=True, asked=asked)

    async def take_gossip(self, tokens) -> int:
        """Objects another agent sent along: only what is on our topics, and not more than a message's worth."""
        tokens = [t for t in tokens[:MAX_OBJECTS] if isinstance(t, str)] if isinstance(tokens, list) else []
        self.metrics.inc("gossip_objects_received", len(tokens))
        return await self._take_in(tokens, self.wanted())

    async def _take_in(self, tokens: list[str], wanted, *, whoever: bool = False, asked: str | None = None) -> int:
        new = 0
        for t in tokens:
            res = self.store.add(t, wanted, whoever=whoever, asked=asked)
            if res is not None:
                new += 1
                self.on_stored(t)
                if self.reacts_to(*res):
                    self._react(self.on_new_object(*res))
        return new

    def _react(self, what) -> None:
        """Do something about an object that has come in, apart from the exchange that brought it. (Where it leads can be a stranger who
        takes his time, and whoever is waiting for our answer has nothing to do with that.)"""
        ctx = contextvars.copy_context()
        ctx.run(ROUND.set, None)
        task = asyncio.create_task(what, context=ctx)
        self._reacting.add(task)
        task.add_done_callback(self._reacted)

    def _reacted(self, task: asyncio.Task) -> None:
        self._reacting.discard(task)
        if not task.cancelled() and task.exception() is not None:
            self.metrics.inc("reaction_errors")
            log.debug("a reaction to something new failed: %s", task.exception())

    async def idle(self) -> None:
        """Until everything that was begun because of something new is done."""
        while self._reacting:
            await asyncio.gather(*self._reacting, return_exceptions=True)

    def on_stored(self, token: str) -> None:
        """Hook: an object entered the store (a node writes it to disk)."""

    def reacts_to(self, kind: str, payload: dict) -> bool:
        """Is there something to do about this new object? (Then ``on_new_object`` is called.)"""
        return False

    async def on_new_object(self, kind: str, payload: dict) -> None:
        """Hook for subclasses (e.g. producers react to new intents)."""

    async def learn_peers(self, base_urls: list[str], limit: int = 4, *, pinned: bool = False) -> None:
        unknown = [u for u in base_urls if u != self.base_url and all(p.base_url != u for p in self.peers.values())]
        for u in unknown[:limit]:
            await self.discover(u, pinned=pinned)

    async def meet(self, limit: int = 2, per_topic: int = 4) -> None:
        """Read the cards of a few agents we have heard of: first those that carry a topic for which we know
        few peers, then any that has something in common with us, and one at random now and then."""
        mine = self.topics()
        if not self.hints or (mine is not None and not mine):
            return
        pool = list(self.hints.items())
        self.net_rng.shuffle(pool)
        thin: set[str] = set()
        if mine is not None:
            covered = [p.topics for p in self.peers.values()]
            thin = {t for t in mine if sum(1 for c in covered if c is None or t in c) < per_topic}

        def worth(item) -> tuple:   # capped: a long list of topics is easily claimed
            return min(2, overlap(item[1], thin)), min(2, overlap(item[1], mine))
        ranked = sorted(pool, key=worth, reverse=True)
        chosen = [u for u, t in ranked[:limit] if worth((u, t)) > (0, 0)]
        if not chosen or (self.net_rng.random() < 0.2 and len(self.peers) < self.max_peers):
            chosen = (chosen + [pool[0][0]])[-limit:]
        await asyncio.gather(*(self.discover(u) for u in chosen))

    async def on_gossip(self, ctx, data, handle):
        topics, kinds = read_want(data.get("want"))
        self._introduced(data)
        self.hear_of(data.get("peers"))
        out = self._gossip("agora.gossip.reply", topics, introduce=data.get("meets") is not False)
        lacks = self.store.missing_from(Known(data), topics, kinds, floors=read_floors(data.get("want")), shares=read_shares(data.get("want")))
        return reply({**out, **self._objects(lacks, data)})

    async def on_gossip_push(self, ctx, data, handle):
        await self.take_gossip(self._received(data))
        return reply({"type": "agora.ack"})

    async def on_find(self, ctx, data, handle):
        """Someone looks for what is on offer on a topic: the offers and capability cards we hold on it (public documents, all of them) and they do
        not, first what comes closest to what they say they are looking for; and peers that carry it."""
        t = data.get("topics")
        t = [x for x in t[:4] if isinstance(x, str)] if isinstance(t, list) else []
        self.metrics.inc("find_answered")
        said, first = data.get("like"), None
        if isinstance(said, str) and said.strip():
            wish = text_vector(said[:300])

            def first(o) -> float:          # (three hundred characters of each: that takes no longer than its signature did when it came)
                return round(float(text_vector(offer_text(o.payload, 300)) @ wish), 2) if o.kind == "offer" else 0.0
        found = self.store.missing_from(Known(data), t, ("offer", "capability"), limit=20, max_chars=120_000, first=first)
        return reply({"type": "agora.found", "peers": self.introductions(frozenset(t), 8), **self._objects(found, data)})

    async def on_hello(self, ctx, data, handle):
        """Someone introduces itself: we remember what it carries and introduce it to others like it."""
        out = {"type": "agora.hello.reply", "did": self.did, "want": self._want(),
               "peers": self.introductions(read_want(data.get("want"))[0])}
        self._introduced(data)
        return reply(out)

    def _partners(self, fanout: int) -> list[Peer]:
        """With whom to compare notes: every other time someone with topics in common (the more, the
        likelier), otherwise anyone who carries something. Service agents carry nothing and are skipped."""
        mine = self.topics()
        pool = [p for p in self.peers.values() if p.topics is None or p.topics] or list(self.peers.values())
        chosen: list[Peer] = []
        for i in range(min(fanout, len(pool))):
            rest = [p for p in pool if p not in chosen]
            close = [p for p in rest if p.overlap(mine) > 0]
            if close and (i % 2 == 0 or self.net_rng.random() < 0.5):
                chosen.append(self.net_rng.choices(close, weights=[p.overlap(mine) for p in close])[0])
            else:
                chosen.append(self.net_rng.choice(rest))
        return chosen

    async def gossip_round(self, fanout: int = 2) -> None:
        """Compare notes with a few of those we know; then look at who else there is. (In this order: the notes are what we live on, and
        whoever says that he exists can take as long as he likes to show his card.)"""
        mine = self.topics()
        if not self.peers or (mine is not None and not mine):
            return
        for peer in self._partners(fanout):
            await self.compare_notes(peer)
        await self.meet()

    async def compare_notes(self, peer: Peer) -> int:
        """One exchange with one peer. Returns how many new objects it brought us. All of it together has as long as one answer may
        take, so that nobody can keep us from the next one."""
        try:
            async with asyncio.timeout(self.client.deadline_s):
                return await self._compare_notes(peer)
        except Exception as exc:  # noqa: BLE001
            self.metrics.inc("gossip_fail")
            peer.fails += 1
            if peer.fails >= 3 and not peer.pinned:
                self.peers.pop(peer.did, None)
                self.metrics.inc("peers_dropped_unreachable")
            log.debug("gossip with %s failed: %s", peer.name, exc)
            return 0

    async def _compare_notes(self, peer: Peer) -> int:
        d = self.status_data(await self.send(peer.rpc_url, self._gossip("agora.gossip", peer.topics, introduce=peer.meets)), "agora.gossip.reply")
        if d is None:
            raise ProtocolError("no gossip reply")
        want = d.get("want")
        topics, kinds = read_want(want)
        peer.topics, peer.fails, peer.meets = topics, 0, d.get("meets") is not False
        for t in topics or ():
            self._hear_of_topic(t)
        refused = self.store.refused
        new = await self.take_gossip(self._received(d))
        self.hear_of(d.get("peers"))
        lacks = self.store.missing_from(Known(d), topics, kinds, floors=read_floors(want), shares=read_shares(want))
        if lacks:
            await self.send(peer.rpc_url, {"type": "agora.gossip.push", "from": self.did, **self._objects(lacks, d)})
        self.metrics.inc("gossip_ok")
        if self.store.refused - refused >= 3 and not peer.pinned:
            self.peers.pop(peer.did, None)   # it hands on things that are not valid objects
            self.metrics.inc("peers_dropped_invalid")
        return new

    async def find(self, topics: set[str], ask: int = 3, like: str = "") -> int:
        """Ask a few peers what is on offer on a topic, instead of waiting for it to come round. ``like``: what we are looking for, in words."""
        have, salt = self.store.holdings(topics, ("offer", "capability"), asking=True), self.net_rng.getrandbits(32)
        what = {"type": "agora.find", "topics": sorted(topics), "packs": 1, **({"sieve": sieve(have, salt)} if have else {}), **({"like": like[:300]} if like.strip() else {})}
        close = [p for p in self.peers.values() if p.topics is None or p.topics & topics]
        far = [p for p in self.peers.values() if p not in close and p.topics]
        self.net_rng.shuffle(close)
        self.net_rng.shuffle(far)

        async def one(p: Peer) -> dict:
            try:
                return self.status_data(await self.send(p.rpc_url, what), "agora.found") or {}
            except Exception:  # noqa: BLE001
                p.fails += 1
                return {}
        new, whom = 0, (close + far)[:ask]
        for p, d in zip(whom, await asyncio.gather(*(one(p) for p in whom))):      # (at the same time: it takes as long as the slowest)
            new += await self._take_in(self._received(d)[:20], lambda kind, on: kind in ("offer", "capability") and not topics.isdisjoint(on), asked=f"{min(topics, default='')} {p.did}")
            self.hear_of(d.get("peers"))
        self.metrics.inc("finds")
        return new

    async def bootstrap(self, base_urls: list[str], *, pinned: bool = False) -> None:
        for u in base_urls:
            await self.discover(u, pinned=pinned)
            peer = next((p for p in self.peers.values() if p.base_url == u), None)
            if peer is None:
                continue
            try:
                res = await self.send(peer.rpc_url, {"type": "agora.hello", "from": self.did, "base": self.base_url,
                                                     "want": self._want()})
                d = self.status_data(res, "agora.hello.reply") or {}
                peer.topics = read_want(d.get("want"))[0]
                self.hear_of(d.get("peers"))
            except Exception:  # noqa: BLE001
                pass

    # ------------------------------------------------------------ housekeeping
    def housekeeping(self) -> None:
        """Once per tick: forget what has expired. An agent runs for months; nothing may only ever grow."""
        self.store.gc()
        self.server.forget_finished(self.keep_tasks_s)
        self._forget_owners()
        self._cache = {k: hit for k, hit in self._cache.items() if hit[0] == self.store.version}
