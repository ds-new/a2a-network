"""Signed protocol objects shared by every agent.

One Offer type covers both physical goods and information goods, so the same
propagation, ranking, negotiation, payment and reputation machinery serves
both. All objects are compact JWS tokens signed by the agent named inside
them; the ``*Id`` of an object is the content hash of its unsigned payload.

A2A carries these tokens in ``data`` parts:
``{"data": {"type": "agora.offer.push", "offer": "<jws>"}, "mediaType": "application/json"}``.
"""

from __future__ import annotations

import math
from typing import Any

from .. import clock, ids
from ..crypto import KeyPair, SeenGood, content_id, jws_sign, jws_verify, text_hash

__all__ = [
    "EXT_MARKET", "EXT_MANDATES", "EXT_GOSSIP", "AGORA_EXTENSIONS", "PHYSICAL", "INFORMATION", "TYP",
    "ProtocolError", "make_offer", "verify_offer", "make_endorsement", "verify_endorsement",
    "endorsement_chain", "make_intent", "verify_intent", "make_checkout", "verify_checkout",
    "checkout_hash", "make_signed", "verify_signed", "referral_splits", "EXT_AGENTNET", "REASONS", "DISCLOSURE",
    "make_interest_card", "verify_interest_card", "card_price_cap", "GROUNDS", "make_feedback", "verify_feedback",
    "make_capability_card", "verify_capability_card", "ABOUT_FIELDS",
]

# A2A extension URIs declared in Agent Cards (URNs: this prototype owns no domain).
EXT_MARKET = "urn:agora:ext:market:v1"          # offers, intents, endorsements, negotiation, fulfilment
EXT_MANDATES = "urn:agora:ext:ap2-mandates:v0.2"  # AP2 v0.2 mandate chain, JWS profile
EXT_GOSSIP = "urn:agora:ext:gossip:v1"          # peer exchange of cards and signed objects
EXT_AGENTNET = "urn:agora:ext:agent-network:v1"  # interest cards, proposals, feedback, queries, recommendations
AGORA_EXTENSIONS = [EXT_MARKET, EXT_MANDATES, EXT_GOSSIP, EXT_AGENTNET]

# Why an agent turned something down (sent back to the producer so it can target better)
REASONS = ("need-match", "relevant", "off-topic", "disliked-category", "too-expensive", "low-trust", "unsafe",
           "attention-budget", "duplicate", "rate-limit", "blocked", "not-shippable", "unsolicited", "min-quantity",
           "need-closed")
# On what grounds a producer may approach an agent that did not ask it anything: something that agent signed
# itself. "card": its interest card lists the category; "intent": it broadcast this need; "follow": it
# subscribed to this producer. The producer hands the card or the intent back with the proposal, so the
# receiver checks its own signature and needs to remember nothing.
GROUNDS = ("card", "intent", "follow")
DISCLOSURE = ("public", "subscribers", "private")

PHYSICAL = "physical"
INFORMATION = "information"

TYP = {
    "offer": "agora.offer+jws",
    "endorsement": "agora.endorsement+jws",
    "intent": "agora.intent+jws",
    "checkout": "agora.checkout+jws",
    "settlement": "agora.settlement+jws",
    "review": "agora.review+jws",
    "label": "agora.label+jws",
    "delivery": "agora.delivery+jws",
    "payment_receipt": "agora.payment-receipt+jws",
    "content": "agora.content+jws",
    "mandate": "ap2.mandate+jws",
    "instruction": "agora.instruction+jws",  # signed commands: release, dispute, ship, return, transfer
    "interest": "agora.interest+jws",        # what an agent is willing to receive, at a disclosure level it picks
    "feedback": "agora.feedback+jws",        # accept/reject decision on a proposal, with reasons
    "capability": "agora.capability+jws",    # what an agent can supply (standing supply; the mirror of an interest card)
    "record": "agora.record+jws",            # an escrow's summary of what it settled for some sellers
    "social": "agora.social+jws",            # what someone says about themselves to people they do not know (protocol/social.py)
    "invite": "agora.invite+jws",            # a friendship offered to whoever presents this
}

MAX_ENDORSEMENT_DEPTH = 6
# An information offer may be *about* someone else's goods (a test report). ``settlement`` is the
# escrow settlement of the author's own purchase from the reviewed producer: proof it bought what it rates.
ABOUT_FIELDS = ("offerId", "producer", "category", "score", "settlement")


