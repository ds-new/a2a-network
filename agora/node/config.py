"""Node configuration: one TOML file describes one agent run as one OS process.

Everything in the file is data. Validation is strict (unknown keys are errors) so a
typo does not silently turn a drive off, and every error names the field it is about,
e.g. ``sell.capability[0].unit_cost: expected a number >= 0, got 'seven'``.
See docs/NODE.md for the full reference.
"""

from __future__ import annotations

import math
import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from ..agents.social import SocialPrefs
from ..llm import CLAUDE, tidy_key
from ..protocol.schema import INFORMATION, MAX_LEAD_DAYS, PHYSICAL
from ..protocol.social import SEEKING

ROLES = ("consumer", "producer", "prosumer", "bank", "escrow", "logistics", "labeler")
KINDS = (PHYSICAL, INFORMATION)
MOST_HOURS = 90 * 24         # how long an offer may be valid (``MAX_TTL_S`` of the protocol: an offer that lives longer is refused by everybody)
MOST_AT_ONCE = 40            # ... and the largest batch an agent makes (``MerchantAgent.max_batch``), which bounds a lot
DISCLOSURES = ("public", "subscribers", "private")
NEED_PURPOSES = ("use", "input", "sample")


class ConfigError(ValueError):
    """A configuration problem; the message starts with the dotted path of the offending field."""

    def __init__(self, path: str, msg: str):
        self.path = path
        super().__init__(f"{path}: {msg}" if path else msg)


# --------------------------------------------------------------------------- typed sections


@dataclass
class Capability:
    category: str
    kind: str
    unit_cost: float
    base_price: float
    inputs: dict[str, float] = field(default_factory=dict)
    input_price: dict[str, float] = field(default_factory=dict)
    min_quantity: int = 1
    trade: bool = False
    lead_days: int = 3
    one_off: float = 0.0             # what a unit costs more when it is made alone, to order, and not in a batch (v0.8)
    paid_only: bool = False          # information: never publish free notes in this category

    def as_kernel(self) -> dict:
        """The dict MerchantAgent.capabilities expects."""
        out: dict[str, Any] = {"kind": self.kind, "unit_cost": self.unit_cost, "base_price": self.base_price,
                               "lead_days": self.lead_days, **({"one_off": self.one_off} if self.one_off else {})}
        if self.inputs:
            out["inputs"] = dict(self.inputs)
        if self.input_price:
            out["input_price"] = dict(self.input_price)
        if self.min_quantity > 1:
            out["min_quantity"] = self.min_quantity
        if self.trade:
            out["trade"] = True
        return out


@dataclass
class ProductTemplate:
    category: str
    title: str
    description: str = ""
    tags: list[str] = field(default_factory=list)
    inventory: int = 20
    content: str | None = None
    teaser: str | None = None
    ttl_hours: float | None = None


@dataclass
class LineTemplate:
    """Something that is made to order, by what a request says (v0.6): a kind of thing, and groups of choices of which one each makes a thing. A model that reads
    says which, for one request; what is made is as many as were asked for, and its text says every choice. What there is to read (v0.7) is put together from
    ``parts``, a file for each choice, or written by a ``program`` that is told the choices (agora/node/writing.py)."""
    category: str
    makes: str
    choices: list[list[str]]
    title: str = ""
    tags: list[str] = field(default_factory=list)
    inventory: int = 20              # at most so many for one request
    ttl_hours: float | None = None
    parts: list[list[Path | None]] = field(default_factory=list)
    program: list[str] = field(default_factory=list)
    seconds: float = 60.0            # it has so long
    env: list[str] = field(default_factory=list)       # names of environment variables that it gets besides the usual ones


@dataclass
class SellConfig:
    capabilities: list[Capability]
    products: list[ProductTemplate]
    lines: list[LineTemplate] = field(default_factory=list)
    referral_bps: int = 300
    regions: list[str] = field(default_factory=list)
    min_margin: float = 0.15
    ttl_hours: float = 48.0
    min_batch: int = 5
    open_with_stock: bool = True     # publish one batch per category at start if nothing is on the shelf
    ship_days: int = 3               # how long a parcel is on its way, as every offer of goods says (v0.8; before, it was three days whatever anybody did)
    shows: int = 3                   # of goods made to order ([[sell.line]]): so many examples of each category are on offer that nobody has asked for yet (v0.8)
    shelf: bool = False              # ... and some are made for the shelf: one batch at the start, and then as many as are taken from it


@dataclass
class NeedConfig:
    text: str
    kind: str
    category: str
    max_price: float
    quantity: int = 1
    ttl_hours: float = 48.0
    purpose: str = "use"
    within_days: float | None = None # goods: they have to be there by then (from the first start; v0.8)


