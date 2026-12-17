"""Process-wide source of unique identifiers (nonces, checkout ids, escrow ids, task ids).

Real agents draw them from the operating system. A simulation swaps in a seeded source so that a run can be
repeated exactly: signed objects embed these ids, and the content id of an object that embeds another one
(a test report carries the settlement of the purchase behind it) depends on them, which is enough to change
what a ranking model that hashes offer ids does. The virtual clock does the same for time.
"""

from __future__ import annotations

import random
import uuid

_rng: random.Random | None = None


def new_id() -> str:
    if _rng is None:
        return str(uuid.uuid4())
    return str(uuid.UUID(int=_rng.getrandbits(128), version=4))


def seed(value: int | None) -> None:
    """Seed the id source (simulations), or pass None to go back to operating-system randomness."""
    global _rng
    _rng = None if value is None else random.Random(f"agora-ids:{value}")
