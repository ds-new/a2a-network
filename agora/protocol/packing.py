"""How two agents tell each other what they have, and hand over what the other lacks, in few bytes.

``sieve``: a list of names takes eight bytes for each object. Almost all of them are known to the other side, and all it wants to
find out is which are not. A sieve (a Bloom filter) answers that with a little more than one byte for each object, and is wrong
about one in a hundred: that one is taken for known, and comes with another exchange, since every exchange draws its own salt. (The salt
is also why nobody can make an object that hides somebody else's: it would have to fall into the same holes for a salt not drawn yet.)

``pack``: a signed object is base64 of JSON, and what it quotes (the offer in a recommendation, the settlement in a review and in that the
quote it is about) is base64 of base64. Taken apart, with everything quoted sent once, and compressed, a message full of objects takes a quarter
of the room. Put together again it is the same to the letter, or the signatures would not hold.
"""

from __future__ import annotations

import base64
import json
import re
import zlib
from functools import lru_cache

import numpy as np

from ..crypto import loads

HASHES, BITS_EACH = 7, 10            # one in 120 is taken for known ...
LEAST_BYTES = 128                    # ... and of a few dozen names hardly ever one
MOST_BYTES = 200_000                 # of a sieve, a pack: what is larger is not read
MOST_UNPACKED = 6_000_000            # ... and of what comes out of a pack, in all
MOST_IN_ONE = 256 * 1024             # characters in one object
_QUOTED = re.compile("\x01([0-9]{1,6})\x02")


def _holes(names: np.ndarray, salt: int, bits: int) -> np.ndarray:
    """Which bits each name falls on: (names, HASHES)."""
    x = (names ^ np.uint64(salt)) * np.uint64(0x9E3779B97F4A7C15)
    x = (x ^ (x >> np.uint64(32))) * np.uint64(0xD6E8FEB86659FD93)
    x ^= x >> np.uint64(29)
    one, other = x & np.uint64(0xFFFFFFFF), (x >> np.uint64(32)) | np.uint64(1)
    return (one[:, None] + np.arange(HASHES, dtype=np.uint64)[None, :] * other[:, None]) % np.uint64(bits)