@dataclass
class BuyConfig:
    region: str | None = None
    disclosure: str = "public"
    budget: float = 400.0
    max_item_price: float = 150.0
    max_order_amount: float | None = None
    likes: dict[str, float] = field(default_factory=dict)
    dislikes: list[str] = field(default_factory=list)
    price_max: dict[str, float] = field(default_factory=dict)
    default_price_max: float = 60.0
    info_price_max: float = 5.0
    attention_per_tick: int = 6
    attention_per_day: int | None = None   # default with a human principal: 12
    exact_words: bool = True               # without a model, buy for a need only if it says no more than its category; else show what comes closest
    max_quantity: int = 2
    max_lead_days: int = 14                # how many days you will wait for something that is made when it is ordered (v0.7)
    trial_hours: float = 60.0              # goods from a seller you have never kept anything of: though they look right, the money stays with the escrow so long (v0.8)
    waiting_costs: float = 0.02            # what a day of waiting takes off a thing's worth: of two as good, the one that is there sooner (v0.8)
    trade: bool = False
    explore: bool = False
    browse: bool | None = None             # look for things nobody asked for, with attention to spare. Default: a person yes, a business no
    use_evidence: bool = True
    compare_quotes: bool = True
    use_x_skills: bool = False
    checkout_items: list[dict] | None = None
    needs: list[NeedConfig] = field(default_factory=list)
    social: SocialPrefs | None = None   # [buy.social]: only if the principal wants to meet people through the agent


@dataclass
class InputConfig:
    category: str
    kind: str = PHYSICAL
    lot: int = 1
    reorder_point: int = 0
    text: str = ""
    max_price: float | None = None
    opening_stock: int = 0

    def as_kernel(self) -> dict:
        out: dict[str, Any] = {"kind": self.kind, "lot": self.lot, "reorder_point": self.reorder_point,
                               "text": self.text or self.category}
        if self.max_price is not None:
            out["max_price"] = self.max_price
        return out


@dataclass
class PrincipalConfig:
    mode: str = "auto"               # auto: fixed rules answer. human: a person does, on the node's page, when they have time
    rating: int = 4
    like_threshold: float = 0.5
    confirm_within_hours: float = 48.0   # human: how long goods that arrived wait for a word before they are taken as good


@dataclass
class TlsConfig:
    cert: Path | None = None         # serve HTTPS with this certificate (chain) ...
    key: Path | None = None          # ... and key
    ca: Path | None = None           # trust this CA too when calling other agents (a private network)


@dataclass
class LimitsConfig:
    body_kb: int = 1024
    response_kb: int = 16_384
    answer_seconds: float = 60.0     # by when an answer has to be there, all of it
    requests_per_minute: float = 600.0
    burst: int = 120
    concurrent: int = 200
    connections_per_address: int = 24
    peers_per_host: int = 4
    trust_forwarded_for: bool | None = None   # default: if it listens on this machine only and has a public address
    private_peers: bool | None = None    # call others at private addresses (10.x, 192.168.x)? Default: if it has one itself


@dataclass
class ModelConfig:
    """A language model that reads: is this what was asked for? The rest is counted by the built-in rules, which without this table
    go by the category and the words that are the same."""
    base_url: str                    # Claude: https://api.anthropic.com. Or any OpenAI-compatible server, e.g. vLLM: http://127.0.0.1:8000/v1
    name: str
    provider: str = "openai"         # which API the server speaks: anthropic, or openai (most others do)
    api_key_env: str | None = None   # the name of the environment variable that holds the key (never the key itself)
    json: str = "off"                # have the server enforce the reply format: schema, object, or off
    effort: str = "medium"           # Claude: how much it thinks before it answers
    decides: bool = False            # it takes the decisions as well, within what the code allows (some seven times as many questions)
    looks_on: bool = False           # it is asked, and what it says is recorded; what is done is what the rules say
    calls_per_day: int = 200
    concurrency: int = 4
    max_items: int = 24              # how much it is given to read at a time; the rest goes to the rules
    timeout_s: float = 60.0
    record: bool = False             # keep what it saw, what it decided and what came of it: state_dir/trajectories.jsonl


@dataclass
class ServicesConfig:
    banks: list[str] = field(default_factory=list)        # ``bank`` and ``logistics`` in the file: one address, or a list of them (v0.8)
    escrows: list[str] = field(default_factory=list)
    carriers: list[str] = field(default_factory=list)
    labelers: list[str] = field(default_factory=list)
    reviewers: list[str] = field(default_factory=list)

    @property
    def bank(self) -> str | None:
        return next(iter(self.banks), None)

    @property
    def logistics(self) -> str | None:
        return next(iter(self.carriers), None)

    def all(self) -> list[str]:
        return list(dict.fromkeys((*self.banks, *self.carriers, *self.escrows, *self.labelers, *self.reviewers)))


@dataclass
class BankAccount:
    did: str
    balance: float


