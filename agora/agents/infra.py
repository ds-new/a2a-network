"""Service agents that replace the platform's built-in functions:

* BankAgent      - AP2 Credential Provider + Merchant Payment Processor (a payment rail, not a marketplace)
* EscrowAgent    - holds funds until delivery is proven; pays merchant, referrers and its own fee
* LogisticsAgent - carrier that signs delivery / return receipts
* LabelerAgent   - independent moderation service that publishes signed labels

Each one is replaceable: consumers and merchants choose which escrows, carriers
and labelers they trust. The simulation runs one bank; real deployments would
use many banks or an on-chain rail behind the same AP2 mandate checks.
"""

from __future__ import annotations

import bisect
from collections import defaultdict

from .. import clock, ids
from ..a2a.card import skill
from ..crypto import jws_decode_unverified
from ..protocol.mandates import MandateError, mandate_id, verify_checkout_chain, verify_payment_chain
from ..protocol.records import (
    make_delivery,
    make_label,
    make_payment_receipt,
    make_record,
    make_settlement,
    sign_instruction,
    verify_checkout_signature,
    verify_content,
    verify_delivery,
    verify_instruction,
    verify_payment_receipt,
)
from ..protocol.schema import ProtocolError, checkout_hash, is_amount, referral_splits, verify_checkout
from ..protocol.store import label_topic
from .base import AgoraAgent, reply

# --------------------------------------------------------------------------- #
# Bank
# --------------------------------------------------------------------------- #


class BankAgent(AgoraAgent):
    role = "bank"
    description = "Holds accounts; executes AP2-authorized payments and signed transfer orders"

    def __init__(self, *a, currency: str = "USD", **kw):
        super().__init__(*a, **kw)
        self.currency = currency   # one ledger, one currency: an amount in any other is not this bank's to move
        self.balances: dict[str, float] = defaultdict(float)
        self.spent: dict[str, float] = defaultdict(float)  # per open payment mandate
        self._nonces: set[str] = set()
        self.handlers.update({"agora.pay": self.on_pay, "agora.transfer": self.on_transfer,
                              "agora.balance": self.on_balance})

    def card_skills(self):
        return super().card_skills() + [
            skill("agora.pay", "Pay under a mandate", "Verify an AP2 open+closed payment mandate chain and pay",
                  ["payments", "ap2"]),
            skill("agora.transfer", "Transfer", "Execute a transfer order signed by the account holder", ["payments"]),
        ]

    def open_account(self, did: str, amount: float) -> None:
        self.balances[did] += amount

    def _move(self, src: str, dst: str, amount: float) -> None:
        if not is_amount(amount, positive=True):
            # the one rule every route into the ledger shares: money moves forwards. "Move -100 from A to B"
            # would take 100 from B, who signed nothing.
            raise ProtocolError("an amount must be a positive number")
        if self.balances[src] + 1e-9 < amount:
            raise ProtocolError("insufficient funds")
        self.balances[src] -= amount
        self.balances[dst] += amount

    async def on_pay(self, ctx, data, handle):
        op_token, pm_token = data["openPaymentMandate"], data["paymentMandate"]
        mid = mandate_id(op_token)
        principal, pm = verify_payment_chain(op_token, pm_token, spent=self.spent[mid])
        if pm["transaction_id"] != data.get("reference"):
            raise MandateError("payment reference does not match the mandate's transaction_id")
        amount, payee = pm["payment_amount"]["amount"], pm["payee"]["did"]
        if pm["payment_amount"].get("currency") != self.currency:
            raise MandateError(f"this bank keeps accounts in {self.currency} only")
        self._move(principal, payee, amount)
        self.spent[mid] += amount
        self.metrics.inc("payments")
        self.metrics.inc("payment_volume", amount)
        receipt = make_payment_receipt(self.key, transaction_id=ids.new_id(), payer=principal, payee=payee,
                                       amount=amount, currency=pm["payment_amount"]["currency"],
                                       reference=pm["transaction_id"])
        return reply({"type": "agora.payment.receipt", "receipt": receipt})

    async def on_transfer(self, ctx, data, handle):
        receipts = []
        for order_token in data["orders"]:
            o = verify_instruction(order_token, "agora.transfer-order")
            if o["nonce"] in self._nonces:
                raise ProtocolError("replayed transfer order")
            if o.get("currency") != self.currency:
                raise ProtocolError(f"this bank keeps accounts in {self.currency} only")
            self._nonces.add(o["nonce"])
            self._move(o["by"], o["to"], o["amount"])
            receipts.append(make_payment_receipt(self.key, transaction_id=ids.new_id(), payer=o["by"],
                                                 payee=o["to"], amount=o["amount"], currency=o["currency"],
                                                 reference=o["reference"]))
        return reply({"type": "agora.transfer.receipts", "receipts": receipts})

    async def on_balance(self, ctx, data, handle):
        """An account holder reads its own balance; the request is signed, so nobody can read someone else's."""
        did = verify_instruction(data["instruction"], "agora.balance")["by"]
        return reply({"type": "agora.balance", "did": did, "balance": round(self.balances.get(did, 0.0), 2)})


