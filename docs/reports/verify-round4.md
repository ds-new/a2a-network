# A2A Agora v0.3: fourth verification round

**Verdict: 0 new BLOCKING, 0 new SHOULD FIX, 1 SHOULD FIX persisting from round 3, 2 MINOR.**
Round-3 money findings N1-N4 and N9 are closed; N5 and N6 are partly closed (griefing remains, no money loss).
The new surface since round 3 (`escrow.lock`, number validation, the buyer's follow-up, eviction bookkeeping,
task closing) holds up: in every attack I ran, money was conserved and no party got both the goods and the money.

Setup: snapshot `/home/claude/work/verify4`, `agora.__file__` resolves inside it (checked). Full suite
**148 passed, 0 failed** (~33 s). My scripts are in `/tmp/verify4r/` (`common.py` helper; `r3_*` are the round-3
scripts rerun, `n_*` are new), run with `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/claude/work/verify4
/home/claude/.venv/bin/python <script>`. Two `agora.sim.run` processes writing to `/tmp/exp/out1` are the
developer's own experiments (flags `--seeds 10`, `--no-buyer-pull` I never used); left running, not mine.

## Status of the round-three findings

| # | Status | Evidence (verified by running unless noted) |
|---|---|---|
| N1 bank moves negative amounts | **Closed.** | r3_a3_negative_payment.py: both open-mandate routes and the signed transfer order give `a payment must be a positive amount` / error; thief=0.0 alice=300.0. `_move` and `verify_payment_chain` use `is_amount(positive=True)`. |
| N2 referral-bps escrow drain | **Closed.** | r3_a1_escrow_drain.py: the checkout with `bps=58000` is refused at open (`check_checkout`: out of range). `MAX_REFERRAL_BPS=5000`; `_pay_out` still asserts every share >= 0 and the escrow refuses `referral.bps+fee_bps>10000`. |
| N3 reclaim races delivery | **Closed.** | r3_a2_reclaim_race.py (10 ms latency on delivery): for information and goods, `reclaim -> error`, contract stays `funded`, buyer balance unchanged, seller lands in `unsettled` (can claim). The seller's `on_funded` locks before delivering, so the race window is gone. |
| N4 no re-tell + double buy | **Closed.** | r3_n4_unreachable.py: tick1 `undelivered`, need `pending`, 1 open order; tick2 (still down) no re-order; tick3 (recovered) `completed` via follow-up, need `satisfied`, paid once (bal 275.62 throughout). |
| N5 task leak + evictable negotiation | **Partly closed.** Tasks fixed; denial-of-trade remains (no money loss). | r3_n5n6_state.py (a): after 1200 throwaway RFQs, `non-terminal=50 task_owner=50` (was 1201/1201): eviction/expiry now close the task via `_drop_negotiation`. But Alice's in-progress negotiation was still evicted and her accept -> `rejected`. See SHOULD-FIX below. |
| N6 unbounded self-signed contracts | **Partly closed.** Bounded by `max_unpaid`; eviction is attacker-steerable; money safe. | n_evict_fund.py: with `max_unpaid=5`, an attacker's 10 opens evict Alice's honest unpaid contract between open and fund. Her later payment is bounced in full (`fund_refused`, returned 24.38), final bal 300.0, escrow 0.0. Griefing, not loss. |
| N9 seller forgets unsettled order on failed claim | **Closed.** (code reading + test) | `follow_up_orders` deletes `unsettled[eid]` only on a settlement or when escrow status leaves `funded`/`settling`; a bank-down claim keeps the entry and retries. test_a_claim_that_fails_for_a_passing_reason_is_made_again passes. |

## New findings, in rank order

No new BLOCKING and no new SHOULD-FIX defect was found in the new surface. The items below are the one
carried-over SHOULD FIX and two MINOR observations.

### S1 (persists, = N5/N6). SHOULD FIX: eviction is attacker-steerable, so trade can be denied at will
Verified: r3_n5n6_state.py (negotiations), n_evict_fund.py (escrow contracts).
- **Attacker:** floods a seller with signed RFQs from throwaway identities (each a new buyer, so the per-buyer
  cap does not bite), or opens `max_unpaid` self-signed escrow contracts.
- **Effect:** the oldest-unaccepted negotiation / oldest-unpaid contract is evicted — which can be an honest
  party's in-flight one. The honest buyer's accept returns `rejected`; a contract evicted between open and
  fund makes the honest payment bounce (`fund_refused`).
