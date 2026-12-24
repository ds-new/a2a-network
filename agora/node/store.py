"""What a node keeps on disk in its ``state_dir``.

    identity.json   agent and principal seeds (0600). Generated with secrets.token_hex on first start,
                    so the DIDs stay the same across restarts.
    local_token     bearer token for the local control API (0600).
    objects.jsonl   every signed object the agent accepted, one JSON string per line, appended as it
                    arrives; replayed through ObjectStore.add (which verifies again) at start.
    state.json      snapshot of what is not a signed object: needs, decisions, stock, prices, balances.
                    Written once per tick and at exit.
    ahead.jsonl     what has happened since that snapshot and must not be lost with the process: money that
                    moved, orders paid for, goods that left the shelf. Appended the moment it happens, before
                    anyone outside hears of it; emptied by the next snapshot.
    library.jsonl   information the principal bought: title, content, who from.
    local.json      where the node listens (A2A and local API URLs, DID, pid); no secrets.
    services.json   who was found at the addresses of the services when the node last started: its own can be away at the next.
    lock            held by the process that runs from this directory: there is one at most.

Every whole-file write is atomic (temporary file in the same directory, fsync, rename) so a crash
leaves the previous version, never half of one. A node that is killed at any moment comes back with the last
snapshot plus the log; what it was in the middle of is finished by the protocol, whose steps can be repeated
(docs/NODE.md, "being killed").
"""

from __future__ import annotations

import contextlib
import json
import logging
import os
import secrets
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from .. import clock
from ..crypto import jws_decode_unverified
from ..mind.profile import Need
from ..protocol.schema import PHYSICAL
from ..protocol.store import parse

try:
    import fcntl
except ImportError:      # (Windows)
    fcntl = None

log = logging.getLogger("agora.node")

IDENTITY = "identity.json"
TOKEN = "local_token"
OBJECTS = "objects.jsonl"
STATE = "state.json"
AHEAD = "ahead.jsonl"
LIBRARY = "library.jsonl"
TRAJECTORIES = "trajectories.jsonl"
LOCK = "lock"
LOCAL = "local.json"
SERVICES = "services.json"
SNAPSHOT = "snapshot"        # the line in the log which says that everything up to here is in a snapshot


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
        d = os.open(path.parent, os.O_RDONLY)   # and the new name itself: after this, the old version is history
        try:
            os.fsync(d)
        except OSError:  # pragma: no cover  (some file systems do not do this for a directory)
            pass
        finally:
            os.close(d)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def write_json(path: Path, data: Any, mode: int = 0o600) -> None:
    """(In the order in which things are: in much of what is kept, the first is the oldest, and goes first when there is no
    more room.)"""
    atomic_write(path, json.dumps(data, indent=1, default=_jsonable), mode)


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def read_known(state_dir: Path) -> dict[str, dict]:
    """Who this node has found at the addresses of its services before (address -> did, base, rpc, roles, name, bank). What cannot be read is as if it had never been found."""
    try:
        got = read_json(Path(state_dir) / SERVICES)
        return {u: x for u, x in got.items() if isinstance(x, dict) and all(isinstance(x.get(k), str) and x[k] for k in ("did", "base", "rpc")) and isinstance(x.get("roles"), list)
                and isinstance(x.get("name"), str)}
    except (OSError, ValueError, RecursionError, AttributeError):
        return {}


def write_known(state_dir: Path, known: dict[str, dict]) -> None:
    write_json(Path(state_dir) / SERVICES, known)


def append_json(path: Path, entry: dict) -> None:
    """One line more, on the disk when this returns. (On a line of its own, also if the one before was not finished when the power went.)"""
    fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        size = os.fstat(fd).st_size
        torn = size > 0 and os.pread(fd, 1, size - 1) != b"\n"
        os.write(fd, (("\n" if torn else "") + json.dumps(entry, ensure_ascii=False, default=_jsonable) + "\n").encode())
        os.fsync(fd)
    finally:
        os.close(fd)


def private_file(path: Path) -> Path:
    """The same path, with a file there that only its owner can read."""
    os.close(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600))
    return path


def damaged_lines(path: Path) -> int:
    """How many lines of such a file cannot be read (but for a last one that was not finished)?"""
    if not path.exists():
        return 0
    return sum(1 for x in path.read_text(encoding="utf-8", errors="replace").split("\n")[:-1] if x.strip()) - len(read_jsonl(path))


def read_jsonl(path: Path) -> list[dict]:
    """The entries of such a file; a line that was not finished, or is damaged, is skipped."""
    out = []
    if path.exists():
        for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
            try:
                if isinstance(e := json.loads(line), dict):
                    out.append(e)
            except (ValueError, RecursionError):
                continue
    return out


def settled_by(settlement: str) -> str:
    from ..crypto import jws_decode_unverified  # noqa: PLC0415
    return jws_decode_unverified(settlement)[1]["escrow"]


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
    if not path.exists() and any((state_dir / f).exists() for f in (STATE, LOCAL)) and not (seed and (principal_seed or not with_principal)):
        # (a new one would be somebody else: whatever this one has, money and all, belongs to a name that nobody can sign for any more)
        raise RuntimeError(f"{path} is missing, and somebody has been running from there: put it back from a copy, or start from an empty directory. Nothing there has been changed")
    try:
        ident: dict = read_json(path) if path.exists() else {}
        if not isinstance(ident, dict) or not all(isinstance(s, str) for s in ident.values()):
            raise ValueError("no seeds")
    except (ValueError, RecursionError):
        raise RuntimeError(f"{path} is damaged: put it back from a copy. Nothing there has been changed") from None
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


