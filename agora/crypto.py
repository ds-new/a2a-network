"""Identity and signatures.

* Ed25519 key pairs with self-certifying ``did:key`` identifiers (no registry).
* RFC 8785 JSON Canonicalization Scheme (JCS), which the A2A v1.0 spec requires
  before signing an Agent Card.
* RFC 7515 JWS: compact tokens for signed protocol objects (offers, checkouts,
  mandates, receipts, labels) and the detached form used by A2A
  ``AgentCardSignature``.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
from collections import Counter
from dataclasses import dataclass
from functools import cached_property, lru_cache
from json.encoder import encode_basestring as _json_str   # the C encoder of one string, no ASCII escaping
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

# --------------------------------------------------------------------------- #
# base64url / base58btc
# --------------------------------------------------------------------------- #


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64url_decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
_B58_INDEX = {c: i for i, c in enumerate(_B58)}


def b58encode(data: bytes) -> str:
    n = int.from_bytes(data, "big")
    out = []
    while n:
        n, r = divmod(n, 58)
        out.append(_B58[r])
    pad = len(data) - len(data.lstrip(b"\0"))
    return "1" * pad + "".join(reversed(out))


def b58decode(text: str) -> bytes:
    n = 0
    for c in text:
        n = n * 58 + _B58_INDEX[c]
    pad = len(text) - len(text.lstrip("1"))
    body = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\0" * pad + body


# --------------------------------------------------------------------------- #
# RFC 8785 canonical JSON
# --------------------------------------------------------------------------- #


def _es_number(x: float) -> str:
    """Serialize a float the way ECMAScript Number.prototype.toString does."""
    if not math.isfinite(x):
        raise ValueError("JCS does not allow NaN or Infinity")
    if x == 0:
        return "0"
    sign = "-" if x < 0 else ""
    r = repr(abs(x))  # shortest round-trip digits
    mant, _, exp = r.partition("e")
    e = int(exp) if exp else 0
    ip, _, fp = mant.partition(".")
    if fp == "0":
        fp = ""
    digits = (ip + fp).lstrip("0")
    exp10 = e - len(fp)
    trailing = len(digits) - len(digits.rstrip("0"))
    if trailing:
        digits = digits[:-trailing]
        exp10 += trailing
    k = len(digits)
    n = exp10 + k  # value = 0.d1..dk * 10**n
    if k <= n <= 21:
        out = digits + "0" * (n - k)
    elif 0 < n <= 21:
        out = digits[:n] + "." + digits[n:]
    elif -6 < n <= 0:
        out = "0." + "0" * (-n) + digits
    else:
        ee = n - 1
        out = digits[0] + ("." + digits[1:] if k > 1 else "") + "e" + ("+" if ee > 0 else "-") + str(abs(ee))
    return sign + out


def _utf16(key: str) -> bytes:
    return key.encode("utf-16-be")


def _jcs(o: Any) -> str:
    # The exact types first: this runs once per value of everything that is signed or checked.
    t = type(o)
    if t is str:
        return _json_str(o)
    if t is dict:
        keys = list(o)
        # RFC 8785 orders keys by UTF-16 code units; for ASCII keys that is Python's own string order
        keys.sort(key=None if all(map(str.isascii, keys)) else _utf16)
        return "{" + ",".join([_json_str(k) + ":" + _jcs(o[k]) for k in keys]) + "}"
    if t is float:
        return str(int(o)) if o.is_integer() and abs(o) < 1e21 else _es_number(o)
    if o is None:
        return "null"
    if o is True:
        return "true"
    if o is False:
        return "false"
    if t is int:
        return str(o)
    if t is list or t is tuple:
        return "[" + ",".join([_jcs(v) for v in o]) + "]"
    # subclasses (an IntEnum, a defaultdict, a Counter): the same rules by isinstance
    if isinstance(o, int):
        return str(int(o))
    if isinstance(o, float):
        return _jcs(float(o))
    if isinstance(o, str):
        return _json_str(o)
    if isinstance(o, (list, tuple)):
        return _jcs(list(o))
    if isinstance(o, dict):
        return _jcs(dict(o))
    raise TypeError(f"not JSON-serializable: {t.__name__}")


def canonical_json(obj: Any) -> bytes:
    """RFC 8785 canonical UTF-8 bytes of ``obj``."""
    return _jcs(obj).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def content_id(obj: Any) -> str:
    """Content address of a JSON value: ``sha256:<hex of JCS bytes>``."""
    return "sha256:" + sha256_hex(canonical_json(obj))


def text_hash(text: str) -> str:
    return "sha256:" + sha256_hex(text.encode("utf-8"))


# --------------------------------------------------------------------------- #
# Keys and did:key
# --------------------------------------------------------------------------- #

_ED25519_MULTICODEC = b"\xed\x01"


@dataclass
class KeyPair:
    private_key: Ed25519PrivateKey

    @classmethod
    def generate(cls) -> "KeyPair":
        return cls(Ed25519PrivateKey.generate())

    @classmethod
    def from_seed(cls, seed: str | bytes) -> "KeyPair":
        """Deterministic key (for reproducible simulations only)."""
        raw = seed.encode() if isinstance(seed, str) else seed
        return cls(Ed25519PrivateKey.from_private_bytes(hashlib.sha256(raw).digest()))

    @cached_property
    def public_bytes(self) -> bytes:
        return self.private_key.public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )

    @cached_property
    def did(self) -> str:
        return "did:key:z" + b58encode(_ED25519_MULTICODEC + self.public_bytes)

    def sign(self, data: bytes) -> bytes:
        return self.private_key.sign(data)


@lru_cache(maxsize=8192)
def public_key_from_did(did: str) -> Ed25519PublicKey:
    if not did.startswith("did:key:z"):
        raise ValueError(f"unsupported DID method: {did[:16]}")
    raw = b58decode(did[len("did:key:z"):])
    if raw[:2] != _ED25519_MULTICODEC or len(raw) != 34:
        raise ValueError("did:key is not an Ed25519 key")
    return Ed25519PublicKey.from_public_bytes(raw[2:])


def verify_bytes(did: str, data: bytes, signature: bytes) -> bool:
    try:
        public_key_from_did(did).verify(signature, data)
        return True
    except (InvalidSignature, ValueError):
        return False


# --------------------------------------------------------------------------- #
# JWS (RFC 7515)
# --------------------------------------------------------------------------- #


class SignatureError(ValueError):
    pass


# What a signature check costs is one of the things a large network has to know about itself:
# "checked" counts the tokens someone asked to verify, "ed25519" the times the curve was really evaluated.
STATS: Counter = Counter()


class SeenGood:
    """Digests of tokens whose signature has been found valid, so that the same token is not checked over
    and over (an offer arrives by gossip, in a proposal, in a quote request and inside endorsements).

    Whether a compact JWS is valid depends on nothing but its own bytes: the signer's key is in its header.
    Only successes are remembered, so a forged token gains nothing here and costs its sender a full check
    every time. Bounded: the oldest half goes when it is full."""

    def __init__(self, limit: int = 40_000):
        self.limit = limit
        self._seen: dict[bytes, None] = {}

    @staticmethod
    def digest(token: str) -> bytes:
        return hashlib.blake2b(token.encode("utf-8", "surrogatepass"), digest_size=20).digest()

    def __contains__(self, digest: bytes) -> bool:
        return digest in self._seen

    def add(self, digest: bytes) -> None:
        if len(self._seen) >= self.limit:
            for old in list(self._seen)[: self.limit // 2]:
                del self._seen[old]
        self._seen[digest] = None


_good = SeenGood()


def jws_sign(payload: dict, key: KeyPair, typ: str = "JWT", extra_header: dict | None = None) -> str:
    """Compact JWS over the canonical JSON of ``payload``. ``kid`` is the signer's DID."""
    header = {"alg": "EdDSA", "kid": key.did, "typ": typ, **(extra_header or {})}
    signing_input = b64url(canonical_json(header)) + "." + b64url(canonical_json(payload))
    return signing_input + "." + b64url(key.sign(signing_input.encode("ascii")))


