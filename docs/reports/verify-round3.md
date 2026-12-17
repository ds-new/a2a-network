# A2A Agora v0.3: third verification round

**Summary: 3 BLOCKING, 3 SHOULD FIX, 4 MINOR.** Of the second round's findings, B1, B3, B5, S3 and S4 are closed. B2, B4, S1 and S2 are partly closed. Reproducibility holds.

Setup: working copy /home/claude/work/verify3. `agora.__file__` resolves to /home/claude/work/verify3/agora/__init__.py. tests/test_order_safety.py, test_hardening.py and test_node.py all pass (51 tests). Every script is under /tmp/verify3r/ and runs with `PYTHONPATH=/home/claude/work/verify3 /home/claude/.venv/bin/python <script>` from /tmp/verify3r. The shared helpers are in common.py. I did not run the full 12-round simulation or the localnet.

## Status of the round-two findings

| # | Status | Evidence |
|---|---|---|
| B1 stranger steers or freezes an order | **Closed.** One residual race, now on the buyer's side (N3). | d_steps.py. A step with Alice's own valid signature was refused (-32001) when it named another task, was addressed to another seller, had no task field, or was replayed. A new step on a task that has ended was refused (-32004). CancelTask on an owned task was refused (-32002), and ListTasks without a contextId returned 0 tasks. Same results on a ProsumerAgent seller (d2_prosumer.py). Frozen money now has an exit (reclaim after 24 h). |
| B2 table eviction freezes money | **Partly closed.** Money is safe: the order is filled from the buyer's documents, as the tests show. Trade denial remains, and so does unbounded task growth (N5). | b1_state_growth.py: 1 200 RFQs from throwaway identities evicted Alice's in-progress negotiation, and her accept gave `rejected`. |
| B3 checkout contentHash differs from the offer's | **Closed.** | The buyer checks the hash (signed_terms). The escrow checks it at delivery and at dispute. test_paid_information... passes. |
| B4 carrier signs a return on the buyer's word | **Closed in the simulation**, which supplies `confirm_return`. Without the hook it is demo-only, as documented. Still open: the seller's stock is not restored after a confirmed return (N7). | Test passes. Read `_parcel_came_back`. |
| B5 per-buyer limit keyed by an unsigned name | **Closed.** The RFQ is signed. A captured RFQ replayed in the window after a restart is covered by N8. | Test passes. Also by reading. |
| S1 Sybil feedback lowers prices | **Partly closed.** Feedback alone can no longer push a price below 0.85 × base. Free identities can still take that 15%. | test_what_buyers_say... passes (price 30 → 25.5). |
| S2 wash-traded reviews | **Partly closed, as designed.** All unknown reviewers together carry the weight of one voice. Inside that voice, a ring still sets the value against an honest unknown reviewer (mean = (8·1.0 + 0.2)/9). | test passes. Read `evidence()`. |
| S3 one checkout, unlimited contracts | **Closed as stated.** Contracts from distinct self-signed checkouts are still unbounded (N6). | Test passes. b1_state_growth.py (b). |
| S4 ListTasks leaks negotiations | **Closed.** | d_steps.py: ListTasks without a contextId returned 0 tasks. Context ids come from the server's random new_id. |
| M1 `_feedback_seen` grows | Closed: a token is recorded only after the relevance check (by reading). | |
| M3 age measured from the RFQ | Closed: `neg["at"]` is reset with every quote (by reading). | |
| M4 instructions dated in the future | Closed, apart from the 300 s skew allowance: once the nonce cache is pruned (more than 4 096 entries), there is a replay window of up to about 300 s (by reading). | |
| M5 report hides stuck money | Closed: the report now has `held_in_escrow_at_end` and `orders_open_at_end`. | |

## New findings, in rank order

