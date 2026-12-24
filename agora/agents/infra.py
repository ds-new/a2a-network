"""Service agents that replace the platform's built-in functions:

* BankAgent      - AP2 Credential Provider + Merchant Payment Processor (a payment rail, not a marketplace)
* EscrowAgent    - holds funds until delivery is proven; pays merchant, referrers and its own fee
* LogisticsAgent - carrier that signs delivery / return receipts
* LabelerAgent   - independent moderation service that publishes signed labels

Each one is replaceable: consumers and merchants choose which escrows, carriers
and labelers they trust, and name as many as they like (v0.8): while one of them is
away, another is used. An escrow keeps its account at one bank, and an order is paid,
held and paid out there; who does not want to depend on one bank takes escrows with
accounts at different ones, and has an account at each.
"""

from __future__ import annotations

import asyncio
import bisect
import logging
import math
import time
from collections import defaultdict

from .. import clock, ids
from ..a2a.card import skill
from ..crypto import jws_decode_unverified
from ..protocol.mandates import (
    VCT_OPEN_PAYMENT,
    MandateError,
    mandate_id,
    mandate_term,
    open_mandate_parties,
    verify_checkout_chain,
    verify_payment_chain,
)
from ..protocol.records import (
    NO_WORD,
    NOT_AS_DESCRIBED,
    NOT_WANTED,
    UNCONFIRMED,
    make_delivery,
    make_label,
    make_payment_receipt,
    make_record,
    make_settlement,
    not_wanted,
    sign_instruction,
    verify_checkout_signature,
    verify_content,
    verify_delivery,
    verify_instruction,
    verify_payment_receipt,
)
from ..protocol.schema import (
    INFORMATION,
    PHYSICAL,
    ProtocolError,
    checkout_hash,
    is_amount,
    is_count,
    is_did,
    is_money,
    referral_splits,
    verify_checkout,
)
from ..protocol.store import label_topic
from .base import AgoraAgent, Refused, _host, reply

log = logging.getLogger("agora.escrow")


def day(t: float) -> str:
    return time.strftime("%Y-%m-%d", time.gmtime(t))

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
        # what each agent paid from its principal's account, and when: "payer|agent" -> [(when, how much), ...]
        self.spent: dict[str, list[tuple[float, float]]] = {}
        # what was carried out, by who ordered it and the reference they gave: asked again (the answer got lost,
        # one side was restarted), the bank shows the receipt again and moves nothing
        self.done: dict[str, dict] = {}
        self.keep_receipts_s = 60 * 86400.0
        self._seen_at, self._back_at = clock.now(), float("-inf")        # when it was last there, and since when it is there again
        self.max_orders = 200                              # transfers in one message
        self.handlers.update({"agora.pay": self.on_pay, "agora.paid": self.on_paid, "agora.transfer": self.on_transfer,
                              "agora.balance": self.on_balance, "agora.statement": self.on_statement})

    def card_skills(self):
        return super().card_skills() + [
            skill("agora.pay", "Pay under a mandate", "Verify an AP2 open+closed payment mandate chain and pay",
                  ["payments", "ap2"]),
            skill("agora.transfer", "Transfer", "Execute a transfer order signed by the account holder", ["payments"]),
        ]

    def open_account(self, did: str, amount: float) -> None:
        self.balances[did] = round(self.balances[did] + amount, 2)

    def execute_payments(self, orders: list[dict]) -> list[str]:
        """The one way money moves here: all of these orders or none. Each has a payer, payee, amount,
        reference and, if the payer's agent paid under a mandate, the mandate it counts against.

        First everything is checked, then it is written down (``note``: a node's log), and only then the balances
        change and receipts exist. If writing fails, nothing has happened; if this process dies after it, the
        payment stands and its receipt is there for whoever asks again. Returns the signed receipts."""
        out: dict[str, float] = defaultdict(float)
        for o in orders:
            if not is_money(o["amount"]):
                # money moves forwards ("move -100 from A to B" would take 100 from B, who signed nothing), and in
                # whole cents: what is moved and what the receipt says are the same number
                raise ProtocolError("an amount must be positive and a whole number of cents")
            if o["payer"] == o["payee"]:
                raise ProtocolError("nothing moves from an account to itself")
            if not is_did(o["payee"]) or not isinstance(o["reference"], str) or not 0 < len(o["reference"]) <= 200:
                # (whoever is paid gets to read this on its statement: thirty payments of a cent with half a megabyte each
                # for a reference, and an escrow could not read its own any more)
                raise ProtocolError("a payment goes to an account, and has a reference of up to 200 characters")
            out[o["payer"]] += o["amount"]
        for payer, total in out.items():
            if self.balances.get(payer, 0.0) + 1e-9 < total:
                raise ProtocolError("insufficient funds")
        now = clock.now()
        moves = [{"payer": o["payer"], "payee": o["payee"], "amount": round(o["amount"], 2), "reference": o["reference"],
                  "mandate": o.get("mandate"), "agent": o.get("agent"), "at": now,
                  "receipt": make_payment_receipt(self.key, transaction_id=ids.new_id(), payer=o["payer"], payee=o["payee"],
                                                  amount=o["amount"], currency=self.currency, reference=o["reference"])}
                 for o in orders]
        if moves:
            self.note("paid", {"moves": moves})
            self.apply(moves)
        return [m["receipt"] for m in moves]

    def apply(self, moves: list[dict]) -> None:
        """Book payments that are on record (just now, or read back from the log after a crash)."""
        for m in moves:
            self.balances[m["payer"]] = round(self.balances[m["payer"]] - m["amount"], 2)
            self.balances[m["payee"]] = round(self.balances[m["payee"]] + m["amount"], 2)
            if m.get("agent"):
                self.spent.setdefault(f"{m['payer']}|{m['agent']}", []).append((m["at"], m["amount"]))
            else:
                self._budget_back(m)
            self.done[f"{m['payer']}|{m['reference']}"] = m

    def _budget_back(self, m: dict) -> None:
        """An agent paid for an order under its budget, and the money, or part of it, comes back from where it went:
        so much of the budget is free again. (Else two parcels sent back would end the shopping for the month.) An
        escrow names the order it pays something back for: ``<order>:...``, or ``bounce:<receipt>:<order>:...``."""
        ref = str(m["reference"]).split(":")
        paid = self.done.get(f"{m['payee']}|{ref[2] if ref[0] == 'bounce' and len(ref) > 2 else ref[0]}")
        if paid is None or not paid.get("agent") or paid["payee"] != m["payer"]:
            return
        back = min(m["amount"], round(paid["amount"] - paid.get("back", 0.0), 2))      # never more than was paid
        if back > 0:
            paid["back"] = round(paid.get("back", 0.0) + back, 2)
            self.spent.setdefault(f"{paid['payer']}|{paid['agent']}", []).append((paid["at"], -back))

    def _already(self, payer: str, reference: str, payee: str, amount: float) -> str | None:
        """The receipt, if this very payment was made before. The same reference with other terms is refused."""
        d = self.done.get(f"{payer}|{reference}")
        if d is None:
            return None
        if d.get("never"):
            raise ProtocolError("this payment was called off")
        if d["payee"] != payee or abs(d["amount"] - amount) > 1e-9:
            raise ProtocolError("this reference was used for another payment")
        self.metrics.inc("repeated_orders")
        return d["receipt"]

    async def on_pay(self, ctx, data, handle):
        """A payment under the principal's mandates. Once per reference: sent again, it gets the same receipt."""
        op_token, pm_token = data["openPaymentMandate"], data["paymentMandate"]
        payer, agent = open_mandate_parties(op_token, VCT_OPEN_PAYMENT)
        # The budget is for the time the mandate is made out for, and it slides: what counts is all that this agent has
        # paid for this principal in so many days up to now, under this mandate or the ones before it. Signing a
        # new one (a changed limit, a restart, a renewal) does not start it again.
        since = clock.now() - mandate_term(op_token)
        spent = self.spent_since(payer, agent, since)
        before = self.done.get(f"{payer}|{data.get('reference')}")   # paid already: it does not count twice
        if before and before.get("agent") == agent and before["at"] >= since:
            spent -= before["amount"] - before.get("back", 0.0)
        principal, pm = verify_payment_chain(op_token, pm_token, spent=spent, bank=self.did)
        if pm["transaction_id"] != data.get("reference"):
            raise MandateError("payment reference does not match the mandate's transaction_id")
        amount, payee = pm["payment_amount"]["amount"], pm["payee"]["did"]
        if pm["payment_amount"].get("currency") != self.currency:
            raise MandateError(f"this bank keeps accounts in {self.currency} only")
        receipt = self._already(principal, pm["transaction_id"], payee, amount)
        if receipt is None:
            (receipt,) = self.execute_payments([{"payer": principal, "payee": payee, "amount": amount,
                                                 "reference": pm["transaction_id"], "mandate": mandate_id(op_token),
                                                 "agent": agent}])
            self.metrics.inc("payments")
            self.metrics.inc("payment_volume", amount)
        return reply({"type": "agora.payment.receipt", "receipt": receipt})

    async def on_paid(self, ctx, data, handle):
        """Was this payment carried out? An agent asks that did not hear our answer. What it gets is final: a payment
        that was not carried out by now never will be (the order may still be on its way here), so the agent can act
        on a "no" at once. And it is about the past only. The same payment sent again might be refused for what
        has changed since (the budget, the term of the mandate, a clock), which says nothing about the first one.

        Only for a payer that has no account here the "no" is not final, and says so: nothing is remembered about people
        this bank does not know, and an account may be opened while the order is on its way. The date that comes with it
        tells the agent when its order has run out by this bank's clock; then it is."""
        q = verify_instruction(data["instruction"], "agora.paid")
        payer, agent = open_mandate_parties(data["openPaymentMandate"], VCT_OPEN_PAYMENT, any_age=True)
        ref = q.get("reference")
        if q["by"] != agent or not isinstance(ref, str) or not 0 < len(ref) <= 200:
            raise ProtocolError("only the agent that pays for this principal can ask about a payment")
        d = self.done.get(f"{payer}|{ref}")
        if d is not None and not d.get("never"):
            return reply({"type": "agora.payment.receipt", "receipt": d["receipt"]})
        if payer not in self.balances:
            return reply({"type": "agora.payment.none", "reference": ref, "final": False, "at": clock.now()})
        if d is None:
            self.note("never", {"payer": payer, "reference": ref})
            self.call_off(payer, ref, clock.now())
        return reply({"type": "agora.payment.none", "reference": ref, "final": True})

    def spent_since(self, payer: str, agent: str, since: float) -> float:
        return round(sum(x for t, x in self.spent.get(f"{payer}|{agent}", ()) if t >= since), 2)

    def call_off(self, payer: str, reference: str, at: float) -> None:
        self.done[f"{payer}|{reference}"] = {"payer": payer, "reference": reference, "never": True, "at": at}

    async def on_transfer(self, ctx, data, handle):
        """Transfer orders signed by the account holder: all of them or none, and each of them once per
        reference (an order sent again under a new signature is the same order)."""
        receipts: dict[tuple[str, str], str | None] = {}   # (who ordered it, reference) -> receipt, in the order asked
        new = []
        if len(data["orders"]) > self.max_orders:
            raise ProtocolError(f"at most {self.max_orders} orders at a time")
        for order_token in data["orders"]:
            o = verify_instruction(order_token, "agora.transfer-order")
            ref, amount = o.get("reference"), o.get("amount")
            if o.get("currency") != self.currency:
                raise ProtocolError(f"this bank keeps accounts in {self.currency} only")
            if not isinstance(ref, str) or not 0 < len(ref) <= 200 or not isinstance(o.get("to"), str) or not is_money(amount):
                raise ProtocolError("a transfer order needs a payee, a positive amount in whole cents and a reference")
            if (o["by"], ref) in receipts:
                raise ProtocolError("two orders with one reference")
            receipts[o["by"], ref] = self._already(o["by"], ref, o["to"], amount)
            if receipts[o["by"], ref] is None:
                new.append({"payer": o["by"], "payee": o["to"], "amount": amount, "reference": ref})
        for o, receipt in zip(new, self.execute_payments(new)):
            receipts[o["payer"], o["reference"]] = receipt
        return reply({"type": "agora.transfer.receipts", "receipts": list(receipts.values())})

    def housekeeping(self) -> None:
        super().housekeeping()
        now = clock.now()
        if now - self._seen_at > 12 * 3600.0:
            self._back_at = now
        self._seen_at = now
        if now - self._back_at < 30 * 86400.0:       # (it has been away, for however long: whoever waited for an answer all that time gets it before it is forgotten)
            return
        old = now - self.keep_receipts_s     # long after any mandate or order of the time has expired
        for key in [k for k, d in self.done.items() if d["at"] < old]:
            del self.done[key]
        for key in [k for k, v in self.spent.items() if v[0][0] < old]:
            self.spent[key] = [(t, x) for t, x in self.spent[key] if t >= old]
            if not self.spent[key]:
                del self.spent[key]

    async def on_balance(self, ctx, data, handle):
        """An account holder reads its own balance; the request is signed, so nobody can read someone else's."""
        did = verify_instruction(data["instruction"], "agora.balance")["by"]
        return reply({"type": "agora.balance", "did": did, "balance": round(self.balances.get(did, 0.0), 2)})

    async def on_statement(self, ctx, data, handle):
        """What came in on an account since a moment, oldest first: the receipts, 200 at a time (``skip`` those that were
        read already). For its holder only. An escrow finds payments with it whose payer went off without a word."""
        q = verify_instruction(data["instruction"], "agora.statement")
        since, skip = q.get("since"), q.get("skip", 0)
        if q.get("target") != self.did or not is_amount(since) or not is_count(skip, 0):
            raise ProtocolError("a statement is asked for from one bank, since a date")
        got = []
        for m in reversed(self.done.values()):          # (in the order they were made)
            if m["at"] < since - 3600.0:
                break
            if m.get("payee") == q["by"] and m["at"] > since:
                got.append(m)
        got.reverse()
        return reply({"type": "agora.statement", "receipts": [m["receipt"] for m in got[skip: skip + 200]],
                      "more": len(got) > skip + 200, "at": clock.now()})