def loads(raw: bytes | str) -> Any:
    """JSON from somebody else. ValueError if it is none, or if there is half a character in it: ``"\\ud83d"`` is valid JSON and no text. It could be passed
    around for a while, until something wants to write it down or send it on, and fails; so it is turned away where it comes in."""
    text = raw.removeprefix("\ufeff") if isinstance(raw, str) else bytes(raw).decode("utf-8-sig")      # (some write a mark in front that says which way round the bytes are)
    try:
        x = json.loads(text)
        if isinstance(raw, str) or "\\ud" in text or "\\uD" in text:
            json.dumps(x, ensure_ascii=False).encode("utf-8")
    except RecursionError:
        raise ValueError("nested too deeply") from None
    return x


def jws_decode_unverified(token: str) -> tuple[dict, dict]:
    try:
        h, p, _ = token.split(".")
        return loads(b64url_decode(h)), loads(b64url_decode(p))
    except Exception as exc:  # noqa: BLE001
        raise SignatureError(f"malformed JWS: {exc}") from exc


def jws_verify(token: str, expected_kid: str | None = None, expected_typ: str | None = None) -> tuple[dict, dict]:
    """Verify a compact JWS whose ``kid`` is a did:key. Returns (header, payload)."""
    header, payload = jws_decode_unverified(token)
    if header.get("alg") != "EdDSA":
        raise SignatureError("only EdDSA is accepted")
    kid = header.get("kid", "")
    if expected_kid is not None and kid != expected_kid:
        raise SignatureError("signed by an unexpected key")
    if expected_typ is not None and header.get("typ") != expected_typ:
        raise SignatureError(f"unexpected typ {header.get('typ')!r}")
    STATS["checked"] += 1
    digest = SeenGood.digest(token)
    if digest not in _good:
        STATS["ed25519"] += 1
        h, p, s = token.split(".")
        if not verify_bytes(kid, f"{h}.{p}".encode("ascii"), b64url_decode(s)):
            raise SignatureError("bad signature")
        _good.add(digest)
    return header, payload


def detached_sign(payload: Any, key: KeyPair, header: dict | None = None) -> dict:
    """JWS with detached payload: returns {"protected", "signature"} (A2A AgentCardSignature)."""
    protected = b64url(canonical_json({"alg": "EdDSA", "kid": key.did, "typ": "JOSE", **(header or {})}))
    signing_input = protected + "." + b64url(canonical_json(payload))
    return {"protected": protected, "signature": b64url(key.sign(signing_input.encode("ascii")))}


def detached_verify(payload: Any, sig: dict) -> str:
    """Verify a detached JWS and return the signer's DID."""
    header = loads(b64url_decode(sig["protected"]))
    if header.get("alg") != "EdDSA":
        raise SignatureError("only EdDSA is accepted")
    kid = header.get("kid", "")
    signing_input = sig["protected"] + "." + b64url(canonical_json(payload))
    if not verify_bytes(kid, signing_input.encode("ascii"), b64url_decode(sig["signature"])):
        raise SignatureError("bad agent card signature")
    return kid
