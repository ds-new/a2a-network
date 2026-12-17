"""What a node keeps on disk in its ``state_dir``.

    identity.json   agent and principal seeds (0600). Generated with secrets.token_hex on first start,
                    so the DIDs stay the same across restarts.
    local_token     bearer token for the local control API (0600).
    objects.jsonl   every signed object the agent accepted, one JSON string per line, appended as it
                    arrives; replayed through ObjectStore.add (which verifies again) at start.
    state.json      snapshot of what is not a signed object: needs, decisions, stock, prices, balances.
    local.json      where the node listens (A2A and local API URLs, DID, pid); no secrets.

Every whole-file write is atomic (temporary file in the same directory, fsync, rename) so a crash
leaves the previous version, never half of one.
"""

from __future__ import annotations

import json
import os
import secrets
import tempfile
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .. import clock
from ..mind.profile import Need

IDENTITY = "identity.json"
TOKEN = "local_token"
OBJECTS = "objects.jsonl"
STATE = "state.json"
LOCAL = "local.json"


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(path, 0o700)
    except OSError:  # pragma: no cover  (e.g. a directory owned by someone else)
        pass
    return path


def atomic_write(path: Path, text: str, mode: int = 0o600) -> None:
    """Write ``text`` to ``path`` atomically with permissions ``mode`` from the first byte."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        os.fchmod(fd, mode)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def write_json(path: Path, data: Any, mode: int = 0o600) -> None:
    atomic_write(path, json.dumps(data, indent=1, sort_keys=True, default=_jsonable), mode)


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def _jsonable(o: Any) -> Any:
    if isinstance(o, (set, frozenset)):
        return sorted(o)
    raise TypeError(f"not JSON serializable: {type(o).__name__}")


# --------------------------------------------------------------------------- identity and token


def load_or_create_identity(state_dir: Path, *, with_principal: bool, seed: str | None = None,
                            principal_seed: str | None = None) -> dict:
    """Seeds for the agent key and (for agents that buy or sell) the principal key.

    Seeds given in the config win; missing ones come from identity.json, or are generated once and
    saved there (0600). The returned dict holds secrets: never log it or put it in an API answer."""
    ensure_dir(state_dir)
    path = state_dir / IDENTITY
    ident: dict = read_json(path) if path.exists() else {}
    changed = False
    if not ident.get("agent_seed"):
        ident["agent_seed"] = secrets.token_hex(32)
        changed = True
    if with_principal and not ident.get("principal_seed"):
        ident["principal_seed"] = secrets.token_hex(32)
        changed = True
    if changed or not path.exists():
        write_json(path, ident)
    else:
        os.chmod(path, 0o600)
    out = dict(ident)
    if seed:
        out["agent_seed"] = seed
    if principal_seed:
        out["principal_seed"] = principal_seed
    if not with_principal:
        out.pop("principal_seed", None)
    return out


def load_or_create_token(state_dir: Path) -> str:
    ensure_dir(state_dir)
    path = state_dir / TOKEN
    if path.exists():
        tok = path.read_text(encoding="utf-8").strip()
        if len(tok) >= 32:
            os.chmod(path, 0o600)
            return tok
    tok = secrets.token_urlsafe(32)
    atomic_write(path, tok + "\n")
    return tok


# --------------------------------------------------------------------------- object journal


class ObjectJournal:
    """Append-only log of accepted signed objects.

    Installed by wrapping the agent's ``ingest`` (and, for a ProsumerAgent, both drives' ``ingest``,
    which the kernel points at the node's): every token the store accepted is appended. Nothing in the
    kernel changes; see docs/NODE.md for the hook the kernel could offer instead."""

    def __init__(self, state_dir: Path):
        self.path = ensure_dir(state_dir) / OBJECTS
        self._f = None

    def replay(self, store) -> tuple[int, int]:
        """Re-add every saved token through ``store.add`` (signatures are verified again).

        Returns (accepted, dropped). The file is then rewritten with the accepted tokens only, so it
        does not keep garbage that would be rejected at every start."""
        if not self.path.exists():
            return 0, 0
        kept: list[str] = []
        dropped = 0
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    tok = json.loads(line)
                except json.JSONDecodeError:   # a torn last line after a crash
                    dropped += 1
                    continue
                try:
                    res = store.add(tok)
                except Exception:  # noqa: BLE001  an object that no longer verifies is dropped
                    res = None
                if res is not None:
                    kept.append(tok)
                else:
                    dropped += 1
        atomic_write(self.path, "".join(json.dumps(t) + "\n" for t in kept))
        return len(kept), dropped

    def append(self, token: str) -> None:
        if self._f is None:
            fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            self._f = os.fdopen(fd, "a", encoding="utf-8")
        self._f.write(json.dumps(token) + "\n")
        self._f.flush()

    def close(self) -> None:
        if self._f is not None:
            self._f.close()
            self._f = None


def journal_ingest(agent, journal: ObjectJournal) -> None:
    """Route every intake of ``agent`` (and of its drives) through the journal."""
    original = agent.ingest

    async def ingest(tokens: list[str]) -> int:
        new = 0
        for t in tokens:
            n = await original([t])
            if n:
                journal.append(t)
                new += n
        return new

    agent.ingest = ingest
    for face in getattr(agent, "faces", lambda: [])():
        face.ingest = ingest


# --------------------------------------------------------------------------- runtime snapshot


def _counter_dict(c) -> dict:
    return {k: v for k, v in dict(c).items() if v}


def snapshot_buyer(b) -> dict:
    prof = b.profile
    return {
        "needs": [asdict(n) for n in prof.needs],
        "likes": dict(prof.likes),
        "evidence": {k: list(v) for k, v in prof.evidence.items()},
        "decided": sorted(b.memory.decided), "bought": sorted(b.memory.bought), "unsafe": sorted(b.memory.unsafe),
        "blocked": sorted(b.blocked), "subscriptions": dict(b.subscriptions), "producer_urls": dict(b.producer_urls),
        "friends": dict(b.friends), "my_intents": sorted(b.my_intents),
        "producers": {k: dict(v) for k, v in b.memory.producers.items()},
        "mandates": {"checkout": b.open_checkout, "payment": b.open_payment},
        # orders paid into escrow and not settled yet: without these a restart would forget money that is owed back
        "open_orders": {eid: {k: v for k, v in o.items() if k != "busy"} for eid, o in b.open_orders.items()},
    }


def _same_mandate(saved: str, fresh: str, now: float) -> bool:
    """Reuse a saved open mandate if it has not expired and grants exactly what a new one would."""
    from ..crypto import jws_decode_unverified  # noqa: PLC0415

    try:
        old, new = jws_decode_unverified(saved)[1], jws_decode_unverified(fresh)[1]
    except Exception:  # noqa: BLE001
        return False
    keys = ("vct", "constraints", "cnf", "payment_instrument", "iss")
    return old.get("exp", 0) > now + 60 and all(old.get(k) == new.get(k) for k in keys)


def restore_buyer(b, s: dict) -> None:
    prof = b.profile
    prof.needs = [Need(**n) for n in s.get("needs", [])]
    prof.likes.update(s.get("likes", {}))
    prof.evidence.update({k: (float(v[0]), int(v[1])) for k, v in s.get("evidence", {}).items()})
    b.memory.decided |= set(s.get("decided", []))
    b.memory.bought |= set(s.get("bought", []))
    b.memory.unsafe |= set(s.get("unsafe", []))
    b.blocked |= set(s.get("blocked", []))
    b.subscriptions.update(s.get("subscriptions", {}))
    b.producer_urls.update(s.get("producer_urls", {}))
    b.friends.update(s.get("friends", {}))
    b.my_intents |= set(s.get("my_intents", []))
    for did, c in s.get("producers", {}).items():
        b.memory.producers[did].update(c)
    b.open_orders.update(s.get("open_orders", {}))
    # The bank counts spending per open payment mandate. Signing a new one at every start would give the
    # agent a fresh budget each restart, so the saved mandates are kept while they still say the same thing.
    m, now = s.get("mandates") or {}, clock.now()
    if m.get("checkout") and _same_mandate(m["checkout"], b.open_checkout, now):
        b.open_checkout = m["checkout"]
    if m.get("payment") and _same_mandate(m["payment"], b.open_payment, now):
        b.open_payment = m["payment"]


def snapshot_seller(m) -> dict:
    return {
        "stock": _counter_dict(m.stock), "input_cost": dict(m.input_cost), "price_factor": dict(m.price_factor),
        "batches": _counter_dict(m.batches), "sold_units": _counter_dict(m.sold_units),
        "listings": {sku: asdict(lst) for sku, lst in m.listings.items()},
        "offers": {sku: tok for sku, (tok, _) in m.offer_of_sku.items()},
        "proposed": sorted([list(x) for x in m.proposed]), "blocked_by": sorted(m.blocked_by),
        "subscribers": dict(m.subscribers), "answered_intents": sorted(m.answered_intents),
        "feedback_stats": {k: _counter_dict(v) for k, v in m.feedback_stats.items()},
        # delivered, not yet paid out: kept so the money can be claimed if the buyer never confirms; and the
        # orders already filled, so that one paid order is never filled twice after a restart
        "unsettled": dict(m.unsettled),
        "orders": {eid: o for eid, o in m._orders.items() if o["fulfil"] is not None},
        "filled_quotes": dict(m._filled_quotes),
    }


def restore_seller(m, s: dict) -> None:
    from ..agents.merchant import Listing  # noqa: PLC0415
    from ..crypto import jws_decode_unverified  # noqa: PLC0415

    m.stock.update(Counter(s.get("stock", {})))
    m.input_cost.update(s.get("input_cost", {}))
    m.price_factor.update(s.get("price_factor", {}))
    m.batches.update(Counter(s.get("batches", {})))
    m.sold_units.update(Counter(s.get("sold_units", {})))
    offers = s.get("offers", {})
    for sku, d in s.get("listings", {}).items():
        m.listings[sku] = Listing(**d)
        tok = offers.get(sku)
        if tok:   # our own signature: its payload is what we signed (ObjectStore re-verified it at replay)
            payload = jws_decode_unverified(tok)[1]
            m.offer_of_sku[sku] = (tok, payload)
            m.sku_of_offer[payload["offerId"]] = sku
    m.proposed |= {tuple(x) for x in s.get("proposed", [])}
    m.blocked_by |= set(s.get("blocked_by", []))
    m.subscribers.update(s.get("subscribers", {}))
    m.answered_intents |= set(s.get("answered_intents", []))
    for k, v in s.get("feedback_stats", {}).items():
        m.feedback_stats[k].update(v)
    m.unsettled.update(s.get("unsettled", {}))
    m._orders.update(s.get("orders", {}))
    m._filled_quotes.update(s.get("filled_quotes", {}))


def snapshot_bank(bank) -> dict:
    return {"balances": {k: round(v, 6) for k, v in bank.balances.items()},
            "spent": {k: round(v, 6) for k, v in bank.spent.items() if v}, "nonces": sorted(bank._nonces)}


def restore_bank(bank, s: dict) -> None:
    bank.balances = defaultdict(float, {k: float(v) for k, v in s.get("balances", {}).items()})
    bank.spent = defaultdict(float, {k: float(v) for k, v in s.get("spent", {}).items()})
    bank._nonces = set(s.get("nonces", []))


def snapshot_escrow(esc) -> dict:
    # the receipts already acted on are part of the escrow's books: forgetting them would let an old
    # receipt be "returned" a second time out of other customers' money
    return {"contracts": esc.contracts, "receipts": sorted(esc._receipts)}


def restore_escrow(esc, s: dict) -> None:
    from ..protocol.schema import checkout_hash  # noqa: PLC0415

    esc.contracts.update(s.get("contracts", {}))
    esc._receipts |= set(s.get("receipts", []))
    for eid, c in esc.contracts.items():
        for field in ("funded_at", "locked_at", "delivered_at", "proof"):
            c.setdefault(field, None)
        esc._by_checkout[checkout_hash(c["checkout"])] = eid
        if c["status"] == "open":
            esc._unpaid[eid] = None


def snapshot_carrier(carrier) -> dict:
    return {"shipped": dict(carrier.shipped)}   # what it delivered, and whether it came back: returns depend on it


def restore_carrier(carrier, s: dict) -> None:
    carrier.shipped.update(s.get("shipped", {}))


def snapshot_replay_guard(agent) -> dict:
    """Nonces of signed requests seen in the last hour or so. Forgotten at a restart, a request someone
    captured before it could be sent again after it."""
    return dict(agent._seen_nonces)


def restore_replay_guard(agent, saved: dict) -> None:
    agent._seen_nonces.update({str(k): float(v) for k, v in (saved or {}).items()})


def snapshot_ledgers(agent) -> list[dict]:
    return [dict(m.counters) for m in agent.ledgers()]


def restore_ledgers(agent, saved: list[dict]) -> None:
    for m, c in zip(agent.ledgers(), saved):
        m.counters.update(c)


__all__ = ["atomic_write", "write_json", "read_json", "ensure_dir", "load_or_create_identity", "load_or_create_token",
           "ObjectJournal", "journal_ingest", "snapshot_buyer", "restore_buyer", "snapshot_seller", "restore_seller",
           "snapshot_bank", "restore_bank", "snapshot_escrow", "restore_escrow", "IDENTITY", "TOKEN", "OBJECTS",
           "STATE", "LOCAL"]