class Tenancy:
    """A state directory belongs to one running process. Two of them would write over each other's books, and it is
    enough to start a node a second time by mistake: the second one reads the snapshot, finds the port taken,
    and on its way out writes a snapshot of its own and empties the log that the first one is still writing."""

    def __init__(self, state_dir: Path):
        self.path, self._fd = Path(state_dir) / LOCK, -1

    def take(self) -> None:
        """Raises RuntimeError if somebody is in there. The lock goes with the process, however it ends."""
        if fcntl is None or self._fd >= 0:
            return
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            who = os.read(fd, 20).decode(errors="replace").strip() or "?"
            os.close(fd)
            raise RuntimeError(f"another process (pid {who}) is running from {self.path.parent}: stop it first, or give "
                               f"this node a state_dir of its own") from None
        os.ftruncate(fd, 0)
        os.write(fd, str(os.getpid()).encode())
        self._fd = fd

    def leave(self) -> None:
        if self._fd >= 0:
            os.close(self._fd)
            self._fd = -1


class ObjectJournal:
    """Append-only log of accepted signed objects: the kernel calls ``on_stored`` for each one (see
    ``AgoraAgent.on_stored``), and the token is appended.

    What expires leaves the store and stays in the file, so the file is rewritten from the store when it has
    grown to several times what is still held (``compact_if_large``), and at every start."""

    def __init__(self, state_dir: Path):
        self.path = ensure_dir(state_dir) / OBJECTS
        self._f = None
        self._kept: list[str] | None = None
        self.lines = self.chars = 0
        self.damaged = 0            # lines that were finished once, and that nobody can read any more

    def replay(self, store, asked: dict[str, list] | None = None) -> tuple[int, int]:
        """Re-add every saved token through ``store.add`` (signatures are verified again). ``asked``: which of them are kept because the
        agent had asked for them, as the store said when the node was last written down (``ObjectStore.asked_for``).

        Returns (accepted, dropped). The file stays as it is until ``tidy``."""
        self._kept = None
        if not self.path.exists():
            return 0, 0
        kept: list[str] = []
        dropped = 0
        self.damaged = 0
        with self.path.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                whole, line = line.endswith("\n"), line.strip()
                if not line:
                    continue
                try:
                    tok = json.loads(line)
                except (ValueError, RecursionError):
                    dropped += 1
                    self.damaged += whole       # (else it is the last one, and the process died while writing it)
                    continue
                try:
                    was = (asked or {}).get(obj.gid.hex()) if isinstance(tok, str) and (obj := parse(tok)) is not None else None
                    res = store.add(tok) if was is None else store.add(tok, asked=str(was[1]), until=float(was[0]))
                except Exception:  # noqa: BLE001  an object that no longer verifies is dropped
                    res = None
                if res is not None:
                    kept.append(tok)
                else:
                    dropped += 1
        self._kept = kept
        self.lines, self.chars = len(kept), sum(map(len, kept))
        return len(kept), dropped

    def tidy(self) -> None:
        """Write the file again with what was accepted, so that it does not keep garbage that would be rejected at every start."""
        if self._kept is not None:
            atomic_write(self.path, "".join(json.dumps(t) + "\n" for t in self._kept))
            self._kept = None

    def compact_if_large(self, store, slack: int = 5_000, slack_chars: int = 32_000_000) -> bool:
        """Rewrite the file with what the store still holds, once most of it is about things that are gone."""
        if self.lines <= slack and self.chars <= slack_chars:
            return False
        live = store.tokens()
        if self.lines <= 3 * len(live) + slack and self.chars <= 3 * sum(map(len, live)) + slack_chars:
            return False
        self.close()
        atomic_write(self.path, "".join(json.dumps(t) + "\n" for t in live))
        self.lines, self.chars = len(live), sum(map(len, live))
        return True

    def append(self, token: str) -> None:
        if self._f is None:
            fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            self._f = os.fdopen(fd, "a", encoding="utf-8")
        self._f.write(json.dumps(token) + "\n")
        self._f.flush()
        self.lines += 1
        self.chars += len(token)

    def close(self) -> None:
        if self._f is not None:
            self._f.close()
            self._f = None


# --------------------------------------------------------------------------- what cannot wait for the next snapshot