# --------------------------------------------------------------------------- #
# Escrow
# --------------------------------------------------------------------------- #


class EscrowAgent(AgoraAgent):
    role = "escrow"
    description = "Neutral escrow: releases funds on proof of delivery, refunds on proven fraud"

    def __init__(self, *a, fee_bps: int = 50, bank=None, carriers: set[str] | None = None,
                 require_mandate: bool = True, reclaim_after_s: float = 24 * 3600.0,
                 claim_after_s: float = 72 * 3600.0, **kw):
        """``reclaim_after_s``: how long after funding a buyer can take its money back if no proof of delivery
        has reached the escrow. ``claim_after_s``: how long after delivery the seller can take the money if
        the buyer has neither confirmed nor disputed. Without these two, one silent party freezes the other's
        money for good."""
        super().__init__(*a, **kw)
        self.fee_bps = fee_bps
        self.require_mandate = require_mandate
        self.reclaim_after_s, self.claim_after_s = reclaim_after_s, claim_after_s
        self.complain_within_s = 60 * 86400.0
        self.bank = bank  # Peer
        self.carriers = set(carriers or ())
        self.contracts: dict[str, dict] = {}
        self._by_checkout: dict[str, str] = {}   # hash of a checkout -> its one contract
        self._unpaid: dict[str, None] = {}       # contracts opened and not paid yet, oldest first
        self.max_unpaid = 20_000                 # opening one costs nothing, so there is a limit to how many are kept
        self._swept_at = 0.0
        self.books: dict[str, dict] = {}         # seller -> what was settled for it here (see on_record)
        self._closed: list[tuple[int, str]] = [] # (running number, contract), in the order contracts were closed
        self._seq = 0
        self._receipts: set[str] = set()   # bank receipts already acted on (each one funds or bounces once)
        self.handlers.update({"agora.escrow.open": self.on_open, "agora.escrow.fund": self.on_fund,
                              "agora.escrow.status": self.on_status, "agora.escrow.release": self.on_release,
                              "agora.escrow.dispute": self.on_dispute, "agora.escrow.cancel": self.on_cancel,
                              "agora.escrow.delivered": self.on_delivered, "agora.escrow.collect": self.on_collect,
                              "agora.escrow.reclaim": self.on_reclaim, "agora.escrow.claim": self.on_claim,
                              "agora.escrow.lock": self.on_lock, "agora.record": self.on_record,
                              "agora.escrow.complain": self.on_complain,
                              "agora.escrow.closed": self.on_closed})

    def roles(self):
        return ["escrow"]

    def card_skills(self):
        return super().card_skills() + [
            skill("agora.escrow", "Escrow", "Open, fund, release or dispute an escrow for a signed checkout",
                  ["escrow", "payments", "trust"]),
            skill("agora.record", "Seller records", "What this escrow settled for a seller: sales, distinct buyers, "
                  "refunds. Signed.", ["trust", "reputation"]),
        ]

    async def on_open(self, ctx, data, handle):
        """Open an escrow for a seller-signed checkout the buyer's principal authorized.

        The seller checks the buyer's mandate before it takes an order, but a seller in league with a
        compromised buying agent would not. So the escrow checks it too: the order must fall inside the
        open checkout mandate the principal signed (what may be bought, how many, from whom), and only
        that principal's account may fund it."""
        co = verify_checkout(data["checkout"])
        if co["escrow"] != self.did:
            raise ProtocolError("checkout names a different escrow")
        if co["referral"]["bps"] + self.fee_bps > 10_000:
            raise ProtocolError("the referral rate and the escrow fee exceed the price")
        principal = None
        if self.require_mandate or data.get("openCheckoutMandate"):
            open_token, closed = data.get("openCheckoutMandate"), data.get("checkoutMandate")
            if not open_token or not closed:
                raise MandateError("the escrow needs the principal's checkout mandate")
            principal, authorized = verify_checkout_chain(open_token, closed, merchant=co["merchant"])
            agent_did = (jws_decode_unverified(open_token)[1].get("cnf") or {}).get("kid")
            if jws_decode_unverified(closed)[1]["checkout_jwt"] != data["checkout"] or authorized["buyer"] != agent_did:
                raise MandateError("the mandate does not authorize this checkout for this buyer")
        # one contract per signed checkout: opening it again returns the same contract while it is unpaid
        h = checkout_hash(data["checkout"])
        eid = self._by_checkout.get(h)
        if eid is not None and self.contracts[eid]["status"] != "open":
            raise ProtocolError("this checkout already has a contract that is funded or settled")
        if eid is None:
            self._forget_stale()
            eid = ids.new_id()
            self._by_checkout[h] = eid
            self._unpaid[eid] = None
            self.contracts[eid] = {"checkout": data["checkout"], "co": co, "status": "open", "payer": None,
                                   "principal": principal, "funded_at": None, "locked_at": None,
                                   "delivered_at": None, "proof": None}
        return reply({"type": "agora.escrow.opened", "escrowId": eid, "payTo": self.did,
                      "amount": co["total"]["amount"], "currency": co["total"]["currency"]})

    def _drop(self, eid: str) -> None:
        c = self.contracts.pop(eid, None)
        self._unpaid.pop(eid, None)
        if c is not None:
            self._by_checkout.pop(checkout_hash(c["checkout"]), None)

    def _forget_stale(self, keep_settled_s: float = 30 * 86400.0) -> None:
        """Opening a contract costs the caller nothing, so unpaid ones are kept only up to a limit: beyond it
        the oldest go (a payment that arrives for a forgotten contract is sent straight back). Settled
        contracts are dropped after a month; their signed settlements live on in everyone's object store.
        Used receipts are never forgotten: a receipt that could be shown again would be returned twice."""
        while len(self._unpaid) >= self.max_unpaid:
            self._drop(next(iter(self._unpaid)))
        now = clock.now()
        if len(self.contracts) > 2 * self.max_unpaid and now - self._swept_at > 3600:   # not on every call
            self._swept_at = now
            for eid in [e for e, c in self.contracts.items()
                        if c["status"] in ("released", "refunded", "cancelled")
                        and now - c.get("settled_at", now) > keep_settled_s]:
                self._drop(eid)
            self._closed = [(n, e) for n, e in self._closed if e in self.contracts]

    async def on_fund(self, ctx, data, handle):
        """A bank receipt for money paid to this escrow either funds the order it names or goes straight back.

        The escrow never keeps money it has no order for: a payment from the wrong account (not the principal
        who authorized the order), of the wrong amount, or for an order that is not open, is returned to the
        account it came from. Each receipt is acted on once."""
        if self.bank is None:
            raise ProtocolError("this escrow has no bank and cannot hold money")
        r = verify_payment_receipt(data["receipt"], bank=self.bank.did)
        if r["payee"] != self.did:
            raise ProtocolError("this payment was not made to this escrow")
        if r["transactionId"] in self._receipts:
            raise ProtocolError("this payment receipt was already used")
        self._receipts.add(r["transactionId"])
        c = self.contracts.get(r["reference"])
        why = None
        if c is None or r["reference"] != data.get("escrowId"):
            why = "the payment names no order of this escrow"
        elif c["status"] != "open":
            why = f"the order is {c['status']}, not open"
        elif abs(r["amount"] - c["co"]["total"]["amount"]) > 0.005 or r["currency"] != c["co"]["total"]["currency"]:
            why = "the payment is not the order's total"
        elif c.get("principal") and r["payer"] != c["principal"]:
            why = "the payment is not from the principal who authorized the order"
        if why is not None:
            try:
                await self._pay([(r["payer"], r["amount"], "bounce")], r["reference"], r["currency"])
            except Exception:
                self._receipts.discard(r["transactionId"])   # not returned yet: the receipt can be shown again
                raise
            self.metrics.inc("payments_returned")
            return reply({"type": "agora.escrow.fund_refused", "escrowId": data.get("escrowId"), "reason": why,
                          "returned": r["amount"]})
        self._unpaid.pop(r["reference"], None)
        c.update(status="funded", payer=r["payer"], funded_at=clock.now())
        return reply({"type": "agora.escrow.funded", "escrowId": r["reference"],
                      "reclaimableAt": c["funded_at"] + self.reclaim_after_s})

    def _state_of(self, eid: str) -> dict:
        """How an order stands. For a closed one the signed settlement comes along: it is a public record."""
        c = self.contracts.get(eid)
        if c is None:
            return {"escrowId": eid, "status": "unknown"}
        out = {"escrowId": eid, "status": c["status"], "checkoutHash": checkout_hash(c["checkout"]),
               "amount": c["co"]["total"]["amount"], "delivered": c.get("delivered_at") is not None}
        if c.get("settlement"):
            out["settlement"] = c["settlement"]
        return out

    async def on_status(self, ctx, data, handle):
        """How one order stands (``escrowId``), or up to 200 at once (``escrowIds``): a seller asks about all
        its open orders in one message."""
        several = data.get("escrowIds")
        if isinstance(several, list):
            return reply({"type": "agora.escrow.statuses", "orders": [self._state_of(str(e)) for e in several[:200]]})
        return reply({"type": "agora.escrow.status", **self._state_of(data["escrowId"])})

    async def _pay(self, orders: list[tuple[str, float, str]], reference: str, currency: str) -> None:
        tokens = [sign_instruction(self.key, {"type": "agora.transfer-order", "to": to, "amount": round(amt, 2),
                                              "currency": currency, "reference": f"{reference}:{role}"})
                  for to, amt, role in orders if amt > 0]
        if tokens:
            res = await self.send(self.bank.rpc_url, {"type": "agora.transfer", "orders": tokens})
            if self.status_data(res, "agora.transfer.receipts") is None:
                raise ProtocolError("the bank did not execute the transfer")

    async def _settle(self, c: dict, orders: list[tuple[str, float, str]], reference: str, final: str) -> None:
        """Pay out and close a contract, once. The contract leaves "funded" before the bank is called, so a
        second instruction arriving while the first is being paid (a release racing a cancellation or a
        dispute) finds nothing left to settle; if the bank fails, the contract is funded again."""
        before = c["status"]
        c["status"] = "settling"
        try:
            await self._pay(orders, reference, c["co"]["total"]["currency"])
        except Exception:
            c["status"] = before
            raise
        c.update(status=final, proof=None, settled_at=clock.now())   # nothing is kept for a closed order but its record
        self._enter_in_books(reference)

    # ---- the escrow's word on a seller
    def _enter_in_books(self, eid: str) -> None:
        c = self.contracts[eid]
        self._seq += 1
        c["seq"] = self._seq
        self._closed.append((self._seq, eid))
        self._count_in(c)

    def _count_in(self, c: dict) -> None:
        co = c["co"]
        row = self.books.setdefault(co["merchant"], self._blank_row())
        if c["status"] == "released":
            row["sales"] += 1
            row["gmv"] = round(row["gmv"] + co["total"]["amount"], 2)
            row["buyers"][co["buyer"]] = None
        elif c["status"] == "refunded":
            row["refunds"] += 1
        else:
            row["cancelled"] += 1

    async def on_record(self, ctx, data, handle):
        """What did this escrow settle for these sellers? Anyone may ask: the settlements are public. The
        answer is one signed document. A seller this escrow never settled anything for has zeros, which is
        an answer too."""
        sellers = {}
        for did in [d for d in data.get("sellers", []) if isinstance(d, str)][:100]:
            row = self.books.get(did) or self._blank_row()
            sellers[did] = {**row, "buyers": len(row["buyers"]), "complaints": len(row["complaints"])}
        self.metrics.inc("records_given", len(sellers))
        return reply({"type": "agora.records", "record": make_record(self.key, sellers)})

    @staticmethod
    def _blank_row() -> dict:
        return {"sales": 0, "refunds": 0, "cancelled": 0, "gmv": 0.0, "buyers": {}, "complaints": {}}

    async def on_complain(self, ctx, data, handle):
        """A buyer that confirmed an order finds out later that it was not what was promised. The money is
        gone; what is left to it is to have that on the seller's record. Only who really bought can do this,
        once per order, and a seller's record counts complaining buyers, not complaints: a rival that wants to
        smear a seller has to be its paying customer first."""
        instr = verify_instruction(data["instruction"], "agora.complain")
        c = self.contracts.get(instr["escrowId"])
        if c is None or instr["by"] != c["co"]["buyer"] or c["status"] != "released":
            raise ProtocolError("only the buyer of a completed order can complain about it")
        if clock.now() - c.get("settled_at", 0.0) > self.complain_within_s:
            raise ProtocolError("too late to complain about this order")
        if not c.get("complaint"):
            c["complaint"] = str(instr.get("reason", ""))[:80]
            self.books.setdefault(c["co"]["merchant"], self._blank_row())["complaints"][instr["by"]] = None
            self.metrics.inc("complaints")
        return reply({"type": "agora.escrow.complaint_noted", "escrowId": instr["escrowId"]})

    async def on_closed(self, ctx, data, handle):
        """The settlements after running number ``after``, at most 200 at once: how a labeler (or anyone who
        studies the market) follows what happened without every agent having to pass every purchase around."""
        after = int(data.get("after") or 0)
        at = bisect.bisect_right(self._closed, (after, "\uffff"))
        page = self._closed[at: at + 200]
        tokens = [c["settlement"] for _, eid in page if (c := self.contracts.get(eid)) and c.get("settlement")]
        return reply({"type": "agora.escrow.closed", "settlements": tokens, "next": page[-1][0] if page else after,
                      "more": at + 200 < len(self._closed)})

    async def _pay_out(self, eid: str, reason: str) -> dict:
        """Release a funded contract to the seller: its share, the referrers' shares, the escrow's fee."""
        c = self.contracts[eid]
        co = c["co"]
        amount = co["total"]["amount"]
        fee = round(amount * self.fee_bps / 10_000, 2)
        offer_stub = {"producer": co["merchant"], "referral": {"bps": co["referral"]["bps"], "maxDepth": 6}}
        refs = referral_splits(amount, offer_stub, co["referral"]["chain"], co["buyer"])
        merchant_amt = round(amount - fee - sum(a for _, a in refs), 2)
        if merchant_amt < 0 or fee < 0 or any(a < 0 for _, a in refs):
            # what goes out for an order is what came in for it, never more: the escrow's account holds
            # other people's orders too
            raise ProtocolError("the shares of this checkout exceed its total")
        splits = ([{"to": co.get("payTo") or co["merchant"], "amount": merchant_amt, "role": "merchant"}]
                  + [{"to": d, "amount": a, "role": "referrer"} for d, a in refs])
        await self._settle(c, [(s["to"], s["amount"], s["role"]) for s in splits], eid, "released")
        token = c["settlement"] = make_settlement(self.key, escrow_id=eid, checkout_token=c["checkout"], status="released",
                                                  reason=reason, splits=splits, fee=fee)
        await self.ingest([token])
        self.metrics.inc("released")
        self.metrics.inc("fees", fee)
        return reply({"type": "agora.settlement", "settlement": token})

    async def _refund(self, eid: str, reason: str) -> dict:
        c = self.contracts[eid]
        amount = c["co"]["total"]["amount"]
        await self._settle(c, [(c["payer"], amount, "refund")], eid, "refunded")
        token = c["settlement"] = make_settlement(
            self.key, escrow_id=eid, checkout_token=c["checkout"], status="refunded", reason=reason,
            splits=[{"to": c["payer"], "amount": amount, "role": "refund"}], fee=0.0)
        await self.ingest([token])
        self.metrics.inc("refunded")
        return reply({"type": "agora.settlement", "settlement": token})

    async def on_release(self, ctx, data, handle):
        instr = verify_instruction(data["instruction"], "agora.release")
        c = self.contracts[instr["escrowId"]]
        if instr["by"] != c["co"]["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can release a funded escrow")
        return await self._pay_out(instr["escrowId"], str(instr.get("reason", "buyer-confirmed"))[:80])

    # ---- delivery on record, and what each side can do when the other goes silent
    def _reclaimable_at(self, c: dict) -> float:
        return max(c["funded_at"], c.get("locked_at") or 0.0) + self.reclaim_after_s

    async def on_lock(self, ctx, data, handle):
        """The seller is about to deliver. From now on, for one more waiting time, the buyer cannot take the
        money back for non-delivery. Without this a buyer could sit out the waiting time, then tell the
        seller and reclaim in the same instant, and end up with the goods and the money. A contract is
        locked once: a seller that locks and then delivers nothing delays the buyer by one waiting time."""
        instr = verify_instruction(data["instruction"], "agora.lock")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        if instr["by"] != c["co"]["merchant"] or c["status"] != "funded":
            raise ProtocolError("only the seller can lock a funded escrow")
        if c.get("locked_at") is None:
            c["locked_at"] = clock.now()
        return reply({"type": "agora.escrow.locked", "escrowId": eid, "deliverBy": self._reclaimable_at(c)})

    async def on_delivered(self, ctx, data, handle):
        """Proof that an order was delivered: for goods the carrier's signed receipt, for information the
        seller-signed content itself, which must be the content the checkout committed to by hash. The escrow
        keeps the proof and hands it to the buyer on request. From here on the buyer can no longer take the
        money back for non-delivery, only dispute with evidence; and if the buyer stays silent, the seller
        can claim the money after ``claim_after_s``."""
        eid = data["escrowId"]
        c = self.contracts[eid]
        co = c["co"]
        if c["status"] != "funded":
            raise ProtocolError("there is no funded order to deliver")
        item = co["lineItems"][0]
        if item["kind"] == "information":
            content = verify_content(data["proof"])
            ok = (content["producer"] == co["merchant"] and content["buyer"] == co["buyer"]
                  and content["offerId"] == item["offerId"] and content["contentHash"] == co.get("contentHash"))
        else:
            d = verify_delivery(data["proof"])
            ok = (d["status"] == "delivered" and d["checkoutHash"] == checkout_hash(c["checkout"])
                  and (not self.carriers or d["carrier"] in self.carriers))
        if not ok:
            raise ProtocolError("this is not proof of delivery for this order")
        if c["delivered_at"] is None:
            c.update(delivered_at=clock.now(), proof=data["proof"])
        return reply({"type": "agora.escrow.delivery_noted", "escrowId": eid,
                      "claimableAt": c["delivered_at"] + self.claim_after_s})

    async def on_collect(self, ctx, data, handle):
        """The buyer asks how its order stands and collects what was delivered through the escrow. For an
        order that is closed, it gets the settlement again: the answer that carried it may never have arrived."""
        instr = verify_instruction(data["instruction"], "agora.collect")
        if instr.get("target") != self.did or not self.fresh_nonce(instr["nonce"]):
            # what this hands out is the delivery itself (paid content): a request overheard must not work twice
            raise ProtocolError("collect: addressed to another escrow, or replayed")
        c = self.contracts.get(instr["escrowId"])
        if c is None:
            return reply({"type": "agora.escrow.proof", "escrowId": instr["escrowId"], "status": "unknown"})
        if instr["by"] != c["co"]["buyer"]:
            raise ProtocolError("only the buyer can collect")
        out = {"type": "agora.escrow.proof", "escrowId": instr["escrowId"], "status": c["status"],
               "proof": c["proof"] if c["status"] == "funded" else None}
        if c["status"] == "funded":
            out["reclaimableAt"] = self._reclaimable_at(c)
        elif c.get("settlement"):
            out["settlement"] = c["settlement"]
        return reply(out)

    async def on_reclaim(self, ctx, data, handle):
        """The buyer takes its money back: nothing was delivered and the waiting time is over."""
        instr = verify_instruction(data["instruction"], "agora.reclaim")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        if instr["by"] != c["co"]["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can reclaim a funded escrow")
        if c["delivered_at"] is not None:
            raise ProtocolError("the order was delivered: confirm it, or dispute it with evidence")
        if clock.now() < self._reclaimable_at(c):
            raise ProtocolError("too early: the seller still has time to deliver")
        self.metrics.inc("reclaimed")
        return await self._refund(eid, "not-delivered")

    async def on_claim(self, ctx, data, handle):
        """The seller takes the money: it delivered, and the buyer neither confirmed nor disputed in time."""
        instr = verify_instruction(data["instruction"], "agora.claim")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        if instr["by"] != c["co"]["merchant"] or c["status"] != "funded":
            raise ProtocolError("only the seller can claim a funded escrow")
        if c["delivered_at"] is None or clock.now() < c["delivered_at"] + self.claim_after_s:
            raise ProtocolError("too early: no delivery on record, or the buyer still has time to answer")
        self.metrics.inc("claimed")
        return await self._pay_out(eid, "delivered-unconfirmed")

    async def on_cancel(self, ctx, data, handle):
        """The seller calls an order off before it is settled (sold out, cannot ship): the payer gets
        everything back. Only the seller can do this, and it can only cost the seller itself."""
        instr = verify_instruction(data["instruction"], "agora.cancel")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        co = c["co"]
        if instr["by"] != co["merchant"] or c["status"] not in ("open", "funded"):
            raise ProtocolError("only the seller can cancel an order that is not settled yet")
        amount = co["total"]["amount"]
        splits = [{"to": c["payer"], "amount": amount, "role": "refund"}] if c["status"] == "funded" else []
        self._unpaid.pop(eid, None)
        await self._settle(c, [(s["to"], s["amount"], s["role"]) for s in splits], eid, "cancelled")
        token = c["settlement"] = make_settlement(
            self.key, escrow_id=eid, checkout_token=c["checkout"], status="cancelled",
            reason=str(instr.get("reason", "seller-cancelled"))[:80], splits=splits, fee=0.0)
        await self.ingest([token])
        self.metrics.inc("cancelled")
        return reply({"type": "agora.settlement", "settlement": token})

    async def on_dispute(self, ctx, data, handle):
        instr = verify_instruction(data["instruction"], "agora.dispute")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        co = c["co"]
        if instr["by"] != co["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can dispute a funded escrow")
        reason = None
        ev = data.get("evidence", "")
        if co["lineItems"][0]["kind"] == "information":
            content = verify_content(ev)  # producer-signed: non-repudiable
            if (content["producer"] == co["merchant"] and content["buyer"] == co["buyer"]
                    and content["offerId"] == co["lineItems"][0]["offerId"]
                    and content["contentHash"] != co.get("contentHash")):
                reason = "hash-mismatch"
        else:
            d = verify_delivery(ev)
            if (d["status"] == "returned" and d["checkoutHash"] == checkout_hash(c["checkout"])
                    and (not self.carriers or d["carrier"] in self.carriers)):
                reason = "returned"
        if reason is None:
            return reply({"type": "agora.dispute.rejected", "escrowId": eid})
        return await self._refund(eid, reason)


