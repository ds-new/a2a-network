# A2A Agora v0.3: second verification round

Summary: 5 BLOCKING, 4 SHOULD FIX, 5 MINOR. Reproducibility: holds (identical reports for every seed, round count and PYTHONHASHSEED tried).

Setup: working copy /home/claude/work/verify2 (`agora.__file__` resolves there). tests/test_hardening.py passes (16 tests). All scripts are under /tmp/verify2/ and run with
`PYTHONPATH=/home/claude/work/verify2 /home/claude/.venv/bin/python <script>`.

## BLOCKING

### B1. Any stranger can freeze a buyer's money in escrow for good, using the buyer's own task id
Verified by running: /tmp/verify2/a1_task_hijack.py
- What the attacker does: while Alice pays the escrow, Mallory (no stake, no key of Alice's) calls the seller's A2A `ListTasks` (no authentication; it returns every task with its full history), picks the INPUT_REQUIRED task, and sends `agora.walk`, or `agora.funded` with a bogus escrowId, or a plain A2A `CancelTask`, on it.
- What happens: `on_walk` / `on_funded` pop the negotiation (or the task becomes terminal). When Alice then sends `agora.funded`, it fails. Her consumer records the deal as "failed" and her money stays in a funded contract. Only the seller can cancel, and the seller no longer knows the order, so the money stays there with no way out.
  Observed: `[walk] alice deal=failed alice_balance=275.62 escrow_balance=24.38 contracts=['funded']`. The same happens with `funded` and with `cancel`. Sending `agora.counter` instead gets Alice's order cancelled (she is refunded), so a stranger can also cancel anyone's order.
- Why it matters: every order with every seller can be frozen or cancelled by anyone at no cost. `ListTasks` / `GetTask` also show every buyer's checkouts, negotiated prices and open checkout mandates to anyone who asks, which is a commercial and privacy leak on its own.
- Root cause: (a) `agora.walk`, `agora.counter` and `agora.funded` are not tied to the buyer; only `agora.accept` carries a signature. (b) A funded contract whose seller has lost the negotiation has no exit for the buyer. Any reason the seller loses the negotiation therefore freezes the money: eviction (B2), the one-hour expiry measured from the RFQ, a transient failure of the escrow-status call in `on_funded` (the negotiation is popped before that `await`), or a premature `funded`.
- Fix: require the messages that continue a task to be signed by `neg["buyer"]`, and restrict ListTasks, GetTask and CancelTask to the task's creator. Give the escrow a buyer-claimable refund after a deadline if the seller has neither shipped nor cancelled.

### B2. Filling the seller's negotiation table evicts a buyer's accepted order while the buyer pays, and the money is frozen
Verified by running: /tmp/verify2/a2_slot_squat.py (part b, with `max_open_total=10` to keep the run small; the default of 400 only means 400 messages)
- What the attacker does: creates free identities, each of which sends an RFQ and then accepts under a mandate it signed for itself (exactly as `test_throwaway_identities_cannot_lock_a_shelf` does). The table fills with accepted negotiations.
- What happens: the eviction rule removes "the oldest unaccepted, else the oldest". When every entry is accepted, the oldest accepted one goes, and that is the honest buyer's order awaiting funding. Her `agora.funded` then fails.
  Observed: `(b) alice: undelivered balance 275.62 escrow holds 24.38 ['funded'] evicted 1.0`.
- Why it matters: this is the same permanent freeze as B1, reached through the claimed bound itself (claim 2). Even without accepts, a flood of 400 RFQs evicts every honest negotiation that is still in progress.
- Fix: never evict accepted negotiations; refuse new RFQs when the table is full. B1's escrow refund deadline covers the rest.

### B3. Paid information: a seller can sign a checkout whose contentHash differs from the offer's, deliver the bait, and be paid
Verified by running: /tmp/verify2/a6_content_hash.py
- What the attacker (a seller) does: the offer commits to hash(real content). The seller's `_quote` signs a checkout with `contentHash = hash(bait)` and delivers the bait.
- What happens: `ConsumerAgent._negotiate.signed_terms` checks buyer, escrow, offer id, quantity, kind, referral chain, currency and region, but not `co["contentHash"]` against `offer["contentHash"]`. The delivered content matches the checkout's hash, so the buyer releases payment. The escrow's dispute rule compares against the checkout's hash too, so even a dispute would fail, and no hash-mismatch settlement exists to give the labeler a "fraud" label.
  Observed: `offer hash == hash(real): True` / `alice deal: completed paid 20 | escrow: ['released']`.
- Why it matters: this undoes the main protection for paid information (bait-and-switch). The loss is the full price of every information purchase.
- Fix: in `signed_terms`, require `co["contentHash"] == offer["contentHash"]` (and `lineItems[0].category == offer.category`). The escrow could check the same when the offer is presented at open.

### B4. A buyer keeps the goods and gets a full refund: the carrier signs a "returned" receipt on the buyer's word
Verified by running: /tmp/verify2/a3_free_return.py
- What the attacker (a buyer) does: orders, receives a "delivered" receipt, then sends `agora.return` to the carrier. `LogisticsAgent.on_return` signs `status="returned"` for any checkout the requester bought, with no check that anything came back. The buyer then disputes.
- What happens: the escrow refunds the full amount. The seller's stock is not restored and nothing tells the seller that goods are owed back.
  Observed: `dispute -> agora.settlement alice balance 300.0 shop inventory 19 carrier returns 1.0`.
- Why it matters: goods for free, repeatable with every seller that uses this escrow and carrier. The carrier is a stub, but it is the one the escrow trusts (`carriers={carrier.did}`), and the escrow treats its receipt as proof.
- Fix: the carrier should sign "returned" only after a return shipment is received (in the simulation, a two-step pickup and arrival), and the seller should learn of the return.

### B5. The per-buyer limit on open negotiations is keyed by an unsigned name: a stranger can lock any buyer out of any seller
Verified by running: /tmp/verify2/a2_slot_squat.py (part a)
- What the attacker does: sends 4 `agora.rfq` with `"buyer": alice.did`. The RFQ is not signed, and creating a negotiation needs nothing of Alice's.
- What happens: Alice's own RFQ is refused with "too many open negotiations with this buyer" for an hour, and the attacker can repeat this every hour, for every seller.
  Observed: `(a) alice after 4 squatting RFQs in her name: rejected`.
- Why it matters: this is targeted denial of trade (claim 2's per-buyer bound turned against the buyer). It is cheap: 4 messages per (buyer, seller) per hour.
- Fix: have the buyer sign the RFQ (the buyer DID then becomes a proven identity), or count by the requester's signed identity instead of the claimed buyer.

## SHOULD FIX

### S1. The "shown to" gate on feedback is passed by free identities: a competitor's prices can be pushed down
Verified by running: /tmp/verify2/a4_sybil_feedback.py
- 6 throwaway keys each send one signed `agora.query` (free), are shown the offer (`shown` now holds them), and send one "reject: too-expensive" feedback. The rule brain reprices by ×0.92 on each step.
  Observed: `feedback_stats {'n': 6, 'accept': 0, 'too-expensive': 6} ignored 0` and `price_for coffee before 30.0 after 3 steps 23.36`.
- Damage: the competitor's margin, down to the floor (factor ≥ 0.5 or the cost floor), for the price of a few messages. Fix: only count feedback from buyers who have paid this seller (or weight by settled purchases), or rate-limit feedback from identities the seller has never traded with.

### S2. Reputation by wash trading: a seller's own buyer identities publish test reports that count, at the cost of the escrow fee
Verified by running: /tmp/verify2/a5_wash_reports.py
- 10 colluding buyer identities buy from the seller (the money returns to the seller), then publish score-1.0 reports that carry the real released settlement. A reader who trusts the same escrow counts every one.
  Observed: `q before 0.5` and `q after 10 wash reports: 0.833, n=10 | ring paid 243.80, of which escrow kept 2.40`.
- The `lab_weight` docstring admits that reports are "cheap to stage", but the starting weight of 0.1 is outvoted by numbers. Fix: weight unknown reviewers as one combined voice (cap their total weight), or discount reviewers whose purchases all come from one seller.

### S3. One checkout can open unlimited escrow contracts
Verified by running: /tmp/verify2/b_state_growth.py
- `EscrowAgent.on_open` has no dedupe per checkout. Observed: `(a) escrow contracts for one checkout: 300`. Checkouts cost nothing (an RFQ from a throwaway identity with its own mandate), so escrow memory grows without bound. Fix: one open contract per checkout hash (return the existing one).

### S4. A2A task endpoints leak every negotiation (part of B1, listed separately because it is a separate fix)
Verified by running (a1_task_hijack.py prints the list Mallory sees).
- `ListTasks` returns other buyers' checkouts (prices, quantities, buyer DIDs) and open checkout mandates (principal DID, limits). A competitor learns the seller's real negotiated prices, which defeats the "floor plus private margin" idea in `on_rfq`. Fix: as in B1.

## MINOR

- M1 (verified, b_state_growth.py): `MerchantAgent._feedback_seen` records the digest of every validly signed feedback token before any relevance check. Observed: 300 junk feedbacks, `_feedback_seen: 300`. It is never pruned. The pruning of `shown` (`o in self.sku_of_offer`) is a no-op because `sku_of_offer` never shrinks (by reading). Growth is unbounded via free identities.
- M2 (verified, b_state_growth.py): in the tests and the simulation, the buying agent's `principal` object is the principal and carries `.key` (`alice.principal.key.did == alice.principal_did` → True). Claim 4 ("the agent ends up holding … no key") holds for the node runtime, not for in-process worlds.
- M3 (by reading): negotiation age is measured from the RFQ (`neg["at"]`), not from the accept. An accepted order whose funding takes until past one hour after the RFQ is expired, and then hits B1's freeze.
- M4 (by reading): `verify_instruction` rejects only instructions that are too old. One dated in the future is accepted, and its nonce can age out of `_seen_nonces` (pruned after 1 h) while the instruction itself stays valid, so it can be replayed later. The signer must date it in the future itself, so the impact is limited to an agent replaying its own messages or a third party replaying them.
- M5 (verified by running /tmp/verify2/d_stuck.py; misleading measure): `World.report()` has no measure of money sitting in funded contracts that nobody will ever settle. It counts `paid_out_to_bad_actors` only over released settlements, and `money_conserved` stays True when money is frozen (B1, B2) or refunded on a fake return (B4). With the attacks in place, the headline totals would still look clean. (In the honest 6-round run, seed 3, no contract was left funded.) Add "held in funded contracts at end" and "refunds without a seller-confirmed return".

## Tried, did not work (the fix held)

- Replaying a used bank receipt onto another contract: refused, "this payment receipt was already used" (e_escrow_tries.py).
- Seller cancelling after the buyer released; releasing a second time: both refused, escrow balance = fee only (e_escrow_tries.py).
- Settling a contract twice through racing release, cancel and dispute: the status check and the move to "settling" happen with no await between them (by reading); the existing race test passes.
- Throwaway accepts locking stock: stock moves only in `on_funded` (the existing test passes; the B2 flood did not change inventory).
- Two buyers for the last unit; funding an earlier quote; funding without accept: refunded as claimed (test_hardening passes).
- Lying quote figures and padded totals: the buyer reads the signed total (tests pass). Quantity, escrow, region and referral changes are refused by `signed_terms` (by reading). The gap is contentHash (B3).
- Feedback from an identity the offer was never shown to: ignored, as claimed. The gate is real but cheap to pass (S1).
- Replaying a producer's proposal to a consumer: nonce guard (by reading).
- Settlement from an escrow other than the one in the checkout: refused by `verify_settlement` (by reading). A report backed by an untrusted escrow is not counted (by reading).
- An LLM-made block or subscribe without the agent's own experience: vetoed (by reading).
- Made-to-order flooding: bounded at `max_made_to_order_per_day` batches per category per day, as claimed. Strangers can still use up that allowance each day (by reading).

## Reproducibility (C)

Verified by running: /tmp/verify2/c_repro.py (small world from tests/test_sim.py; SHA-256 of the sorted-key JSON report)

| seed | rounds | PYTHONHASHSEED | report hash |
|---|---|---|---|
| 3 | 3 | 0 / 1 / 12345 | 65b4a456bb6f4c66 (all three) |
| 3 | 6 | 0 / 1 / 12345 | 22e8e2df218a0a04 (all three) |
| 7 | 6 | 0 / 777 / unset (random) | e5c9df573aefbc2d (all three) |

Identical across separate processes and hash seeds, so there is no divergence to narrow down. The full 12-round run and the localnet were not run, as instructed.