MAX_REFERRAL_BPS = 5000        # a seller can promise at most half the price to those who pass an offer on
MAX_CHECKOUT_TTL_S = 2 * 3600  # a quote is good for an hour; one that claims to be good for days is refused
MAX_CLOCK_SKEW_S = 300
MAX_QUANTITY = 1_000_000       # units in one order line; beyond this the arithmetic of a total stops being exact
MAX_TTL_S = {"offer": 90 * 86400, "intent": 7 * 86400, "interest": 7 * 86400, "capability": 7 * 86400,
             "label": 366 * 86400}   # nothing announced to the network stays valid for ever
MAX_CARD_CATEGORIES = 24
MAX_LEAD_DAYS = 30             # what is made when it is ordered: so long at most, for the buyer's money waits with the escrow until it comes


class ProtocolError(ValueError):
    pass


MAX_AMOUNT = 1e12


def is_amount(x: Any, *, positive: bool = False) -> bool:
    """A number that can be money or a price: not negative (and above zero when ``positive``), and small enough to be
    exact to the cent when it is added up.

    Everything signed is checked with this before it is used in arithmetic. A negative amount moved
    "from A to B" is a payment from B to A; a referral rate of 580% pays out more than came in."""
    return (isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and x <= MAX_AMOUNT
            and (x > 0 if positive else x >= 0))


def is_money(x: Any) -> bool:
    """An amount that can change hands: positive, and a whole number of cents. Half a cent that one side rounds up and
    the other does not is money made out of nothing, and can be made as often as one likes."""
    return is_amount(x, positive=True) and x >= 0.01 - 1e-9 and abs(x - round(x, 2)) <= 1e-9 * max(1.0, x)


def is_count(x: Any, least: int = 1) -> bool:
    return isinstance(x, int) and not isinstance(x, bool) and x >= least


def is_text(x: Any, most: int = 200, *, empty: bool = False) -> bool:
    return isinstance(x, str) and len(x) <= most and (empty or bool(x))


def is_texts(x: Any, most: int = 50, each: int = 200) -> bool:
    return isinstance(x, list) and len(x) <= most and all(is_text(t, each) for t in x)


def is_did(x: Any) -> bool:
    """The name of an agent or of an account."""
    return is_text(x, 200) and x.startswith("did:")


def _validity_ok(p: dict, issued: str, expires: str, kind: str) -> bool:
    """Dates are numbers, in order, not ahead of the clock and not further apart than this kind may live."""
    a, b = p.get(issued), p.get(expires)
    return (is_amount(a) and is_amount(b) and a <= b <= a + MAX_TTL_S[kind] + 1 and a <= clock.now() + MAX_CLOCK_SKEW_S)


def _refuse_unless(kind: str, ok) -> None:
    """Everything an agent reads was written by another one. A signature says who wrote it, not that it makes
    sense, and one field of the wrong type used in a comparison would end the reader's whole tick, every
    tick, for as long as the object lives. So every kind has its fields checked where it is verified."""
    try:
        good = bool(ok())
    except (ArithmeticError, TypeError, KeyError, AttributeError, ValueError):
        good = False
    if not good:
        raise ProtocolError(f"{kind}: a field is missing, of the wrong type or out of range")


def _lead_ok(shipping: dict) -> bool:
    """How long it takes to make what is made when it is ordered: whole days, and nobody's money waits longer than ``MAX_LEAD_DAYS`` for that."""
    return "leadDays" not in shipping or is_count(shipping["leadDays"], 0) and shipping["leadDays"] <= MAX_LEAD_DAYS


def _referral_ok(ref: Any, with_depth: bool) -> bool:
    return (isinstance(ref, dict) and is_count(ref.get("bps"), 0) and ref["bps"] <= MAX_REFERRAL_BPS
            and (not with_depth or (is_count(ref.get("maxDepth"), 0) and ref["maxDepth"] <= MAX_ENDORSEMENT_DEPTH)))