### N1. BLOCKING: the bank moves negative amounts, so anyone can take money out of any account
Verified by running: /tmp/verify3r/a3_negative_payment.py
- **What the attacker does:** they create a fresh principal key and sign their own open payment mandate with no `payment.amount_range` constraint. Then they send `agora.pay` with `amount = -100` and `payee` set to the victim. A second route: a signed `agora.transfer-order` with `amount = -50` and `to` set to the victim.
- **What happens:** `BankAgent._move(src, dst, amount)` only checks `balances[src] >= amount`, which is always true for a negative amount. The victim pays the attacker.
  Observed: `no amount_range constraint: agora.payment.receipt | thief=100.0 alice=200.0`, then `signed transfer order of -50 to alice: agora.transfer.receipts | thief=50.0 alice=250.0`. A standard mandate, which has `min: 0`, is refused.
- **Why it matters and how large:** every balance at the bank can be taken, including escrow accounts that hold other people's orders, with no account or stake needed. This is the node runtime's `bank` role.
- **Fix:** in `_move` (or in on_pay and on_transfer), refuse any amount that is not finite and greater than 0. Require an amount range in the payment chain.
- **Changes what honest agents do in a normal run?** No.

### N2. BLOCKING: a self-signed checkout with a huge referral rate drains every buyer's money held by an escrow
Verified by running: /tmp/verify3r/a1_escrow_drain.py
- **What the attacker does:** Mallory signs a checkout with her own seller key, without any offer or real seller. It names the escrow, has a total of 10.00, `referral.bps = 58 000` and `chain = [her sybil]`. Her own buyer agent opens it under her own mandate, pays 10.00, funds it and releases it.
- **What happens:** `_pay_out` computes the referral pool as `amount × bps / 10 000` from the checkout, with no cap. The merchant's share comes out negative and is skipped, while the sybil is paid 58.00 out of the escrow account.
  Observed: `escrow holds for honest orders: 48.76`, then `sybil balance: 58.0 | escrow balance now: 0.76`. Alice's later release fails with `the bank did not execute the transfer` and the honest shop gets 0.
- **Why it matters and how large:** all money held for funded orders at that escrow, for the cost of one small order. Retries are free, because a failed release leaves the contract funded and Mallory can cancel it as the seller. Honest contracts stay "funded" against an empty account, so later releases, refunds and claims fail.
- **Fix:** the escrow refuses checkouts whose `referral.bps` exceeds a fixed maximum (for example 10 000 − fee_bps), and asserts before paying that merchant share + referrals + fee = amount, each part ≥ 0.
- **Changes what honest agents do in a normal run?** No.

### N3. BLOCKING: a buyer gets the goods or the paid content AND a full refund by racing `agora.reclaim` against `agora.funded`
Verified by running: /tmp/verify3r/a2_reclaim_race.py. The script adds 10 ms of latency to the escrow's handling of the seller's `agora.escrow.delivered`, as the task allowed.
- **What the attacker does:** a buyer accepts, opens, pays and funds, but does not tell the seller. After `reclaim_after_s` (24 h), they send `agora.funded` to the seller and `agora.escrow.reclaim` to the escrow at the same time.
- **What happens:**
  1. The seller checks the status: the contract is funded with no delivery on record.
  2. The seller fills the order and sends `agora.escrow.delivered`.
  3. The reclaim reaches the escrow first and refunds the buyer.
  4. `_note_delivery` gets an error, drops the order from `unsettled`, and returns without raising. `on_funded` then completes the task with the fulfilment anyway.

  Observed for information: `seller task: TASK_STATE_COMPLETED | fulfilment kind: information`, `content hash matches offer: True`, then `reclaim -> agora.settlement | contract: refunded | buyer balance ... 280.0 300.0`. For goods: same result, plus `shop inventory: 19 carrier shipments: 1.0`.
- **Why it matters and how large:** the full price of every paid information item, and of goods, from any seller. It needs only patience and a race window of one round trip.
- **Fix:** hand over the fulfilment only after the escrow has answered `delivery_noted`; otherwise do not deliver (and restore stock). Or have the escrow refuse a reclaim once the seller has checked the status.
- **Changes what honest agents do in a normal run?** No. Delivery happens immediately in normal runs.