class WriteAhead:
    """An append-only log of what changed since the last snapshot. Each entry is numbered; the snapshot says up to
    which number it includes, so it does not matter whether a crash comes before or after the log is emptied."""

    def __init__(self, state_dir: Path, *, durable: bool = True):
        """``durable``: wait for the disk after every entry. Without it an entry survives the death of the
        process and not a power cut."""
        self.path = ensure_dir(state_dir) / AHEAD
        self.durable = durable
        self.seq = 0            # number of the last entry
        self.pending = 0        # entries since the last snapshot
        # (a node that has written a snapshot has a log. If there is none any more, that has to be said, and not made good for by an empty one)
        self.gone = (state_dir / STATE).exists() and not self.path.exists()
        self._fd = -1 if self.gone else os.open(self.path, os.O_RDWR | os.O_CREAT | os.O_APPEND, 0o600)
        self._size = 0 if self.gone else os.fstat(self._fd).st_size

    def append(self, op: str, data: dict) -> None:
        """Write one entry, or raise and leave the log as it was: the caller then does not do what it was about to."""
        line = (json.dumps({"n": self.seq + 1, "op": op, "t": clock.now(), **data}, default=_jsonable) + "\n").encode()
        try:
            if os.write(self._fd, line) != len(line):
                raise OSError("the log could not be written in full")
            if self.durable:
                os.fsync(self._fd)
        except OSError:
            os.ftruncate(self._fd, self._size)
            raise
        self._size += len(line)
        self.seq += 1
        self.pending += 1

    def entries(self, after: int, first: bool = False) -> list[dict]:
        """What is in the log beyond entry ``after``, or all of it if this is the ``first`` start and there is no snapshot. A last line that was not finished
        (the process died while writing it) is cut off: nobody outside had been told of that one.

        Any other line was finished, and what it says has happened: money has moved, an order has been paid. If one of them cannot be read, or is
        missing, it is not for a program to go on as if it had not: raises ValueError, and the log stays as it is."""
        if self.gone:
            raise ValueError(f"{self.path.name} is missing, and with it whatever has happened since {STATE} was written: put it back from a copy, or, if nothing has happened "
                             "or you can do without it, put an empty file there")
        out, good, last = [], 0, after
        with open(self.path, "rb") as f:
            for at, line in enumerate(f, 1):
                if not line.endswith(b"\n"):
                    break
                try:
                    e = json.loads(line)
                    n = int(e["n"])
                except (ValueError, KeyError, TypeError, RecursionError):
                    raise ValueError(f"line {at} of {self.path.name} is damaged, and what it says has happened") from None
                if e.get("op") == SNAPSHOT:
                    if first or n > after:
                        raise ValueError(f"{self.path.name} goes on from a later {STATE} than the one that is there" if not first else f"{STATE} is missing: {self.path.name} goes on from one")
                elif n > after:
                    if n != last + 1:
                        raise ValueError(f"line {at} of {self.path.name} should be entry {last + 1} and is entry {n}: something that has happened is missing")
                    last = n
                    out.append(e)
                good += len(line)
        if good < self._size:
            log.warning("%s: %d bytes at the end, a line that was not finished, were cut off", self.path, self._size - good)
            os.ftruncate(self._fd, good)
            self._size = good
        self.seq = last
        self.pending = len(out)
        return out

    def empty(self) -> None:
        """Everything in it is in a snapshot now. One line stays, which says so: a node whose snapshot has gone, or is an older one, is not to take
        that for its first start, or for all that has happened."""
        os.ftruncate(self._fd, 0)
        self._size = self.pending = 0
        with contextlib.suppress(OSError):         # (no room on the disk: it is not needed for anything else)
            line = (json.dumps({"n": self.seq, "op": SNAPSHOT, "t": clock.now()}) + "\n").encode()
            if os.write(self._fd, line) == len(line):
                self._size = len(line)
            else:
                os.ftruncate(self._fd, 0)

    @property
    def size(self) -> int:
        return self._size

    def close(self) -> None:
        if self._fd >= 0:
            os.close(self._fd)
            self._fd = -1


# --------------------------------------------------------------------------- runtime snapshot


def _made(cls, d: dict):
    """An object as it was written down, by this version or another: what this one does not know about it is left out."""
    return cls(**{k: v for k, v in d.items() if k in cls.__dataclass_fields__})


def _counter_dict(c) -> dict:
    return {k: v for k, v in dict(c).items() if v}


