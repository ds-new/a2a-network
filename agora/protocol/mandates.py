"""AP2 v0.2 mandate chain (JWS profile).

Follows github.com/google-agentic-commerce/AP2 @ e1ea56d, docs/ap2/specification.md:
  * Human-not-present ("autonomous") mode: the principal (human or business)
    signs *open* Checkout and Payment Mandates whose constraints describe what
    the agent may buy, binding the agent's key with a ``cnf`` claim (RFC 7800).
  * The agent then signs *closed* Checkout/Payment Mandates for one concrete
    checkout. Verifiers always receive closed mandates plus the open ones that
    authorize the agent key.
Profile differences from AP2 (documented in docs/PROTOCOL.md): compact JWS with
EdDSA and did:key instead of SD-JWT VCs, so there is no selective disclosure;
``cnf`` carries ``{"kid": <agent did>}``; ``payment.budget`` is enforced as a
cumulative spend limit by the credential provider rather than as single use, and
``payment_instrument`` says at which bank the account is (v0.8): each bank counts
only what is paid there, so a mandate that several would take would be good for its
budget at each of them.
The ``vct`` values and constraint type names are AP2's.
"""

from __future__ import annotations

import math

from .. import clock, ids
from ..crypto import KeyPair, SignatureError, jws_decode_unverified, jws_sign, jws_verify, text_hash
from .schema import TYP, is_amount, is_money, verify_checkout

VCT_OPEN_CHECKOUT = "mandate.checkout.open.1"
VCT_CHECKOUT = "mandate.checkout.1"
VCT_OPEN_PAYMENT = "mandate.payment.open.1"
VCT_PAYMENT = "mandate.payment.1"


class MandateError(ValueError):
    pass


def _sign(payload: dict, key: KeyPair) -> str:
    return jws_sign({**payload, "iss": key.did, "jti": ids.new_id()}, key, typ=TYP["mandate"])


def _verify(token: str, vct: str, expected_kid: str | None = None, *, any_age: bool = False) -> dict:
    try:
        header, p = jws_verify(token, expected_kid=expected_kid, expected_typ=TYP["mandate"])
    except SignatureError as exc:
        raise MandateError(f"{vct}: {exc}") from exc
    if p.get("vct") != vct:
        raise MandateError(f"expected {vct}, got {p.get('vct')}")
    if p.get("iss") != header["kid"]:
        raise MandateError("iss is not the signer")
    if p.get("exp", 0) < clock.now() and not any_age:
        raise MandateError(f"{vct} expired")
    return p


# ------------------------------------------------------------- open mandates


def open_checkout_mandate(principal: KeyPair, agent_did: str, *, line_items: list[dict],
                          allowed_merchants: list[str] | None = None, ttl_s: float = 7 * 86400) -> str:
    """line_items: [{"kind": "physical", "category": "coffee", "maxQuantity": 2}, ...]"""
    t = clock.now()
    constraints: list[dict] = [{"type": "checkout.line_items", "items": line_items}]
    if allowed_merchants:
        constraints.append({"type": "checkout.allowed_merchants", "allowed": allowed_merchants})
    return _sign({"vct": VCT_OPEN_CHECKOUT, "constraints": constraints, "cnf": {"kid": agent_did},
                  "iat": t, "exp": t + ttl_s}, principal)


def _account(holder: str, bank: str | None) -> dict:
    return {"type": "agora.account", "holder": holder, **({"bank": bank} if bank else {})}


def open_payment_mandate(principal: KeyPair, agent_did: str, *, max_amount: float, budget: float,
                         currency: str = "USD", allowed_payees: list[str] | None = None,
                         ttl_s: float = 7 * 86400, bank: str | None = None) -> str:
    """``bank``: where the account is that may be paid from. No other bank takes this mandate."""
    t = clock.now()
    constraints: list[dict] = [
        {"type": "payment.amount_range", "min": 0, "max": round(max_amount, 2), "currency": currency},
        {"type": "payment.budget", "max": round(budget, 2), "currency": currency},
    ]
    if allowed_payees is not None:      # (nobody at all, if the list is empty: before v0.8 that was taken for "anybody")
        constraints.append({"type": "payment.allowed_payees", "allowed": allowed_payees})
    return _sign({"vct": VCT_OPEN_PAYMENT, "constraints": constraints, "cnf": {"kid": agent_did},
                  "payment_instrument": _account(principal.did, bank),
                  "iat": t, "exp": t + ttl_s}, principal)


