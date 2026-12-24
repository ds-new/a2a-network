"""Run one agent as one OS process.

``build_agent`` turns a validated config into the kernel class for its role (a ProsumerAgent for a
prosumer, so both drives share one identity); ``Node`` gives it a life outside the simulation:

    start:  identity and object store from state_dir -> resolve services from their Agent Cards ->
            serve A2A (config host:port) and the local control API (127.0.0.1 only) -> bootstrap ->
            announce (interest card, capability card, an opening batch per category)
    tick:   sell step -> gossip -> buy step            (labeler: analyze; bank/escrow/logistics: gossip)
    stop:   after --ticks N, or on SIGINT/SIGTERM; state is written on every tick and at exit.

Nothing here changes the kernel. Persistence hooks into the agent through ``on_stored`` (every object that
enters the store is appended to a journal) and by reading/writing public attributes of the drives.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import os
import signal
import socket
import ssl
import time
from collections import Counter, deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urlsplit

try:
    import httpx  # type: ignore
except ImportError:  # pragma: no cover
    import httpx2 as httpx  # type: ignore

import uvicorn

from .. import clock
from ..a2a import egress
from ..a2a.client import ROUND, Patience
from ..a2a.limits import Limits, doorman
from ..agents.base import AgoraAgent, Peer
from ..agents.consumer import ConsumerAgent
from ..agents.infra import BankAgent, EscrowAgent, LabelerAgent, LogisticsAgent
from ..agents.merchant import Listing, MerchantAgent
from ..agents.prosumer import ProsumerAgent
from ..crypto import KeyPair, jws_decode_unverified
from ..llm import LLMClient
from ..mind.brain import Brain, LLMBrain
from ..mind.consumer_brain import ConsumerRuleBrain
from ..mind.producer_brain import ProducerRuleBrain
from ..mind.profile import UserProfile
from ..mind.reading import Reader
from ..mind.trajectory import Trajectories
from ..protocol.records import sign_instruction
from ..protocol.schema import INFORMATION, PHYSICAL
from ..protocol.store import GOSSIP_KINDS
from ..skills.market import says_more
from ..skills.wording import asks_more
from . import store as st
from . import writing
from .config import Capability, ConfigError, NodeConfig, SellConfig
from .page import Page, buyers_view, sellers_view
from .principal import AutoPrincipal, HumanPrincipal

log = logging.getLogger("agora.node")
NOTHING_MOVED = {"rejected", "walked", "failed", "skipped", "escrow_refused", "payment_refused", "service_away", "cannot_pay", "no_way"}         # what can come of an order for which no money was paid


# --------------------------------------------------------------------------- assembling the agent


@dataclass
class Services:
    """Service agents this node relies on, resolved from their Agent Cards (DID, RPC URL, roles)."""
    bank: Peer | None = None
    escrows: list[Peer] = field(default_factory=list)
    logistics: Peer | None = None
    labelers: list[Peer] = field(default_factory=list)
    reviewers: list[Peer] = field(default_factory=list)
    banks: list[Peer] = field(default_factory=list)          # all of them, the first included (v0.8)
    carriers: list[Peer] = field(default_factory=list)
    bank_of: dict[str, str] = field(default_factory=dict)    # escrow -> the bank at which it has its account
    goes_by: dict[str, set[str]] = field(default_factory=dict)      # ... and the carriers whose word it takes
    away: list[str] = field(default_factory=list)            # did not answer when this node started: known from before (DID), or not at all (URL)

    def __post_init__(self) -> None:
        self.banks = self.banks or ([self.bank] if self.bank is not None else [])
        self.carriers = self.carriers or ([self.logistics] if self.logistics is not None else [])
        self.bank, self.logistics = next(iter(self.banks), None), next(iter(self.carriers), None)

    def all(self) -> list[Peer]:
        return [*self.banks, *self.carriers, *self.escrows, *self.labelers, *self.reviewers]

    def known(self, sv, before: dict) -> dict:
        """Who was found at which address, for the next start: some of them may be away then."""
        at = {p.base_url: {"did": p.did, "base": p.base_url, "rpc": p.rpc_url, "roles": list(p.roles), "name": p.name, "bank": self.bank_of.get(p.did)} for p in self.all()}
        return {u: x for u in sv.all() if (x := at.get(u) or before.get(u)) is not None}


async def resolve_services(cfg: NodeConfig, http, *, wait_s: float | None = None, known: dict | None = None) -> Services:
    """Fetch and verify each configured service's Agent Card, retrying while it is not up yet.

    Uses AgoraAgent.discover on a throw-away probe identity, so the check is the kernel's own
    (card signed by the DID it claims).

    ``known``: what this node has found at these addresses before (v0.8). Somebody who depends on a bank, two escrows and two carriers starts more often than not while
    one of them is away; that is no reason not to start. One that is known is taken for who it was, and used when it is back; one that is not is left out until the next
    start, as long as there is another one of its kind."""
    sv, known = cfg.services, known or {}
    urls = sv.all()
    found: dict[str, Peer] = {}
    terms: dict[str, str] = {}
    deadline = time.monotonic() + (cfg.service_wait_s if wait_s is None else wait_s)
    probe = AgoraAgent("probe", port=1, seed=os.urandom(16).hex(), http=http)
    probe.client.max_response = cfg.limits.response_kb * 1024
    while True:
        async def look(u: str) -> None:        # (at the same time: one of them that is slow keeps no other from being found)
            if (peer := await probe.discover(u)) is not None:
                found[u] = peer
        probe.peers.clear()
        probe.client.deadline_s = min(cfg.limits.answer_seconds, max(1.0, deadline - time.monotonic()))
        await asyncio.gather(*(look(u) for u in urls if u not in found))
        missing = [u for u in urls if u not in found]
        if not missing:
            break
        # (whoever is known from before is not waited for as long as somebody that nobody has ever seen)
        if time.monotonic() >= deadline or all(u in known for u in missing) and time.monotonic() >= deadline - 0.75 * (cfg.service_wait_s if wait_s is None else wait_s):
            break
        await asyncio.sleep(0.5)
    away = [u for u in urls if u not in found]
    for u in away:
        if u in known:
            found[u] = Peer(*(known[u][k] for k in ("did", "base", "rpc", "roles", "name")))
    here = [u for u in urls if u in found]
    lost = [u for kind in (sv.banks, sv.carriers, sv.escrows, sv.labelers, sv.reviewers) if kind and not set(kind) & set(here) for u in kind]
    if lost:
        raise RuntimeError(f"services not reachable (no valid Agent Card): {', '.join(lost)}")
    for u in away:
        log.warning("%s: %s does not answer%s", cfg.name, u, "; it is taken for who it was, and used when it is back" if u in known
                    else ", and nobody knows who it is: it is left out until this node starts again")
    goes_by: dict[str, set[str]] = {}
    if cfg.buy is not None and sv.banks:       # who buys has to know at which bank an escrow has its account, and whose word for parcels it takes
        async def ask(u: str) -> None:
            try:
                said = probe.status_data(await probe.send(found[u].rpc_url, {"type": "agora.escrow.terms"}), "agora.escrow.terms") or {}
            except Exception:  # noqa: BLE001  (it is asked again later: ConsumerAgent.learn_terms)
                said = {}
            if (bank := said.get("bank") or (known.get(u) or {}).get("bank")) is not None:
                terms[found[u].did] = bank
            if isinstance(said.get("carriers"), list):
                goes_by[found[u].did] = {str(c) for c in said["carriers"]}
        await asyncio.gather(*(ask(u) for u in sv.escrows if u in found and u not in away))
        for u in (u for u in away if u in found and u in sv.escrows and (known.get(u) or {}).get("bank")):
            terms[found[u].did] = known[u]["bank"]
        ours, ships = {found[u].did: u for u in sv.banks if u in found}, {found[u].did for u in sv.carriers if u in found}
        for u in (u for u in sv.escrows if u in found):
            e = found[u].did
            if (bank := terms.get(e)) not in ours and (bank is not None or len(ours) > 1):
                log.warning("%s: the escrow %s %s: nothing is paid through it", cfg.name, u, "has its account at a bank that is not in the settings, or was not there"
                            if bank is not None else "has not said at which bank it has its account; it is asked again")
            if ships and e in goes_by and not goes_by[e] & ships:
                log.warning("%s: the escrow %s does not take the word of any carrier in the settings: no goods can be paid through it", cfg.name, u)
        for b in (b for b in ours if len(ours) > 1 and b not in terms.values()):
            log.warning("%s: no escrow on the list has its account at the bank %s: nothing can be paid from there", cfg.name, ours[b])
    return Services(banks=[found[u] for u in sv.banks if u in found], carriers=[found[u] for u in sv.carriers if u in found], escrows=[found[u] for u in sv.escrows if u in found],
                    labelers=[found[u] for u in sv.labelers if u in found], reviewers=[found[u] for u in sv.reviewers if u in found], bank_of=terms, goes_by=goes_by,
                    away=[found[u].did if u in found else u for u in away])


def sell_face(agent: AgoraAgent) -> MerchantAgent | None:
    if isinstance(agent, ProsumerAgent):
        return agent.seller
    return agent if isinstance(agent, MerchantAgent) else None


def buy_face(agent: AgoraAgent) -> ConsumerAgent | None:
    if isinstance(agent, ProsumerAgent):
        return agent.buyer
    return agent if isinstance(agent, ConsumerAgent) else None


def listing_factory(sell: SellConfig, seller: MerchantAgent, base_dir: Path) -> Callable[[str, bool, float], Listing | None]:
    """MerchantAgent.make_listing from the [[sell.product]] templates: the one that was asked for by its words, or
    else the one that has been off the shelf longest. ``base_dir``: where the configuration is, and what it names."""
    caps: dict[str, Capability] = {c.category: c for c in sell.capabilities}
    turn: Counter = Counter()
    seller.makes_to_wish = True
    seller.makes = {c: [{"title": p.title, "description": p.description, "tags": p.tags} for p in sell.products if p.category == c] for c in caps}
    # made to order by what a request says ([[sell.line]], v0.6): a model that reads says which line and which choice of each group (``MerchantAgent.make_to_order``)
    seller.lines = {c: [{"makes": ln.makes, "choices": ln.choices, "template": ln} for ln in sell.lines if ln.category == c] for c in caps if any(ln.category == c for ln in sell.lines)}
    seller.on_the_spot = False       # (and nothing is made at a guess for a request that it can read)

    def to_order(category: str, paid: bool, price: float, wish: dict) -> Listing:
        ln = wish["line"]["template"]
        said = [ln.choices[g][c] for g, c in enumerate(wish["choice"])]
        # what it is comes first, then every choice that was made: whoever reads the offer has to see what the thing is, and two things of one line
        # have to say different things about themselves (before v0.7 the title held the first choice alone, and the description the choices alone)
        common = dict(sku=f"{category}-{os.urandom(4).hex()}", title=f"{ln.title or ln.makes}, {said[0]}"[:120],
                      description=f"{ln.makes}: " + "; ".join(said), category=category,
                      tags=list(ln.tags) or [category], ttl_hours=ln.ttl_hours)
        if caps[category].kind == PHYSICAL:
            return Listing(kind=PHYSICAL, list_price=price, cost=seller.unit_cost(category), inventory=ln.inventory, ship_regions=list(sell.regions),
                           min_quantity=caps[category].min_quantity, **common)
        return Listing(kind=INFORMATION, list_price=price if paid or caps[category].paid_only else 0.0, content=wish["content"], **common)

    async def write_to_order(wish: dict) -> str | None:
        return await writing.write(wish["line"]["template"], wish["choice"], base_dir)
    seller.write_to_order = write_to_order

    def make(category: str, paid: bool, price: float) -> Listing | None:
        if seller.wish is not None and "line" in seller.wish:
            return to_order(category, paid, price, seller.wish)
        temps = [p for p in sell.products if p.category == category]
        if not temps:
            return None   # (sold by hand only: see ``MerchantAgent.only_by_hand``)
        shelf = {p["title"] for _, p in seller.active_offer_tokens() if p["category"] == category}
        if caps[category].kind == INFORMATION and all(p.title in shelf for p in temps):
            return None   # all there is to read is on offer already: the same text again is no news
        t = min(temps, key=lambda p: (p.title in shelf, turn[category, p.title], temps.index(p)))
        if seller.wish is not None:
            t = next((p for p, x in zip(temps, seller.makes[category]) if x is seller.wish), t)
        turn[category, t.title] = max(turn.values(), default=0) + 1
        cap = caps[category]
        sku = f"{category}-{os.urandom(4).hex()}"
        common = dict(sku=sku, title=t.title, description=t.description or t.title, category=category,
                      tags=list(t.tags) or [category], ttl_hours=t.ttl_hours)
        if cap.kind == PHYSICAL:
            return Listing(kind=PHYSICAL, list_price=price, cost=seller.unit_cost(category), inventory=t.inventory,
                           ship_regions=list(sell.regions), min_quantity=cap.min_quantity, **common)
        if paid or cap.paid_only:
            return Listing(kind=INFORMATION, list_price=price, content=t.content or t.description or t.title,
                           teaser=t.teaser, min_quantity=1, **common)
        return Listing(kind=INFORMATION, list_price=0.0, content=t.content or t.description or t.title, **common)
    return make


def _profile(cfg: NodeConfig) -> UserProfile:
    b = cfg.buy
    assert b is not None
    likes, price_max = dict(b.likes), dict(b.price_max)
    max_q, trade = b.max_quantity, b.trade
    if cfg.inputs:   # a business: its interest card announces the inputs it buys, in lots
        caps = {c.category: c for c in cfg.sell.capabilities} if cfg.sell else {}
        for inp in cfg.inputs:
            likes.setdefault(inp.category, 0.9)
            ref = max((c.input_price.get(inp.category, 0.0) for c in caps.values()), default=0.0)
            if inp.category not in price_max and (inp.max_price or ref):
                price_max[inp.category] = round(inp.max_price or ref * 1.5, 2)
            if inp.kind == PHYSICAL:
                max_q = max(max_q, 2 * inp.lot)
        trade = True
    return UserProfile(likes=likes, dislikes=set(b.dislikes), stated_likes=set(likes), price_max=price_max,
                       default_price_max=b.default_price_max, info_price_max=b.info_price_max,
                       attention_per_tick=b.attention_per_tick, attention_per_day=b.attention_per_day,
                       exact_words=b.exact_words, max_quantity=max_q, max_lead_days=b.max_lead_days, waiting_costs=b.waiting_costs, trade=trade, explore=b.explore,
                       browse=b.browse if b.browse is not None else not trade,
                       use_evidence=b.use_evidence, compare_quotes=b.compare_quotes, region=b.region,
                       disclosure=b.disclosure)


def _checkout_items(cfg: NodeConfig, profile: UserProfile) -> list[dict] | None:
    """What the open checkout mandate lets the agent buy. A business that only restocks inputs may buy
    only those inputs; with explicit needs too, also ordinary goods up to the usual quantity."""
    b = cfg.buy
    if b.checkout_items is not None:
        return b.checkout_items
    if not cfg.inputs:
        return None   # kernel default: any goods up to max_quantity, information one at a time
    items = [{"kind": i.kind, "category": i.category, "maxQuantity": 2 * i.lot if i.kind == PHYSICAL else 1}
             for i in cfg.inputs]
    if b.needs:
        items += [{"kind": PHYSICAL, "maxQuantity": b.max_quantity}, {"kind": INFORMATION, "maxQuantity": 1}]
    return items


@dataclass
class Model:
    """The language model a node asks, and the record of what it was asked."""
    client: LLMClient
    log: Trajectories | None

    @classmethod
    def of(cls, cfg: NodeConfig) -> "Model | None":
        m = cfg.model
        if m is None:
            return None
        client = LLMClient({"provider": m.provider, "base_url": m.base_url, "model": m.name, "json": m.json, "effort": m.effort,
                            "concurrency": m.concurrency, "api_key": os.environ.get(m.api_key_env, "") if m.api_key_env else ""}, timeout=m.timeout_s)
        # the last ones are held back: what comes of a decision is known later
        return cls(client, Trajectories(limit=200, path=st.private_file(cfg.state_dir / st.TRAJECTORIES)) if m.record else None)

    def reader(self, cfg: NodeConfig) -> Reader:
        m = cfg.model
        return Reader(self.client, max_items=m.max_items, calls_per_day=m.calls_per_day, timeout=m.timeout_s, log=self.log, looks_on=m.looks_on)

    def mind(self, rules: Brain, cfg: NodeConfig) -> Brain:
        m = cfg.model
        return rules if not m.decides else LLMBrain(rules, cfg=self.client.cfg, client=self.client, timeout=m.timeout_s, max_items=m.max_items,
                        calls_per_day=m.calls_per_day, log=self.log, shadow=m.looks_on)


def build_agent(cfg: NodeConfig, *, identity: dict, services: Services, http=None, model: Model | None = None) -> AgoraAgent:
    """The kernel agent for ``cfg.role``, wired to the resolved services. No I/O happens here."""
    kw: dict[str, Any] = dict(port=cfg.port, host=cfg.host, seed=identity["agent_seed"], rng_seed=cfg.rng_seed,
                              base_url=cfg.base_url, trusted_escrows={e.did for e in services.escrows} or None)
    if http is not None:
        kw["http"] = http
    role = cfg.role
    if role == "bank":
        return BankAgent(cfg.name, **kw)
    if role == "logistics":
        return LogisticsAgent(cfg.name, **kw)
    if role == "escrow":
        return EscrowAgent(cfg.name, fee_bps=cfg.escrow_fee_bps, bank=services.bank, carriers={p.did for p in services.carriers}, **kw)
    if role == "labeler":
        return LabelerAgent(cfg.name, min_refunds=cfg.labeler_min_refunds, refund_rate=cfg.labeler_refund_rate, **kw)

    principal_key = KeyPair.from_seed(identity["principal_seed"])

    def mind(rules: Brain) -> Brain:
        return rules if model is None else model.mind(rules, cfg)
    sell = buy = None
    if cfg.sell is not None:
        s = cfg.sell
        sell = dict(escrows=services.escrows, logistics=services.carriers, referral_bps=s.referral_bps, ship_days=s.ship_days,
                    min_margin=s.min_margin, ttl_hours=s.ttl_hours, min_batch=s.min_batch, regions=s.regions,
                    capabilities={c.category: c.as_kernel() for c in s.capabilities}, use_x_skills=False,
                    brain=mind(ProducerRuleBrain(seed=cfg.rng_seed)), payout=principal_key.did)
    if cfg.buy is not None:
        b = cfg.buy
        profile = _profile(cfg)
        lots = [i.lot for i in cfg.inputs if i.kind == PHYSICAL]
        max_order = b.max_order_amount or round(b.max_item_price * max([1, *lots]), 2)
        person = HumanPrincipal() if cfg.principal.mode == "human" else AutoPrincipal(
            profile, like_threshold=cfg.principal.like_threshold, rating=cfg.principal.rating)
        buy = dict(principal=person, social=b.social, principal_key=principal_key, profile=profile, bank=services.banks, bank_of=services.bank_of, goes_by=services.goes_by,
                   escrows=services.escrows, logistics=services.carriers, labelers={p.did for p in services.labelers},
                   reviewers={p.did for p in services.reviewers}, use_x_skills=b.use_x_skills,
                   brain=mind(ConsumerRuleBrain(explore_rate=0.35 if b.explore else 0.0)), budget=b.budget,
                   max_item_price=b.max_item_price, max_order_amount=max_order,
                   checkout_items=_checkout_items(cfg, profile))
    if role == "consumer":
        agent: AgoraAgent = ConsumerAgent(cfg.name, **buy, **kw)
    elif role == "producer":
        agent = MerchantAgent(cfg.name, **sell, **kw)
    else:
        if buy is not None and sell is not None:
            sell.pop("payout")   # ProsumerAgent pays sales into the buy drive's principal account
        agent = ProsumerAgent(cfg.name, sell=sell, buy=buy, inputs={i.category: i.as_kernel() for i in cfg.inputs},
                              **kw)
    seller, buyer = sell_face(agent), buy_face(agent)
    if seller is not None:
        seller.make_listing = listing_factory(cfg.sell, seller, cfg.source.parent if cfg.source is not None else Path.cwd())
        seller.shows, seller.keeps_a_shelf = cfg.sell.shows, cfg.sell.shelf
    if buyer is not None:
        buyer.confirm_within_s = cfg.principal.confirm_within_hours * 3600.0
        buyer.trial_s = cfg.buy.trial_hours * 3600.0
    if model is not None:
        reader = model.reader(cfg)               # one for both drives: they share what may be asked in a day
        if seller is not None:
            seller.text_reader = reader
        if buyer is not None:
            buyer.take_reader(reader)
    return agent


# --------------------------------------------------------------------------- serving


def _bind(host: str, port: int) -> socket.socket:
    fam = socket.AF_INET6 if ":" in host else socket.AF_INET
    sock = socket.socket(fam, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        sock.bind((host, port))
    except OSError:
        sock.close()
        raise
    return sock


async def serve_app(app, host: str, port: int, *, cert: Path | None = None, key: Path | None = None, concurrent: int | None = None,
                    protocol: type[asyncio.Protocol] | None = None) -> tuple[uvicorn.Server, asyncio.Task, int]:
    """Start a uvicorn server on host:port (0 = any free port) in this loop; returns the bound port. With ``cert``
    and ``key`` it speaks HTTPS. ``concurrent``: more requests or connections than this at one time are turned away
    (503). ``protocol``: see a2a/limits.py, doorman.

    uvicorn's own signal capture is disabled: the Node owns SIGINT/SIGTERM."""
    sock = _bind(host, port)
    bound = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(
        app, http=protocol or doorman(per_address=None), ws="none", log_level="warning", lifespan="off", access_log=False,
        server_header=False, proxy_headers=False,
        limit_concurrency=concurrent, timeout_keep_alive=15, h11_max_incomplete_event_size=65_536,
        ssl_certfile=str(cert) if cert else None, ssl_keyfile=str(key) if key else None))
    server.capture_signals = contextlib.nullcontext  # type: ignore[method-assign]
    server.install_signal_handlers = lambda: None  # type: ignore[method-assign]  (older uvicorn)
    task = asyncio.create_task(server.serve(sockets=[sock]))
    for _ in range(1000):
        if server.started:
            return server, task, bound
        if task.done():
            task.result()
            raise RuntimeError(f"server on {host}:{port} exited at start")
        await asyncio.sleep(0.01)
    raise RuntimeError(f"server on {host}:{port} did not start")