# --------------------------------------------------------------------------- #
# Logistics
# --------------------------------------------------------------------------- #


class LogisticsAgent(AgoraAgent):
    """The carrier is the one party that can say what happened in the physical world: a parcel was handed
    over, a parcel came back. Escrows release and refund money on its signed word, so it must not sign on
    request alone. Nothing physical exists here, so whether a parcel was really delivered or really came
    back is a question for ``confirm_delivery`` and ``confirm_return`` (a simulation answers them from what
    its world knows; a real carrier from its own scans). Without them a delivery is taken on the seller's
    word and a return on the buyer's: fine for a demo, not for money."""

    role = "logistics"
    description = "Carrier: ships orders and signs delivery and return receipts"

    def __init__(self, *a, confirm_delivery=None, confirm_return=None, **kw):
        super().__init__(*a, **kw)
        self.confirm_delivery = confirm_delivery   # callable(checkout payload) -> bool: was the parcel handed over?
        self.confirm_return = confirm_return       # callable(checkout payload) -> bool: did the parcel come back?
        self.shipped: dict[str, bool] = {}     # checkout hash -> already returned?
        self.handlers.update({"agora.ship": self.on_ship, "agora.return": self.on_return})

    def card_skills(self):
        return super().card_skills() + [skill("agora.ship", "Ship", "Ship an order and sign a delivery receipt",
                                         ["logistics"])]

    async def on_ship(self, ctx, data, handle):
        order = verify_instruction(data["order"], "agora.ship-order")
        co = verify_checkout_signature(order["checkout"])   # the seller ships what it signed, whenever
        if order["by"] != co["merchant"]:
            raise ProtocolError("only the seller of an order can ship it")
        if self.confirm_delivery is not None and not self.confirm_delivery(co):
            raise ProtocolError("no parcel was handed over for this order")
        self.metrics.inc("shipments")
        if len(self.shipped) > 50_000:
            self.shipped = dict(list(self.shipped.items())[-25_000:])
        self.shipped.setdefault(checkout_hash(order["checkout"]), False)
        token = make_delivery(self.key, checkout_hash=checkout_hash(order["checkout"]), merchant=co["merchant"],
                              buyer=co["buyer"], status="delivered", region=(co.get("shipping") or {}).get("region"))
        return reply({"type": "agora.delivery", "delivery": token})

    async def on_return(self, ctx, data, handle):
        order = verify_instruction(data["order"], "agora.return-order")
        co = verify_checkout_signature(order["checkout"])
        if order["by"] != co["buyer"]:
            raise ProtocolError("only the buyer can return an order")
        h = checkout_hash(order["checkout"])
        if self.shipped.get(h) is not False:
            raise ProtocolError("this carrier did not deliver that order, or has taken it back already")
        if self.confirm_return is not None and not self.confirm_return(co):
            raise ProtocolError("no parcel came back for this order")
        self.shipped[h] = True
        self.metrics.inc("returns")
        token = make_delivery(self.key, checkout_hash=checkout_hash(order["checkout"]), merchant=co["merchant"],
                              buyer=co["buyer"], status="returned", region=None)
        return reply({"type": "agora.delivery", "delivery": token})