### N4. SHOULD FIX: the buyer never tells the seller again, so a transient failure locks the money for 24 h and the buyer orders a second time
Verified by running: /tmp/verify3r/c2_seller_unreachable.py
- **What happens to an honest user:** the seller is unreachable once, at the moment `_tell_funded` runs. The network error escapes `_settle`, so `buy()` reports `failed`. This is not `undelivered`, so the offer is not marked unsafe.
  - `follow_up_orders` only collects or reclaims. It never re-sends `agora.funded` (for example as a fresh request), so the seller never fills the order.
  - At the next tick the agent buys the same offer again.

  Observed: `tick 1: ['failed'] ... balance: 275.62`, `tick 2: ['completed'] open orders: 1 balance: 251.24`, and the first payment came back only `after 24h: ['reclaimed']`.

  The same happens if the seller's escrow status call fails transiently in `on_funded` on the task path: the task is rejected and the negotiation already popped, and the consumer does not try the fresh path (by reading).
- **Damage:** one order's money locked for 24 h and a duplicate purchase. No loss.
- **Fix:** in `follow_up_orders`, while the escrow holds no proof, re-send a fresh `agora.funded` with the documents. Treat any exception after payment as `undelivered`.
- **Changes what honest agents do in a normal run?** Yes, slightly: they recover sooner.

### N5. SHOULD FIX: evicted and expired negotiations leave their A2A task open forever, so the seller's memory grows without bound and honest negotiations can be evicted at will
Verified by running: /tmp/verify3r/b1_state_growth.py (a), with `max_open_total = 50`
- **What the attacker does:** sends RFQs, each signed by a free new identity.
- **What happens:**
  - Eviction and `_expire_negotiations` delete the negotiation but never end its task. `_forget_old_tasks` and `own_task` prune only terminal tasks.
    Observed: `negotiations=50 A2A tasks=1201 non-terminal=1201 task_owner=1201`.
  - Past 20 000 entries, every new task and every `own_task` call rescans the whole table without freeing anything (by reading).
  - Alice's in-progress negotiation was evicted, and her accept gave `rejected`: denial of trade at the cost of 400 messages, as in round 2.
- **Fix:** move the task to a terminal state (`handle.reject`) when a negotiation is evicted or expires. Refuse new RFQs when the table is full instead of evicting.
- **Changes what honest agents do in a normal run?** No.

### N6. SHOULD FIX: anyone can open unlimited escrow contracts with checkouts they sign themselves; past the limit each open costs a full scan
Verified by running: /tmp/verify3r/b1_state_growth.py (b), with the limit scaled down from 20 000 to 1 000
- **What the attacker does:** signs checkouts with their own throwaway merchant key and opens a contract for each, under their own mandate. No seller and no payment are needed.
- **What happens:** `contracts: 0 -> 3000` despite the limit of 1 000. `_forget_stale` drops only open contracts whose checkout has expired, and it iterates over all contracts on every open once past the limit: ms/open went from 1.30 to 2.05.
- **Damage:** escrow memory and CPU. Checkouts last 1 h, so the live set is bounded only by the attacker's message rate.
- **Fix:** cap open (unfunded) contracts per buyer or principal and in total, and run the cleanup by time, not on every open.
- **Changes what honest agents do in a normal run?** No.

### N7. MINOR: a confirmed return refunds the buyer, but the seller is never told and its stock is not restored
By reading only: the merchant has no code path for "returned".
- **Damage:** the seller's books and inventory drift. The simulation does not count returned goods.
- **Fix:** the escrow or carrier notifies the seller of a return settlement, and the seller restocks.
- **Changes what honest agents do in a normal run?** Yes: refunded sellers would have more stock.

### N8. MINOR: persistence gaps that matter after a restart
By reading only: agora/node/store.py, agora/node/runtime.py
- `_seen_nonces` is not saved for any role. After a restart, a captured `agora.escrow.collect` (it returns paid content), a fresh `agora.funded` or an RFQ can be replayed within its hour. This needs a captured message, so it is close to the accepted transport limit.
- The escrow snapshot is taken while request handlers run. A contract caught in `"settling"`, then a crash, restores it as `"settling"`. No release, claim, reclaim, dispute or cancel works on it ever again, so the money is frozen rather than the interval lost.
- Unfilled `_orders` entries (with `fulfil` None) are not saved. That is fine: the escrow's `delivered` flag prevents a second fill.

