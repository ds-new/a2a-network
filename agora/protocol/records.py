"""Records issued after a deal: payment receipts, deliveries, content deliveries,
settlements, reviews and moderation labels. Each is signed by the party that
attests to it, so any agent can verify the history without trusting a platform."""

from __future__ import annotations

from .. import clock, ids
from ..crypto import KeyPair, text_hash
from .schema import (MAX_CHECKOUT, ProtocolError, _refuse_unless, _validity_ok, check_checkout, is_amount, is_count, is_text,
                     make_signed, verify_checkout, verify_signed)

# -------------------------------------------------------------- instructions


def sign_instruction(key: KeyPair, payload: dict) -> str:
    """A signed command (release, dispute, ship-order, return-order, transfer-order, follow).

    Economically meaningful requests are signed objects, so an agent can act on
    them without trusting the transport or holding sessions."""
    return make_signed("instruction", {**payload, "by": key.did, "at": clock.now(), "nonce": ids.new_id()}, key)


def verify_instruction(token: str, expected_type: str, max_age_s: float = 3600) -> dict:
    if not is_text(token, 64_000):
        raise ProtocolError("this is no instruction")
    p = verify_signed("instruction", token, "by")
    if p.get("type") != expected_type:
        raise ProtocolError(f"expected {expected_type}, got {p.get('type')}")
    age = clock.now() - p["at"]
    if age > max_age_s:
        raise ProtocolError("instruction too old")
    if age < -300:
        # dated in the future, it would stay "young" long after its nonce has been forgotten, and could be replayed
        raise ProtocolError("instruction dated in the future")
    return p


# ------------------------------------------------------------------ payments


def make_payment_receipt(bank: KeyPair, *, transaction_id: str, payer: str, payee: str, amount: float,
                         currency: str, reference: str) -> str:
    return make_signed("payment_receipt", {
        "type": "agora.payment-receipt", "bank": bank.did, "transactionId": transaction_id, "payer": payer,
        "payee": payee, "amount": round(amount, 2), "currency": currency, "reference": reference,
        "at": clock.now()}, bank)


def verify_payment_receipt(token: str, bank: str | None = None) -> dict:
    p = verify_signed("payment_receipt", token, "bank")
    if bank is not None and p["bank"] != bank:
        raise ProtocolError("receipt from an unexpected bank")
    return p


# ---------------------------------------------------------------- deliveries


def make_delivery(carrier: KeyPair, *, checkout_hash: str, merchant: str, buyer: str, status: str,
                  region: str | None) -> str:
    return make_signed("delivery", {
        "type": "agora.delivery", "carrier": carrier.did, "shipmentId": ids.new_id(),
        "checkoutHash": checkout_hash, "merchant": merchant, "buyer": buyer, "status": status,
        "region": region, "at": clock.now()}, carrier)


def verify_delivery(token: str) -> dict:
    return verify_signed("delivery", token, "carrier")


def make_content(producer: KeyPair, *, offer_id: str, content: str, buyer: str) -> str:
    """Producer-signed delivery of paid information: non-repudiable evidence of what was sent."""
    return make_signed("content", {
        "type": "agora.content", "producer": producer.did, "offerId": offer_id, "buyer": buyer,
        "content": content, "contentHash": text_hash(content), "at": clock.now()}, producer)


def verify_content(token: str) -> dict:
    p = verify_signed("content", token, "producer")
    if p["contentHash"] != text_hash(p["content"]):
        raise ProtocolError("content hash field is inconsistent")
    return p


# --------------------------------------------------------------- settlements

UNCONFIRMED = "delivered-unconfirmed"   # why an order was paid out whose buyer was silent after the delivery
# What a buyer says about something that was delivered and that it sends back (``said`` in the settlement, next to ``reason``, which is what the escrow has seen
# itself). A thing that is just what its offer said, and that its buyer does not want after all (its agent had read the request wrongly, say), is no
# fault of the seller's: before v0.7 it was counted as one, and in a market where most agents cannot read, half the honest sellers looked like cheats.
NOT_AS_DESCRIBED, NOT_WANTED = "not-as-described", "not-wanted"
NO_WORD = "the carrier cannot be asked just now"      # (how an escrow says that it will not decide before it has heard the carrier)


def make_settlement(escrow: KeyPair, *, escrow_id: str, checkout_token: str, status: str, reason: str,
                    splits: list[dict], fee: float, said: str | None = None) -> str:
    co = verify_checkout(checkout_token) if status == "pending" else verify_checkout_signature(checkout_token)
    return make_signed("settlement", {
        "type": "agora.settlement", "escrow": escrow.did, "escrowId": escrow_id,
        "checkoutHash": text_hash(checkout_token), "checkout": checkout_token,
        "merchant": co["merchant"], "buyer": co["buyer"], "offerIds": [li["offerId"] for li in co["lineItems"]],
        "kind": co["lineItems"][0]["kind"], "category": co["lineItems"][0]["category"],
        "amount": co["total"]["amount"], "currency": co["total"]["currency"], "status": status,
        "reason": reason, **({"said": said} if said else {}), "splits": splits, "escrowFee": round(fee, 2), "at": clock.now()}, escrow)


def not_wanted(settlement: dict) -> bool:
    """Did this buyer send back something that was as described? (By its own word; an escrow or a buyer from before v0.7 says nothing about that.)"""
    return settlement["status"] == "refunded" and settlement["reason"] == "returned" and settlement.get("said") == NOT_WANTED