@dataclass
class NodeConfig:
    name: str
    role: str
    port: int
    state_dir: Path
    host: str = "127.0.0.1"
    local_port: int = 0
    bootstrap: list[str] = field(default_factory=list)
    tick_seconds: float = 2.0
    gossip_fanout: int = 3
    gossip_seconds: float = 0.0      # ... no more often than this; 0: in every tick
    rng_seed: int = 0
    seed: str | None = None
    principal_seed: str | None = None
    service_wait_s: float = 60.0
    announce_hours: float = 12.0
    public_url: str | None = None    # where others reach this node, if it is behind a proxy
    allow_plain_http: bool = False   # serve plain HTTP on an address others can reach
    tls: TlsConfig = field(default_factory=TlsConfig)
    limits: LimitsConfig = field(default_factory=LimitsConfig)
    services: ServicesConfig = field(default_factory=ServicesConfig)
    sell: SellConfig | None = None
    buy: BuyConfig | None = None
    inputs: list[InputConfig] = field(default_factory=list)
    principal: PrincipalConfig = field(default_factory=PrincipalConfig)
    model: ModelConfig | None = None
    bank_accounts: list[BankAccount] = field(default_factory=list)
    escrow_fee_bps: int = 50
    labeler_min_refunds: int = 2
    labeler_refund_rate: float = 0.3
    source: Path | None = None

    @property
    def has_principal(self) -> bool:
        return self.sell is not None or self.buy is not None

    @property
    def base_url(self) -> str:
        """The URL in the Agent Card."""
        host = f"[{self.host}]" if ":" in self.host else self.host
        return self.public_url or f"{'https' if self.tls.cert else 'http'}://{host}:{self.port}"

    @property
    def is_local(self) -> bool:
        """Is it for this machine alone? (Behind a proxy with a public address it is not, whatever it listens on.)"""
        return _on_this_machine(self.host) and _on_this_machine(urlsplit(self.base_url).hostname)

    @property
    def named(self) -> list[str]:
        """The addresses its owner wrote down."""
        return [*self.bootstrap, *self.services.all()]


# --------------------------------------------------------------------------- field readers


class _Table:
    """Reads one TOML table, remembering which keys were consumed so leftovers can be reported."""

    def __init__(self, data: Any, path: str):
        if not isinstance(data, dict):
            raise ConfigError(path, f"expected a table, got {type(data).__name__}")
        self.data, self.path, self.used = data, path, set()

    def _p(self, key: str) -> str:
        return f"{self.path}.{key}" if self.path else key

    def has(self, key: str) -> bool:
        return key in self.data

    def raw(self, key: str, default: Any = None) -> Any:
        self.used.add(key)
        return self.data.get(key, default)

    def str(self, key: str, default: Any = ..., *, choices: tuple[str, ...] | None = None) -> Any:
        v = self.raw(key, None)
        if v is None:
            if default is ...:
                raise ConfigError(self._p(key), "is required")
            return default
        if not isinstance(v, str) or not v.strip():
            raise ConfigError(self._p(key), f"expected a non-empty string, got {v!r}")
        if choices and v not in choices:
            raise ConfigError(self._p(key), f"must be one of {', '.join(choices)}, got {v!r}")
        return v

    def num(self, key: str, default: Any = ..., *, lo: float | None = None, hi: float | None = None,
            integer: bool = False) -> Any:
        v = self.raw(key, None)
        what = "an integer" if integer else "a number"
        bounds = (f" in [{lo}, {hi}]" if lo is not None and hi is not None else f" >= {lo}" if lo is not None
                  else f" <= {hi}" if hi is not None else "")
        if v is None:
            if default is ...:
                raise ConfigError(self._p(key), "is required")
            return default
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or (integer and not isinstance(v, int)):
            raise ConfigError(self._p(key), f"expected {what}{bounds}, got {v!r}")
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            raise ConfigError(self._p(key), f"expected {what}{bounds}, got {v!r}")
        return int(v) if integer else float(v)

    def bool(self, key: str, default: bool | None) -> bool | None:
        v = self.raw(key, None)
        if v is None:
            return default
        if not isinstance(v, bool):
            raise ConfigError(self._p(key), f"expected true or false, got {v!r}")
        return v

    def strlist(self, key: str, default: list[str] | None = None) -> list[str]:
        v = self.raw(key, None)
        if v is None:
            return list(default or [])
        if not isinstance(v, list) or not all(isinstance(x, str) and x for x in v):
            raise ConfigError(self._p(key), f"expected a list of strings, got {v!r}")
        return list(v)

    def numtable(self, key: str, *, lo: float = 0.0, hi: float | None = None) -> dict[str, float]:
        v = self.raw(key, None)
        if v is None:
            return {}
        if not isinstance(v, dict):
            raise ConfigError(self._p(key), f"expected a table of numbers, got {v!r}")
        out = {}
        for k, x in v.items():
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not lo <= x <= (1e12 if hi is None else hi):
                rng = f">= {lo}" + (f" and <= {hi}" if hi is not None else "")
                raise ConfigError(f"{self._p(key)}.{k}", f"expected a number {rng}, got {x!r}")
            out[k] = float(x)
        return out

    def tables(self, key: str) -> list["_Table"]:
        v = self.raw(key, None)
        if v is None:
            return []
        if isinstance(v, dict):
            v = [v]
        if not isinstance(v, list):
            raise ConfigError(self._p(key), "expected an array of tables ([[...]])")
        return [_Table(x, f"{self._p(key)}[{i}]") for i, x in enumerate(v)]

    def sub(self, key: str) -> "_Table | None":
        v = self.raw(key, None)
        return None if v is None else _Table(v, self._p(key))

    def done(self) -> None:
        extra = sorted(set(self.data) - self.used)
        if extra:
            raise ConfigError(self._p(extra[0]), "unknown key" + (f" (also: {', '.join(extra[1:])})" if extra[1:] else ""))


