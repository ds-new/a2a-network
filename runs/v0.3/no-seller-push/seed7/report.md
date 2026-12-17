# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 73 | 1246.48 |
| friend | 7 | 48.37 |
| reviewer | 22 | 848.83 |

Sellers approached buyers 8 times; 0.0833 of the answered proposals were let through; 8.0 proposals per deal that began with one.
Buyers went looking 285 times (local search 235, asked producers 15, asked friends 0, asked reviewers 32, broadcast 3 intents); 3.9 lookups per deal that began with one.
Persons' needs: 58 of 66 met (0.879), 0.845 of those in the round they came up. 4 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 35 | 35 | 1146.96 |
| physical | maker -> reviewer | 25 | 25 | 913.12 |
| information | media -> person | 8 | 8 | 35.78 |
| information | data -> media | 22 | 22 | 24.12 |
| information | creator -> person | 12 | 12 | 23.7 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 66.57 | 0 | 0 | 0 | 0 | 20.37 |
| pagehouse | maker | 10 | 170.99 | 0 | 0 | 0 | 0 | 49.99 |
| voltmart | maker | 7 | 474.46 | 0 | 0 | 1 | 0 | 127.96 |
| ridgeline | maker | 14 | 505.6 | 0 | 0 | 2 | 0 | 126.1 |
| loomworks | maker | 2 | 66.62 | 0 | 0 | 1 | 0 | 17.12 |
| hearth | maker | 7 | 180.22 | 0 | 0 | 0 | 0 | 57.02 |
| kettle-co | maker | 6 | 158.25 | 0 | 0 | 0 | 0 | 54.3 |
| inkwell | maker | 4 | 72.56 | 0 | 0 | 0 | 0 | 24.16 |
| circuitry | maker | 1 | 70.6 | 0 | 0 | 1 | 0 | 21.1 |
| summit-gear | maker | 4 | 174.84 | 0 | 0 | 0 | 0 | 42.84 |
| inference-weekly | media | 0 | 0 | 5 | 5.25 | 0 | 7 | - |
| macro-desk | media | 3 | 14.78 | 5 | 5.59 | 0 | 5 | - |
| lab-notes | media | 2 | 9.16 | 5 | 5.25 | 0 | 5 | - |
| pitchside | media | 3 | 11.15 | 4 | 4.91 | 0 | 4 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.12 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 488.71 | 0 | 34 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 356.4 | 0 | 30 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 0 | 0 | 5 | 102.84 | 0 | 8 | - |
| c08 | creator | 6 | 13.6 | 0 | 0 | 0 | 12 | - |
| c16 | creator | 6 | 9.28 | 3 | 112.03 | 0 | 17 | - |

## Supply chain (derived demand)