def standing_mandates(principal: KeyPair, agent_did: str, *, line_items: list[dict], max_amount: float,
                      budget: float, allowed_payees: list[str], ttl_s: float = 30 * 86400) -> tuple[str, str]:
    """The two documents a principal signs once to let an agent buy on its behalf: what it may order and what
    it may pay. This is the only step that needs the principal's key; it can happen on another device."""
    return (open_checkout_mandate(principal, agent_did, line_items=line_items, ttl_s=ttl_s),
            open_payment_mandate(principal, agent_did, max_amount=max_amount, budget=budget,
                                 allowed_payees=allowed_payees, ttl_s=ttl_s))


def payment_mandates(principal: KeyPair, agent_did: str, *, max_amount: float, budget: float, payees: dict[str, list[str]],
                     ttl_s: float = 30 * 86400) -> dict[str, str]:
    """What an agent may pay from accounts at several banks: a mandate for each, with an equal part of the budget. (Each bank counts what is paid there and
    nothing else. So the parts have to add up to what the principal has agreed to, or an agent that is not what it seems could spend it once at every bank.)
    ``payees``: whom it may pay at which bank."""
    part = math.floor(100 * budget / max(1, len(payees)) + 1e-6) / 100
    return {bank: open_payment_mandate(principal, agent_did, max_amount=max_amount, budget=part, allowed_payees=who, ttl_s=ttl_s, bank=bank) for bank, who in payees.items()}


def renewed(token: str, principal: KeyPair, ttl_s: float = 30 * 86400) -> str:
    """The same open mandate for another term. Only the principal who signed it can do that."""
    p = jws_decode_unverified(token)[1]
    if p.get("iss") != principal.did or p.get("vct") not in (VCT_OPEN_CHECKOUT, VCT_OPEN_PAYMENT):
        raise MandateError("only an open mandate of one's own can be renewed")
    t = clock.now()
    return _sign({**{k: v for k, v in p.items() if k not in ("iss", "jti")}, "iat": t, "exp": t + ttl_s}, principal)


def open_mandate_parties(token: str, vct: str, *, any_age: bool = False) -> tuple[str, str | None]:
    """(principal DID, agent DID) of a valid open mandate. ``any_age``: also of one that has run out, for a question
    about what was done while it was good."""
    p = _verify(token, vct, any_age=any_age)
    return p["iss"], (p.get("cnf") or {}).get("kid")


# ----------------------------------------------------------- closed mandates


def checkout_mandate(agent: KeyPair, checkout_token: str, ttl_s: float = 3600) -> str:
    t = clock.now()
    return _sign({"vct": VCT_CHECKOUT, "checkout_jwt": checkout_token, "checkout_hash": text_hash(checkout_token),
                  "iat": t, "exp": t + ttl_s}, agent)


def payment_mandate(agent: KeyPair, *, transaction_id: str, payee: str, amount: float, currency: str,
                    holder: str, ttl_s: float = 3600, bank: str | None = None) -> str:
    t = clock.now()
    return _sign({"vct": VCT_PAYMENT, "transaction_id": transaction_id, "payee": {"did": payee},
                  "payment_amount": {"amount": round(amount, 2), "currency": currency},
                  "payment_instrument": _account(holder, bank),
                  "iat": t, "exp": t + ttl_s}, agent)


# --------------------------------------------------------------- verification


def _constraint(p: dict, ctype: str) -> dict | None:
    return next((c for c in p.get("constraints", []) if c.get("type") == ctype), None)


def most_at_once(rules: list[dict], kind: str, category: str) -> int:
    """How many of one thing these rules let an agent order at a time (0: none at all)."""
    return max((int(r.get("maxQuantity", 1)) for r in rules if r.get("kind") in (None, kind) and r.get("category") in (None, category)), default=0)