def snapshot_buyer(b) -> dict:
    prof = b.profile
    return {
        "needs": [n.written() for n in prof.needs], "needed_by": {n.need_id: n.by for n in prof.needs if n.by is not None},
        "likes": dict(prof.likes),
        "evidence": {k: list(v) for k, v in prof.evidence.items()},
        # (oldest first; and beside them since when, which v0.4 does not know)
        "decided": (d := b.memory.decided.written())["what"], "bought": (g := b.memory.bought.written())["what"], "since": {"decided": d["since"], "bought": g["since"]},
        "unsafe": list(b.memory.unsafe),
        "sent_back": {m: list(ts) for m, ts in b.memory.sent_back.items()},
        "seen": {a: list(x) for a, x in b.memory.seen.items()}, "found": [list(x) for x in b.found],
        "readings": [[need, text, v] for (need, text), v in b.memory.readings.items()] if b.memory.readings else [],
        "read": list(b.memory.read), "offered": list(b.memory.offered), "said": dict(b.profile.said),
        "blocked": sorted(b.blocked), "subscriptions": dict(b.subscriptions), "producer_urls": dict(b.producer_urls),
        "friends": dict(b.friends),
        "producers": {k: dict(v) for k, v in b.memory.producers.items()},
        "mandates": {"checkout": b.open_checkout, "payment": b.open_payment, **({"payments": dict(b.open_payments)} if len(b.open_payments) > 1 else {})},
        "paid": [list(x) for x in b.paid],          # what counts against the budget: when, how much, at which bank (v0.8)
        # orders paid into escrow and not settled yet: without these a restart would forget money that is owed back
        "open_orders": {eid: {k: v for k, v in o.items() if k != "busy"} for eid, o in b.open_orders.items()},
        "invites": dict(b.invites), "joined": dict(b.joined), "decoys": list(b.decoys), "unseen": list(b.unseen.items()),
        "shown_at": list(b.shown_at), "strangers_at": list(b.strangers_at), "shown_dear": [[*k, x] for k, x in b._shown_dear.items()], "let_down": dict(b.memory.let_down), "untried": dict(b.memory.untried),
        "lost_to": dict(b.memory.lost_to), "no_at_once": dict(b.memory.no_at_once),
        "social": b.social.state() if b.social is not None else None,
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
    prof.needs = [_made(Need, {**n, "by": s.get("needed_by", {}).get(n["need_id"])}) for n in s.get("needs", [])]
    prof.likes.update(s.get("likes", {}))
    prof.evidence.update({k: (float(v[0]), int(v[1])) for k, v in s.get("evidence", {}).items()})
    for cat, v in (s.get("said") or {}).items():   # what was said on the page is newer than the configuration
        prof.said[cat] = v
        prof.stated_likes.discard(cat)
        prof.dislikes.discard(cat)
        if v["avoid"]:
            prof.dislikes.add(cat)
        elif v["like"] is not None:
            prof.stated_likes.add(cat)
        if cat not in s.get("likes", {}):
            prof.likes.pop(cat, None)
    b.memory.decided.update(s.get("decided", []), s.get("since", {}).get("decided", ()))
    b.memory.seen.update({a: (float(p), float(t)) for a, (p, t) in s.get("seen", {}).items()})
    b.found.extend(tuple(x) for x in s.get("found", []))
    b.memory.bought.update(s.get("bought", []), s.get("since", {}).get("bought", ()))
    b.memory.read |= s.get("read", [])
    b.memory.readings.update({(need, text): v for need, text, v in s.get("readings", [])})
    b.memory.offered |= s.get("offered", [])
    b.memory.unsafe |= s.get("unsafe", [])
    b.memory.sent_back.update({m: [float(t) for t in ts] for m, ts in s.get("sent_back", {}).items()})
    b.blocked |= set(s.get("blocked", []))
    b.subscriptions.update(s.get("subscriptions", {}))
    b.producer_urls.update(s.get("producer_urls", {}))
    b.friends.update(s.get("friends", {}))
    for did, c in s.get("producers", {}).items():
        b.memory.producers[did].update(c)
    b.open_orders.update(s.get("open_orders", {}))
    for o in b.open_orders.values():
        if o.pop("gaveUp", False):          # (v0.3: the escrow had turned a dispute down)
            o["returning"] = True
    b.invites.update(s.get("invites") or {})
    b.joined.update(s.get("joined") or {})
    b.unseen.update((oid, w) for oid, w in s.get("unseen") or [])
    b.shown_at.extend(s.get("shown_at") or [])
    b.strangers_at.extend(s.get("strangers_at") or [])
    b._shown_dear.update({(need, what): float(x) for need, what, x in s.get("shown_dear") or []})
    b.memory.let_down.update({k: [int(x[0]), float(x[1]), float(x[2]), list(x[3])] if isinstance(x, list) else [int(x), 0.0, clock.now(), []] for k, x in (s.get("let_down") or {}).items()})
    b.memory.untried.update({did: [[float(t), float(x)] for t, x in xs] for did, xs in (s.get("untried") or {}).items()})
    b.memory.lost_to.update({did: float(x) for did, x in (s.get("lost_to") or {}).items()})
    b.memory.no_at_once.update({did: [float(t) for t in ts] for did, ts in (s.get("no_at_once") or {}).items()})
    b.decoys = list(s.get("decoys") or [])
    if b.social is not None and s.get("social"):
        b.social.restore(s["social"])
    # The saved mandates are kept while they still say the same thing. (What was spent does not depend on that: the bank
    # counts it for the agent, whatever mandate it paid under.)
    m, now = s.get("mandates") or {}, clock.now()
    if m.get("checkout") and _same_mandate(m["checkout"], b.open_checkout, now):
        b.open_checkout = m["checkout"]
    for bank, saved in (m.get("payments") or {next(iter(b.open_payments)): m.get("payment")}).items():
        if saved and bank in b.open_payments and _same_mandate(saved, b.open_payments[bank], now):
            b.open_payments[bank] = saved
    b.paid.extend((float(t), float(x), str(bank)) for t, x, bank in s.get("paid", []))


def goods_kept_before(b) -> None:
    """A version before v0.8 did not write down how much of a seller's goods the principal has kept (whose first goods are tried out before they are paid, see ``_on_trial``).
    The settlements say it, those of the last ninety days."""
    kept = Counter()
    for _, p in b.store.settlements.values():
        if p["buyer"] == b.did and p["status"] == "released" and p.get("kind") == PHYSICAL:
            kept[p["merchant"]] += float(p["amount"])
    for did, amount in kept.items():
        b.memory.producers[did]["goods_kept"] = max(b.memory.producers[did]["goods_kept"], round(amount, 2))


def paid_by_the_list(b, deals) -> None:
    """A state that v0.7 has written says nothing of what counts against the budget. The node's own list of purchases does: when, how much, and how it ended. (Without that
    an agent that had 10 left would have thought that it had 400, for up to a month after the update: the sixteenth verification.)"""
    from ..agents.consumer import CAME_BACK  # noqa: PLC0415

    # (its list was not told when an order was called off: there it says "undelivered" for good. What did come later is "completed" there)
    never = {*CAME_BACK, "undelivered", "unsettled"}
    bank = next(iter(b.banks))
    b.paid.extend(sorted((float(d["t"]), float(d["amount"]), bank) for d in deals if d.get("escrowId") and d.get("amount") and d["escrowId"] not in b.open_orders
                         and d.get("status") not in never))


def buyer_catches_up(b, e: dict, on_end=None) -> None:
    """One entry of the log, applied to a buy drive that was restored from the snapshot before it."""
    if e["op"] == "order":
        b.open_orders.setdefault(e["id"], {}).update(e["set"])
        if e["set"].get("offer"):        # (it may have been closed since: then only the log knows)
            from ..crypto import jws_decode_unverified  # noqa: PLC0415
            b._no_longer_waiting(jws_decode_unverified(e["set"]["offer"])[1])
        n = e.get("need")
        if n is not None and all(x.need_id != n["need_id"] for x in b.profile.needs):
            b.profile.needs.append(_made(Need, {**n, "by": e.get("neededBy")}))
        o = b.open_orders[e["id"]]
        if "verdict" in e["set"]:
            b.found_out(o)
        if e["set"].get("kept") is False:
            b.not_theirs(o)
        if e["set"].get("returning"):
            b._reopen_need((o.get("ctx") or {}).get("need"), o.get("at"), e["t"])
    elif e["op"] == "order_over":
        o = b.open_orders.pop(e["id"], None)
        if o is not None:           # (every order was written down when it was paid for)
            b.order_ended(o, e["status"], e["t"])
            if on_end is not None:
                on_end(e["id"], o, e["status"], e["t"])
    elif e["op"] == "friend":
        if e["url"] is None:
            b.friends.pop(e["did"], None)
        else:
            b.friends[e["did"]] = e["url"]
        if e.get("code"):
            b.invites.pop(e["code"], None)
            b.joined[e["code"]] = e["did"]
    elif e["op"] == "invite":
        b.invites[e["code"]] = float(e["until"])
    elif e["op"] == "social" and b.social is not None:
        b.social.catch_up(e["set"])


def catch_up(agent, entries: list[dict], on_end=None) -> None:
    """Bring an agent that was restored from its snapshot to where its process was when it died. ``on_end``: is told of every
    purchase that came to its end after the snapshot (id, order, status, when)."""
    from ..agents.infra import BankAgent, EscrowAgent, LogisticsAgent  # noqa: PLC0415

    buyer, seller = (getattr(agent, "buyer", None), getattr(agent, "seller", None))
    if buyer is None and seller is None:   # an agent with one drive is that drive
        buyer = agent if hasattr(agent, "open_orders") else None
        seller = agent if hasattr(agent, "listings") else None
    for e in entries:
        if isinstance(agent, BankAgent):
            bank_catches_up(agent, e)
        elif isinstance(agent, EscrowAgent):
            escrow_catches_up(agent, e)
        elif isinstance(agent, LogisticsAgent):
            carrier_catches_up(agent, e)
        else:
            if buyer is not None:
                buyer_catches_up(buyer, e, on_end)
            if seller is not None:
                seller_catches_up(seller, e)
    if buyer is not None:
        needs_wait_for_their_orders(buyer)
        buyer.take_stock()


def needs_wait_for_their_orders(b) -> None:
    """After a restart: a need whose order is paid and not closed is not ordered a second time."""
    waiting = {(o.get("ctx") or {}).get("need") for o in b.open_orders.values() if not o.get("returning")}
    here = {(o.get("ctx") or {}).get("need"): jws_decode_unverified(o["offer"])[1]["offerId"] for o in b.open_orders.values() if o.get("kept")}
    for n in b.profile.needs:
        if n.need_id in here and n.status in ("open", "pending"):       # they have it, and its money is still with the escrow
            n.status, n.satisfied_by = "satisfied", here[n.need_id]
        if n.status in ("open", "pending"):
            n.status = "pending" if n.need_id in waiting else "open"


def snapshot_seller(m) -> dict:
    from ..agents.merchant import batch_written  # noqa: PLC0415

    return {
        "stock": _counter_dict(m.stock), "input_cost": dict(m.input_cost), "price_factor": dict(m.price_factor),
        "batches": _counter_dict(m.batches), "sold_units": _counter_dict(m.sold_units), "selling_since": dict(m.selling_since),
        "listings": {sku: lst.written() for sku, lst in m.listings.items()}, "least": {sku: lst.least for sku, lst in m.listings.items() if lst.least is not None},
        # made to order: how many could be ordered and how many days it takes. (``written()`` says the shelf holds none of it, which is true, so a version
        # that does not know these fields finds nothing to sell rather than goods that were never made.)
        "to_order": {sku: [lst.lead_days, lst.inventory, lst.made_already] for sku, lst in m.listings.items() if lst.to_order},
        "consumer_stats": [[*k, _counter_dict(v)] for k, v in m.consumer_stats.items()],
        "crowded": {d: list(x) for d, x in m.crowded.items()}, "tick_no": m.tick_no,
        "feedback_from": sorted([list(x) for x in m._feedback_from]), "last_markdown": dict(m.last_markdown),
        "subscriber_cards": dict(m.subscriber_cards),
        "advice": [[*k, v] for k, v in m.advice.items()], "too_dear": [[*k, *v] for k, v in m.too_dear.items()],
        "approached": [[*k, *v] for k, v in m.approached.items() if clock.now() - v[0] < 86400.0],
        "offers": {sku: tok for sku, (tok, _) in m.offer_of_sku.items()},
        "sku_of_offer": {o: sku for o, sku in m.sku_of_offer.items() if sku in m.listings},   # (an order can be for an earlier offer)
        "proposed": sorted([list(x) for x in m.proposed]), "blocked_by": sorted(m.blocked_by),
        "subscribers": dict(m.subscribers), "answered_intents": sorted(m.answered_intents), "by_hand": {r: list(x) for r, x in m.by_hand.items()},
        # made to order: for whom, by what words, what the model has been asked about, and how many batches a day
        "recipes": {sku: list(r) for sku, r in m.recipes.items() if sku in m.listings}, "wanted": [[*r, [list(x) for x in ts]] for r, ts in m.in_demand.items()],
        "not_made": [[c, makes, list(choice), until] for (c, makes, choice), until in m.not_made.items()],
        "workshop": {bid: batch_written(b) for bid, b in m.workshop.items()},
        "made_for": dict(m.made_for), "asked_words": {s: w for s, w in m.asked_words.items() if s in m.listings}, "asked_how": sorted(m._asked_how),
        "made_batches": sorted([c, d, n] for (c, d), n in m._made_batches.items() if n and d >= int(clock.now() // 86400) - 1),
        "feedback_stats": {k: _counter_dict(v) for k, v in m.feedback_stats.items()},
        # delivered, not yet paid out: kept so the money can be claimed if the buyer never confirms; and the
        # orders already filled, so that one paid order is never filled twice after a restart
        "unsettled": dict(m.unsettled),
        "orders": {eid: {k: v for k, v in o.items() if k != "busy"} for eid, o in m._orders.items()},
        "filled_quotes": dict(m._filled_quotes),
    }


def _recipe(r) -> tuple:
    category, makes, words = r
    return category, makes, tuple(words)


def _batch(d: dict) -> dict:
    from ..agents.merchant import Listing  # noqa: PLC0415

    r = d.get("recipe")
    return {"listing": _made(Listing, {**d["listing"], "least": d.get("least")}), "recipe": None if r is None else _recipe(r),
            "at": float(d["at"]), "readyAt": float(d["readyAt"])}


def restore_seller(m, s: dict) -> None:
    from ..agents.merchant import Listing  # noqa: PLC0415
    from ..crypto import jws_decode_unverified  # noqa: PLC0415

    m.stock.update(Counter(s.get("stock", {})))
    m.input_cost.update(s.get("input_cost", {}))
    m.price_factor.update(s.get("price_factor", {}))
    m.batches.update(Counter(s.get("batches", {})))
    m.sold_units.update(Counter(s.get("sold_units", {})))
    m.selling_since.update(s.get("selling_since", {}))
    offers = s.get("offers", {})
    m.sku_of_offer.update(s.get("sku_of_offer", {}))
    for sku, d in s.get("listings", {}).items():
        made = s.get("to_order", {})
        m.listings[sku] = _made(Listing, {**d, "least": s.get("least", {}).get(sku),
                                         **({"to_order": True, "lead_days": int(made[sku][0]), "inventory": int(made[sku][1]),
                                             "made_already": int(made[sku][2]) if len(made[sku]) > 2 else 0} if sku in made else {})})
        tok = offers.get(sku)
        if tok:   # our own signature: its payload is what we signed (ObjectStore re-verified it at replay)
            payload = jws_decode_unverified(tok)[1]
            m.offer_of_sku[sku] = (tok, payload)
            m.sku_of_offer[payload["offerId"]] = sku
    m.proposed |= {tuple(x) for x in s.get("proposed", [])}
    m.blocked_by |= set(s.get("blocked_by", []))
    m.subscribers.update(s.get("subscribers", {}))
    m.answered_intents |= set(s.get("answered_intents", []))
    m.by_hand.update({r: (sku, price) for r, (sku, price) in s.get("by_hand", {}).items()})
    m.made_for.update(s.get("made_for", {}))
    m.recipes.update({sku: _recipe(r) for sku, r in s.get("recipes", {}).items()})
    m.in_demand.update({_recipe(r): [(float(t), int(n)) for t, n in ts] for *r, ts in s.get("wanted", [])})
    m.not_made.update({(c, makes, tuple(choice)): float(until) for c, makes, choice, until in s.get("not_made", [])})
    m.workshop.update({bid: _batch(d) for bid, d in s.get("workshop", {}).items()})
    m.asked_words.update(s.get("asked_words", {}))
    m._asked_how |= set(s.get("asked_how", []))
    m._made_batches.update({(c, int(d)): int(n) for c, d, n in s.get("made_batches", [])})
    for k, v in s.get("feedback_stats", {}).items():
        m.feedback_stats[k].update(v)
    m.unsettled.update(s.get("unsettled", {}))
    m._orders.update(s.get("orders", {}))
    m.customers.update(o["buyer"] for o in m._orders.values() if o.get("fulfil"))
    m._filled_quotes.update(s.get("filled_quotes", {}))
    for did, cat, v in s.get("consumer_stats", []):
        m.consumer_stats[(did, cat)].update(v)
    m.crowded.update({d: (int(x[0]), int(x[1])) for d, x in s.get("crowded", {}).items()})
    m.tick_no = int(s.get("tick_no", 0))
    m._feedback_from |= {tuple(x) for x in s.get("feedback_from", [])}
    m.last_markdown.update(s.get("last_markdown", {}))
    m.subscriber_cards.update(s.get("subscriber_cards", {}))
    m.advice.update({(p, c): v for p, c, v in s.get("advice", [])})
    m.too_dear.update({(d, k, c): (float(v), float(t)) for d, k, c, v, t in s.get("too_dear", [])})
    m.approached.update({(d, sku): (float(t), float(p)) for d, sku, t, p in s.get("approached", [])})


def seller_catches_up(m, e: dict) -> None:
    from ..agents.merchant import Listing  # noqa: PLC0415
    from ..crypto import jws_decode_unverified  # noqa: PLC0415

    if e["op"] == "published":
        sku, payload = e["listing"]["sku"], jws_decode_unverified(e["offer"])[1]
        made = e.get("toOrder")
        m.listings[sku] = _made(Listing, {**e["listing"], "least": e.get("least"),
                                         **({"to_order": True, "lead_days": int(made[1]), "inventory": int(made[2]), "made_already": int(made[3]) if len(made) > 3 else 0} if made else {})})
        m.offer_of_sku[sku] = (e["offer"], payload)
        m.sku_of_offer[payload["offerId"]] = sku
        if (r := e.get("recipe")) is not None:
            m.recipes[sku] = _recipe(r)
        for old in e.get("swept", ()):
            if old in m.listings:
                m.listings[old].inventory = 0
        if (whom := e.get("madeFor")) is not None:
            m.was_made_for(*whom, payload, e["t"])
        m.workshop.pop(e.get("batch"), None)         # (it was being made until then)
        m.stock.clear()
        m.stock.update(e["stock"])
    elif e["op"] == "batch_begun":
        m.workshop[e["id"]] = b = _batch(e["batch"])
        m._count_batch(b["listing"], e["t"])
        m.stock.clear()
        m.stock.update(e["stock"])
    elif e["op"] == "batch_off":
        if e["id"] in m.workshop:
            m.batch_off(e["id"], e["t"])
    elif e["op"] == "order_taken":
        m.order_taken(e["id"], e["order"])
    elif e["op"] == "order_undone":
        m.order_undone(e["id"])
    elif e["op"] == "order_off":
        if e["id"] in m._orders:
            m.order_off(e["id"], e["t"])
    elif e["op"] == "order_ready":
        if e["id"] in m._orders:
            m._orders[e["id"]]["readyAt"] = float(e["at"])
    elif e["op"] == "order_filled":
        m.order_filled(e["id"], e["fulfil"])
    elif e["op"] == "order_closed":
        m.order_closed(e["id"], e["back"])
    elif e["op"] == "order_over" and e.get("purpose") == "input" and e["status"] == "completed":
        m.input_arrived(e["category"], int(e["units"]), float(e["unitPrice"]))


def snapshot_bank(bank) -> dict:
    return {"balances": {k: round(v, 6) for k, v in bank.balances.items()},
            "spent": {k: list(v) for k, v in bank.spent.items()}, "done": dict(bank.done), "seen": [bank._seen_at, max(0.0, bank._back_at)]}


def restore_bank(bank, s: dict) -> None:
    bank.balances = defaultdict(float, {k: float(v) for k, v in s.get("balances", {}).items()})
    # (v0.3 kept one sum per mandate, without dates: those start anew)
    bank.spent = {k: [(float(t), float(x)) for t, x in v] for k, v in s.get("spent", {}).items() if isinstance(v, list)}
    # (oldest first, as they were made: the file has them by name)
    bank.done.update(sorted(s.get("done", {}).items(), key=lambda kv: kv[1]["at"]))
    bank._seen_at, bank._back_at = map(float, s.get("seen", (0.0, 0.0)))            # (a version before this one does not say: then it has been away)


def bank_catches_up(bank, e: dict) -> None:
    bank._seen_at = max(bank._seen_at, e["t"])
    if e["op"] == "paid":
        bank.apply(e["moves"])
    elif e["op"] == "never":
        bank.call_off(e["payer"], e["reference"], e["t"])


def snapshot_escrow(esc) -> dict:
    # the receipts already acted on are part of the escrow's books: forgetting them would let an old
    # receipt be "returned" a second time out of other customers' money
    return {"contracts": esc.contracts, "receipts": dict(esc._receipts), "bounced": dict(esc._bounced), "returning": dict(esc._returning), "books": esc.books,
            "seq": esc._seq, "read_until": esc._read_until, "there": esc._there, "unread": esc._unread, "heard": esc._heard, "quiet": esc._quiet,
            "alive": esc._alive, "cut": esc._cut}


def restore_escrow(esc, s: dict) -> None:
    from ..protocol.schema import checkout_hash  # noqa: PLC0415

    esc.contracts.update(s.get("contracts", {}))
    old = s.get("receipts", {})
    esc._receipts.update(old if isinstance(old, dict) else dict.fromkeys(old, clock.now()))   # (v0.3 kept no dates)
    esc._bounced.update(s.get("bounced", {}))
    esc._returning.update(s.get("returning", {}))
    # (books that v0.3 wrote: what came in before the update is not sent back by itself. That version did not always write down
    # that something had gone back, and had another name for it, so that the bank would do it a second time)
    esc._read_until = float(s.get("read_until", clock.now()))
    if s.get("there"):
        esc._there = [[float(a), float(b)] for a, b in s["there"]]
    esc._unread = [[float(a), float(b)] for a, b in s.get("unread", [])]
    esc._heard = float(s.get("heard", esc._there[-1][1]))        # (when it is told something again, it finds out from this how long it was away)
    esc._quiet = [[float(a), float(b)] for a, b in s.get("quiet", [])]
    esc._alive = float(s.get("alive", esc._heard))
    esc._cut = [[float(a), float(b)] for a, b in s.get("cut", [])]
    for p in esc._returning.values():         # (a version before this one gives no date: it is not later than the last time that this escrow was there)
        p.setdefault("at", esc._there[-1][1])
    esc.books.update(s.get("books", {}))
    esc._seq = int(s.get("seq", 0))
    if "books" not in s:             # written by v0.3: count the contracts that are still there
        for eid in sorted((e for e, c in esc.contracts.items() if c["status"] in CLOSED),
                          key=lambda e: esc.contracts[e].get("settled_at") or 0.0):
            esc.contracts[eid]["seq"] = esc._seq + 1
            esc.enter_in_books(eid)
    for eid, c in esc.contracts.items():
        for field in ("funded_at", "locked_at", "delivered_at", "proof"):
            c.setdefault(field, None)
        esc._by_checkout[checkout_hash(c["checkout"])] = eid
        if c["status"] == "open":
            esc._unpaid[eid] = None
    esc._closed = sorted((c["seq"], eid) for eid, c in esc.contracts.items() if c.get("seq"))


CLOSED = ("released", "refunded", "cancelled")


def escrow_catches_up(esc, e: dict) -> None:
    from ..protocol.schema import checkout_hash  # noqa: PLC0415

    esc._there[-1][1] = max(esc._there[-1][1], e["t"])
    esc._heard, esc._alive = max(esc._heard, e["t"]), max(esc._alive, e["t"])
    if e["op"] == "receipt":
        if e.get("returning"):
            esc._returning[e["id"]] = {"at": e["t"], **e["returning"]}
        elif e.get("back"):
            esc._bounced[e["id"]] = [e["t"], *e["back"]]
            esc._returning.pop(e["id"], None)
        else:
            esc._receipts[e["id"]] = e["t"]
    elif e["op"] == "contract":
        eid, new = e["id"], e["set"]
        c = esc.contracts.setdefault(eid, {})
        c.update(new)
        esc._by_checkout[checkout_hash(c["checkout"])] = eid
        if e.get("receipt"):
            esc._receipts[e["receipt"]] = e["t"]
        if c["status"] == "open":
            esc._unpaid[eid] = None
        else:
            esc._unpaid.pop(eid, None)
        if new.get("status") in CLOSED:
            esc.enter_in_books(eid)
        if new.get("complaint") is not None:
            esc.enter_complaint(eid)


def snapshot_carrier(carrier) -> dict:
    return {"shipped": dict(carrier.shipped)}   # what it delivered, and whether it came back: returns depend on it


def restore_carrier(carrier, s: dict) -> None:
    carrier.shipped.update({h: x for h, x in s.get("shipped", {}).items() if isinstance(x, dict)})
    carrier._to_tell.update({h: None for h, x in carrier.shipped.items() if carrier.untold(x)})
    carrier._off.update({h: None for h, x in carrier.shipped.items() if x.get("never")})


def carrier_catches_up(carrier, e: dict) -> None:
    if e["op"] == "parcel":
        p = carrier.shipped.setdefault(e["hash"], {})
        p.update(e["set"])
        if carrier.untold(p):         # (if the escrow knows already, telling it again does no harm)
            carrier._to_tell[e["hash"]] = None
        if p.get("never"):
            carrier._off[e["hash"]] = None


def snapshot_labeler(lab) -> dict:
    return {"read_upto": dict(lab._read_upto), "issued": [[*k, t] for k, t in lab._issued.items()]}


def restore_labeler(lab, s: dict) -> None:
    lab._read_upto.update({d: int(n) for d, n in s.get("read_upto", {}).items()})
    lab._issued.update({(m, label): float(t) for m, label, t in s.get("issued", [])})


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
           "ObjectJournal", "snapshot_buyer", "restore_buyer", "snapshot_seller", "restore_seller",
           "snapshot_bank", "restore_bank", "snapshot_escrow", "restore_escrow", "WriteAhead", "bank_catches_up",
           "escrow_catches_up", "carrier_catches_up", "buyer_catches_up", "seller_catches_up",
           "needs_wait_for_their_orders", "IDENTITY", "TOKEN", "OBJECTS", "STATE", "AHEAD", "LOCAL"]