def _on_this_machine(host: str | None) -> bool:
    return host in ("localhost", "::1") or (host or "").startswith("127.")


def _model(t: _Table) -> ModelConfig:
    provider = t.str("provider", "openai", choices=("anthropic", "openai"))
    known = CLAUDE if provider == "anthropic" else {}       # (what need not be said about Claude)
    m = ModelConfig(
        provider=provider, base_url=_url(f"{t.path}.base_url", t.str("base_url", *[known["base_url"]] if known else ())),
        name=t.str("name", *[known["model"]] if known else ()), api_key_env=t.str("api_key_env", known.get("key")),
        json=t.str("json", known.get("json", "off"), choices=("off", "schema") if known else ("off", "object", "schema")),
        effort=t.str("effort", CLAUDE["effort"], choices=("low", "medium", "high", "xhigh", "max")),
        decides=t.bool("decides", False), looks_on=t.bool("looks_on", False),
        calls_per_day=t.num("calls_per_day", 200, lo=0, integer=True), concurrency=t.num("concurrency", 4, lo=1, integer=True),
        max_items=t.num("max_items", 24, lo=1, integer=True), timeout_s=t.num("timeout_s", known.get("timeout_s", 60.0), lo=1.0),
        record=t.bool("record", False))
    if 0 < m.calls_per_day < 4:
        raise ConfigError(f"{t.path}.calls_per_day", "with fewer than four questions a day nothing would be read at all (a quarter of them may be put at once, "
                                                     "and half of those are for what others ask). Leave it out for the usual 200, or set 0 for a model that is never asked")
    if m.looks_on and not m.record:
        raise ConfigError(f"{t.path}.looks_on", "what a model would do is found in the record: set record = true as well")
    if m.base_url.startswith("http://") and not _on_this_machine(urlsplit(m.base_url).hostname) and not t.bool("allow_plain_http", False):
        raise ConfigError(f"{t.path}.base_url", "the model is told what the principal likes and is looking for, and this would "
                                                "go over the network in the clear. Use https, a model on this machine, or set "
                                                "model.allow_plain_http = true")
    t.raw("allow_plain_http")
    if m.api_key_env and m.api_key_env not in os.environ:
        raise ConfigError(f"{t.path}.api_key_env", f"there is no environment variable {m.api_key_env} (this is the name of one, "
                                                   "the key itself does not belong in this file)")
    try:
        tidy_key(os.environ.get(m.api_key_env or "", ""))
    except ValueError as exc:
        raise ConfigError(f"{t.path}.api_key_env", f"what is in {m.api_key_env} cannot be a key: {exc}") from None
    t.done()
    return m


def _url(path: str, v: str) -> str:
    if not (v.startswith("http://") or v.startswith("https://")):
        raise ConfigError(path, f"expected an http(s) base URL, got {v!r}")
    return v.rstrip("/")


# --------------------------------------------------------------------------- sections


def _capability(t: _Table) -> Capability:
    cap = Capability(
        category=t.str("category"), kind=t.str("kind", choices=KINDS), unit_cost=t.num("unit_cost", lo=0),
        base_price=t.num("base_price", lo=0), inputs=t.numtable("inputs"), input_price=t.numtable("input_price"),
        min_quantity=t.num("min_quantity", 1, lo=1, integer=True), trade=t.bool("trade", False),
        lead_days=t.num("lead_days", 3, lo=0, hi=MAX_LEAD_DAYS, integer=True), one_off=t.num("one_off", 0.0, lo=0), paid_only=t.bool("paid_only", False))
    for ic in cap.input_price:
        if ic not in cap.inputs:
            raise ConfigError(f"{t.path}.input_price.{ic}", "is not listed in inputs")
    t.done()
    return cap


def _product(t: _Table) -> ProductTemplate:
    p = ProductTemplate(
        category=t.str("category"), title=t.str("title"), description=t.str("description", ""),
        tags=t.strlist("tags"), inventory=t.num("inventory", 20, lo=1, integer=True), content=t.str("content", None),
        teaser=t.str("teaser", None), ttl_hours=t.num("ttl_hours", None, lo=0.1, hi=MOST_HOURS))
    t.done()
    return p