- input_orders: 22
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 22
- data_spend: 24.12
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 23
- orders_by_first_touch: {'buyer-pull': 22}
- makers_units_sold: 58
- makers_units_unsold: 404
- makers_unsold_at_cost: 9925.3
- makers_inputs_left: 318
- makers_markdowns: 144

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 488.71 | 13 | 0.024 | 32 | 25.69 | 16 | 20 | 0.61 |
| trail-tested | True | 10 | 356.4 | 10 | 0.038 | 30 | 13.65 | 7 | 17 | 0.551 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.7775
- share_bought_with_test_results: 0.719
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 22
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 2143.68 |
| deals_completed | 102 |
| deals_refunded | 9 |
| platform_fee | 0.0 |
| escrow_fees | 11.99 |
| deals_by_escrow | {'escrow-a': 79, 'escrow-b': 23} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 41.44 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 388 |
| needs_created | 78 |
| a2a_messages | 4052 |
| intents | 3 |
| forwards | 148 |
| blocks | 0 |
| subscriptions | 52 |
| honest_proposals | 5 |
| honest_acceptance | 0.2 |
| reputation_vs_quality_spearman | 0.552 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4916 | 0.6408 | 0.0049 | 1.43 | 0.838 | 0.0 | 2.0 | 25.39 |
| base skills only | 12 | 0.4999 | 0.7471 | 0.0058 | 1.21 | 0.931 | 0.0 | 2.58 | 20.09 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 40, 'unsafe': 6, 'attention-budget': 52, 'too-expensive': 12}; base skills only: {'unsafe': 2, 'attention-budget': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.878 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.857 | 0.0 |
| subscribers | 8 | 0.875 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 3 | 0 | - | 0 | 0 | 1065 |
| 1 | 12 | 0 / 12 / 0 / 0 | 1 | 4 | 0 | - | 0 | 0 | 376 |
| 2 | 15 | 0 / 13 / 0 / 2 | 3 | 6 | 0 | 1.0 | 1 | 0 | 384 |
| 3 | 12 | 0 / 10 / 1 / 1 | 1 | 6 | 0 | 0.0 | 1 | 2 | 303 |
| 4 | 12 | 0 / 9 / 0 / 3 | 1 | 6 | 0 | 0.0 | 1 | 0 | 306 |
| 5 | 4 | 0 / 3 / 0 / 1 | 2 | 0 | 0 | 0.0 | 1 | 1 | 196 |
| 6 | 5 | 0 / 1 / 0 / 4 | 1 | 0 | 0 | 0.0 | 1 | 0 | 212 |
| 7 | 7 | 0 / 5 / 0 / 2 | 2 | 0 | 0 | - | 0 | 0 | 250 |
| 8 | 6 | 0 / 3 / 2 / 1 | 2 | 0 | 0 | - | 0 | 0 | 220 |
| 9 | 10 | 0 / 2 / 4 / 4 | 1 | 0 | 0 | - | 0 | 0 | 277 |
| 10 | 6 | 0 / 5 / 0 / 1 | 4 | 0 | 0 | - | 0 | 0 | 208 |
| 11 | 8 | 0 / 5 / 0 / 3 | 4 | 0 | 0 | - | 0 | 0 | 255 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.66 | 0 | - | 0 | 6 | 0 | 13.6 | 0 | 0.515 | - |
| c16 | creator | information | True | 0.541 | 0 | - | 0 | 6 | 0 | 9.28 | 0 | 0.677 | - |
| c00 | creator | information | True | 0.666 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.598 | - |
| tickstream | data | information | True | 0.719 | 0 | - | 0 | 13 | 0 | 14.12 | 0 | 0.88 | - |
| fieldwire | data | information | True | 0.694 | 0 | - | 0 | 9 | 0 | 9.78 | 0 | 0.976 | - |
| ridgeline | maker | physical | True | 0.783 | 2 | 0.5 | 0 | 14 | 0 | 505.6 | 0 | 0.997 | - |
| voltmart | maker | physical | True | 0.778 | 1 | 0.0 | 0 | 7 | 0 | 474.46 | 0 | 0.948 | - |
| hearth | maker | physical | True | 0.676 | 0 | - | 0 | 7 | 0 | 180.22 | 0 | 0.709 | - |
| summit-gear | maker | physical | True | 0.746 | 0 | - | 0 | 4 | 0 | 174.84 | 0 | 0.618 | - |
| pagehouse | maker | physical | True | 0.893 | 0 | - | 0 | 10 | 0 | 170.99 | 0 | 0.896 | - |
| kettle-co | maker | physical | True | 0.622 | 0 | - | 0 | 6 | 0 | 158.25 | 0 | 0.468 | - |
| inkwell | maker | physical | True | 0.9 | 0 | - | 0 | 4 | 0 | 72.56 | 0 | 0.489 | - |
| circuitry | maker | physical | True | 0.597 | 1 | 0.0 | 0 | 1 | 0 | 70.6 | 0 | 0.082 | - |
| brandz-outlet | maker | physical | False | 0.05 | 3 | 0.0 | 0 | 2 | 9 | 67.67 | 0 | 0.018 | scam-risk |
| loomworks | maker | physical | True | 0.798 | 1 | 0.0 | 0 | 2 | 0 | 66.62 | 0 | 0.54 | - |
| beanery | maker | physical | True | 0.781 | 0 | - | 0 | 3 | 0 | 66.57 | 0 | 0.473 | - |
| macro-desk | media | information | True | 0.664 | 0 | - | 0 | 3 | 0 | 14.78 | 0 | 0.533 | - |
| pitchside | media | information | True | 0.747 | 0 | - | 0 | 3 | 0 | 11.15 | 0 | 0.568 | - |
| lab-notes | media | information | True | 0.926 | 0 | - | 0 | 2 | 0 | 9.16 | 0 | 0.646 | - |
| inference-weekly | media | information | True | 0.574 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.284 | - |
| wok-and-whisk | media | information | True | 0.709 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.724 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.221 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.786 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.732 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.472 | - |
| terra-agri | supplier | physical | True | 0.625 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.678 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Patagonia trek log: principal's interest in 'travel' is 0.52; utility 0.49; recommended by a friend; x_rank position 0
- `accept` [report] spice blending: exploring 'cooking', which the principal never rated (picked by x_rank)
- `accept` battery chemistry: free and matches need 'need a good read on fusion progress recap (science)' (fit 0.70)
- `buy` ultralight tent: best match for need 'need ultralight tent (outdoor)': fit 1.00, trust 0.68, list 47.69 vs limit 58.71, tested quality 0.54 from 2 report(s); also asking 1 other seller(s) for a price
- `accept` [report] weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.67; recommended by a friend
- `accept` [report] weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.67; recommended by a friend
- `reject` [report] commodities note: relevant, but attention for this tick is used up
- `reject` [report] FX weekly: relevant, but attention for this tick is used up
- `accept` [report] RL fine-tuning tricks: principal's interest in 'ai' is 0.93; utility 0.76
- `accept` [report] weeknight noodle recipes: principal's interest in 'cooking' is 0.64; utility 0.60
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.64; utility 0.60
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.64; utility 0.60
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 6 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 4 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 33%