def sieve(names: bytes, salt: int) -> dict:
    """``names``: eight bytes each, one after the other."""
    x = np.frombuffer(names, dtype="<u8")
    size = max(LEAST_BYTES, (len(x) * BITS_EACH + 7) // 8)
    bits = np.zeros(size * 8, dtype=np.uint8)
    if len(x):
        bits[_holes(x, salt, size * 8).ravel()] = 1
    return {"salt": salt, "bits": base64.b64encode(np.packbits(bits).tobytes()).decode("ascii")}


class Known:
    """What another agent says it has, by a sieve; or by a list of names, as agents before v0.5 do."""

    def __init__(self, said: dict):
        self.names, self.bits, self.salt = None, None, 0
        s = said.get("sieve")
        if isinstance(s, dict):
            salt, raw = s.get("salt"), _bytes(s.get("bits"), MOST_BYTES)
            if raw and isinstance(salt, int) and 0 <= salt < 2 ** 63:
                self.bits, self.salt = np.unpackbits(np.frombuffer(raw, dtype=np.uint8)), salt
        else:
            raw = _bytes(said.get("have"), 400_000)
            self.names = {raw[i:i + 8] for i in range(0, len(raw) - 7, 8)}

    def among(self, names: list[bytes]) -> np.ndarray:
        """For each name: does the other side have it (as far as this can be said)?"""
        if self.bits is not None and names:
            return self.bits[_holes(np.frombuffer(b"".join(names), dtype="<u8"), self.salt, len(self.bits))].all(axis=1)
        return np.array([n in (self.names or ()) for n in names], dtype=bool)


def _bytes(text, most: int) -> bytes:
    if not isinstance(text, str) or len(text) > most * 4 // 3 + 4:
        return b""
    try:
        return base64.b64decode(text, validate=True)
    except ValueError:
        return b""


def _part(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _whole(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _in_parts(token: str) -> tuple[str, tuple[str, ...], bytes] | None:
    """Head, body (cut at its quotation marks) and signature. None: it is written in a way that would not come out the same."""
    try:
        head, body, sig = token.split(".")
        h, b, s = _part(head), _part(body), _part(sig)
        text = b.decode("utf-8")
        if len(s) == 64 and (_whole(h), _whole(b), _whole(s)) == (head, body, sig) and b"\n" not in h and not re.search("[\x00-\x1f]", text):
            return h.decode("utf-8"), tuple(text.split('"')), s
    except ValueError:
        pass
    return None


_in_parts_lately = lru_cache(maxsize=1024)(_in_parts)         # (what is new goes to one neighbour after the other)
KEPT = 8192                                                   # ... if it is no longer than this, and few objects are: what is kept has to have a size, too


def pack(tokens: list[str]) -> str:
    """Signed objects, taken apart and compressed."""
    index: dict[str, int | None] = {}
    texts: list[str] = []
    signatures: list[bytes] = []

    def take_apart(token: str) -> int | None:
        """Where it is in the pack. None: it is written in a way that would not come out the same."""
        if token not in index:
            index[token] = None
            if (known := (_in_parts_lately if len(token) <= KEPT else _in_parts)(token)) is not None:
                # (what it quotes stands in it as a text of its own, between two quotation marks. The text is a stranger's, and looked
                # through at every exchange: so no pattern that would have to try again from every one of its letters)
                head, parts, signature = known[0], list(known[1]), known[2]
                for i, x in enumerate(parts):
                    if x.startswith("eyJ") and x.count(".") == 2 and (n := take_apart(x)) is not None:
                        parts[i] = f"\x01{n}\x02"
                texts.append(head + "\n" + '"'.join(parts))
                signatures.append(signature)
                index[token] = len(texts) - 1
        return index[token]
    top = [n if (n := take_apart(t)) is not None else t for t in tokens]
    text = "\n".join([json.dumps(top), *texts]).encode()
    return base64.b64encode(len(texts).to_bytes(4, "big") + b"".join(signatures) + zlib.compress(text, 6)).decode("ascii")


def unpack(packed) -> list[str]:
    """What ``pack`` was given; what makes no sense, or would be larger than objects are, is left out."""
    raw = _bytes(packed, 4 * MOST_BYTES)
    n = int.from_bytes(raw[:4], "big")
    if len(raw) < 4 + 64 * n:
        return []
    try:
        z = zlib.decompressobj()
        lines = z.decompress(raw[4 + 64 * n:], MOST_UNPACKED).decode("utf-8").split("\n")
        top = loads(lines[0])
    except (zlib.error, ValueError, RecursionError):
        return []
    if z.unconsumed_tail or len(lines) != 1 + 2 * n or not isinstance(top, list):
        return []
    whole: list[str] = []
    room = MOST_UNPACKED

    def quoted(m: "re.Match[str]") -> str:
        return whole[int(m.group(1))] if int(m.group(1)) < len(whole) else ""
    for i in range(n):
        body = lines[2 + 2 * i]
        # (what quotes something that quotes something twice, and so on, grows without end: so it is looked at before it is put together)
        size = len(body) + sum(len(quoted(m)) for m in _QUOTED.finditer(body))
        room -= size
        ok = size <= MOST_IN_ONE and room >= 0
        whole.append(f"{_whole(lines[1 + 2 * i].encode())}.{_whole(_QUOTED.sub(quoted, body).encode())}.{_whole(raw[4 + 64 * i:68 + 64 * i])}" if ok else "")
    out = [whole[x] if isinstance(x, int) and 0 <= x < len(whole) else x for x in top]
    return [t for t in out if isinstance(t, str) and t]


__all__ = ["Known", "pack", "sieve", "unpack"]