def _line(t: _Table, base_dir: Path, files: bool) -> LineTemplate:
    choices = t.raw("choices")
    if (not isinstance(choices, list) or not 1 <= len(choices) <= 8
            or not all(isinstance(g, list) and 1 <= len(g) <= 12 and all(isinstance(c, str) and c.strip() and len(c) <= 200 for c in g) and len(set(g)) == len(g) for g in choices)):
        raise ConfigError(f"{t.path}.choices", "expected 1 to 8 groups of 1 to 12 different choices each, every choice a text of at most 200 characters: "
                                               '[["size M", "size L"], ["with a hood", "no hood"]]')
    parts = t.raw("parts", [])
    if parts and (not isinstance(parts, list) or [len(g) if isinstance(g, list) else 0 for g in parts] != [len(g) for g in choices]
                  or not all(isinstance(p, str) for g in parts for p in g)):
        raise ConfigError(f"{t.path}.parts", "expected a file for every choice, in the same groups (\"\" for a choice that adds no text)")

    def file(name: str) -> Path | None:
        if not name:
            return None
        p = Path(name) if Path(name).is_absolute() else base_dir / name
        if files and not p.is_file():
            raise ConfigError(f"{t.path}.parts", f"no such file: {p}")
        return p
    if any(len({c.strip() for c in g}) != len(g) for g in choices):
        raise ConfigError(f"{t.path}.choices", "two choices of one group that read the same (one with a space at the end, say): a model cannot tell them apart")
    ln = LineTemplate(category=t.str("category"), makes=t.str("makes"), choices=[list(g) for g in choices], title=t.str("title", ""), tags=t.strlist("tags"),
                      inventory=t.num("inventory", 20, lo=1, integer=True), ttl_hours=t.num("ttl_hours", None, lo=0.1, hi=MOST_HOURS),
                      parts=[[file(p) for p in g] for g in parts], program=t.strlist("program"), seconds=t.num("seconds", 60.0, lo=1.0, hi=600.0), env=t.strlist("env"))
    if (t.has("seconds") or ln.env) and not ln.program:
        raise ConfigError(f"{t.path}.{'env' if ln.env else 'seconds'}", "is about a program, and there is none")
    if missing := [k for k in ln.env if k not in os.environ and files]:
        raise ConfigError(f"{t.path}.env", f"there is no environment variable {missing[0]}")
    t.done()
    return ln


def _sell(t: _Table, base_dir: Path, files: bool) -> SellConfig:
    caps = [_capability(x) for x in t.tables("capability")]
    if not caps:
        raise ConfigError(f"{t.path}.capability", "at least one [[sell.capability]] is required")
    seen: set[str] = set()
    for i, c in enumerate(caps):
        if c.category in seen:
            raise ConfigError(f"{t.path}.capability[{i}].category", f"duplicate category {c.category!r}")
        seen.add(c.category)
    products = [_product(x) for x in t.tables("product")]
    for i, p in enumerate(products):
        if p.category not in seen:
            raise ConfigError(f"{t.path}.product[{i}].category", f"{p.category!r} is not a capability category")
    lines = [_line(x, base_dir, files) for x in t.tables("line")]
    for i, ln in enumerate(lines):
        if ln.category not in seen:
            raise ConfigError(f"{t.path}.line[{i}].category", f"{ln.category!r} is not a capability category")
        goods = next(c for c in caps if c.category == ln.category).kind == PHYSICAL
        if goods and (ln.parts or ln.program):
            raise ConfigError(f"{t.path}.line[{i}].{'parts' if ln.parts else 'program'}", f"is for what there is to read, and {ln.category!r} is goods")
        if not goods and bool(ln.parts) == bool(ln.program):
            raise ConfigError(f"{t.path}.line[{i}].parts", "a text has to be written: name a file for every choice (parts), or a program that writes it (program)"
                                                           + (", and not both" if ln.parts else ""))
    s = SellConfig(
        capabilities=caps, products=products, lines=lines, referral_bps=t.num("referral_bps", 300, lo=0, hi=10_000, integer=True),
        regions=t.strlist("regions"), min_margin=t.num("min_margin", 0.15, lo=0), ttl_hours=t.num("ttl_hours", 48.0, lo=0.1, hi=MOST_HOURS),
        min_batch=t.num("min_batch", 5, lo=1, integer=True), open_with_stock=t.bool("open_with_stock", True), ship_days=t.num("ship_days", 3, lo=0, hi=60, integer=True),
        shows=t.num("shows", 3, lo=0, hi=40, integer=True), shelf=t.bool("shelf", False))
    if any(c.kind == PHYSICAL for c in caps) and not s.regions:
        raise ConfigError(f"{t.path}.regions", "physical goods need at least one region to ship to")
    for i, c in enumerate(caps):
        if c.kind == PHYSICAL and c.min_quantity > MOST_AT_ONCE:
            raise ConfigError(f"{t.path}.capability[{i}].min_quantity", f"nothing can be sold in lots of more than {MOST_AT_ONCE} (that is the largest batch this agent makes)")
    for i, p in enumerate(products):
        least = next(c for c in caps if c.category == p.category).min_quantity
        if p.inventory < least:
            raise ConfigError(f"{t.path}.product[{i}].inventory", f"{p.inventory} is less than the smallest order in {p.category!r} ({least}): nobody could buy it")
    t.done()
    return s


def _need(t: _Table) -> NeedConfig:
    n = NeedConfig(text=t.str("text"), kind=t.str("kind", choices=KINDS), category=t.str("category"),
                   max_price=t.num("max_price", lo=0.01, hi=1e9), quantity=t.num("quantity", 1, lo=1, hi=1_000_000, integer=True),
                   ttl_hours=t.num("ttl_hours", 48.0, lo=0.01, hi=87_600), purpose=t.str("purpose", "use", choices=NEED_PURPOSES),
                   within_days=t.num("within_days", None, lo=0.0, hi=3650.0))
    if n.within_days is not None and n.kind != PHYSICAL:
        raise ConfigError(f"{t.path}.within_days", "is for goods: what there is to read is there when it is paid for")
    t.done()
    return n