def check_offer(p: dict) -> dict:
    """The numbers in an offer make sense (a signature says who wrote them, not that they are sane)."""
    price = p.get("price")
    try:
        bad = (not isinstance(price, dict) or not is_amount(price.get("amount")) or not isinstance(price.get("currency"), str)
               or not _referral_ok(p.get("referral"), True)
               or p.get("kind") not in (PHYSICAL, INFORMATION)
               or (p["kind"] == PHYSICAL and not is_count(p.get("inventory"), 0))
               or ("minQuantity" in p and (not is_count(p["minQuantity"]) or p["minQuantity"] > MAX_QUANTITY))
               or not _validity_ok(p, "createdAt", "expiresAt", "offer")
               or not is_text(p.get("producerUrl"), 500) or not is_text(p.get("category"), 80)
               or not is_text(p.get("title"), 300) or not is_text(p.get("description"), 20_000, empty=True)
               or ("for" in p and not is_text(p["for"], 200)) or ("insteadOf" in p and not is_text(p["insteadOf"], 100))
               or not is_texts(p.get("tags"), 30, 80) or ("sku" in p and not is_text(p["sku"], 200))
               or (p["kind"] == PHYSICAL and (not is_texts(p["shipping"]["regions"], 300, 80) or not _lead_ok(p["shipping"])))
               or (p["kind"] == INFORMATION and price["amount"] > 0 and not is_text(p.get("contentHash"), 100))
               or ("about" in p and not (is_text(p["about"].get("producer")) and is_text(p["about"].get("category"), 80)
                                         and is_amount(p["about"].get("score")) and p["about"]["score"] <= 1)))
    except (ArithmeticError, TypeError, KeyError, AttributeError):
        bad = True
    if bad:
        raise ProtocolError("offer: a price, quantity, referral rate or date is out of range")
    return p


def check_checkout(p: dict) -> dict:
    """The numbers in a checkout make sense and add up: quantities are whole and at least one, prices are
    not negative, the total is what the lines and the shipping fee come to, the referral rate is within
    the limit, and it does not claim to be valid for longer than a quote can be."""
    items, total, ref = p.get("lineItems"), p.get("total"), p.get("referral")
    ship = p.get("shipping")
    fee = ship.get("fee", 0.0) if isinstance(ship, dict) else 0.0
    try:
        bad = (not isinstance(items, list) or not items or not isinstance(total, dict) or not isinstance(ref, dict)
               or not (ship is None or (isinstance(ship, dict) and isinstance(ship.get("carrier", ""), (str, type(None))) and _lead_ok(ship)))
               or any(not isinstance(i, dict) or not is_count(i.get("quantity")) or i["quantity"] > MAX_QUANTITY
                      or not is_amount(i.get("unitPrice")) or i.get("kind") not in (PHYSICAL, INFORMATION) for i in items)
               or not is_money(total.get("amount")) or not isinstance(total.get("currency"), str)
               or not is_amount(fee)
               or abs(sum(i["unitPrice"] * i["quantity"] for i in items) + fee - total["amount"]) > 0.005 * len(items) + 0.005
               or not _referral_ok(ref, False) or not isinstance(ref.get("chain"), list)
               or len(ref["chain"]) > MAX_ENDORSEMENT_DEPTH or not all(is_did(d) for d in ref["chain"])
               or not (p.get("payTo") is None or is_did(p["payTo"])) or not is_did(p.get("escrow"))
               or not is_amount(p.get("iat")) or not is_amount(p.get("exp"))
               or not 0 < p["exp"] - p["iat"] <= MAX_CHECKOUT_TTL_S)
    except (ArithmeticError, TypeError, KeyError, AttributeError):   # numbers too large to add up are not numbers we take
        bad = True
    if bad:
        raise ProtocolError("checkout: a quantity, price, total, referral rate, date or account is out of range")
    return p


def _with_id(payload: dict, id_field: str) -> dict:
    payload = {k: v for k, v in payload.items() if k != id_field}
    return {**payload, id_field: content_id(payload)}


def _check_id(payload: dict, id_field: str) -> None:
    body = {k: v for k, v in payload.items() if k != id_field}
    if payload.get(id_field) != content_id(body):
        raise ProtocolError(f"{id_field} does not match content")


def make_signed(kind: str, payload: dict, key: KeyPair, id_field: str | None = None) -> str:
    if id_field:
        payload = _with_id(payload, id_field)
    return jws_sign(payload, key, typ=TYP[kind])


_ids_checked = SeenGood()   # tokens whose content id was found to match (as with signatures: only successes)


def verify_signed(kind: str, token: str, signer_field: str, id_field: str | None = None) -> dict:
    header, payload = jws_verify(token, expected_typ=TYP[kind])
    if payload.get(signer_field) != header["kid"]:
        raise ProtocolError(f"{kind}: {signer_field} is not the signer")
    if id_field:
        digest = SeenGood.digest(token)   # the kind, and with it the id field, is part of the signed token
        if digest not in _ids_checked:
            _check_id(payload, id_field)
            _ids_checked.add(digest)
    return payload


# --------------------------------------------------------------------------- #
# Offer: a unit of supply, physical or informational
# --------------------------------------------------------------------------- #