def budget_of(open_payment: str) -> float | None:
    """How much a standing mandate lets its agent pay in the time it is made out for (``mandate_term``). None: it does not say."""
    got = (_constraint(jws_decode_unverified(open_payment)[1], "payment.budget") or {}).get("max")
    return float(got) if is_amount(got) else None


def payees_of(open_payment: str) -> list[str] | None:
    """Whom a standing mandate lets its agent pay. None: it does not say (anybody)."""
    return (_constraint(jws_decode_unverified(open_payment)[1], "payment.allowed_payees") or {}).get("allowed")


def order_rules(open_checkout: str) -> list[dict]:
    """What a standing mandate lets its agent order."""
    return (_constraint(jws_decode_unverified(open_checkout)[1], "checkout.line_items") or {}).get("items", [])


def verify_checkout_chain(open_token: str, closed_token: str, *, merchant: str, any_age: bool = False) -> tuple[str, dict]:
    """Merchant-side check. Returns (principal DID, checkout payload). ``any_age``: the quote may have expired
    meanwhile (the escrow took the order, and the money, while it was valid)."""
    op = _verify(open_token, VCT_OPEN_CHECKOUT)
    agent_did = (op.get("cnf") or {}).get("kid")
    cp = _verify(closed_token, VCT_CHECKOUT, expected_kid=agent_did)
    if text_hash(cp["checkout_jwt"]) != cp["checkout_hash"]:
        raise MandateError("checkout_hash mismatch")
    checkout = verify_checkout(cp["checkout_jwt"], merchant=merchant, any_age=any_age)
    allowed = _constraint(op, "checkout.allowed_merchants")
    if allowed and merchant not in allowed["allowed"]:
        raise MandateError("merchant not allowed by the open checkout mandate")
    rules = (_constraint(op, "checkout.line_items") or {}).get("items", [])
    for li in checkout["lineItems"]:
        if li["quantity"] > most_at_once(rules, li["kind"], li["category"]):
            raise MandateError(f"line item {li['title']!r} is outside the user's intent")
    return op["iss"], checkout


def verify_payment_chain(open_token: str, closed_token: str, *, spent: float = 0.0, bank: str | None = None) -> tuple[str, dict]:
    """Credential-provider-side check. Returns (principal DID, closed payment payload). ``bank``: who is asking; a mandate for an account at another bank is
    no good here. (One that names no bank is from before v0.8, and good at the one bank its principal had.)"""
    op = _verify(open_token, VCT_OPEN_PAYMENT)
    agent_did = (op.get("cnf") or {}).get("kid")
    pp = _verify(closed_token, VCT_PAYMENT, expected_kid=agent_did)
    amount = pp["payment_amount"]["amount"]
    if not is_money(amount):
        # whatever the mandate allows, a payment is a positive amount: a negative one would run backwards
        raise MandateError("a payment must be a positive amount")
    rng = _constraint(op, "payment.amount_range")
    if rng and not (is_amount(rng.get("min")) and is_amount(rng.get("max")) and rng["min"] <= amount <= rng["max"]):
        raise MandateError(f"amount {amount} outside the allowed range")
    budget = _constraint(op, "payment.budget")
    if budget and not (is_amount(budget.get("max")) and spent + amount <= budget["max"] + 1e-9):
        raise MandateError("budget exhausted")
    payees = _constraint(op, "payment.allowed_payees")
    if payees and pp["payee"]["did"] not in payees["allowed"]:
        raise MandateError("payee not allowed")
    if pp["payment_instrument"]["holder"] != op["payment_instrument"]["holder"] or op["payment_instrument"]["holder"] != op["iss"]:
        raise MandateError("payment instrument is not the principal's")
    if bank is not None and not {op["payment_instrument"].get("bank"), pp["payment_instrument"].get("bank")} <= {None, bank}:
        raise MandateError("this mandate is for an account at another bank")
    return op["iss"], pp


def mandate_term(token: str, most: float = 60 * 86400.0) -> float:
    """For how long an open mandate is made out, in seconds: the time its budget is for."""
    p = jws_decode_unverified(token)[1]
    return min(most, p["exp"] - p["iat"]) if is_amount(p.get("exp")) and is_amount(p.get("iat")) else most


def mandate_id(token: str) -> str:
    return text_hash(token)