# --------------------------------------------------------------------------- #
# Labeler
# --------------------------------------------------------------------------- #


class LabelerAgent(AgoraAgent):
    role = "labeler"
    description = "Independent moderation: publishes signed labels backed by verifiable evidence"

    def __init__(self, *a, min_refunds: int = 2, refund_rate: float = 0.3, **kw):
        super().__init__(*a, **kw)
        self.min_refunds, self.refund_rate = min_refunds, refund_rate
        self._issued: dict[tuple[str, str], float] = {}   # (seller, label) -> when it was last issued
        self._read_upto: dict[str, int] = {}              # escrow -> running number of the last settlement read
        self.relabel_after_s = 20 * 86400.0               # a label lives a month; it is renewed while its reasons last
        self.handlers.update({"agora.labels.query": self.on_query})

    def card_skills(self):
        return super().card_skills() + [skill("agora.labels", "Labels", "Signed moderation labels with evidence",
                                         ["moderation", "trust"])]

    def own_topics(self) -> set[str] | None:
        return {label_topic(self.did)}

    async def collect(self) -> int:
        """Read what the escrows this labeler trusts have settled since the last time."""
        new = 0
        for p in [p for p in list(self.peers.values()) if "escrow" in p.roles
                  and (not self.store.trusted_escrows or p.did in self.store.trusted_escrows)]:
            for _ in range(50):   # at most ten thousand at a time
                try:
                    d = self.status_data(await self.send(p.rpc_url, {"type": "agora.escrow.closed",
                                                                     "after": self._read_upto.get(p.did, 0)}),
                                         "agora.escrow.closed") or {}
                except Exception:  # noqa: BLE001  not reachable just now
                    break
                new += await self.ingest([t for t in d.get("settlements", []) if isinstance(t, str)])
                self._read_upto[p.did] = int(d.get("next") or self._read_upto.get(p.did, 0))
                if not d.get("more"):
                    break
        return new

    async def analyze(self) -> list[str]:
        """One round of moderation: read the new settlements, label the sellers they speak against."""
        self.housekeeping()
        await self.collect()
        new: list[str] = []
        now = clock.now()

        def due(merchant: str, label: str) -> bool:
            if now - self._issued.get((merchant, label), float("-inf")) < self.relabel_after_s:
                return False
            self._issued[(merchant, label)] = now
            return True
        by_merchant: dict[str, list[tuple[str, dict]]] = defaultdict(list)
        for token, s in self.store.settlements.values():
            by_merchant[s["merchant"]].append((token, s))
        for merchant, items in by_merchant.items():
            fraud = [t for t, s in items if s["status"] == "refunded" and s["reason"] == "hash-mismatch"]
            if fraud and due(merchant, "fraud"):
                new.append(make_label(self.key, subject=merchant, subject_type="agent", label="fraud",
                                      severity=0.9, evidence=fraud))
            refunds = [t for t, s in items if s["status"] == "refunded"]
            rate = len(refunds) / len(items)
            if len(refunds) >= self.min_refunds and rate >= self.refund_rate and due(merchant, "scam-risk"):
                new.append(make_label(self.key, subject=merchant, subject_type="agent", label="scam-risk",
                                      severity=min(1.0, rate + 0.3), evidence=refunds))
        new += await self._from_complaints(due)
        await self.ingest(new)
        self.metrics.inc("labels", len(new))
        return new

    async def _from_complaints(self, due) -> list[str]:
        """Buyers who confirmed and found out later do not show in the settlements, only on the escrow's
        record of the seller. Several of them, making up a good part of its customers, are a reason to warn."""
        sellers, out = sorted(self.store.settlements_by_merchant), []
        for p in [p for p in list(self.peers.values()) if "escrow" in p.roles
                  and (not self.store.trusted_escrows or p.did in self.store.trusted_escrows)]:
            for i in range(0, len(sellers), 100):
                try:
                    d = self.status_data(await self.send(p.rpc_url, {"type": "agora.record", "sellers": sellers[i:i + 100]}),
                                         "agora.records") or {}
                except Exception:  # noqa: BLE001
                    break
                if not self.store.add_record(d.get("record", ""), p.did):
                    continue
                for did, row in self.store.records.items():
                    r = row.get(p.did)
                    if r is None or r["complaints"] < self.min_refunds:
                        continue
                    rate = (r["complaints"] + r["refunds"]) / max(1, r["buyers"] + r["refunds"])
                    if rate >= self.refund_rate and due(did, "scam-risk"):
                        out.append(make_label(self.key, subject=did, subject_type="agent", label="scam-risk",
                                              severity=min(1.0, rate + 0.3), evidence=[d["record"]]))
        return out

    async def on_query(self, ctx, data, handle):
        labels = [self.store.labels[k][0] for k in self.store.labels_by_subject.get(data["subject"], [])]
        return reply({"type": "agora.labels", "labels": labels})


__all__ = ["BankAgent", "EscrowAgent", "LogisticsAgent", "LabelerAgent"]