def make_offer(
    key: KeyPair,
    *,
    producer_url: str,
    kind: str,
    title: str,
    description: str,
    category: str,
    tags: list[str] | None = None,
    price: float = 0.0,
    currency: str = "USD",
    inventory: int | None = None,
    ship_regions: list[str] | None = None,
    ship_days: int | None = None,
    content: str | None = None,
    paid_content: str | None = None,
    teaser: str | None = None,
    license: str | None = None,
    referral_bps: int = 0,
    referral_depth: int = 3,
    reply_to: str | None = None,
    ttl_hours: float = 48.0,
    sku: str | None = None,
    min_quantity: int = 1,
    about: dict | None = None,
    trade: bool = False,
    for_agent: str | None = None,
    instead_of: str | None = None,
    lead_days: int = 0,
    after: float | None = None,
) -> tuple[str, dict]:
    """``lead_days``: goods that are not there yet and are made when somebody orders them: that takes so many days more. (Then ``inventory`` says how many can be ordered.)
    ``after``: the date of the offer that this one takes the place of. It is dated later than that in any case: of two with one date nobody could say which holds."""
    if kind not in (PHYSICAL, INFORMATION):
        raise ProtocolError(f"unknown kind {kind!r}")
    if kind == PHYSICAL and (inventory is None or not ship_regions):
        raise ProtocolError("physical offers need inventory and ship_regions")
    if kind == INFORMATION and price > 0 and paid_content is None:
        raise ProtocolError("paid information needs paid_content to commit to its hash")
    t = clock.now() if after is None else max(clock.now(), round(after + 0.001, 3))
    payload: dict[str, Any] = {
        "type": "agora.offer", "v": 1, "producer": key.did, "producerUrl": producer_url, "kind": kind,
        "title": title, "description": description, "category": category, "tags": list(tags or []),
        "price": {"amount": round(float(price), 2), "currency": currency},
        "referral": {"bps": int(referral_bps), "maxDepth": int(referral_depth)},
        "createdAt": t, "expiresAt": t + ttl_hours * 3600,
    }
    if sku:
        payload["sku"] = sku
    if int(min_quantity) > 1:  # wholesale: sold in lots, not to someone who wants one
        payload["minQuantity"] = int(min_quantity)
    if trade:  # an input for someone's production (raw material, a dataset): of no interest to end users
        payload["trade"] = True
    if about is not None:
        if kind != INFORMATION:
            raise ProtocolError("only information offers can be about another offer")
        unknown = set(about) - set(ABOUT_FIELDS)
        if unknown or not {"producer", "category", "score"} <= set(about):
            raise ProtocolError(f"about needs producer, category, score; unknown fields {sorted(unknown)}")
        payload["about"] = {**about, "score": round(float(about["score"]), 3)}
    if kind == PHYSICAL:
        payload["inventory"] = int(inventory)  # type: ignore[arg-type]
        payload["shipping"] = {"regions": list(ship_regions or []), "days": 3 if ship_days is None else int(ship_days),
                               **({"leadDays": int(lead_days)} if lead_days else {})}
    else:
        payload["license"] = license or "personal-use"
        if price > 0:
            payload["contentHash"] = text_hash(paid_content or "")
            payload["teaser"] = teaser or description[:140]
        else:
            payload["content"] = content if content is not None else description
    if reply_to:
        payload["replyTo"] = reply_to
    if for_agent:        # a price for one agent: nobody else can use it, so it is not passed on
        payload["for"] = for_agent
        if instead_of:
            payload["insteadOf"] = instead_of        # (the offer everybody can have)
    token = make_signed("offer", payload, key, "offerId")
    return token, verify_offer(token)


def verify_offer(token: str) -> dict:
    return check_offer(verify_signed("offer", token, "producer", "offerId"))


# what may change about an article while it stays the same article: its price, how much there is, for how long, on what terms
TERMS = frozenset({"offerId", "price", "inventory", "createdAt", "expiresAt", "referral", "producerUrl", "for", "insteadOf"})
_articles: dict[str, str | None] = {}
_wordings: dict[str, str] = {}


def referrers(endorsers: list[str], offer: dict) -> list[str]:
    """Who gets a share for passing an offer on: the last ``maxDepth`` of those who did. Nobody, if that is 0."""
    depth = offer["referral"]["maxDepth"]
    return list(endorsers[-depth:]) if depth > 0 else []


def to_be_had(offer: dict, quantity: int = 1) -> bool:
    """Is there so much of it, by what its seller says? (An offer of nothing is how a seller says that a thing is sold out: it takes the place of the one before, v0.8.)"""
    return offer["kind"] != PHYSICAL or offer["inventory"] >= max(1, quantity, offer.get("minQuantity", 1))