# --------------------------------------------------------------------------- the node


class Node:
    """One agent, one process: servers, persistence, the tick loop and the local control API."""

    def __init__(self, cfg: NodeConfig, *, http=None, max_ticks: int | None = None, hold: bool = False,
                 tick_seconds: float | None = None):
        self.cfg = cfg
        self.max_ticks, self.hold = max_ticks, hold
        self.tick_seconds = cfg.tick_seconds if tick_seconds is None else tick_seconds
        self._own_http = http is None
        trust = ssl.create_default_context()   # what the system trusts, and the network's own CA if it has one
        if cfg.tls.ca is not None:
            trust.load_verify_locations(cafile=str(cfg.tls.ca))
        self.egress: egress.Egress | None = None
        self.http_own: httpx.AsyncClient | None = None       # for those this node's owner named, so that no stranger can be in the way
        # (an agent that thinks before it answers says nothing meanwhile: that is what it has the time for)
        patience = httpx.Timeout(cfg.limits.answer_seconds, connect=min(30.0, cfg.limits.answer_seconds))
        if http is not None:
            self.http = http
        elif cfg.is_local:      # a network on one machine: everybody is at an address of this machine
            self.http, self.http_own = (httpx.AsyncClient(timeout=patience, trust_env=False, verify=trust, follow_redirects=False,
                                                          limits=httpx.Limits(max_connections=n, max_keepalive_connections=16)) for n in (64, 32))
        else:
            private = cfg.limits.private_peers
            if private is None:
                try:
                    private = egress.reach(urlsplit(cfg.base_url).hostname or "") == "private"
                except ValueError:      # a name, not an address
                    private = False
            self.http, self.egress = egress.client(trust, named=cfg.named, private=private, timeout=patience)
            self.http_own, _ = egress.client(trust, named=cfg.named, private=private, timeout=patience, connections=32)
        self.state_dir = st.ensure_dir(cfg.state_dir)
        self.agent: AgoraAgent | None = None
        self.opened = False                          # (the agent is what it was when it last stopped, and what is on disk may be written anew)
        self.principal_key: KeyPair | None = None
        self.services = Services()
        self.tenancy = st.Tenancy(self.state_dir)
        self.journal = st.ObjectJournal(self.state_dir)
        self.ahead = st.WriteAhead(self.state_dir)
        self.token = ""
        self.ticks = 0
        self.ticks_done = False
        self.started_at = 0.0
        self.local_url = ""
        self.deals: deque = deque(maxlen=500)   # purchases this node made: who from, what, how it ended
        self.tick_errors = 0
        self.saved_at = 0.0
        self.last_tick: dict = {}
        self.genesis: set[str] = set()
        self.announced_at = 0.0
        self.compared_at = float("-inf")        # when this node last went round comparing notes with others
        self._servers: list[tuple[uvicorn.Server, asyncio.Task]] = []
        self.gate: Limits | None = None
        self.model = Model.of(cfg)
        self.page = Page(self)
        self.turn = asyncio.Lock()      # a tick, or something the principal asked for: one at a time
        self.stop_event = asyncio.Event()

    # ------------------------------------------------------------ start
    async def start(self) -> None:
        cfg = self.cfg
        self.tenancy.take()             # before anything in there is read, let alone written
        identity = st.load_or_create_identity(self.state_dir, with_principal=cfg.has_principal, seed=cfg.seed,
                                              principal_seed=cfg.principal_seed)
        self.token = st.load_or_create_token(self.state_dir)
        was = st.read_known(self.state_dir)
        services = await resolve_services(cfg, self.http, known=was)
        fresh, kept, dropped = self.open(identity, services)
        st.write_known(self.state_dir, services.known(cfg.services, was))
        del identity
        agent = self.agent
        lim = cfg.limits
        self.gate = Limits(agent.app, max_body=lim.body_kb * 1024, per_minute=lim.requests_per_minute, burst=lim.burst,
                           trust_forwarded_for=lim.trust_forwarded_for)
        # (behind a proxy every connection is the proxy's)
        server, task, _ = await serve_app(self.gate, cfg.host, cfg.port, cert=cfg.tls.cert, key=cfg.tls.key, concurrent=lim.concurrent,
                                          protocol=doorman(per_address=None if lim.trust_forwarded_for else lim.connections_per_address))
        self._servers.append((server, task))
        lserver, ltask, lport = await serve_app(self.local_app(), "127.0.0.1", cfg.local_port)
        self._servers.append((lserver, ltask))
        self.local_url = f"http://127.0.0.1:{lport}"
        self.started_at = time.time()
        st.write_json(self.state_dir / st.LOCAL, {"name": cfg.name, "role": cfg.role, "did": agent.did,
                                                  "a2a": agent.base_url, "local": self.local_url, "pid": os.getpid()},
                      mode=0o644)
        log.info("%s (%s) %s serving A2A at %s, local API at %s; %d objects reloaded (%d dropped), %s start",
                 cfg.name, cfg.role, agent.did, agent.base_url, self.local_url, kept, dropped,
                 "first" if fresh else "re")
        await self.join()

    async def join(self) -> None:
        """Serving now: get to know the others, say what we have and look for, and write down where we are."""
        await self.agent.bootstrap(self.cfg.bootstrap, pinned=True)
        await self.announce(opening=True)
        self.last_snapshot()

    def open(self, identity: dict, services: Services) -> tuple[bool, int, int]:
        """Build the agent and bring it to where it was when it last stopped, however it stopped: the last
        snapshot, then what the log says happened after it. From here on what it does is written down.
        Returns (first start?, objects reloaded, objects dropped)."""
        try:
            return self._open(identity, services)
        except ConfigError:
            raise
        except Exception as exc:
            raise RuntimeError(f"{self.cfg.name}: what is written down in {self.state_dir} could not be read ({type(exc).__name__}: {exc}). Nothing there has been changed") from exc

    def _open(self, identity: dict, services: Services) -> tuple[bool, int, int]:
        cfg = self.cfg
        self.services = services
        agent = self.agent = build_agent(cfg, identity=identity, services=services, http=self.http, model=self.model)
        # The kernel agent gets the principal's two signed mandates and never the key. This node does keep
        # the key, in its own object, to read the balance and to sign fresh mandates at the next start
        # (docs/NODE.md, limits): whoever runs the node is the principal.
        self.principal_key = KeyPair.from_seed(identity["principal_seed"]) if identity.get("principal_seed") else None
        for inp in cfg.inputs:
            if inp.text and cfg.model is None and asks_more(inp.text, inp.category):
                log.warning("%s: without a model that reads, %s is ordered only from who calls it exactly %r (leave text out, and anything of the category will do)", cfg.name, inp.category, inp.text)
        agent.client.max_response = cfg.limits.response_kb * 1024
        agent.client.deadline_s = cfg.limits.answer_seconds
        if self.http_own is not None:
            agent.client.keep_for(cfg.named, self.http_own)
        if not cfg.is_local:
            agent.max_peers_per_host = cfg.limits.peers_per_host   # names are free, machines are not
        if (b := buy_face(agent)) is not None:
            b.on_content, b.on_over = self._keep_content, self._order_is_over
        for p in self.services.all():
            p.pinned = True
            agent.peers.setdefault(p.did, p)
        agent.silent.update({did: clock.now() for did in services.away if did.startswith("did:")})      # (not asked first, and looked for in every tick)
        state_path = self.state_dir / st.STATE
        fresh = not state_path.exists()
        saved = {} if fresh else st.read_json(state_path)
        known = saved.get("who") or ({"agent": st.read_json(local).get("did")} if (local := self.state_dir / st.LOCAL).exists() else {})
        for who, did in ({"agent": agent.did, "principal": self.principal_key.did if self.principal_key is not None else None}).items():
            if known.get(who) not in (None, did):
                raise ValueError(f"it is the state of {known[who]}, and by {st.IDENTITY} and the settings this is {did}")
        if not fresh:
            self._restore(saved)        # (first whom it knows and what it has asked for: that is what the store keeps more of)
        kept, dropped = self.journal.replay(agent.store, saved.get("asked_for"))
        if fresh:
            self._first_start()
        self._apply_genesis()
        if saved.get("who") and self.ahead.size == 0 and not self.ahead.gone:
            log.warning("%s: %s is empty. If this node was killed in the moment in which it wrote its snapshot, nothing is missing; if somebody has emptied the file, "
                        "whatever has happened since the snapshot is", cfg.name, st.AHEAD)
        since = self.ahead.entries(int(saved.get("ahead", 0)), first=fresh)
        st.catch_up(agent, since, self._purchase_ended)
        if b is not None and "buy" in saved and "let_down" not in saved["buy"]:
            st.goods_kept_before(b)
        if since:
            log.warning("%s was not shut down properly: %d steps since the last snapshot were read back from the log",
                        cfg.name, len(since))
        if isinstance(agent, EscrowAgent):
            agent.patience_s = min(25.0, cfg.limits.answer_seconds / 2)      # with a carrier: less than others have with us
            agent.quiet_s = max(60.0, 20 * self.tick_seconds, 6 * cfg.gossip_seconds)     # (in a network that is alive somebody says something to it all the time)
            agent.notice_absence()
        if self.journal.damaged:
            log.warning("%s: %d lines of %s could not be read and are left out: offers, cards and records of others, which are to be had again from the network",
                        cfg.name, self.journal.damaged, st.OBJECTS)
        if bad := st.damaged_lines(self.state_dir / st.LIBRARY):
            log.warning("%s: %d lines of %s cannot be read: something that was bought to be read is missing on the page. The file stays as it is; a copy of it may have it",
                        cfg.name, bad, st.LIBRARY)
        self.journal.tidy()                     # (everything could be read: only now is anything in the directory changed)
        if b is not None and b.profile.exact_words and cfg.model is None and cfg.principal.mode == "auto":
            for n in b.profile.open_needs():
                if n.purpose == "use" and says_more(n):
                    log.warning("%s: without a model that reads, and with nobody to ask (mode = \"auto\"), %r is bought only from who calls it exactly that", cfg.name, n.text)
        agent.on_stored = self.journal.append   # every object that enters the store is written to disk
        agent.note = self.ahead.append          # and so is every step that must not be lost, before it takes effect
        self.opened = True
        return fresh, kept, dropped

    def _first_start(self) -> None:
        """What only happens once in a node's life: config needs and opening stock."""
        b, s = buy_face(self.agent), sell_face(self.agent)
        if b is not None:
            for n in self.cfg.buy.needs:
                if n.quantity > (most := b.most_at_once(n.kind, n.category)):
                    raise ConfigError("buy.need", f"{n.text!r}: the agent may order at most {most} of one thing at a time (max_quantity "
                                                  f"under [buy], or a [[buy.checkout_item]])")
                b.profile.add_need(text=n.text, kind=n.kind, category=n.category, max_price=n.max_price,
                                   quantity=n.quantity, ttl_s=n.ttl_hours * 3600, purpose=n.purpose, by=None if n.within_days is None else clock.now() + n.within_days * 86400.0)
        if s is not None:
            for inp in self.cfg.inputs:
                s.stock[inp.category] += inp.opening_stock

    def _apply_genesis(self) -> None:
        """Bank only: open each configured account once (tracked by DID across restarts)."""
        if not isinstance(self.agent, BankAgent):
            return
        for acc in self.cfg.bank_accounts:
            if acc.did not in self.genesis:
                self.agent.open_account(acc.did, acc.balance)
                self.genesis.add(acc.did)

    async def announce(self, opening: bool = False) -> None:
        """Interest card (buy drive), capability card and, if the shelf is empty, an opening batch (sell drive)."""
        b, s = buy_face(self.agent), sell_face(self.agent)
        if b is not None:
            await b.share_card()
        if s is not None:
            await s.publish_capabilities()
            if opening and self.cfg.sell.open_with_stock:
                for cap in self.cfg.sell.capabilities:
                    if s.active_count(cap.category) == 0 and not s.coming_units(cap.category):
                        await s.produce(cap.category, paid=cap.kind == INFORMATION)
        self.announced_at = time.time()

    # ------------------------------------------------------------ persistence
    def snapshot(self) -> None:
        a = self.agent
        if a is None:
            return
        data: dict[str, Any] = {"version": 1, "who": {"agent": a.did, "principal": p.did if (p := self.principal_key) is not None else None}, "ticks": self.ticks, "saved_at": time.time(),
                                "ledgers": st.snapshot_ledgers(a), "nonces": st.snapshot_replay_guard(a),
                                "deals": list(self.deals), "ahead": self.ahead.seq,
                                "genesis": sorted(self.genesis), "tick_errors": self.tick_errors, "asked_for": a.store.asked_for()}
        if (b := buy_face(a)) is not None:
            data["buy"] = st.snapshot_buyer(b)
        if (s := sell_face(a)) is not None:
            data["sell"] = st.snapshot_seller(s)
        if isinstance(a, BankAgent):
            data["bank"] = st.snapshot_bank(a)
        if isinstance(a, EscrowAgent):
            data["escrow"] = st.snapshot_escrow(a)
        if isinstance(a, LogisticsAgent):
            data["carrier"] = st.snapshot_carrier(a)
        if isinstance(a, LabelerAgent):
            data["labeler"] = st.snapshot_labeler(a)
        st.write_json(self.state_dir / st.STATE, data)
        self.ahead.empty()   # (nothing can have been added in between: this function does not wait for anything)
        self.saved_at = time.monotonic()

    def snapshot_if_due(self) -> None:
        """After a tick. What a drive has learned is only in memory, so it is written every time. The log of a
        service holds everything that counts, so its snapshot (which can be large) waits until there is
        something to shorten."""
        service = isinstance(self.agent, (BankAgent, EscrowAgent, LogisticsAgent))
        if not service or self.ahead.pending >= 500 or time.monotonic() - self.saved_at > 60:
            self.snapshot()

    def _restore(self, data: dict) -> None:
        a = self.agent
        self.ticks = int(data.get("ticks", 0))
        self.deals.extend(data.get("deals", []))
        self.genesis = set(data.get("genesis", []))
        self.tick_errors = int(data.get("tick_errors", 0))
        st.restore_ledgers(a, data.get("ledgers", []))
        st.restore_replay_guard(a, data.get("nonces", {}))
        if (b := buy_face(a)) is not None and "buy" in data:
            st.restore_buyer(b, data["buy"])
            if "paid" not in data["buy"]:
                st.paid_by_the_list(b, self.deals)
        if (s := sell_face(a)) is not None and "sell" in data:
            st.restore_seller(s, data["sell"])
        if isinstance(a, BankAgent) and "bank" in data:
            st.restore_bank(a, data["bank"])
        if isinstance(a, EscrowAgent) and "escrow" in data:
            st.restore_escrow(a, data["escrow"])
        if isinstance(a, LogisticsAgent) and "carrier" in data:
            st.restore_carrier(a, data["carrier"])
        if isinstance(a, LabelerAgent) and "labeler" in data:
            st.restore_labeler(a, data["labeler"])

    # ------------------------------------------------------------ one tick
    async def tick(self) -> dict:
        a, cfg = self.agent, self.cfg
        report: dict[str, Any] = {"tick": self.ticks + 1}
        ROUND.set(Patience())
        b = buy_face(a)
        if b is not None and self.principal_key is not None and (b.has_to_be_signed() or b.mandates_until() - clock.now() < 3600):
            log.info("%s: the standing mandates %s are signed again, for another 30 days", cfg.name,
                     "say nothing yet of an escrow that has told us where it has its account, and" if b.has_to_be_signed() else "run out, and")
            b.renew_mandates(self.principal_key)
        s, part = sell_face(a), self._part
        if time.time() - self.announced_at > cfg.announce_hours * 3600:
            await part("announcing", self.announce())
        if s is not None:
            report["sell"] = await part("selling", a.sell_step() if isinstance(a, ProsumerAgent) else a.step())
            if report["sell"] is None:
                await part("following up what was sold", s.follow_up_orders())
        missing = [u for u in cfg.bootstrap if u != a.base_url and all(p.base_url != u for p in a.peers.values())]
        if missing:
            await part("bootstrapping", a.bootstrap(missing, pinned=True))   # bootstrap peers that were down at start
        if time.monotonic() - self.compared_at >= cfg.gossip_seconds:
            self.compared_at = time.monotonic()
            await part("gossip", a.gossip_round(fanout=cfg.gossip_fanout))     # (each exchange has a limit of its own)
        if b is not None:
            bought = await part("buying", a.buy_step() if isinstance(a, ProsumerAgent) else a.step())
            if bought is not None:
                self.record_deals(bought)
                report["buy"] = {"purchases": len(bought.get("purchases", [])),
                                 "decisions": dict(bought.get("decisions", {}))}
            else:
                closed = await part("following up what was bought", b.settle_waiting())
                self.record_deals({"purchases": [o for _, o in closed or []]})
        if isinstance(a, LabelerAgent):
            report["labels"] = len(await part("labeling", a.analyze()) or [])
        if b is None and s is None:   # the drives look after themselves in their own step
            await part("upkeep", a.upkeep())
        self.journal.compact_if_large(a.store)
        self.ticks += 1
        self.last_tick = report
        return report

    async def _part(self, name: str, work) -> Any:
        """One part of a tick. When it fails the others are done all the same: whatever a stranger sends, and whatever we
        make of it, orders that are paid for are followed up."""
        try:
            return await work
        except Exception:  # noqa: BLE001
            self.tick_errors += 1
            log.exception("%s: %s failed in tick %d", self.cfg.name, name, self.ticks + 1)
            return None

    def record_deals(self, report: dict) -> None:
        """Purchases for the principal to look up. One entry per order: what became of it later replaces what was
        known first."""
        names = {p.did: p.name for p in self.agent.peers.values()}
        for o in report.get("purchases", []):
            offer, eid = o.get("offer") or {}, o.get("escrowId")
            order = (buy_face(self.agent).open_orders.get(eid) or {}) if eid else {}
            entry = {
                "t": round(clock.now(), 3), "status": o.get("status"), "producer": o.get("producer"),
                "producerName": names.get(o.get("producer"), ""), "category": o.get("category") or offer.get("category"),
                "kind": o.get("kind"), "title": offer.get("title"), "quantity": o.get("quantity", 1),
                "unitPrice": o.get("unitPrice"), "amount": o.get("amount"), "purpose": o.get("purpose"),
                "why": o.get("why"), "error": o.get("error"), "escrowId": eid, "offerId": o.get("offerId"),
                "escrow": order.get("escrow") or (st.settled_by(o["settlement"]) if o.get("settlement") else None)}
            before = next((d for d in self.deals if eid and d.get("escrowId") == eid), None)
            if before is None and o.get("status") in NOTHING_MOVED:
                # (tried once more, and nothing came of it again: that is no other purchase. Else the real ones would be out of sight soon)
                same = next((d for d in self.deals if (d.get("status"), d.get("producer"), d.get("title")) == (entry["status"], entry["producer"], entry["title"])), None)
                if same is not None:
                    self.deals.remove(same)
                    entry["times"] = same.get("times", 1) + 1
            if before is None:
                self._room_for_a_deal()
                self.deals.append(entry)
            else:
                before.update({k: v for k, v in entry.items() if v is not None})

    def _room_for_a_deal(self) -> None:
        """The list has an end. What goes first is the oldest of what came to nothing: a purchase can still be complained about."""
        if len(self.deals) == self.deals.maxlen and (none := next((d for d in self.deals if d.get("status") in NOTHING_MOVED), None)) is not None:
            self.deals.remove(none)

    def _order_is_over(self, eid: str, o: dict, status: str) -> None:
        """On the list of purchases, too. (What its maker had called off was "being made" there for good, though the money was back.)"""
        if (deal := next((d for d in self.deals if d.get("escrowId") == eid), None)) is not None:
            deal["status"] = status

    def _purchase_ended(self, eid: str, o: dict, status: str, at: float) -> None:
        """An order was closed after the last snapshot (so the log says): on the list of purchases, too."""
        deal = next((d for d in self.deals if d.get("escrowId") == eid), None)
        if deal is None:
            offer = jws_decode_unverified(o["offer"])[1]
            self._room_for_a_deal()
            self.deals.append(deal := {
                "t": round(at, 3), "producer": o["producer"], "producerName": "", "category": offer["category"], "kind": o["kind"], "title": offer["title"],
                "quantity": o["quantity"], "unitPrice": o["unitPrice"], "amount": o["amount"], "purpose": (o.get("ctx") or {}).get("purpose"),
                "why": "need" if (o.get("ctx") or {}).get("need") else "principal", "error": None, "escrowId": eid, "offerId": offer["offerId"]})
        deal.update(status=status, escrow=o["escrow"])

    # ------------------------------------------------------------ what was bought to be read
    def _keep_content(self, eid: str, offer: dict, content: str) -> None:
        """Information the principal paid for: kept where they find it again."""
        st.append_json(self.state_dir / st.LIBRARY, {"escrowId": eid, "offerId": offer["offerId"], "title": offer["title"],
                                                     "category": offer["category"], "producer": offer["producer"],
                                                     "content": content, "at": clock.now()})

    def library(self, last: int) -> list[dict]:
        seen: dict[str, dict] = {}
        for e in st.read_jsonl(self.state_dir / st.LIBRARY):
            if isinstance(eid := e.get("escrowId"), str) and isinstance(e.get("title"), str) and isinstance(e.get("content"), str):
                seen[eid] = e                # (delivered twice after a crash, it is still one)
        return list(seen.values())[-last:][::-1]

    # ------------------------------------------------------------ main loop
    async def run(self) -> None:
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            with contextlib.suppress(NotImplementedError, RuntimeError):
                loop.add_signal_handler(sig, self.stop_event.set)
        try:
            await self.start()
            await self.loop()
            if self.hold and not self.stop_event.is_set():
                log.info("%s finished %d ticks; holding (serving only) until signalled", self.cfg.name, self.ticks)
                await self.stop_event.wait()
        finally:
            await self.close()

    async def loop(self) -> None:
        start_ticks = self.ticks
        while not self.stop_event.is_set():
            if self.max_ticks is not None and self.ticks - start_ticks >= self.max_ticks:
                break
            t0 = time.monotonic()
            try:
                async with self.turn:
                    rep = await self.tick()
                log.debug("%s tick %s: %s", self.cfg.name, rep["tick"], json.dumps(rep, default=str)[:400])
            except Exception:  # noqa: BLE001  one bad tick must not take the node down
                self.tick_errors += 1
                self.ticks += 1
                log.exception("%s: tick failed", self.cfg.name)
            try:
                self.snapshot_if_due()
            except Exception:  # noqa: BLE001  a full disk, say. The log written ahead has everything; at the next tick it is tried again
                log.exception("%s: the snapshot could not be written", self.cfg.name)
            wait = self.tick_seconds - (time.monotonic() - t0)
            if wait > 0:
                with contextlib.suppress(asyncio.TimeoutError):
                    await asyncio.wait_for(self.stop_event.wait(), wait)
        self.last_snapshot()     # (a service does not write one after every tick)
        self.ticks_done = True

    def last_snapshot(self) -> None:
        """Unless something the principal asked for is being done just now: then it stays as it is. The log has everything that
        has happened up to now, and what is not finished is found there after the next start."""
        if not self.turn.locked():
            self.snapshot()

    async def close(self) -> None:
        try:
            if self.opened:          # (if it was never brought to where it was, this would write down that it has nothing)
                self.last_snapshot()
        except Exception:  # noqa: BLE001
            log.exception("final snapshot failed")
        if self.agent is not None:
            for task in list(self.agent._reacting):
                task.cancel()
            await self.agent.idle()
        self.journal.close()
        self.ahead.close()
        if self.model is not None:
            try:
                if self.model.log is not None:
                    self.model.log.flush()
                await self.model.client.aclose()
            except Exception:  # noqa: BLE001  (a record that cannot be written is no reason not to close the rest)
                log.exception("the record of the model could not be closed")
        for server, _ in self._servers:
            server.should_exit = True
        await asyncio.gather(*(t for _, t in self._servers), return_exceptions=True)
        self._servers.clear()
        if self._own_http:
            await self.http.aclose()
            await self.http_own.aclose()
        self.tenancy.leave()

    # ------------------------------------------------------------ the principal's side
    def local_app(self):
        """The page and the API behind it (agora/node/page.py). For 127.0.0.1 only."""
        return self.page.app()

    async def balance(self) -> float | None:
        """The principal's balance, read from the bank with a request signed by the principal key."""
        a = self.agent
        key = self.principal_key
        if key is None or not self.services.banks:
            return None

        async def at(bank: Peer) -> float | None:
            try:
                res = await a.send(bank.rpc_url, {"type": "agora.balance", "instruction": sign_instruction(key, {"type": "agora.balance"})})
                return float((a.status_data(res, "agora.balance") or {})["balance"])
            except Exception:  # noqa: BLE001
                return None
        got = await asyncio.gather(*(at(b) for b in self.services.banks if b.did not in a.silent))
        return round(sum(x for x in got if x is not None), 2) if any(x is not None for x in got) else None        # (what is at a bank that is away is not known just now)

    async def state_view(self) -> dict:
        """What the principal (or a script) sees. Contains no seeds and no tokens."""
        a = self.agent
        b, s = buy_face(a), sell_face(a)
        key = self.principal_key
        out: dict[str, Any] = {
            "name": self.cfg.name, "role": self.cfg.role, "did": a.did, "principalDid": key.did if key else None,
            "a2a": a.base_url, "roles": a.roles(), "ticks": self.ticks, "ticksDone": self.ticks_done,
            "tickErrors": self.tick_errors, "uptime": round(time.time() - self.started_at, 1),
            "peers": len(a.peers), "objects": {k: a.store.count(k) for k in GOSSIP_KINDS},
            "balance": await self.balance(), "turnedAwayAtTheDoor": dict(self.gate.refused) if self.gate else {},
            "addressesNotCalled": self.egress.refused if self.egress else 0,
            "counters": {name: {k: round(v, 2) for k, v in m.counters.items()}
                         for name, m in zip(self._ledger_names(), a.ledgers())},
            "lastTick": self.last_tick,
        }
        if self.model is not None:
            out["model"] = {"name": self.cfg.model.name, "answering": not self.model.client.down, "trouble": self.model.client.trouble, "looksOn": self.cfg.model.looks_on, **self.model.client.summary()}
        if b is not None:
            out["needs"] = [{**n.brief(), "status": n.status, "purpose": n.purpose, "satisfiedBy": n.satisfied_by, "found": n.found, **({"waitsForMoney": why} if n.status == "open" and (why := b.short_for(n)) else {})}
                            for n in b.profile.needs]
            out["purchases"] = list(self.deals)[-100:]
            out["principal"] = {"mode": self.cfg.principal.mode, **buyers_view(b, self)}
        if s is not None:
            out["offers"] = [_offer_brief(s, p) for _, p in s.active_offer_tokens()]
            out["stock"] = {k: v for k, v in s.stock.items() if v}
            out["sales"] = {"orders": int(s.metrics.counters.get("orders", 0)),
                            "units": int(s.metrics.counters.get("units_sold", 0)),
                            "revenueGross": round(s.metrics.counters.get("revenue_gross", 0.0), 2)}
            out["prices"] = {c: s.price_for(c) for c in s.capabilities}
            out |= sellers_view(s)
        log_ = getattr(a, "decision_log", None) if isinstance(a, ProsumerAgent) else (
            a.decision_log if isinstance(a, (ConsumerAgent, MerchantAgent)) else None)
        if log_ is not None:
            out["decisions"] = [_decision_brief(d) for d in list(log_)[-20:]]
        if isinstance(a, BankAgent):
            out["bank"] = {"accounts": len(a.balances), "total": round(sum(a.balances.values()), 2),
                           "payments": len(a.done)}
        if isinstance(a, EscrowAgent):
            out["escrow"] = dict(Counter(c["status"] for c in a.contracts.values()))
        return out

    def _ledger_names(self) -> list[str]:
        a = self.agent
        if isinstance(a, ProsumerAgent):
            return ["node"] + ["sell" if f is a.seller else "buy" for f in a.faces()]
        return ["node"]