- **Harm:** denial of trade and wasted round-trips. **No money is lost** (bounce returns the payment in full;
  a paid order is always fillable from documents). Bounded by the attacker's message rate, not by any stake.
- **Smallest fix:** when the table is full, refuse the *new* request rather than evicting an existing entry
  (or evict only entries from the same principal); cap open contracts per principal, not just in total.

### M1. MINOR: ≤1-cent checkout rounding tolerance is accepted (not exploitable)
Verified: n_numbers.py. `check_checkout` accepts a `total` up to `0.005*len+0.005` off the line sum (e.g. 9.99
or 10.004 for a 10.00 line). The buyer pays, and the escrow pays out from, the same `total`, so the pool is
never drained; conservation holds. Left as documented rounding slack. No fix needed beyond a note.

### M2. MINOR: a seller can lock-and-not-deliver to delay a buyer's reclaim by one waiting period
By reading + n_lock.py. `on_lock` is seller-only and once-per-contract; a lock after funding pushes the
reclaim deadline to `locked_at + reclaim_after_s`. A seller gains nothing (it cannot claim without delivery)
but can grief the buyer by up to one `reclaim_after_s` (24 h). This is the documented trade-off of the N3 fix.

## Tried, did not work (the fix held) — evidence the repairs are sound

- **`escrow.lock` abuse (n_lock.py):** a stranger and the buyer are both refused (`only the seller can lock a
  funded escrow`); a second lock is a no-op (`locked_at`/`deliverBy` unchanged); lock on a settled contract is
  refused; after the lock window the buyer still reclaims and is refunded in full (bal back to 300.0).
- **Negative / non-finite money (n_numbers.py, r3_a3):** `is_amount` rejects bool, NaN, inf, negative zero;
  `is_count` rejects bool and float; NaN/inf cannot even be signed into a mandate (JCS rejects them);
  payments rounding to 0.00, over-budget, or over-range are refused.
- **Checkout numbers (n_numbers.py):** NaN/inf total, boolean quantity, zero total, negative unit price,
  `referral.bps=5001` (> cap), and a >2 h TTL are all refused; `referral_splits` at the 5000-bps cap over two
  hops pays 3.33+1.67 = exactly 50% of 10.00.
- **Re-telling `funded` (n_double.py):** a second `agora.funded` on the completed task and a fresh re-tell both
  return the same fulfilment; inventory stays 19 and the `orders` metric stays 1 — no double delivery, no
  double stock decrement.
- **Task closed / negotiation forgotten under a paid order (n_double.py):** after `close_task` + dropping the
  negotiation, the fresh `agora.funded` path still fills the paid order from the documents (inventory 19->18,
  contract `funded`). Closing a task cannot strand paid money.
- **Reclaim after recorded delivery, claim without delivery, double settle:** blocked by the `status=="funded"`
  guards and `_settle` flipping to `"settling"` before paying (reading; unchanged since round 2, and N3 race
  now closed).
- **Collect / foreign proof (reading):** `on_collect` is buyer-only, nonce-guarded and escrow-scoped; a funded
  proof with the wrong content hash drives `_conclude` to dispute, not release; `_closed_without_us` only books
  a purchase against an escrow-signed `released` settlement matching the eid and checkout hash.

## Honest-path numbers (sim, memory transport, 12 rounds, seed 7)

Ran twice (`/tmp/verify4r/sim7`, `sim7b`). Reports **identical apart from `wall_seconds`** (verified by
loading both JSONs). Totals: **money_conserved true, held_in_escrow_at_end 0, orders_open_at_end 0,
paid_out_to_bad_actors 0** (and `passed_between_bad_actors` 0). Headline: deals_completed 173, deals_refunded
11, GMV 7932.49, referral_payouts 49.27, escrow_fees 44.13, reclaimed/claimed/cancelled 0; needs_created 74,
offers_published 407, a2a_messages 8460, honest_acceptance 0.682; need fulfilment ~0.94 (report.md).

## Not covered (budget spent; flag for a later round)

- Node persistence / restart gaps (round-3 **N8**: `_seen_nonces` not saved; a contract snapshotted mid
  `"settling"`): not re-examined — needs the localnet, which the task said to avoid.
- Stock not restored after a confirmed return (round-3 **N7**): documented-open, not retested.
- The streaming / `returnImmediately` concurrency path for `_checked_steps` (round-3 "not reproduced").
- LLM-brain decision paths and the ranking/visibility pipeline (out of the money-first scope).