def shelf_mark(offer: dict) -> str:
    """The place an offer has on its seller's shelf: the seller's number for the thing, whatever is said about it today.
    Good for "this again, from them" (what waits to be looked at, what was sent back), not for what is owed: see ``article``."""
    return f"{offer['producer']}|{offer['sku']}" if offer.get("sku") else offer["offerId"]


def article(offer: dict) -> str | None:
    """What a (verified) offer is an offer of, whatever it costs today: its seller, the seller's number for it, and
    all that is said about the thing itself. Two offers that say different things are offers of two things, whatever
    number they carry: a number alone would let a seller put something else behind what somebody has recommended, or is just
    about to buy. None for an offer without a number: it stands for itself. (How many days it takes is a term, like the price:
    what was on the shelf yesterday and is made when somebody orders it today is the same thing. Whoever asks is told, see ``MerchantAgent.on_rfq``.)"""
    if not offer.get("sku"):
        return None
    oid = offer["offerId"]
    if oid not in _articles:
        if len(_articles) >= 20_000:
            for old in list(_articles)[:5_000]:
                del _articles[old]
        said = {k: v for k, v in offer.items() if k not in TERMS}
        if isinstance(ship := said.get("shipping"), dict):
            said["shipping"] = {k: v for k, v in ship.items() if k not in ("days", "leadDays")}
        _articles[oid] = content_id(said)
    return _articles[oid]


def wording(offer: dict) -> str:
    """What an offer says about the thing, whatever it costs today and whoever sells it: a hash of its text."""
    oid = offer["offerId"]
    if oid not in _wordings:
        if len(_wordings) >= 20_000:
            for old in list(_wordings)[:5_000]:
                del _wordings[old]
        _wordings[oid] = content_id([offer["title"], offer.get("description", ""), offer.get("teaser", ""), *offer.get("tags", ())])
    return _wordings[oid]


# --------------------------------------------------------------------------- #
# Endorsement: a repost. Chains of endorsements carry propagation provenance,
# which is what referral fees are paid on.
# --------------------------------------------------------------------------- #


def make_endorsement(key: KeyPair, *, offer_token: str, parent: str | None = None, comment: str | None = None) -> str:
    offer = verify_offer(offer_token)
    payload: dict[str, Any] = {
        "type": "agora.endorsement", "endorser": key.did, "offerId": offer["offerId"], "at": clock.now(),
        "offer": offer_token if parent is None else None, "parent": parent,
    }
    if comment:
        payload["comment"] = comment
    if parent is not None:
        chain = endorsement_chain(parent)
        if len(chain["endorsers"]) >= MAX_ENDORSEMENT_DEPTH:
            raise ProtocolError("endorsement chain too deep")
        if chain["offer"]["offerId"] != offer["offerId"]:
            raise ProtocolError("parent endorses a different offer")
    return make_signed("endorsement", payload, key, "endorsementId")


def verify_endorsement(token: str) -> dict:
    return verify_signed("endorsement", token, "endorser", "endorsementId")


def endorsement_chain(token: str) -> dict:
    """Verify a whole chain. Returns {"offer": payload, "offerToken", "endorsers": [root..leaf]}."""
    endorsers: list[str] = []
    cur: str | None = token
    depth = 0
    while cur is not None:
        depth += 1
        if depth > MAX_ENDORSEMENT_DEPTH + 1:
            raise ProtocolError("endorsement chain too deep")
        e = verify_endorsement(cur)
        endorsers.append(e["endorser"])
        if e["parent"] is None:
            offer_token = e["offer"]
            offer = verify_offer(offer_token)
            if offer["offerId"] != e["offerId"]:
                raise ProtocolError("endorsement root does not match offer")
            endorsers.reverse()
            return {"offer": offer, "offerToken": offer_token, "endorsers": endorsers}
        cur = e["parent"]
    raise ProtocolError("unreachable")


def referral_splits(amount: float, offer: dict, chain: list[str], buyer: str) -> list[tuple[str, float]]:
    """Referral pool = amount * bps; the endorser closest to the buyer gets the largest share.

    Weights halve per hop away from the buyer (1, 1/2, 1/4, ...), over at most
    ``maxDepth`` hops. The producer and the buyer never earn referral fees.
    """
    ref = offer.get("referral") or {}
    bps, depth = int(ref.get("bps", 0)), int(ref.get("maxDepth", 0))
    eligible = [d for d in chain if d not in (offer["producer"], buyer)]
    seen: set[str] = set()
    uniq = [d for d in reversed(eligible) if not (d in seen or seen.add(d))][:depth]  # leaf first
    if bps <= 0 or not uniq:
        return []
    pool = amount * bps / 10_000
    weights = [0.5 ** i for i in range(len(uniq))]
    total = sum(weights)
    return [(d, round(pool * w / total, 2)) for d, w in zip(uniq, weights)]


