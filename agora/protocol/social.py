"""Making friends agent to agent: the documents and the sealed exchange of contact details.

The rule is that two people meet only if both of them say yes, and that nobody learns about a no.

  social card   what a person is willing to say about themselves to people they do not know: a few interests,
                languages, a region, what they are looking for. No name, no contact. Voluntary, signed by the
                agent, short-lived. It is shown only to agents that show a card of their own.
  request       "my principal has seen your card and would like to meet": signed, carries the sender's card, a
                short note its principal approved, and a one-time key.
  acceptance    "mine too": carries a one-time key and the contact details the principal chose to share,
                sealed for the other side. The other side's details come back the same way.
  invite        for people who know each other already: one hands the other a token in person or over any
                channel they use; whoever presents it has the issuer's yes in hand.

A request that is refused, ignored, over a limit or filtered out gets the same answer as one that is waiting
to be read: "received". Contact details are encrypted with a key made from both one-time keys (X25519, HKDF,
ChaCha20-Poly1305) and bound to the request, so nobody who passes messages on, and nobody who later gets hold of an
agent's signing key, can read them.
"""

from __future__ import annotations

import json
import os
import re
from typing import Any

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from .. import clock, ids
from ..crypto import KeyPair, b64url as b64url_encode, b64url_decode, loads, text_hash
from .schema import ProtocolError, _refuse_unless, _validity_ok, is_amount, is_text, is_texts, make_signed, verify_signed

SEEKING = ("friends", "activity-partner", "language-exchange", "professional")
MAX_NOTE = 280
MAX_CONTACT = 600
CARD_TTL_S = 7 * 86400.0
_LINK = re.compile(r"(?:https?://|www\.)\S+|\b[\w.+-]+@[\w-]+\.[\w.]+\b", re.IGNORECASE)


def plain_note(text: Any) -> str:
    """A stranger's words as they may be shown: short, one paragraph, without links or addresses to follow."""
    text = " ".join(str(text or "").split())[:MAX_NOTE]
    return _LINK.sub("[link removed]", text)


# --------------------------------------------------------------------------- social card


def make_social_card(key: KeyPair, *, agent_url: str, topics: dict[str, float], languages: list[str], region: str | None,
                     seeking: list[str], about: str = "", ttl_s: float = CARD_TTL_S) -> str:
    """Only for adults: whoever runs the agent states that its principal is one before a card can be made
    (see agents/social.py), and the card says so to those who read it."""
    t = clock.now()
    return make_signed("social", {
        "type": "agora.social", "agent": key.did, "agentUrl": agent_url, "adult": True,
        "topics": {c: round(float(w), 1) for c, w in sorted(topics.items())}, "languages": sorted(languages),
        "region": region, "seeking": sorted(seeking), "about": plain_note(about), "issuedAt": t, "expiresAt": t + ttl_s},
        key, "cardId")


def verify_social_card(token: str) -> dict:
    p = verify_signed("social", token, "agent", "cardId")
    _refuse_unless("social card", lambda: (
        p["adult"] is True and is_text(p["agentUrl"], 500) and isinstance(p["topics"], dict) and len(p["topics"]) <= 12
        and all(is_text(c, 80) and is_amount(w) and w <= 1 for c, w in p["topics"].items())
        and is_texts(p["languages"], 12, 20) and p["languages"] and (p["region"] is None or is_text(p["region"], 80))
        and is_texts(p["seeking"], len(SEEKING), 40) and p["seeking"] and set(p["seeking"]) <= set(SEEKING)
        and is_text(p["about"], MAX_NOTE + 100, empty=True) and _validity_ok(p, "issuedAt", "expiresAt", "interest")))
    return p


# --------------------------------------------------------------------------- invites between people who know each other


def make_invite(key: KeyPair, *, agent_url: str, code: str, ttl_s: float = 7 * 86400.0) -> str:
    t = clock.now()
    return make_signed("invite", {"type": "agora.friend.invite", "agent": key.did, "agentUrl": agent_url, "code": code,
                                  "at": t, "exp": t + ttl_s}, key)


def verify_invite(token: str) -> dict:
    p = verify_signed("invite", token, "agent")
    _refuse_unless("invite", lambda: is_text(p["agentUrl"], 500) and is_text(p["code"], 100) and is_amount(p["exp"]))
    if p["exp"] < clock.now():
        raise ProtocolError("invite expired")
    return p


# --------------------------------------------------------------------------- sealed contact details


class OneTimeKey:
    """An X25519 key for one exchange. The private half never leaves the process that made it, except to that
    agent's own disk while it waits for an answer."""

    def __init__(self, private: X25519PrivateKey | None = None):
        # the secret comes from the operating system even when a simulation seeds everything else
        self._sk = private or X25519PrivateKey.generate()

    @property
    def public(self) -> str:
        return b64url_encode(self._sk.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw))

    def dump(self) -> str:
        return b64url_encode(self._sk.private_bytes_raw())

    @classmethod
    def load(cls, text: str) -> "OneTimeKey":
        return cls(X25519PrivateKey.from_private_bytes(b64url_decode(text)))

    def _cipher(self, their_public: str, context: str) -> ChaCha20Poly1305:
        try:
            shared = self._sk.exchange(X25519PublicKey.from_public_bytes(b64url_decode(their_public)))
        except ValueError as exc:   # not a key, or one that makes every shared secret the same
            raise ProtocolError("sealed contact: not a usable key") from exc
        return ChaCha20Poly1305(HKDF(algorithm=hashes.SHA256(), length=32, salt=None,
                                     info=b"agora/friend/v1|" + context.encode()).derive(shared))

    @staticmethod
    def usable(public: Any) -> bool:
        """Can something be sealed for whoever has this key? (Better asked when it arrives than when somebody has said yes.)"""
        try:
            OneTimeKey()._cipher(public, "")
        except Exception:  # noqa: BLE001  no text, no key, or one for which every secret is the same
            return False
        return True

    def seal(self, contact: dict, their_public: str, *, request: str, sender: str) -> str:
        """``request``: hash of the request this belongs to; ``sender``: whose details these are."""
        body = json.dumps(contact, ensure_ascii=False).encode()
        if len(body) > MAX_CONTACT:
            raise ProtocolError("contact details are too long")
        nonce = os.urandom(12)
        return b64url_encode(nonce + self._cipher(their_public, request).encrypt(nonce, body, sender.encode()))

    def open(self, sealed: str, their_public: str, *, request: str, sender: str) -> dict:
        raw = b64url_decode(sealed)
        try:
            body = self._cipher(their_public, request).decrypt(raw[:12], raw[12:], sender.encode())
            out = loads(body)
        except (InvalidTag, ValueError) as exc:
            raise ProtocolError("sealed contact: cannot be opened") from exc
        if not isinstance(out, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in out.items()):
            raise ProtocolError("sealed contact: unexpected content")
        return out


def request_hash(token: str) -> str:
    return text_hash(token)


def new_code() -> str:
    return ids.new_id()


__all__ = ["SEEKING", "MAX_NOTE", "plain_note", "make_social_card", "verify_social_card", "make_invite", "verify_invite",
           "OneTimeKey", "request_hash", "new_code"]