### N9. MINOR: the seller forgets an unsettled order whenever its claim gets a non-settlement reply
By reading only: `follow_up_orders`, `del self.unsettled[eid]`
- If the bank fails during `on_claim`, the contract returns to "funded" and the claim answers with an error. The seller deletes the entry and never claims again. With a silent buyer, the money then stays in escrow for good.
- **Fix:** delete the entry only on a settlement, or when the escrow says the contract is not funded.
- **Changes what honest agents do in a normal run?** No.

### N10. MINOR: the simulation has no `confirm_delivery` hook
By reading only: world.py line 405 passes only `confirm_return`.
- "A seller registers delivery without delivering" is therefore never exercised in the simulation; its carrier signs deliveries on the seller's word. This is the accepted demo limit, but the simulation's headline totals cannot show that case.

## Tried, did not work (the fix held)

All verified by running unless marked "by reading".

- **Wrong-scope steps:** a step signed by the right buyer for another task, another seller, or with no task field; a replayed step; a step on an ended task; CancelTask; ListTasks without a context. All refused (d_steps.py, d2_prosumer.py). A ProsumerAgent shares one owner table and nonce guard across both drives (d2_prosumer.py and by reading `_adopt`).
- **Fresh `agora.funded` with someone else's documents:** Alice's checkout with Mallory's signature, and Mallory's checkout with Alice's escrow id, both gave `not the buyer of this order`. A bogus escrow id gave `the escrow holds no money for this checkout`. Inventory and orders were unchanged, and nothing was cancelled (d_steps.py).
- **Other escrows and other sellers:** another escrow's contract id is looked up at the escrow the checkout names, and must match the checkout hash. Another seller's checkout is refused by `co["merchant"]` (by reading).
- **Expired checkouts:** an expired checkout cannot be opened at the escrow. Presented without a live negotiation, the mandate check fails, so the seller cancels and refunds (by reading).
- **Filling twice:** two concurrent `agora.funded` for one contract give one fill. The second sees `_orders[eid]` after the await (by reading). A repeat returns the same fulfilment and ships nothing (existing test passes).
- **Collecting someone else's content from the escrow:** refused. A captured collect does not work twice (existing test). `escrow.status` reveals no proof.
- **Reclaiming after a recorded delivery:** refused (existing test). The only hole is N3's race.
- **Seller cancel / buyer release / claim racing:** the contract leaves "funded" before the await, so it is settled exactly once (by reading, unchanged since round 2).
- **Seller's step after it has popped the negotiation:** on the fresh path, the honest buyer is filled from documents (existing tests pass).
- **Losing the `_checked_steps` cache between `authorize` and `signed_step`:** this could reject an honest step. There is no await between the two in the default SendMessage path, so it is reachable only with `returnImmediately` or streaming plus more than 512 concurrent owner-signed steps (by reading). Not reproduced.
- **Honest flows:** a seller reply lost, with the next tick completing (test_an_answer_lost... passes); honest buy, accept and fund on plain sellers and on prosumer sellers (d2_prosumer.py: `deal: completed`).
- **Small simulation:** no money left funded and no open orders at the end (see below).

## Reproducibility (C)

Verified by running: /tmp/verify3r/c_repro.py. It uses the small world from tests/test_sim.py and hashes the SHA-256 of the sorted-key JSON report. Each run is a separate process.

| seed | rounds | PYTHONHASHSEED | report hash | held_in_escrow_at_end | orders_open_at_end | funded contracts | money_conserved |
|---|---|---|---|---|---|---|---|
| 3 | 3 | 0 / 1 / 12345 | 21354250becbef68 (all three) | 0 | 0 | 0 | True |
| 7 | 3 | 0 / 1 / 12345 | c2ff9ab246e2354a (all three) | 0 | 0 | 0 | True |
| 3 | 6 | 0 / random | 7e1a67edd6c37867 (both) | 0 | 0 | 0 | True |

Reports are identical across processes and hash seeds. Honest runs leave nothing in escrow. `paid_out_to_bad_actors` is 0 in every run.