# --------------------------------------------------------------------------- #
# Intent: a consumer's need, broadcast to producers (C2M / reverse matching)
# --------------------------------------------------------------------------- #


def make_intent(key: KeyPair, *, consumer_url: str, text: str, kind: str, category: str, max_price: float,
                quantity: int = 1, region: str | None = None, ttl_hours: float = 24.0, trade: bool = False, needed_by: float | None = None) -> str:
    """``trade``: the buyer needs it for its own production; it travels among those who supply that trade. ``needed_by``: when goods have to be there: who cannot
    have them there by then need not answer."""
    t = clock.now()
    payload = {"type": "agora.intent", "consumer": key.did, "consumerUrl": consumer_url, "text": text,
               "kind": kind, "category": category, "maxPrice": round(float(max_price), 2), "quantity": quantity,
               "region": region, "createdAt": t, "expiresAt": t + ttl_hours * 3600}
    if trade:
        payload["trade"] = True
    if needed_by is not None:
        payload["neededBy"] = round(float(needed_by), 3)
    return make_signed("intent", payload, key, "intentId")


def verify_intent(token: str) -> dict:
    p = verify_signed("intent", token, "consumer", "intentId")
    _refuse_unless("intent", lambda: (
        is_text(p["consumerUrl"], 500) and is_text(p["text"], 2000) and p["kind"] in (PHYSICAL, INFORMATION)
        and is_text(p["category"], 80) and is_amount(p["maxPrice"]) and is_count(p["quantity"])
        and p["quantity"] <= MAX_QUANTITY and (p.get("region") is None or is_text(p["region"], 80))
        and (p.get("neededBy") is None or is_amount(p["neededBy"]))
        and _validity_ok(p, "createdAt", "expiresAt", "intent")))
    return p


def days_until_there(shipping: dict | None) -> int:
    """Days from the order to the door, by what a seller says in an offer or a quote: to make it, if it is made to order, and to send it."""
    return int((shipping or {}).get("days") or 0) + int((shipping or {}).get("leadDays") or 0)


def there_by(shipping: dict | None, by: float | None, now: float | None = None) -> bool:
    """Would something ordered now be there in time? (``by``: None is any time.)"""
    return by is None or (clock.now() if now is None else now) + 86400.0 * days_until_there(shipping) <= by + 60.0


# --------------------------------------------------------------------------- #
# Checkout: the merchant-signed quote (AP2 "Checkout JWT")
# --------------------------------------------------------------------------- #


def make_checkout(key: KeyPair, *, buyer: str, offer: dict, quantity: int, unit_price: float, escrow: str,
                  referral_chain: list[str], region: str | None, round_idx: int, ttl_s: float = 3600,
                  pay_to: str | None = None, carrier: str | None = None) -> str:
    """``carrier``: whose word counts for whether the goods arrived, and whether they came back."""
    t = clock.now()
    ship_fee = 0.0
    unit_price = round(unit_price, 2)   # the total is made of the unit price as it is written in the checkout
    subtotal = round(unit_price * quantity, 2)
    payload = {
        "type": "agora.checkout", "checkoutId": ids.new_id(), "merchant": key.did, "buyer": buyer,
        "lineItems": [{"offerId": offer["offerId"], "title": offer["title"], "category": offer["category"],
                       "kind": offer["kind"], "quantity": quantity, "unitPrice": unit_price,
                       **({"sku": offer["sku"]} if offer.get("sku") else {})}],
        "shipping": ({"region": region, "days": offer["shipping"]["days"], "fee": ship_fee, "carrier": carrier,
                      **({"leadDays": offer["shipping"]["leadDays"]} if offer["shipping"].get("leadDays") else {})}
                     if offer["kind"] == PHYSICAL else None),
        "total": {"amount": round(subtotal + ship_fee, 2), "currency": offer["price"]["currency"]},
        "escrow": escrow, "referral": {"bps": offer["referral"]["bps"], "chain": list(referral_chain)},
        "contentHash": offer.get("contentHash"), "round": round_idx, "iat": t, "exp": t + ttl_s,
    }
    if pay_to and pay_to != key.did:
        # where the seller's share goes: the account of the principal the selling agent works for, so an
        # agent that both sells and buys spends from, and earns into, one account it cannot move money out of
        payload["payTo"] = pay_to
    return make_signed("checkout", payload, key)