def _social(t: _Table) -> SocialPrefs:
    contact = t.raw("contact", {})
    if not isinstance(contact, dict) or not all(isinstance(v, str) for v in contact.values()):
        raise ConfigError(f"{t.path}.contact", "expected a table of strings, e.g. { email = \"me@example.org\" }")
    if not t.bool("adult", False):
        raise ConfigError(f"{t.path}.adult", "meeting people through agents is for adults: set adult = true to state that you "
                                             "are one, or remove this table")
    s = SocialPrefs(
        adult=True, seeking=tuple(t.strlist("seeking", ["friends"])), languages=tuple(t.strlist("languages", ["en"])),
        about=t.str("about", ""), tags=tuple(t.strlist("tags")), contact=dict(contact), same_region=t.bool("same_region", True),
        min_match=t.num("min_match", 0.55, lo=0.0, hi=1.0),
        suggestions_per_day=t.num("suggestions_per_day", 3, lo=0, integer=True),
        requests_per_day=t.num("requests_per_day", 3, lo=0, integer=True),
        incoming_per_day=t.num("incoming_per_day", 5, lo=0, integer=True))
    if not s.seeking or not set(s.seeking) <= set(SEEKING):
        raise ConfigError(f"{t.path}.seeking", f"must be among {', '.join(SEEKING)}")
    if not s.languages:
        raise ConfigError(f"{t.path}.languages", "at least one language is needed")
    t.done()
    return s


def _buy(t: _Table) -> BuyConfig:
    items = None
    if t.has("checkout_item"):
        items = []
        for x in t.tables("checkout_item"):
            items.append({"kind": x.str("kind", choices=KINDS), **({"category": x.str("category")} if x.has("category") else {}),
                          "maxQuantity": x.num("max_quantity", 1, lo=1, integer=True)})
            x.done()
    b = BuyConfig(
        region=t.str("region", None), disclosure=t.str("disclosure", "public", choices=DISCLOSURES),
        budget=t.num("budget", 400.0, lo=0), max_item_price=t.num("max_item_price", 150.0, lo=0.01),
        max_order_amount=t.num("max_order_amount", None, lo=0.01),
        likes=t.numtable("likes", lo=0.0, hi=1.0), dislikes=t.strlist("dislikes"), price_max=t.numtable("price_max"),
        default_price_max=t.num("default_price_max", 60.0, lo=0), info_price_max=t.num("info_price_max", 5.0, lo=0),
        attention_per_tick=t.num("attention_per_tick", 6, lo=0, integer=True),
        attention_per_day=t.num("attention_per_day", None, lo=0, integer=True), exact_words=t.bool("exact_words", True),
        max_quantity=t.num("max_quantity", 2, lo=1, integer=True), max_lead_days=t.num("max_lead_days", 14, lo=0, hi=MAX_LEAD_DAYS, integer=True),
        waiting_costs=t.num("waiting_costs", 0.02, lo=0.0, hi=0.5), trial_hours=t.num("trial_hours", 60.0, lo=0.0, hi=71.0),
        trade=t.bool("trade", False),
        explore=t.bool("explore", False), browse=t.bool("browse", None), use_evidence=t.bool("use_evidence", True),
        compare_quotes=t.bool("compare_quotes", True), use_x_skills=t.bool("use_x_skills", False),
        checkout_items=items, needs=[_need(x) for x in t.tables("need")],
        social=_social(x) if (x := t.sub("social")) is not None else None)
    for d in b.dislikes:
        if d in b.likes:
            raise ConfigError(f"{t.path}.dislikes", f"{d!r} is both liked and disliked")
    t.done()
    return b


def _input(t: _Table) -> InputConfig:
    i = InputConfig(category=t.str("category"), kind=t.str("kind", PHYSICAL, choices=KINDS),
                    lot=t.num("lot", 1, lo=1, integer=True), reorder_point=t.num("reorder_point", 0, lo=0, integer=True),
                    text=t.str("text", ""), max_price=t.num("max_price", None, lo=0.01),
                    opening_stock=t.num("opening_stock", 0, lo=0, integer=True))
    t.done()
    return i