# --------------------------------------------------------------------------- #
# Escrow
# --------------------------------------------------------------------------- #


class EscrowAgent(AgoraAgent):
    role = "escrow"
    description = "Neutral escrow: releases funds on proof of delivery, refunds on proven fraud"

    def __init__(self, *a, fee_bps: int = 50, bank=None, carriers: set[str] | None = None,
                 require_mandate: bool = True, reclaim_after_s: float = 24 * 3600.0,
                 claim_after_s: float = 72 * 3600.0, return_within_s: float = 7 * 86400.0, **kw):
        """``reclaim_after_s``: how long after funding a buyer can take its money back if no proof of delivery
        has reached the escrow. ``claim_after_s``: how long after delivery the seller can take the money if
        the buyer has neither confirmed nor disputed. Without these two, one silent party freezes the other's
        money for good. ``return_within_s``: how long the seller has to wait once the buyer has said that it is
        sending the goods back; if the carrier has not got them by then, they were kept."""
        super().__init__(*a, **kw)
        self.fee_bps = fee_bps
        self.require_mandate = require_mandate
        self.reclaim_after_s, self.claim_after_s, self.return_within_s = reclaim_after_s, claim_after_s, return_within_s
        self.complain_within_s = 60 * 86400.0
        self.keep_content_s = 30 * 86400.0 # information that was paid out without a word from its buyer is kept for it so long
        self.ask_carrier_s = 7 * 86400.0   # how long a carrier that does not answer can hold up a refund
        self.bank = bank  # Peer
        self.carriers = set(carriers or ())
        self.contracts: dict[str, dict] = {}
        self._by_checkout: dict[str, str] = {}   # hash of a checkout -> its one contract
        self._unpaid: dict[str, None] = {}       # contracts opened and not paid yet, oldest first
        self.max_unpaid = 5_000                  # opening one costs nothing, so there is a limit to how many are kept
        self._swept_at = self._tidied_at = 0.0
        self.books: dict[str, dict] = {}         # seller -> what was settled for it here (see on_record)
        self._closed: list[tuple[int, str]] = [] # (running number, contract), in the order contracts were closed
        self._seq = 0
        self._receipts: dict[str, float] = {}   # bank receipts already acted on (each one funds or bounces once), and when
        self._in_hand: set[str] = set()         # ... and those being acted on at this moment: in no snapshot (nobody waits for
                                                # anything with one of them before what will happen to it is on one of the lists)
        self.receipt_age_s = 30 * 86400.0       # older ones are not taken, so what was done with them can be forgotten
        self.bank_knows_s = 58 * 86400.0        # so long the bank can be asked once more to pay something out: it knows for sixty days what it has paid
        self._bounced: dict[str, list] = {}     # receipts of payments that were sent back -> [when, how much, why]
        self._returning: dict[str, dict] = {}   # ... and of those that are to go back: decided, and not yet confirmed by the bank
        self.unclaimed_s = 86400.0              # money that came in and that nobody has said a word about goes back after this
        self.forgotten_s = 30 * 86400.0         # an order that nobody comes back to is closed so long after somebody could have closed it
        self._forgotten: list[str] = []
        self._being_paid: set[str] = set()       # contracts for which the bank has been asked just now, and has not answered yet
        self._for_a_person: set[str] = set()     # ... and what nobody but a person can sort out: said once
        self._unread: list[list[float]] = []     # from when to when the bank could not say any more what had come in: we had been away for longer than it remembers
        self.patience_s = 10.0       # with a carrier that is asked about a parcel: less than whoever waits for our answer has with us
        self._read_until = self._read_at = 0.0  # the bank's statement: up to when, and when it was read last
        self.absence_s = 12 * 3600.0       # away for longer than this (switched off, asleep), it could not be told anything ...
        self._there = [[clock.now(), clock.now()]]     # ... and this is when it could: from, to
        self.quiet_s = math.inf            # after so long without a word from anybody it may be that nobody could reach it (a node: a minute) ...
        self._heard = clock.now()                      # ... when somebody has last said something to it ...
        self._quiet: list[list[float]] = []            # ... and when it was as quiet as that: from, to
        self._alive = clock.now()                      # when somebody has last said something to it, or has answered it ...
        self._cut: list[list[float]] = []              # ... and when neither was so for as long as that: it was not running, or cut off from everybody
        self.hears_out_s = 3600.0          # so long after that nobody has run out of time
        self.handlers.update({"agora.escrow.open": self.on_open, "agora.escrow.fund": self.on_fund, "agora.escrow.terms": self.on_terms,
                              "agora.escrow.status": self.on_status, "agora.escrow.release": self.on_release,
                              "agora.escrow.dispute": self.on_dispute, "agora.escrow.cancel": self.on_cancel,
                              "agora.escrow.delivered": self.on_delivered, "agora.escrow.collect": self.on_collect,
                              "agora.escrow.reclaim": self.on_reclaim, "agora.escrow.claim": self.on_claim,
                              "agora.escrow.returned": self.on_returned,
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

    async def on_terms(self, ctx, data, handle):
        """Where this escrow keeps its account, what it takes, whose word it goes by for parcels, and how long it waits for whom. (v0.8: who has accounts at several banks has
        to know from which one to pay.)"""
        return reply({"type": "agora.escrow.terms", "bank": self.bank.did if self.bank is not None else None, "feeBps": self.fee_bps, "carriers": sorted(self.carriers),
                      "reclaimAfterHours": self.reclaim_after_s / 3600.0, "claimAfterHours": self.claim_after_s / 3600.0, "returnWithinDays": self.return_within_s / 86400.0})

    async def on_open(self, ctx, data, handle):
        """Open an escrow for a seller-signed checkout the buyer's principal authorized.

        The seller checks the buyer's mandate before it takes an order, but a seller in league with a
        compromised buying agent would not. So the escrow checks it too: the order must fall inside the
        open checkout mandate the principal signed (what may be bought, how many, from whom), and only
        that principal's account may fund it."""
        co = verify_checkout(data["checkout"])
        if co["escrow"] != self.did:
            raise ProtocolError("checkout names a different escrow")
        self._shares(co)                 # what could not be paid out in the end is not taken on
        if co["lineItems"][0]["kind"] == PHYSICAL and (co.get("shipping") or {}).get("carrier") not in self.carriers:
            raise ProtocolError("this escrow does not know the carrier of this order, so it could not tell whether the goods arrived")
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
            contract = {"checkout": data["checkout"], "co": co, "status": "open", "payer": None, "principal": principal,
                        "funded_at": None, "locked_at": None, "delivered_at": None, "proof": None}
            self.note("contract", {"id": eid, "set": contract})
            self.contracts[eid] = contract
            self._by_checkout[h] = eid
            self._unpaid[eid] = None
        return reply({"type": "agora.escrow.opened", "escrowId": eid, "payTo": self.did,
                      "amount": co["total"]["amount"], "currency": co["total"]["currency"]})

    def _change(self, eid: str, *, receipt: str | None = None, **fields) -> dict:
        """One step in the life of a contract. It is written down first (``note``: a node's log), whole and in one
        entry, together with the bank receipt it used up, if any; then it is done. So a crash leaves the
        contract before the step or after it, and never a receipt that is used up for an order that is not paid."""
        self.note("contract", {"id": eid, "set": fields, "receipt": receipt})
        c = self.contracts[eid]
        c.update(fields)
        return c

    def _drop(self, eid: str) -> None:
        c = self.contracts.pop(eid, None)
        self._unpaid.pop(eid, None)
        if c is not None:
            self._by_checkout.pop(checkout_hash(c["checkout"]), None)

    def _forget_stale(self, keep_settled_s: float = 30 * 86400.0) -> None:
        """Opening a contract costs the caller nothing, so unpaid ones are kept only up to a limit: beyond it
        the oldest go (a payment that arrives for a forgotten contract is sent straight back). Settled
        contracts are dropped after a month; the seller's record (``books``) keeps their sum."""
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
        tid = r["transactionId"]
        if tid in self._returning and tid not in self._in_hand:
            await self._send_back(tid)
        if (back := self._bounced.get(tid)) is not None:       # the answer to that has not arrived, or it was away for long
            return reply({"type": "agora.escrow.fund_refused", "escrowId": data.get("escrowId"), "reason": back[2], "returned": back[1]})
        if tid in self._receipts or tid in self._in_hand:
            raise ProtocolError("this payment receipt was already used")
        # too old to be used, and, if we have read what came in at that time, too old to know whether it was: what was used
        # is remembered for so long. What came in while we were away and has not been read yet is sure to be unused
        late = clock.now() - r["at"] > self.receipt_age_s
        if late and r["at"] <= self._read_until and not any(a <= r["at"] <= b for a, b in self._unread):
            raise ProtocolError("this payment receipt is too old")
        # used up only once what it is for has been done and written down: if that fails (the bank does not answer,
        # the disk is full, this process dies), it can be shown again
        self._in_hand.add(tid)
        try:
            return await self._take_payment(r, data.get("escrowId"), "it came in too long ago: this escrow was away" if late else None)
        finally:
            self._in_hand.discard(tid)

    async def _take_payment(self, r: dict, meant_for, why: str | None = None) -> dict:
        tid = r["transactionId"]
        c = self.contracts.get(r["reference"])
        if why is not None:
            pass
        elif c is None or r["reference"] != meant_for:
            why = "the payment names no order of this escrow"
        elif c["status"] != "open":
            why = f"the order is {c['status']}, not open"
        elif abs(r["amount"] - c["co"]["total"]["amount"]) > 0.005 or r["currency"] != c["co"]["total"]["currency"]:
            why = "the payment is not the order's total"
        elif c.get("principal") and r["payer"] != c["principal"]:
            why = "the payment is not from the principal who authorized the order"
        elif r["at"] > c["co"]["exp"] + 300:   # the bank dates it: when it is shown here does not matter
            why = "the quote had expired when it was paid"
        if why is not None:
            # As with a settlement: what is going to happen is written down before the bank is asked, and from then on nothing
            # else can happen with this payment. Its order may well be open still, and the money gone while nobody has
            # noted it (the bank's answer was lost): the same receipt would then fund the order with other people's money
            plan = {"to": r["payer"], "amount": r["amount"], "currency": r["currency"], "reference": r["reference"], "why": why, "at": clock.now()}
            self.note("receipt", {"id": tid, "returning": plan})
            self._returning[tid] = plan
            await self._send_back(tid)
            return reply({"type": "agora.escrow.fund_refused", "escrowId": meant_for, "reason": why, "returned": r["amount"]})
        self._change(r["reference"], receipt=tid, status="funded", payer=r["payer"], funded_at=clock.now())
        self._receipts[tid] = clock.now()
        self._unpaid.pop(r["reference"], None)
        return reply({"type": "agora.escrow.funded", "escrowId": r["reference"],
                      "reclaimableAt": self._reclaimable_at(c)})

    async def _send_back(self, tid: str) -> None:
        """Send a payment back that it was decided to send back. (Named after its receipt: once, however often this is tried.)"""
        p = self._returning[tid]
        if self._too_late_to_ask(tid, p["at"], f"payment {tid} ({p['amount']:.2f}) was to go back to {p['to']}"):
            raise ProtocolError("this payment was to go back long ago, and nobody knows whether it has: whoever runs this escrow has to look at it")
        await self._pay([(p["to"], p["amount"], "bounce")], f"bounce:{tid}:{p['reference']}"[:180], p["currency"])
        if tid in self._returning:       # (else: somebody else finished it while we waited)
            self.note("receipt", {"id": tid, "back": [p["amount"], p["why"]]})
            self._bounced[tid] = [clock.now(), p["amount"], p["why"]]
            del self._returning[tid]
            self.metrics.inc("payments_returned")

    def _too_late_to_ask(self, what: str, since: float, words: str) -> bool:
        """The bank remembers what it has paid for a limited time. Asked after that, it would pay again, with other people's money: from then on this is
        for the person who runs the escrow. (Said once.)"""
        days = (clock.now() - since) / 86400.0
        if days * 86400.0 <= self.bank_knows_s:
            return False
        self.metrics.inc("payments_for_the_operator")
        if what not in self._for_a_person:
            self._for_a_person.add(what)
            log.error("%s: %s %.0f days ago, and the bank has never confirmed it. Whether the money has moved is on the bank's statement; if it is asked "
                      "again now, it may pay twice. Somebody has to look at it", self.name, words, days)
        return True

    def _state_of(self, eid: str) -> dict:
        """How an order stands. For a closed one the signed settlement comes along: it is a public record."""
        c = self.contracts.get(eid)
        if c is None:
            return {"escrowId": eid, "status": "unknown"}
        out = {"escrowId": eid, "status": c["status"], "checkoutHash": checkout_hash(c["checkout"]),
               "amount": c["co"]["total"]["amount"], "delivered": c.get("delivered_at") is not None}
        if c["status"] == "funded":
            out["fundedAt"] = c["funded_at"]                 # (the time that it takes to make something counts from here, for the buyer and for us: v0.8)
            out["reclaimableAt"] = self._reclaimable_at(c)   # until then the seller can still deliver
            if c["delivered_at"] is not None:
                out["claimableAt"] = self._claimable_at(c)   # from then on the seller can take the money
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
        """Have the bank carry out these transfers, all or none. Each has a reference of its own, by which the
        bank knows it again if it is sent a second time. Raises Refused if the bank said no (nothing moved);
        any other exception means we do not know. (A "no" is about this attempt, not about earlier ones.)"""
        tokens = [sign_instruction(self.key, {"type": "agora.transfer-order", "to": to, "amount": round(amt, 2),
                                              "currency": currency, "reference": f"{reference}:{i}:{role}"})
                  for i, (to, amt, role) in enumerate(orders) if amt > 0]
        if tokens:
            res = await self.send(self.bank.rpc_url, {"type": "agora.transfer", "orders": tokens})
            if self.status_data(res, "agora.transfer.receipts") is None:
                raise Refused("the bank did not execute the transfer")

    async def _settle(self, eid: str, final: str, reason: str, splits: list[dict], fee: float = 0.0) -> dict:
        """Pay out and close a contract, once.

        What is going to happen is written into the contract before the bank is called, and from then on
        nothing else can happen to it: a second instruction (a release racing a cancellation or a dispute)
        finds nothing left to settle. If the bank refuses, the contract is as it was before. If the bank's answer
        does not arrive, the money may or may not have moved, so the contract stays with its plan, and the
        plan is carried out again until the bank confirms it (``upkeep``). Going back to "funded" at that
        point, as v0.3 did, meant that a later refund could be paid on top of a release that had gone through.
        From then on a "no" does not lead back either: the bank may turn down the second order for a reason of
        its own (it finds it dated in the future, say) and have carried out the first.

        Whoever calls this has looked at the contract before; but it may have waited for somebody since, and others go on
        meanwhile. So whether there is anything left to settle is decided here, in the same breath as the plan is written down."""
        if self.contracts[eid]["status"] not in ("open", "funded"):
            raise ProtocolError("the order has been settled meanwhile, or is being settled")
        self._change(eid, status="settling", plan={"before": self.contracts[eid]["status"], "final": final, "reason": reason,
                                                   "splits": splits, "fee": fee, "at": clock.now()})
        return await self._carry_out(eid, first=True)

    async def _carry_out(self, eid: str, *, first: bool = False) -> dict:
        c = self.contracts[eid]
        plan = c["plan"]
        if self._too_late_to_ask(eid, plan["at"], f"order {eid} was to be paid out ({plan['final']})"):
            raise ProtocolError("this order was to be paid out long ago, and nobody knows whether it has been: whoever runs this escrow has to look at it")
        self._being_paid.add(eid)
        try:
            await self._pay([(s["to"], s["amount"], s["role"]) for s in plan["splits"]], f"{eid}:{plan['final']}",
                            c["co"]["total"]["currency"])
        except Refused as exc:
            if not first:
                self.metrics.inc("settlements_refused_later")
                raise ProtocolError("the order is being settled") from exc
            if c["status"] == "settling":
                self._change(eid, status=plan["before"], plan=None)
            raise
        except Exception as exc:  # noqa: BLE001
            self.metrics.inc("settlements_waiting_for_bank")
            raise ProtocolError("the bank could not be reached; the order is being settled") from exc
        finally:
            self._being_paid.discard(eid)
        if c["status"] == "settling":   # (else: someone else finished the same plan while we waited)
            settlement = make_settlement(self.key, escrow_id=eid, checkout_token=c["checkout"], status=plan["final"],
                                         reason=plan["reason"], splits=plan["splits"], fee=plan["fee"], said=c.get("said") if plan["reason"] == "returned" else None)
            # nothing is kept for a closed order but its record, and information whose buyer has not been heard of:
            # it paid for it, and the copy here may be the only way it ever gets it
            unread = plan["reason"] == UNCONFIRMED and c["co"]["lineItems"][0]["kind"] == INFORMATION
            self._change(eid, status=plan["final"], proof=c["proof"] if unread else None, plan=None, settled_at=clock.now(),
                         settlement=settlement, seq=self._seq + 1)
            self.enter_in_books(eid)
            await self.ingest([settlement])
            self.metrics.inc(plan["final"])
            self.metrics.inc("fees", plan["fee"])
        return reply({"type": "agora.settlement", "settlement": c["settlement"]})

    async def upkeep(self) -> None:
        """Finish what was begun: contracts whose payout the bank has not confirmed yet (it was down, or this
        process was).

        Every step of this round waits for somebody, and meanwhile others deal with the same orders. So each is looked at
        again when its turn comes; what was true when the round began does not count."""
        self.notice_absence()
        if clock.now() - self._alive > 0.5 * self.quiet_s and self.its_turn("knock", most=0.25 * self.quiet_s):
            await self._knock()
        self.housekeeping()
        for eid in [e for e, c in self.contracts.items() if c["status"] == "settling"]:
            c = self.contracts.get(eid)
            if c is None or c["status"] != "settling" or eid in self._being_paid:     # (whoever has asked the bank just now sees to it. A
                continue                                                    # second order beside the first, and its "no" would mean nothing)
            if self._too_late_to_ask(eid, c["plan"]["at"], f"order {eid} was to be paid out ({c['plan']['final']})"):
                continue
            try:
                await self._carry_out(eid)
                self.metrics.inc("settlements_finished_later")
            except Exception:  # noqa: BLE001  next time
                continue
        for tid in list(self._returning):
            if tid not in self._returning or self._too_late_to_ask(tid, self._returning[tid]["at"], f"payment {tid} ({self._returning[tid]['amount']:.2f}) was to go back to {self._returning[tid]['to']}"):
                continue
            try:
                await self._send_back(tid)
            except Exception:  # noqa: BLE001  next time
                break
        for eid in self._forgotten:
            # Nobody has come back for this money (a computer that was lost, say). Whoever could have had it for a month gets it
            # now: the buyer if nothing was delivered, and else the seller. (Unless somebody comes back at this very moment)
            c = self.contracts.get(eid)
            if c is None or c["status"] != "funded":
                continue
            try:
                await (self._reclaim(eid) if c["delivered_at"] is None else self._claim(eid))
                self.metrics.inc("orders_forgotten")
            except Exception:  # noqa: BLE001  tomorrow
                continue
        self._forgotten = []
        try:
            await self.read_statement()
        except Exception:  # noqa: BLE001  the bank cannot be reached: next time
            self.metrics.inc("statements_failed")

    async def read_statement(self, every_s: float = 3600.0) -> int:
        """Look at what has come in. An agent that goes off between paying and showing the receipt here (a power cut, and
        a month of holidays after it) leaves money behind that no order has. What nobody has said a word about for a
        day goes back to where it came from; if the agent comes to show the receipt after all, that is what it is told.
        Returns how many payments went back."""
        now = clock.now()
        if self.bank is None or now - self._read_at < every_s:
            return 0
        # from where it was read last, however long ago that is (this escrow may have been away itself: what it remembers
        # about receipts goes back as far, see ``housekeeping``)
        since, until = self._read_until or now - self.receipt_age_s + 86400.0, now - self.unclaimed_s
        self._read_at = now               # (also if it fails: it is a page of up to 200 receipts, and the next tick is seconds away)
        lost = [since, now - self.bank_knows_s] if since < now - self.bank_knows_s else None
        skip, returned, upto, last = 0, 0, until, since
        while True:
            ask = sign_instruction(self.key, {"type": "agora.statement", "target": self.bank.did, "since": since, "skip": skip})
            d = self.status_data(await self.send(self.bank.rpc_url, {"type": "agora.statement", "instruction": ask}), "agora.statement")
            if d is None:
                raise ProtocolError("the bank gives no statement")
            if lost is not None:
                # so long ago that the bank may not list it any more. What came in then and is not on our list is sure to be unused (that goes back as far, see
                # ``housekeeping``): whoever still has the receipt gets the money back when they show it
                self._unread.append(lost)
                log.warning("%s: nobody has read for %.0f days what came in here, and the bank remembers for %.0f. Money that came in before %s, and that nobody shows a receipt "
                            "for, may be on no list: compare the account with what is held (python -m agora.node.audit)", self.name, (now - since) / 86400.0,
                            self.bank_knows_s / 86400.0, day(lost[1]))
                lost = None
            for token in d["receipts"]:
                try:
                    said = jws_decode_unverified(token)[1]
                    tid, last = str(said["transactionId"]), max(last, float(said["at"]))
                    if tid in self._receipts or tid in self._bounced or tid in self._returning:
                        continue
                    r = verify_payment_receipt(token, bank=self.bank.did)
                    if r["payee"] != self.did or r["at"] > until:      # whoever paid in the last day is about to show it
                        continue
                    if self._silent_until(r["at"], self.unclaimed_s) > now:      # ... or could not, because we were not there
                        upto = min(upto, r["at"] - 1.0)
                        continue
                except Exception:  # noqa: BLE001  one that cannot be read must not keep the others from being read
                    self.metrics.inc("receipts_unreadable")
                    continue
                if str(r["reference"]).startswith("bounce:"):
                    # another escrow has sent this back to us (a seller had named its account to be paid on, say). Sent back once
                    # more it would go to and fro for ever: it stays, for the person who runs this escrow
                    self.note("receipt", {"id": tid})
                    self._receipts[tid] = now
                    self.metrics.inc("for_the_operator")
                    continue
                self._in_hand.add(tid)
                try:
                    await self._take_payment(r, None, "nobody said within a day what this payment is for")
                    returned += 1
                except Exception:  # noqa: BLE001  it is on the list of what is to go back, or could not be put there
                    if tid not in self._returning:
                        raise
                finally:
                    self._in_hand.discard(tid)
            if not d.get("more"):
                break
            skip += len(d["receipts"])
            self._read_until = max(self._read_until, min(upto, last - 1.0))      # so far it is done, whatever becomes of the next page
        self._read_until = max(self._read_until, upto)
        self.metrics.inc("unclaimed_returned", returned)
        return returned

    def housekeeping(self) -> None:
        super().housekeeping()
        now = clock.now()
        # (not while the statement has not been read as far: there, "not on this list" means that nobody has used it)
        self._unread = [x for x in self._unread if now - x[1] < 400 * 86400.0]
        old = min(now - self.receipt_age_s - 86400.0, self._read_until, *(a for a, _ in self._unread))
        if len(self._receipts) > 1000:
            self._receipts = {k: t for k, t in self._receipts.items() if t >= old}
        if len(self._bounced) > 1000:      # (rare, and its payer may be away for long)
            self._bounced = {k: x for k, x in list(self._bounced.items())[-100_000:] if x[0] >= now - 400 * 86400.0}
        if now - self._tidied_at > 86400.0:
            self._tidied_at = now
            self._forgotten = [eid for eid, c in self.contracts.items() if c["status"] == "funded" and now > self.forgotten_s + (
                self._reclaimable_at(c) if c["delivered_at"] is None else self._claimable_at(c))]
            for c in self.contracts.values():
                if c["proof"] is not None and c["status"] == "released" and now - c.get("settled_at", now) > self.keep_content_s:
                    c["proof"] = None

    # ---- the escrow's word on a seller
    def enter_in_books(self, eid: str) -> None:
        """A contract that was just closed (its running number is on it) goes on the list and on its seller's record."""
        c = self.contracts[eid]
        self._seq = max(self._seq, c["seq"])
        self._closed.append((c["seq"], eid))
        co = c["co"]
        row = self.books.setdefault(co["merchant"], self._blank_row())
        if c["status"] == "released":
            row["sales"] += 1
            row["gmv"] = round(row["gmv"] + co["total"]["amount"], 2)
            row["buyers"][co["buyer"]] = None
        elif c["status"] == "refunded":
            row["refunds"] += 1
            row["notWanted"] = row.get("notWanted", 0) + not_wanted(jws_decode_unverified(c["settlement"])[1])      # (our own signature)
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
        return {"sales": 0, "refunds": 0, "notWanted": 0, "cancelled": 0, "gmv": 0.0, "buyers": {}, "complaints": {}}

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
        if c.get("complaint") is None:
            self._change(instr["escrowId"], complaint=str(instr.get("reason", ""))[:80])
            self.enter_complaint(instr["escrowId"])
            self.metrics.inc("complaints")
        return reply({"type": "agora.escrow.complaint_noted", "escrowId": instr["escrowId"]})

    def enter_complaint(self, eid: str) -> None:
        co = self.contracts[eid]["co"]
        self.books.setdefault(co["merchant"], self._blank_row())["complaints"][co["buyer"]] = None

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
        splits, fee = self._shares(self.contracts[eid]["co"])
        return await self._settle(eid, "released", reason, splits, fee)

    def _shares(self, co: dict) -> tuple[list[dict], float]:
        """Who gets what of the price of an order, and what is left for the escrow."""
        amount = co["total"]["amount"]
        if co["referral"]["bps"] + self.fee_bps > 10_000:
            raise ProtocolError("the referral rate and the escrow fee exceed the price")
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
        if any(s["to"] == self.did for s in splits):
            raise ProtocolError("the escrow has no share in the price of an order it holds the money for")
        return splits, fee

    async def _refund(self, eid: str, reason: str, final: str = "refunded") -> dict:
        c = self.contracts[eid]
        return await self._settle(eid, final, reason, [{"to": c["payer"], "amount": c["co"]["total"]["amount"], "role": "refund"}])

    async def on_release(self, ctx, data, handle):
        instr = verify_instruction(data["instruction"], "agora.release")
        c = self.contracts[instr["escrowId"]]
        if instr["by"] != c["co"]["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can release a funded escrow")
        return await self._pay_out(instr["escrowId"], str(instr.get("reason", "buyer-confirmed"))[:80])

    # ---- delivery on record, and what each side can do when the other goes silent
    async def execute(self, ctx, handle):
        now = clock.now()
        if now - self._heard > self.quiet_s:
            self._quiet = [*self._quiet[-99:], [self._heard, now]]
        self._heard = now
        self._in_touch()
        return await super().execute(ctx, handle)

    def _in_touch(self) -> None:
        now = clock.now()
        if now - self._alive > self.quiet_s:
            self._cut = [*self._cut[-99:], [self._alive, now]]
        self._alive = now

    async def _knock(self) -> None:
        """Nobody has said anything for half a minute. In a small network that is so for hours, and means nothing; or this escrow is cut off, and then nobody answers it either.
        (Somebody on another machine, if it knows one: what runs on the same answers when the line is down, too.)"""
        here, peers = _host(self.base_url), list(self.peers.values())
        some = [p for p in peers if _host(p.base_url) != here][:4] or peers[:4]
        if any(await asyncio.gather(*(self.is_there(p) for p in some))):
            self._in_touch()

    def notice_absence(self) -> None:
        """At every tick, and when a node starts: has this escrow been away?"""
        now = clock.now()
        if now - self._there[-1][1] > self.absence_s:
            self._there = [x for x in self._there if now - x[1] < 90 * 86400.0] + [[now, now]]
        self._there[-1][1] = now

    def _silent_until(self, since: float, for_s: float) -> float:
        """When somebody who has said nothing since then has had its time. Silence counts only while there is somebody to talk to: for
        half a day of that time this escrow must have been there itself. (Else the first thing it does after two days
        of repairs is to send away the money of a buyer who has been knocking all the time.) With an escrow that is hardly
        ever there it is over two weeks later all the same: nobody's money waits for ever.

        And if the last hours of that time were hours in which it was not running, or cut off, there is one more hour from when it was back, as often as that happens. (Else
        whoever asks first when it is back has the money, and somebody who has said no in time, to an escrow that was not there, has lost: the seventeenth verification, and the
        eighteenth.) If it was here, and others answered it, and nobody said anything to it, that may still be because nobody could (its address leads nowhere any more),
        but as a rule because nobody had anything to say: that is worth one such hour, and not another one after it for two weeks (the nineteenth, and the twentieth)."""
        now, latest = clock.now(), since + for_s + 14 * 86400.0
        there = sum(max(0.0, b - max(a, since)) for a, b in self._there) + now - max(since, self._there[-1][1])
        missing = min(for_s, self.absence_s) - there
        due = max(since + for_s, min(now + missing, latest) if missing > 0 else 0.0)
        for gone, back in sorted([(a[1], b[0]) for a, b in zip(self._there, self._there[1:])] + [(a, b) for a, b in self._cut]) if self._cut or len(self._there) > 1 else ():
            if since < back and gone < due < back + self.hears_out_s:
                due = min(back + self.hears_out_s, latest)
        return max([due, *(min(back + self.hears_out_s, latest) for gone, back in self._quiet if since < back and gone < due)])

    def _reclaimable_at(self, c: dict) -> float:
        """From then on a buyer to whom nothing has come can have its money back. (What is made when it is ordered may take as long as its seller has said before, and the
        buyer has agreed to.)

        The days the seller said are counted once, from the funding: the thing is being made in those days. A lock that comes later still adds one waiting
        time, as ``on_lock`` says, but never a second lead: else a seller who locks a minute before the buyer could reclaim would hold a thirty-day order
        for sixty days (the fifteenth verification). So the hold is at most the days agreed plus two waiting times, whatever the seller does."""
        lead = float((c["co"].get("shipping") or {}).get("leadDays", 0)) * 86400.0
        return max(self._silent_until(c["funded_at"], self.reclaim_after_s + lead),
                   self._silent_until(max(c["funded_at"], c.get("locked_at") or 0.0), self.reclaim_after_s))

    def _claimable_at(self, c: dict) -> float:
        back = c.get("disputed_at")
        return max(self._silent_until(c["delivered_at"], self.claim_after_s),
                   self._silent_until(back, self.return_within_s) if back is not None else 0.0)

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
            self._change(eid, locked_at=clock.now())
        return reply({"type": "agora.escrow.locked", "escrowId": eid, "deliverBy": self._reclaimable_at(c)})

    async def on_delivered(self, ctx, data, handle):
        """Proof that an order was delivered: for goods the carrier's signed receipt, for information the
        seller-signed content itself, which must be the content the checkout committed to by hash. The escrow
        keeps the proof and hands it to the buyer on request. From here on the buyer can no longer take the
        money back for non-delivery, only dispute with evidence; and if the buyer stays silent, the seller
        can claim the money after ``claim_after_s``."""
        eid = data["escrowId"]
        c = self.contracts[eid]
        if c["status"] != "funded":
            raise ProtocolError("there is no funded order to deliver")
        self._delivered(eid, data["proof"])
        return reply({"type": "agora.escrow.delivery_noted", "escrowId": eid, "claimableAt": self._claimable_at(c)})

    def _delivered(self, eid: str, proof: str) -> None:
        c = self.contracts[eid]
        co, item = c["co"], c["co"]["lineItems"][0]
        if item["kind"] == "information":
            content = verify_content(proof)
            ok = (content["producer"] == co["merchant"] and content["buyer"] == co["buyer"]
                  and content["offerId"] == item["offerId"] and content["contentHash"] == co.get("contentHash"))
        else:
            d = verify_delivery(proof)
            ok = d["status"] == "delivered" and self._our_parcel(c, d)
        if not ok:
            raise ProtocolError("this is not proof of delivery for this order")
        if c["delivered_at"] is None:
            self._change(eid, delivered_at=clock.now(), proof=proof)

    async def on_collect(self, ctx, data, handle):
        """The buyer asks how its order stands and collects what was delivered through the escrow. For an
        order that is closed, it gets the settlement again: the answer that carried it may never have arrived. And if
        it was away so long that the seller claimed the money, it still gets the information it paid for."""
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
               "proof": c["proof"] if c["status"] in ("funded", "released") else None}
        if c["status"] == "funded":
            out["reclaimableAt"] = self._reclaimable_at(c)
            if c["delivered_at"] is not None:
                out["claimableAt"] = self._claimable_at(c)
        elif c.get("settlement"):
            out["settlement"] = c["settlement"]
        return reply(out)

    async def _find_parcel(self, eid: str) -> bool:
        """The money of an order is about to go back. Ask its carrier whether it delivered it. If it did, its receipt
        goes on record; if it did not, it will not do it any more. Returns whether it has answered."""
        c = self.contracts[eid]
        peer = self.peers.get(c["co"]["shipping"]["carrier"])
        if peer is None:
            return True
        what = sign_instruction(self.key, {"type": "agora.call-off", "checkout": c["checkout"]})
        try:
            async with asyncio.timeout(self.patience_s):
                d = self.status_data(await self.send(peer.rpc_url, {"type": "agora.call-off", "order": what})) or {}
        except Exception:  # noqa: BLE001
            return False
        if d.get("type") == "agora.delivery" and c["status"] == "funded":
            self._delivered(eid, d["delivery"])
        return d.get("type") in ("agora.delivery", "agora.delivery.none")     # (an error is no answer to that)

    async def on_reclaim(self, ctx, data, handle):
        """The buyer takes its money back: nothing was delivered and the waiting time is over. If the seller had
        announced that it was about to ship, the carrier is asked first: its word may not have got here."""
        instr = verify_instruction(data["instruction"], "agora.reclaim")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        if instr["by"] != c["co"]["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can reclaim a funded escrow")
        return await self._reclaim(eid)

    async def _reclaim(self, eid: str) -> dict:
        c = self.contracts[eid]
        if c["delivered_at"] is not None:
            raise ProtocolError("the order was delivered: confirm it, or dispute it with evidence")
        if clock.now() < self._reclaimable_at(c):
            raise ProtocolError("too early: the seller still has time to deliver")
        if c["locked_at"] is not None and c["co"]["lineItems"][0]["kind"] == "physical":
            sure = await self._find_parcel(eid)
            if c["status"] != "funded" or c["delivered_at"] is not None:
                raise ProtocolError("the order was delivered: confirm it, or dispute it with evidence")
            if not sure and clock.now() < self._reclaimable_at(c) + self.ask_carrier_s:
                raise ProtocolError(f"{NO_WORD} whether this order was delivered: try again later")
        # A refund counts against the seller, so it takes the seller's own signature that it had the order: the lock.
        # Without one, all that is known is that somebody paid. Else a rival could pay, tell the seller nothing, take
        # its money back a day later, and repeat that until the seller's record is ruined, for free
        done = await self._refund(eid, "not-delivered", "refunded" if c["locked_at"] is not None else "cancelled")
        self.metrics.inc("reclaimed")
        return done

    async def on_claim(self, ctx, data, handle):
        """The seller takes the money: it delivered, and the buyer neither confirmed nor disputed in time."""
        instr = verify_instruction(data["instruction"], "agora.claim")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        if instr["by"] != c["co"]["merchant"] or c["status"] != "funded":
            raise ProtocolError("only the seller can claim a funded escrow")
        return await self._claim(eid)

    async def _claim(self, eid: str) -> dict:
        c = self.contracts[eid]
        if c["delivered_at"] is None or clock.now() < self._claimable_at(c):
            raise ProtocolError("too early: no delivery on record, or the buyer still has time to answer")
        if c["co"]["lineItems"][0]["kind"] == PHYSICAL:
            # the parcel may have come back, and the buyer's agent is off, or its word has not got here
            back = await self._came_back(eid)
            if c["status"] != "funded":
                raise ProtocolError("the order has been settled meanwhile")
            if back:
                return await self._refund(eid, "returned")
            if clock.now() < self._claimable_at(c):
                raise ProtocolError("too early: the buyer is sending it back")      # it has said so while the carrier was asked, or the carrier says so
            if back is None and clock.now() < self._claimable_at(c) + self.ask_carrier_s:
                raise ProtocolError(f"{NO_WORD} whether the parcel came back: try again later")
        done = await self._pay_out(eid, UNCONFIRMED)
        self.metrics.inc("claimed")
        return done

    async def _came_back(self, eid: str) -> bool | None:
        """Does the carrier of a delivered order have the parcel again? None: it cannot be asked just now. If it is on its way
        back and the buyer has not said so here (its node went off after it had told the carrier), that is noted now."""
        c = self.contracts[eid]
        peer = self.peers.get(c["co"]["shipping"]["carrier"])
        if peer is None:
            return False
        try:
            async with asyncio.timeout(self.patience_s):
                d = self.status_data(await self.send(peer.rpc_url, {"type": "agora.track", "checkout": c["checkout"]})) or {}
        except Exception:  # noqa: BLE001
            return None
        if d.get("type") not in ("agora.delivery", "agora.delivery.none"):      # an error is no answer: it may have the parcel, and
            return None                                                       # no room to write that down
        self._handed_on(eid, d.get("order"))
        since = d.get("expected")
        if d.get("returned") is None and is_amount(since) and c.get("disputed_at") is None and c["status"] == "funded":
            self._change(eid, disputed_at=min(clock.now(), max(c["delivered_at"], since)))
        try:
            return d.get("returned") is not None and self._proves(c, d["returned"]) == "returned"
        except Exception:  # noqa: BLE001  what cannot be read proves nothing
            return False

    async def on_returned(self, ctx, data, handle):
        """The carrier has a parcel back and says so itself: its receipt is what the buyer gets its money back for,
        whether or not the buyer's agent is there to show it."""
        eid = data["escrowId"]
        c = self.contracts[eid]
        if c["status"] != "funded":
            raise ProtocolError("there is no funded order to refund")
        if c["co"]["lineItems"][0]["kind"] != PHYSICAL or self._proves(c, data["proof"]) != "returned":
            raise ProtocolError("this is not proof that this order came back")
        self._handed_on(eid, data.get("order"))
        return await self._refund(eid, "returned")

    def _handed_on(self, eid: str, order) -> None:
        """Why it goes back, in the words of the buyer, who has told the carrier. (The buyer tells us as well; but while this escrow was away it could not, and the carrier is
        here first when it is back. Then all that was known was that the goods had come back, and that counted against a seller who had done nothing wrong, and three of
        them made it a cheat in the eyes of the labelers: the nineteenth verification.)"""
        c = self.contracts[eid]
        if order is None or c["co"]["lineItems"][0]["kind"] != PHYSICAL:
            return
        try:
            p = verify_instruction(order, "agora.return-order", max_age_s=math.inf)
        except Exception:  # noqa: BLE001  what cannot be read says nothing
            return
        if p["by"] == c["co"]["buyer"] and p.get("checkout") == c["checkout"] and p["at"] >= (c.get("said_at") or 0.0):
            self._says_why(eid, p)

    def _says_why(self, eid: str, instr: dict) -> None:
        """(Until it is settled, the last word counts: a person can press the wrong button.)"""
        if (why := instr.get("reason")) in (NOT_AS_DESCRIBED, NOT_WANTED):
            if why != self.contracts[eid].get("said"):
                self._change(eid, said=why, said_at=instr["at"])
            else:
                self.contracts[eid]["said_at"] = instr["at"]       # (said again, every ten minutes: nothing to write down)

    async def on_cancel(self, ctx, data, handle):
        """The seller calls an order off before it is settled (sold out, cannot ship): the payer gets
        everything back. Only the seller can do this, and it can only cost the seller itself.

        What has been delivered cannot be called off: the instruction may be from before (it was late, not lost), and
        the buyer would have the goods and the money. A seller that wants to give the money back for something it
        did deliver says so (``delivered: true``). That is a refund, and goes on its record as one: else a seller of
        fakes would call an order off as soon as it hears that the parcel is on its way back."""
        instr = verify_instruction(data["instruction"], "agora.cancel")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        co = c["co"]
        if instr["by"] != co["merchant"] or c["status"] not in ("open", "funded"):
            raise ProtocolError("only the seller can cancel an order that is not settled yet")
        knows = instr.get("delivered") is True
        if c["status"] == "funded" and c.get("locked_at") is not None and c["delivered_at"] is None and co["lineItems"][0]["kind"] == PHYSICAL:
            sure = await self._find_parcel(eid)
            if c["status"] != "funded":
                raise ProtocolError("only the seller can cancel an order that is not settled yet")
            if not sure:
                raise ProtocolError(f"{NO_WORD} whether this order was delivered: try again later")
        if c["delivered_at"] is not None and not knows:
            raise ProtocolError("the order was delivered")
        amount = co["total"]["amount"]
        splits = [{"to": c["payer"], "amount": amount, "role": "refund"}] if c["status"] == "funded" else []
        self._unpaid.pop(eid, None)
        return await self._settle(eid, "refunded" if c["delivered_at"] is not None else "cancelled",
                                  str(instr.get("reason", "seller-cancelled"))[:80], splits)

    async def on_dispute(self, ctx, data, handle):
        """The buyer wants its money back for something that was delivered. What decides is evidence: a text that is
        not the promised one, under the seller's own signature; the carrier's receipt for goods that came
        back. Goods take time to come back, so for these the buyer can say so first, once: the seller then has to
        wait ``return_within_s`` before it can take the money. A buyer that says it and keeps the goods gains
        nothing but that delay.

        It can say why, too: that the goods are not what the offer said, or that they are and it does not want them. That is its word and
        nothing else, and changes nothing about the money. It stands in the settlement, and only the first of the two counts against the seller."""
        instr = verify_instruction(data["instruction"], "agora.dispute")
        eid = instr["escrowId"]
        c = self.contracts[eid]
        co = c["co"]
        if instr["by"] != co["buyer"] or c["status"] != "funded":
            raise ProtocolError("only the buyer can dispute a funded escrow")
        if co["lineItems"][0]["kind"] == PHYSICAL:
            self._says_why(eid, instr)
        try:
            reason = self._proves(c, data.get("evidence"))
        except Exception:  # noqa: BLE001  what cannot be read proves nothing
            reason = None
        if reason is not None:
            return await self._refund(eid, reason)
        if co["lineItems"][0]["kind"] == PHYSICAL:
            if c.get("disputed_at") is None:
                self._change(eid, disputed_at=clock.now())
            if clock.now() < c["disputed_at"] + self.return_within_s:
                return reply({"type": "agora.dispute.noted", "escrowId": eid, "until": c["disputed_at"] + self.return_within_s})
        return reply({"type": "agora.dispute.rejected", "escrowId": eid})

    def _our_parcel(self, c: dict, d: dict) -> bool:
        return (d["checkoutHash"] == checkout_hash(c["checkout"]) and d["carrier"] in self.carriers
                and d["carrier"] == (c["co"].get("shipping") or {}).get("carrier"))

    def _proves(self, c: dict, evidence) -> str | None:
        """What a buyer's evidence shows about an order, if it is a reason for a refund."""
        co = c["co"]
        if co["lineItems"][0]["kind"] == INFORMATION:
            content = verify_content(evidence)  # producer-signed: non-repudiable
            if (content["producer"] == co["merchant"] and content["buyer"] == co["buyer"]
                    and content["offerId"] == co["lineItems"][0]["offerId"]
                    and content["contentHash"] != co.get("contentHash")):
                return "hash-mismatch"
            return None
        d = verify_delivery(evidence)
        return "returned" if d["status"] == "returned" and self._our_parcel(c, d) else None


# --------------------------------------------------------------------------- #
# Logistics
# --------------------------------------------------------------------------- #


class LogisticsAgent(AgoraAgent):
    """The carrier is the one party that can say what happened in the physical world: a parcel was handed
    over, a parcel came back. Escrows release and refund money on its signed word, so it must not sign on
    request alone. Nothing physical exists here, so whether a parcel was really delivered or really came
    back is a question for ``confirm_delivery`` and ``confirm_return`` (a simulation answers them from what
    its world knows; a real carrier from its own scans). Without them a delivery is taken on the seller's
    word and a return on the buyer's: fine for a demo, not for money.

    It takes parcels for orders that are paid for: before it ships one it asks the order's escrow, which has to be one
    it works with, whether it holds the money. (A carrier that knows no escrow at all takes anything.) And it tells
    the escrow itself what it delivered. If that were left to the seller, a seller that went down between shipping
    and telling would lose the goods: the buyer could take its money back for non-delivery."""

    role = "logistics"
    description = "Carrier: ships orders and signs delivery and return receipts"

    def __init__(self, *a, confirm_delivery=None, confirm_return=None, **kw):
        super().__init__(*a, **kw)
        self.confirm_delivery = confirm_delivery   # callable(checkout payload) -> bool: was the parcel handed over?
        self.confirm_return = confirm_return       # callable(checkout payload) -> bool: did the parcel come back?
        # checkout hash -> {"receipt", "returned": the return receipt or None, "expects", "expectsSince": the checkout of a
        # parcel that is on its way back, and since when, "escrow", "escrowId", "told", "toldBack": does the escrow know of the
        # delivery, and of the return?}
        self.shipped: dict[str, dict] = {}
        self._to_tell: dict[str, None] = {}    # parcels their escrow has not confirmed knowing about
        self.max_parcels, self.keep_parcels_s = 100_000, 60 * 86400.0     # how many are remembered, and for how long
        self._off: dict[str, None] = {}        # of these, the ones that were called off: at most a tenth
        self._tidied_at = 0.0
        self.handlers.update({"agora.ship": self.on_ship, "agora.return": self.on_return, "agora.track": self.on_track,
                              "agora.call-off": self.on_call_off})

    def card_skills(self):
        return super().card_skills() + [skill("agora.ship", "Ship", "Ship an order and sign a delivery receipt",
                                         ["logistics"])]

    async def on_ship(self, ctx, data, handle):
        order = verify_instruction(data["order"], "agora.ship-order")
        co = verify_checkout_signature(order["checkout"])   # the seller ships what it signed, whenever
        if order["by"] != co["merchant"]:
            raise ProtocolError("only the seller of an order can ship it")
        if (co.get("shipping") or {}).get("carrier") != self.did:
            raise ProtocolError("this order names another carrier")
        h = checkout_hash(order["checkout"])
        if h not in self.shipped:   # asked again for the same order, the same parcel's receipt is shown again
            if await self._paid_for(co, h, order.get("escrowId")) is False:
                raise ProtocolError("the escrow of this order holds no money for it, or is not one this carrier works with")
        if h not in self.shipped:   # (it may have been called off, or shipped, while we asked)
            if self.confirm_delivery is not None and not self.confirm_delivery(co):
                raise ProtocolError("no parcel was handed over for this order")
            self.metrics.inc("shipments")
            token = make_delivery(self.key, checkout_hash=h, merchant=co["merchant"], buyer=co["buyer"], status="delivered",
                                  region=(co.get("shipping") or {}).get("region"))
            parcel = {"receipt": token, "returned": None, "escrow": co["escrow"], "escrowId": order.get("escrowId"),
                      "told": not isinstance(order.get("escrowId"), str), "at": clock.now()}
            self._remember(h, parcel)
            if not parcel["told"]:
                self._to_tell[h] = None
                await self._tell_escrow(h)
        if self.shipped[h].get("never"):
            raise ProtocolError("this order was called off")
        return reply({"type": "agora.delivery", "delivery": self.shipped[h]["receipt"]})

    async def on_call_off(self, ctx, data, handle):
        """The seller will not ship an order after all, or its escrow is about to send the money back. If it was
        shipped, the answer is the receipt. If not, it never will be: a shipping order that arrives after this
        one (it was late, not lost) is not carried out. (What nobody has paid for would not be shipped anyway, so
        there is nothing to remember about it.)"""
        order = verify_instruction(data["order"], "agora.call-off")
        co = verify_checkout_signature(order["checkout"])
        if order["by"] not in (co["merchant"], co["escrow"]):
            raise ProtocolError("only the seller of an order, or its escrow, can call it off")
        h = checkout_hash(order["checkout"])
        if h not in self.shipped:
            known = order["by"] == co["escrow"] and order["by"] in self.peers
            paid = known or await self._paid_for(co, h, order.get("escrowId")) is not False
            if paid and h not in self.shipped:
                self._remember(h, {"receipt": None, "returned": None, "never": True, "told": True, "at": clock.now()})
        parcel = self.shipped.get(h)
        if parcel is None or parcel.get("never"):
            return reply({"type": "agora.delivery.none", "checkoutHash": h})
        return reply({"type": "agora.delivery", "delivery": parcel["receipt"]})

    async def _paid_for(self, co: dict, h: str, escrow_id) -> bool | None:
        """Does the escrow of this order hold the money for it? None: it cannot be asked just now, or this carrier knows
        no escrow, and has to go by the seller's word."""
        peer = self.peers.get(co["escrow"])
        if peer is None or "escrow" not in peer.roles:
            return False if self.peers_with_role("escrow") else None
        try:
            d = self.status_data(await self.send(peer.rpc_url, {"type": "agora.escrow.status", "escrowId": str(escrow_id)}),
                                 "agora.escrow.status")
        except Exception:  # noqa: BLE001
            return None
        return None if d is None else d.get("status") == "funded" and d.get("checkoutHash") == h

    def _remember(self, h: str, parcel: dict) -> None:
        self.note("parcel", {"hash": h, "set": parcel})
        self.shipped[h] = parcel
        if parcel.get("never"):         # (calling off costs nothing: that must not push out what is known about real parcels)
            self._off[h] = None
            if len(self._off) > self.max_parcels // 10:
                self._forget(next(iter(self._off)))
        if len(self.shipped) > self.max_parcels:
            self._forget(next(iter(self.shipped)))

    def _forget(self, h: str) -> None:
        self.shipped.pop(h, None)
        self._off.pop(h, None)
        self._to_tell.pop(h, None)

    def housekeeping(self) -> None:
        super().housekeeping()
        now = clock.now()
        if now - self._tidied_at > 86400.0:       # long after anything about them can still be asked
            self._tidied_at = now
            for h in [h for h, p in self.shipped.items() if now - p.setdefault("at", now) >= self.keep_parcels_s]:
                self._forget(h)

    async def on_track(self, ctx, data, handle):
        """Was this order delivered? Whoever has the signed checkout is a party to it, or its escrow."""
        co = verify_checkout_signature(data["checkout"])
        h = checkout_hash(data["checkout"])
        parcel = self.shipped.get(h)
        if parcel is None or parcel.get("never"):
            return reply({"type": "agora.delivery.none", "merchant": co["merchant"]})
        if parcel.get("expects") and parcel["returned"] is None and self._is_back(parcel["expects"]):
            self._sign_for_return(h, parcel["expects"])         # (it is in the house, and nobody has looked yet)
        return reply({"type": "agora.delivery", "delivery": parcel["receipt"],
                      **({"returned": parcel["returned"]} if parcel["returned"] else
                         {"expected": parcel["expectsSince"]} if parcel.get("expectsSince") else {}),
                      **({"order": parcel["order"]} if parcel.get("order") else {})})

    @staticmethod
    def untold(parcel: dict) -> bool:
        return not parcel.get("told", True) or bool(parcel.get("returned")) and not parcel.get("toldBack")

    async def _tell_escrow(self, h: str) -> None:
        """Put a delivery, and a parcel that came back, on record at the escrow that holds the money for it (if it is
        one this carrier knows)."""
        parcel = self.shipped.get(h) or {}
        peer = self.peers.get(parcel.get("escrow", ""))
        if peer is None or not isinstance(parcel.get("escrowId"), str):
            self._to_tell.pop(h, None)   # the seller tells it, or the buyer
            return
        for what, proof, told in (("agora.escrow.delivered", "receipt", "told"), ("agora.escrow.returned", "returned", "toldBack")):
            if not parcel.get(proof) or parcel.get(told):
                continue
            try:
                answer = self.status_data(await self.send(peer.rpc_url, {"type": what, "escrowId": parcel["escrowId"], "proof": parcel[proof],
                                                                         **({"order": parcel["order"]} if proof == "returned" and parcel.get("order") else {})}))
            except Exception:  # noqa: BLE001  not reachable: at the next tick
                return
            if answer is None:
                return
            parcel[told] = True          # noted, or the order is closed already: either way nothing more to say
        self._to_tell.pop(h, None)

    async def upkeep(self) -> None:
        self.housekeeping()
        for h, parcel in list(self.shipped.items()):
            try:
                if parcel.get("expects") and parcel["returned"] is None and self._is_back(parcel["expects"]):
                    self._sign_for_return(h, parcel["expects"])
            except Exception:  # noqa: BLE001  one that cannot be looked up does not keep the others waiting
                self.metrics.inc("parcels_not_looked_up")
        for h in list(self._to_tell):
            await self._tell_escrow(h)

    def _is_back(self, checkout_token: str) -> bool:
        return self.confirm_return is None or bool(self.confirm_return(verify_checkout_signature(checkout_token)))

    def _sign_for_return(self, h: str, checkout_token: str) -> None:
        co = verify_checkout_signature(checkout_token)
        self.metrics.inc("returns")
        token = make_delivery(self.key, checkout_hash=h, merchant=co["merchant"], buyer=co["buyer"], status="returned", region=None)
        self.note("parcel", {"hash": h, "set": {"returned": token}})
        self.shipped[h]["returned"] = token
        self._to_tell[h] = None

    @staticmethod
    def _why(parcel: dict) -> str | None:
        return jws_decode_unverified(parcel["order"])[1].get("reason") if parcel.get("order") else None      # (its signature was checked when it came)

    async def on_return(self, ctx, data, handle):
        """The buyer sends a parcel back. The answer is the receipt for it, once it is here; until then the buyer is told
        that it is expected, and asks again. The escrow hears of it from this carrier too: the buyer may be away when
        the parcel comes in, or its agent may go off with the receipt in its hand."""
        order = verify_instruction(data["order"], "agora.return-order")
        co = verify_checkout_signature(order["checkout"])
        if order["by"] != co["buyer"]:
            raise ProtocolError("only the buyer can return an order")
        h = checkout_hash(order["checkout"])
        parcel = self.shipped.get(h)
        if parcel is None or parcel.get("never"):
            raise ProtocolError("this carrier did not deliver that order")
        if order.get("reason") in (NOT_AS_DESCRIBED, NOT_WANTED) and order["reason"] != self._why(parcel) and not parcel.get("toldBack") \
                and len(data["order"]) <= 2 * len(order["checkout"]) + 2_000 and parcel.get("orders", 0) < 10:       # (nothing else in it, and not for ever: it is written down)
            said = {"order": data["order"], "orders": parcel.get("orders", 0) + 1}
            self.note("parcel", {"hash": h, "set": said})       # (for the escrow, which believes the buyer's signature and not ours)
            parcel.update(said)
        if parcel["returned"] is None:
            if not self._is_back(order["checkout"]):
                if not parcel.get("expects"):
                    coming = {"expects": order["checkout"], "expectsSince": clock.now()}
                    self.note("parcel", {"hash": h, "set": coming})
                    parcel.update(coming)
                return reply({"type": "agora.return.expected", "checkoutHash": h})
            self._sign_for_return(h, order["checkout"])
        return reply({"type": "agora.delivery", "delivery": parcel["returned"]})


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
            # what was as described and not wanted after all says nothing about the seller, for or against (else whoever wants to look better has friends order
            # and send back, which costs them nothing)
            counted = [(t, s) for t, s in items if not not_wanted(s)]
            refunds = [t for t, s in counted if s["status"] == "refunded"]
            rate = len(refunds) / max(1, len(counted))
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
                    back = r["refunds"] - r.get("notWanted", 0)
                    rate = (r["complaints"] + back) / max(1, r["buyers"] + back)
                    if rate >= self.refund_rate and due(did, "scam-risk"):
                        out.append(make_label(self.key, subject=did, subject_type="agent", label="scam-risk",
                                              severity=min(1.0, rate + 0.3), evidence=[d["record"]]))
        return out

    async def on_query(self, ctx, data, handle):
        labels = [self.store.labels[k][0] for k in self.store.labels_by_subject.get(data["subject"], [])]
        return reply({"type": "agora.labels", "labels": labels})


__all__ = ["BankAgent", "EscrowAgent", "LogisticsAgent", "LabelerAgent"]