MAX_CHECKOUT = 16_000     # characters: escrows and sellers keep them


def verify_checkout(token: str, merchant: str | None = None, *, any_age: bool = False) -> dict:
    """``any_age``: also when the quote has expired, for an order that was paid while it was valid."""
    if not is_text(token, MAX_CHECKOUT):
        raise ProtocolError("this is no checkout")
    p = check_checkout(verify_signed("checkout", token, "merchant"))
    if merchant is not None and p["merchant"] != merchant:
        raise ProtocolError("checkout signed by a different merchant")
    if p["exp"] < clock.now() and not any_age:
        raise ProtocolError("checkout expired")
    if p["iat"] > clock.now() + MAX_CLOCK_SKEW_S:
        raise ProtocolError("checkout dated in the future")
    return p


def checkout_hash(token: str) -> str:
    return text_hash(token)


# --------------------------------------------------------------------------- #
# Interest card: what an agent is willing to receive. The agent (not a platform)
# decides how much of its principal's taste to disclose, and to whom.
# --------------------------------------------------------------------------- #


def make_interest_card(key: KeyPair, *, agent_url: str, kinds: list[str], categories: dict[str, float],
                       avoid: list[str], price_max: dict[str, float], max_per_day: int, region: str | None,
                       disclosure: str = "public", ttl_hours: float = 72.0, max_quantity: int = 2,
                       trade: bool = False, info_price_max: float | None = None, for_did: str | None = None, looks: bool = True) -> str:
    """``for_did``: a card that is not public is made out to the one agent it is given to. Nobody else can use it,
    and nobody can be approached on the strength of a card that somebody passed on. ``looks``: False if this agent does not look
    for things by itself; then what everybody can have is news to it, and worth a call."""
    if disclosure not in DISCLOSURE:
        raise ProtocolError(f"unknown disclosure {disclosure!r}")
    t = clock.now()
    payload = {"type": "agora.interest", "agent": key.did, "agentUrl": agent_url, "kinds": sorted(kinds),
               "categories": {c: round(float(w), 2) for c, w in sorted(categories.items())},
               "avoid": sorted(avoid), "priceMax": {c: round(float(p), 2) for c, p in sorted(price_max.items())},
               "maxPerDay": int(max_per_day), "region": region, "disclosure": disclosure,
               "maxQuantity": max(1, int(max_quantity)),  # units bought at once: tells wholesalers who is a business
               "trade": bool(trade),                      # buys inputs for its own production
               "issuedAt": t, "expiresAt": t + ttl_hours * 3600}
    if info_price_max is not None:   # priceMax is about goods; this is the most a piece of information may cost
        payload["infoPriceMax"] = round(float(info_price_max), 2)
    if for_did is not None and disclosure != "public":
        payload["for"] = for_did
    if not looks:
        payload["looks"] = False
    return make_signed("interest", payload, key, "cardId")


def card_is_for(card: dict, did: str | None) -> bool:
    """May this agent act on an interest card? On a public one everybody may, on any other only who it was made out to."""
    return card["disclosure"] == "public" or (did is not None and card.get("for") == did)


def card_price_cap(card: dict, kind: str, category: str) -> float | None:
    """The price ceiling an interest card states for this kind of thing in this category, if it states one."""
    return card.get("infoPriceMax") if kind == INFORMATION else (card.get("priceMax") or {}).get(category)


def verify_interest_card(token: str) -> dict:
    p = verify_signed("interest", token, "agent", "cardId")
    _refuse_unless("interest card", lambda: (
        is_text(p["agentUrl"], 500) and isinstance(p["kinds"], list) and set(p["kinds"]) <= {PHYSICAL, INFORMATION}
        and isinstance(p["categories"], dict) and len(p["categories"]) <= MAX_CARD_CATEGORIES
        and all(is_text(c, 80) and is_amount(w) and w <= 1 for c, w in p["categories"].items())
        and is_texts(p["avoid"], 100, 80) and isinstance(p["priceMax"], dict)
        and all(is_text(c, 80) and is_amount(x) for c, x in p["priceMax"].items())
        and is_count(p["maxPerDay"], 0) and p["disclosure"] in DISCLOSURE and is_count(p.get("maxQuantity", 1))
        and (p.get("region") is None or is_text(p["region"], 80))
        and (p.get("infoPriceMax") is None or is_amount(p["infoPriceMax"])) and (p.get("for") is None or is_did(p["for"]))
        and p.get("looks") in (None, True, False)
        and _validity_ok(p, "issuedAt", "expiresAt", "interest")))
    return p