def _offer_brief(s: MerchantAgent, p: dict) -> dict:
    sku = s.sku_of_offer.get(p["offerId"])
    lst = s.listings.get(sku) if sku else None
    return {"offerId": p["offerId"], "title": p["title"], "category": p["category"], "kind": p["kind"],
            "price": p["price"]["amount"], "inventory": lst.made_yet() if lst and p["kind"] == PHYSICAL else None,
            "minQuantity": p.get("minQuantity", 1), **({"toOrder": s.can_be_had(lst), "leadDays": lst.lead_days} if lst is not None and lst.to_order else {}),
            **({"madeFor": s.asked_words[sku], "description": p.get("description", "")[:200]} if sku in s.asked_words else {})}


def _decision_brief(d: dict) -> dict:
    out = {k: d.get(k) for k in ("drive", "action", "target", "reason", "title") if d.get(k) is not None}
    args = d.get("args") or {}
    for k in ("need", "reservation", "to", "factor"):
        if k in args:
            out[k] = args[k]
    return out


def load_local(state_dir: Path) -> tuple[str, str]:
    """(local API URL, bearer token) of a running node, read from its state_dir (same user only)."""
    info = st.read_json(Path(state_dir) / st.LOCAL)
    tok = (Path(state_dir) / st.TOKEN).read_text(encoding="utf-8").strip()
    return info["local"], tok


__all__ = ["Node", "Services", "build_agent", "resolve_services", "sell_face", "buy_face", "listing_factory",
           "serve_app", "load_local"]