def parse_config(data: dict, *, base_dir: Path | None = None, source: Path | None = None, files: bool = True) -> NodeConfig:
    """Validate a parsed TOML document. Relative ``state_dir`` is resolved against ``base_dir``. ``files``: the files it
    names have to exist."""
    root = _Table(data, "")
    a = root.sub("agent")
    if a is None:
        raise ConfigError("agent", "the [agent] table is required")
    role = a.str("role", choices=ROLES)
    state_dir = Path(a.str("state_dir"))
    if not state_dir.is_absolute():
        state_dir = (base_dir or Path.cwd()) / state_dir
    cfg = NodeConfig(
        name=a.str("name"), role=role, port=a.num("port", lo=1, hi=65535, integer=True), state_dir=state_dir,
        host=a.str("host", "127.0.0.1"), local_port=a.num("local_port", 0, lo=0, hi=65535, integer=True),
        bootstrap=[_url(f"agent.bootstrap[{i}]", u) for i, u in enumerate(a.strlist("bootstrap"))],
        tick_seconds=a.num("tick_seconds", 2.0, lo=0.0), gossip_fanout=a.num("gossip_fanout", 3, lo=1, integer=True),
        gossip_seconds=a.num("gossip_seconds", 0.0, lo=0.0, hi=86400.0),
        rng_seed=a.num("rng_seed", 0, integer=True), seed=a.str("seed", None), principal_seed=a.str("principal_seed", None),
        service_wait_s=a.num("service_wait_s", 60.0, lo=0.0), announce_hours=a.num("announce_hours", 12.0, lo=0.01),
        public_url=_url("agent.public_url", u) if (u := a.str("public_url", None)) else None,
        allow_plain_http=a.bool("allow_plain_http", False), source=source)
    a.done()
    if cfg.host in ("0.0.0.0", "::") and cfg.public_url is None:
        raise ConfigError("agent.public_url", f"is required with host = \"{cfg.host}\", which means every address of this "
                                              "machine: others have to be told one, e.g. \"https://shop.example.org:8443\"")
    if (t := root.sub("tls")) is not None:
        def file(key: str) -> Path | None:
            v = t.str(key, None)
            if v is None:
                return None
            p = Path(v) if Path(v).is_absolute() else (base_dir or Path.cwd()) / v
            if not p.is_file() and files:
                raise ConfigError(f"tls.{key}", f"no such file: {p}")
            return p
        cfg.tls = TlsConfig(cert=file("cert"), key=file("key"), ca=file("ca"))
        if (cfg.tls.cert is None) != (cfg.tls.key is None):
            raise ConfigError("tls.key" if cfg.tls.key is None else "tls.cert", "a certificate and its key go together")
        t.done()
    if (t := root.sub("limits")) is not None:
        cfg.limits = LimitsConfig(
            body_kb=t.num("body_kb", 1024, lo=16, integer=True), response_kb=t.num("response_kb", 16_384, lo=64, integer=True),
            answer_seconds=t.num("answer_seconds", 60.0, lo=5.0, hi=600.0),
            requests_per_minute=t.num("requests_per_minute", 600.0, lo=1.0), burst=t.num("burst", 120, lo=1, integer=True),
            concurrent=t.num("concurrent", 200, lo=1, integer=True), peers_per_host=t.num("peers_per_host", 4, lo=1, integer=True),
            connections_per_address=t.num("connections_per_address", 24, lo=1, integer=True),
            trust_forwarded_for=t.bool("trust_forwarded_for", None),
            private_peers=t.bool("private_peers", False) if t.has("private_peers") else None)
        t.done()
    if cfg.limits.trust_forwarded_for is None:
        # only this machine can connect to it, and others know it by another address: what is in between is a proxy
        cfg.limits.trust_forwarded_for = _on_this_machine(cfg.host) and not cfg.is_local
    if not (cfg.is_local or cfg.tls.cert or (cfg.public_url or "").startswith("https://") or cfg.allow_plain_http):
        raise ConfigError("agent.host", f"{urlsplit(cfg.base_url).hostname} can be reached by others, and without TLS anyone on the way can read what "
                                        "is bought, and what paid content says. Give the node a certificate ([tls] cert and "
                                        "key), or put a proxy with one in front of it (agent.public_url = \"https://...\"), or "
                                        "set agent.allow_plain_http = true")

    s = root.sub("services")
    if s is not None:
        def many(key: str) -> list[str]:
            return list(dict.fromkeys(_url(f"services.{key}[{i}]", u) for i, u in enumerate(s.strlist(key))))

        def one_or_more(key: str) -> list[str]:
            if isinstance(s.data.get(key), list):
                return many(key)
            v = s.str(key, None)
            return [] if v is None else [_url(f"services.{key}", v)]
        cfg.services = ServicesConfig(banks=one_or_more("bank"), escrows=many("escrows"), carriers=one_or_more("logistics"),
                                      labelers=many("labelers"), reviewers=many("reviewers"))
        s.done()

    if (t := root.sub("sell")) is not None:
        cfg.sell = _sell(t, base_dir or Path.cwd(), files)
    if (t := root.sub("buy")) is not None:
        cfg.buy = _buy(t)
    cfg.inputs = [_input(x) for x in root.tables("input")]
    if (t := root.sub("principal")) is not None:
        cfg.principal = PrincipalConfig(mode=t.str("mode", "auto", choices=("auto", "human")),
                                        rating=t.num("rating", 4, lo=1, hi=5, integer=True),
                                        like_threshold=t.num("like_threshold", 0.5, lo=0.0, hi=1.0),
                                        confirm_within_hours=t.num("confirm_within_hours", 48.0, lo=0.0, hi=71.0))
        if cfg.principal.mode == "human" and cfg.buy is not None and cfg.buy.attention_per_day is None:
            cfg.buy.attention_per_day = 12
        t.done()
    if (t := root.sub("model")) is not None:
        cfg.model = _model(t)
    if (t := root.sub("bank")) is not None:
        if role != "bank":
            raise ConfigError("bank", "only a node with role = \"bank\" may have a [bank] table")
        for x in t.tables("account"):
            did = x.str("did")
            if not did.startswith("did:key:z"):
                raise ConfigError(f"{x.path}.did", f"expected a did:key, got {did!r}")
            cfg.bank_accounts.append(BankAccount(did, x.num("balance", lo=0)))
            x.done()
        t.done()
    if (t := root.sub("escrow")) is not None:
        if role != "escrow":
            raise ConfigError("escrow", "only a node with role = \"escrow\" may have an [escrow] table")
        cfg.escrow_fee_bps = t.num("fee_bps", 50, lo=0, hi=10_000, integer=True)
        t.done()
    if (t := root.sub("labeler")) is not None:
        if role != "labeler":
            raise ConfigError("labeler", "only a node with role = \"labeler\" may have a [labeler] table")
        cfg.labeler_min_refunds = t.num("min_refunds", 2, lo=1, integer=True)
        cfg.labeler_refund_rate = t.num("refund_rate", 0.3, lo=0.0, hi=1.0)
        t.done()
    root.done()
    _check_role(cfg)
    if role == "logistics":
        # a carrier tells the escrows what it delivered. It looks for them until it finds them, and does not wait
        # for them at start: they are waiting for the carrier then
        cfg.bootstrap = list(dict.fromkeys([*cfg.bootstrap, *cfg.services.escrows]))
        cfg.services.escrows = []
    return cfg