def verify_checkout_signature(token: str) -> dict:
    """The checkout whatever its age (settlements and returns may happen after the quote expired). Its
    numbers are checked all the same: a checkout that does not add up settles nothing."""
    if not is_text(token, MAX_CHECKOUT):
        raise ProtocolError("this is no checkout")
    return check_checkout(verify_signed("checkout", token, "merchant"))


def verify_settlement(token: str) -> dict:
    p = verify_signed("settlement", token, "escrow")
    co = verify_checkout_signature(p["checkout"])
    if text_hash(p["checkout"]) != p["checkoutHash"] or co["merchant"] != p["merchant"] or co["buyer"] != p["buyer"]:
        raise ProtocolError("settlement does not match its checkout")
    if p["escrow"] != co["escrow"]:
        # the seller's checkout names the escrow that holds the money; nobody else can settle that order
        raise ProtocolError("settlement is not signed by the escrow the checkout names")
    items = co["lineItems"]
    _refuse_unless("settlement", lambda: (
        is_text(p["escrowId"], 100) and p["status"] in ("released", "refunded", "cancelled") and is_text(p["reason"], 200) and is_text(p.get("said", "-"), 40)
        and is_amount(p["at"]) and p["at"] <= clock.now() + 300 and is_amount(p["escrowFee"])
        and p["amount"] == co["total"]["amount"] and p["currency"] == co["total"]["currency"]
        and p["offerIds"] == [i["offerId"] for i in items] and (p["kind"], p["category"]) == (items[0]["kind"], items[0]["category"])
        and isinstance(p["splits"], list) and all(is_text(s["to"]) and is_amount(s["amount"]) and is_text(s["role"], 40)
                                                  for s in p["splits"])
        and sum(s["amount"] for s in p["splits"]) + p["escrowFee"] <= p["amount"] + 0.02))   # it cannot pay out more than came in
    return p


# ------------------------------------------------------------------- reviews


def make_review(buyer: KeyPair, *, settlement_token: str, rating: int, text: str = "") -> str:
    s = verify_settlement(settlement_token)
    if s["buyer"] != buyer.did:
        raise ProtocolError("only the buyer of a settled deal can review it")
    return make_signed("review", {
        "type": "agora.review", "reviewer": buyer.did, "subject": s["merchant"], "settlement": settlement_token,
        "offerIds": s["offerIds"], "rating": int(max(1, min(5, rating))), "text": text, "at": clock.now()},
        buyer, "reviewId")


def verify_review(token: str) -> dict:
    p = verify_signed("review", token, "reviewer", "reviewId")
    _refuse_unless("review", lambda: (is_count(p["rating"]) and p["rating"] <= 5 and is_amount(p["at"])
                                      and is_text(p.get("text", ""), 5000, empty=True)))
    s = verify_settlement(p["settlement"])
    if s["buyer"] != p["reviewer"] or s["merchant"] != p["subject"]:
        raise ProtocolError("review is not backed by the reviewer's own settlement")
    return p


# -------------------------------------------------------------------- labels


def make_label(labeler: KeyPair, *, subject: str, subject_type: str, label: str, severity: float,
               evidence: list[str], ttl_hours: float = 24 * 30) -> str:
    t = clock.now()
    return make_signed("label", {
        "type": "agora.label", "labeler": labeler.did, "subject": subject, "subjectType": subject_type,
        "label": label, "severity": round(float(severity), 3), "evidence": evidence[:10], "at": t,
        "exp": t + ttl_hours * 3600}, labeler, "labelId")


def verify_label(token: str) -> dict:
    p = verify_signed("label", token, "labeler", "labelId")
    _refuse_unless("label", lambda: (is_text(p["subject"]) and is_text(p["label"], 80) and is_amount(p["severity"])
                                     and p["severity"] <= 1 and _validity_ok(p, "at", "exp", "label")))
    return p


# ------------------------------------------------------------------- records


def make_record(escrow: KeyPair, sellers: dict[str, dict]) -> str:
    """What this escrow has settled for each of these sellers, in numbers. ``refunds`` are all orders that were paid back, and ``notWanted`` (since v0.7) those of them
    whose buyers said that the thing was as described.

    A buyer asks for it before it deals with a seller. The seller cannot leave out its refunds, and the
    buyer does not have to store everybody's purchases to notice them. Only as good as the escrow that
    signs it, which is an escrow the buyer already trusts with its money."""
    return make_signed("record", {"type": "agora.record", "escrow": escrow.did, "sellers": sellers, "at": clock.now()},
                       escrow)


def verify_record(token: str) -> dict:
    p = verify_signed("record", token, "escrow")
    _refuse_unless("record", lambda: (
        is_amount(p["at"]) and p["at"] <= clock.now() + 300 and isinstance(p["sellers"], dict) and len(p["sellers"]) <= 200
        and all(is_text(d) and is_count(r["sales"], 0) and is_count(r["buyers"], 0) and is_count(r["refunds"], 0)
                and is_count(r["complaints"], 0) and r["complaints"] <= r["buyers"] and r["buyers"] <= r["sales"] and is_amount(r["gmv"])
                and is_count(r.get("notWanted", 0), 0) and r.get("notWanted", 0) <= r["refunds"] for d, r in p["sellers"].items())))
    return p