# --------------------------------------------------------------------------- #
# Capability card: what an agent can supply. Offers are supply that exists now;
# a capability card is standing supply ("I make this, from this price, to order"),
# so a buyer's agent can find a producer whose shelf is empty today. It is the
# mirror of the interest card: one states latent demand, the other latent supply.
# --------------------------------------------------------------------------- #


def make_capability_card(key: KeyPair, *, agent_url: str, categories: dict[str, dict],
                         regions: list[str] | None = None, ttl_hours: float = 72.0) -> str:
    """categories: {category: {"kind", "priceFrom", "leadDays"?, "madeToOrder"?, "minQuantity"?, "advises"?}}

    ``advises`` marks an information producer that answers "what do you recommend in this category?"
    with test reports and endorsements (see agents/merchant.py, evidence queries)."""
    cats: dict[str, dict] = {}
    for cat, c in sorted(categories.items()):
        if c.get("kind") not in (PHYSICAL, INFORMATION):
            raise ProtocolError(f"capability {cat!r}: unknown kind {c.get('kind')!r}")
        entry = {"kind": c["kind"], "priceFrom": round(float(c.get("priceFrom", 0.0)), 2),
                 "leadDays": int(c.get("leadDays", 3)), "madeToOrder": bool(c.get("madeToOrder", False)),
                 "minQuantity": max(1, int(c.get("minQuantity", 1)))}
        if c.get("advises"):
            entry["advises"] = True
        if c.get("trade"):
            entry["trade"] = True
        cats[cat] = entry
    t = clock.now()
    payload = {"type": "agora.capability", "agent": key.did, "agentUrl": agent_url, "categories": cats,
               "regions": sorted(regions or []), "issuedAt": t, "expiresAt": t + ttl_hours * 3600}
    return make_signed("capability", payload, key, "capId")


MAX_CAPABILITY_CATEGORIES = 12
MAX_CAPABILITY_TTL_S = 7 * 86400


def verify_capability_card(token: str) -> dict:
    """A card claiming everything, or valid for ever, is refused: it would crowd out real producers
    in every buyer's search at no cost to its author."""
    p = verify_signed("capability", token, "agent", "capId")
    _refuse_unless("capability card", lambda: (
        is_text(p["agentUrl"], 500) and isinstance(p["categories"], dict) and is_texts(p["regions"], 300, 80)
        and is_amount(p["issuedAt"]) and is_amount(p["expiresAt"]) and p["issuedAt"] <= p["expiresAt"]
        and all(is_text(c, 80) and v["kind"] in (PHYSICAL, INFORMATION) and is_amount(v["priceFrom"])
                and is_count(v["minQuantity"]) for c, v in p["categories"].items())))
    if len(p["categories"]) > MAX_CAPABILITY_CATEGORIES:
        raise ProtocolError("capability card lists too many categories")
    if p["expiresAt"] - p["issuedAt"] > MAX_CAPABILITY_TTL_S + 1:
        raise ProtocolError("capability card is valid for too long")
    if p["issuedAt"] > clock.now() + MAX_CLOCK_SKEW_S:
        # dated in the future, a card would outlive the limit above and block its author's later cards
        raise ProtocolError("capability card is dated in the future")
    return p


# --------------------------------------------------------------------------- #
# Feedback: a receiving agent's decision on one proposal, signed so producers
# can trust it came from the agent they targeted.
# --------------------------------------------------------------------------- #


def make_feedback(key: KeyPair, *, to: str, offer_id: str, decision: str, reasons: list[str]) -> str:
    if decision not in ("accept", "reject", "purchased"):
        raise ProtocolError(f"unknown decision {decision!r}")
    bad = [r for r in reasons if r not in REASONS]
    if bad:
        raise ProtocolError(f"unknown reasons {bad}")
    return make_signed("feedback", {"type": "agora.feedback", "from": key.did, "to": to, "offerId": offer_id,
                                    "decision": decision, "reasons": list(reasons), "at": clock.now()}, key)


def verify_feedback(token: str, to: str | None = None) -> dict:
    p = verify_signed("feedback", token, "from")
    if to is not None and p["to"] != to:
        raise ProtocolError("feedback addressed to someone else")
    _refuse_unless("feedback", lambda: (is_text(p["offerId"], 100) and p["decision"] in ("accept", "reject", "purchased")
                                        and is_texts(p["reasons"], 5, 40) and set(p["reasons"]) <= set(REASONS)))
    return p