def _check_role(cfg: NodeConfig) -> None:
    """Which tables a role must and must not have, and which services its drives depend on."""
    role, sv = cfg.role, cfg.services
    if role == "consumer" and (cfg.buy is None or cfg.sell is not None):
        raise ConfigError("buy" if cfg.buy is None else "sell", "a consumer has a [buy] table and no [sell] table")
    if role == "producer" and (cfg.sell is None or cfg.buy is not None):
        raise ConfigError("sell" if cfg.sell is None else "buy", "a producer has a [sell] table and no [buy] table")
    if role == "prosumer" and cfg.sell is None and cfg.buy is None:
        raise ConfigError("sell", "a prosumer needs a [sell] table, a [buy] table, or both")
    if cfg.model is not None and not cfg.has_principal:
        raise ConfigError("model", f"a {role} node goes by fixed rules: money, contracts and labels are not for a model")
    if role in ("bank", "escrow", "logistics", "labeler") and (cfg.sell or cfg.buy or cfg.inputs):
        raise ConfigError("sell" if cfg.sell else "buy" if cfg.buy else "input",
                          f"a {role} node has no sell or buy drive")
    if cfg.inputs:
        if role != "prosumer" or cfg.sell is None or cfg.buy is None:
            raise ConfigError("input", "[[input]] is for a prosumer with both [sell] and [buy]")
        used = {ic for c in cfg.sell.capabilities for ic in c.inputs}
        for i, inp in enumerate(cfg.inputs):
            if inp.category not in used:
                raise ConfigError(f"input[{i}].category", f"{inp.category!r} is not an input of any capability")
    if cfg.buy is not None:
        for key in ("bank", "logistics"):
            if getattr(sv, key) is None:
                raise ConfigError(f"services.{key}", "is required for a buy drive")
        if not sv.escrows:
            raise ConfigError("services.escrows", "a buy drive needs at least one escrow")
    if cfg.sell is not None:
        for c in cfg.sell.capabilities:
            if cfg.principal.mode != "human" and not any(p.category == c.category for p in (*cfg.sell.products, *cfg.sell.lines)):
                raise ConfigError("sell.product", f"no [[sell.product]] template and no [[sell.line]] for category {c.category!r} (only a human principal can put things on offer by hand)")
        if cfg.sell.lines and (cfg.model is None or cfg.model.looks_on):
            raise ConfigError("sell.line", "making to order takes a model that reads what is asked for, and whose word counts: add a [model] table (without looks_on)")
        if not sv.escrows:
            raise ConfigError("services.escrows", "a sell drive needs at least one escrow")
        if sv.logistics is None and any(c.kind == PHYSICAL for c in cfg.sell.capabilities):
            raise ConfigError("services.logistics", "is required to sell physical goods")
    if role == "escrow" and len(sv.banks) != 1:
        raise ConfigError("services.bank", "is required for an escrow" if not sv.banks else "an escrow has its account at one bank: run a second escrow for a second bank")
    if len(sv.banks) > len(sv.escrows) and cfg.buy is not None:
        raise ConfigError("services.bank", "an order is paid at the bank where its escrow has its account: with more banks than escrows, one of them would never be used")
    if role == "labeler" and not sv.escrows:
        raise ConfigError("services.escrows", "a labeler reads what escrows have settled: name the ones it trusts")


def load_config(path: str | Path, *, files: bool = True) -> NodeConfig:
    """``files=False``: the certificates it names need not be there yet."""
    path = Path(path)
    try:
        with path.open("rb") as f:
            data = tomllib.load(f)
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError("", f"{path}: invalid TOML: {exc}") from exc
    return parse_config(data, base_dir=path.parent.resolve(), source=path.resolve(), files=files)


__all__ = ["ConfigError", "NodeConfig", "Capability", "ProductTemplate", "SellConfig", "BuyConfig", "NeedConfig",
           "InputConfig", "PrincipalConfig", "ModelConfig", "ServicesConfig", "TlsConfig", "LimitsConfig", "BankAccount", "parse_config",
           "load_config", "ROLES"]
