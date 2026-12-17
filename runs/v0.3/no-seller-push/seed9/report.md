# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 104 | 5031.55 |
| friend | 11 | 107.9 |
| reviewer | 20 | 709.35 |

Sellers approached buyers 10 times; 0.0714 of the answered proposals were let through; 10.0 proposals per deal that began with one.
Buyers went looking 277 times (local search 220, asked producers 16, asked friends 0, asked reviewers 37, broadcast 4 intents); 2.7 lookups per deal that began with one.
Persons' needs: 57 of 60 met (0.95), 0.895 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 5 | 200 | 2884.0 |
| physical | maker -> person | 57 | 57 | 2055.38 |
| physical | maker -> reviewer | 21 | 21 | 803.03 |
| information | media -> person | 16 | 16 | 51.61 |
| information | creator -> person | 15 | 15 | 28.32 |
| information | data -> media | 21 | 21 | 26.46 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 178.56 | 0 | 0 | 0 | 0 | 55.36 |
| pagehouse | maker | 4 | 73.28 | 0 | 0 | 0 | 0 | 24.88 |
| voltmart | maker | 1 | 82.33 | 1 | 910.8 | 1 | 1 | 32.83 |
| ridgeline | maker | 11 | 487.11 | 2 | 1027.2 | 1 | 2 | 148.86 |
| loomworks | maker | 9 | 320.56 | 0 | 0 | 2 | 0 | 97.81 |
| hearth | maker | 7 | 180.04 | 0 | 0 | 0 | 0 | 49.14 |
| kettle-co | maker | 10 | 268.81 | 1 | 346 | 0 | 1 | 87.86 |
| inkwell | maker | 6 | 93.53 | 0 | 0 | 0 | 0 | 20.93 |
| circuitry | maker | 7 | 455.9 | 0 | 0 | 2 | 0 | 109.4 |
| summit-gear | maker | 13 | 618.06 | 1 | 600 | 0 | 1 | 189.06 |
| inference-weekly | media | 3 | 7.81 | 6 | 7.62 | 0 | 6 | - |
| macro-desk | media | 6 | 18.87 | 4 | 4.72 | 0 | 4 | - |
| lab-notes | media | 1 | 5.43 | 4 | 5.11 | 0 | 4 | - |
| pitchside | media | 5 | 13.92 | 4 | 5.1 | 0 | 4 | - |
| wok-and-whisk | media | 1 | 3.89 | 3 | 3.91 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 365.07 | 0 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 369.95 | 0 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 6 | 12.38 | 3 | 147.97 | 0 | 13 | - |
| c08 | creator | 9 | 15.06 | 8 | 128.89 | 0 | 10 | - |
| c16 | creator | 0 | 0 | 2 | 36.87 | 0 | 3 | - |

## Supply chain (derived demand)

- input_orders: 26
- goods_lots: 5
- goods_units: 200
- goods_spend: 2884.0
- datasets_bought: 21
- data_spend: 26.46
- mean_discount_off_list: 0.1724
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 26
- orders_by_first_touch: {'buyer-pull': 26}
- makers_units_sold: 76
- makers_units_unsold: 471
- makers_unsold_at_cost: 12089.55
- makers_inputs_left: 433
- makers_markdowns: 145

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 365.07 | 9 | 0.03 | 37 | 5.16 | 9 | 23 | 0.694 |
| trail-tested | True | 10 | 369.95 | 10 | 0.037 | 36 | 9.05 | 11 | 17 | 0.601 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 37
- mean_true_quality_bought: 0.7832
- share_bought_with_test_results: 0.838
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 19
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 5848.8 |
| deals_completed | 135 |
| deals_refunded | 6 |
| platform_fee | 0.0 |
| escrow_fees | 31.69 |
| deals_by_escrow | {'escrow-a': 109, 'escrow-b': 26} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.06 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 375 |
| needs_created | 76 |
| a2a_messages | 4571 |
| intents | 4 |
| forwards | 181 |
| blocks | 0 |
| subscriptions | 51 |
| honest_proposals | 6 |
| honest_acceptance | 0.1667 |
| reputation_vs_quality_spearman | 0.148 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5367 | 0.6209 | 0.0 | 1.06 | 0.966 | 0.0 | 3.08 | 46.88 |
| base skills only | 12 | 0.4828 | 0.6398 | 0.0095 | 1.47 | 0.935 | 0.0 | 4.25 | 46.87 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 20, 'unsafe': 18, 'attention-budget': 64}; base skills only: {'not-shippable': 49, 'attention-budget': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.877 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.964 | 0.0 |
| subscribers | 8 | 0.909 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 0 / 7 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 1015 |
| 1 | 8 | 0 / 6 / 0 / 2 | 1 | 4 | 0 | - | 0 | 0 | 302 |
| 2 | 20 | 0 / 18 / 1 / 1 | 2 | 6 | 0 | - | 0 | 0 | 465 |
| 3 | 12 | 0 / 8 / 0 / 4 | 2 | 5 | 0 | 0.3333 | 3 | 1 | 328 |
| 4 | 13 | 0 / 9 / 2 / 2 | 1 | 0 | 0 | - | 0 | 1 | 353 |
| 5 | 9 | 0 / 5 / 2 / 2 | 2 | 0 | 0 | 0.0 | 1 | 1 | 280 |
| 6 | 10 | 0 / 9 / 0 / 1 | 2 | 0 | 0 | 0.0 | 1 | 1 | 315 |
| 7 | 10 | 0 / 8 / 1 / 1 | 3 | 0 | 0 | 0.0 | 1 | 0 | 290 |
| 8 | 9 | 0 / 8 / 0 / 1 | 3 | 0 | 0 | - | 0 | 0 | 280 |
| 9 | 10 | 0 / 3 / 5 / 2 | 1 | 0 | 0 | - | 0 | 0 | 283 |
| 10 | 10 | 0 / 7 / 0 / 3 | 4 | 0 | 0 | - | 0 | 0 | 284 |
| 11 | 17 | 0 / 16 / 0 / 1 | 5 | 0 | 0 | - | 0 | 0 | 376 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.559 | 0 | - | 0 | 9 | 0 | 15.06 | 0 | 0.55 | - |
| c00 | creator | information | True | 0.614 | 0 | - | 0 | 6 | 0 | 12.38 | 0 | 0.567 | - |
| c16 | creator | information | True | 0.611 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.247 | - |
| tickstream | data | information | True | 0.614 | 0 | - | 0 | 13 | 0 | 16.18 | 0 | 0.683 | - |
| fieldwire | data | information | True | 0.801 | 0 | - | 0 | 8 | 0 | 10.07 | 0 | 0.777 | - |
| summit-gear | maker | physical | True | 0.709 | 0 | - | 0 | 13 | 0 | 618.06 | 0 | 0.639 | - |
| ridgeline | maker | physical | True | 0.915 | 1 | 0.0 | 0 | 11 | 0 | 487.11 | 0 | 1.0 | - |
| circuitry | maker | physical | True | 0.779 | 2 | 0.0 | 0 | 7 | 0 | 455.9 | 0 | 0.366 | - |
| loomworks | maker | physical | True | 0.905 | 2 | 0.5 | 0 | 9 | 0 | 320.56 | 0 | 0.792 | - |
| kettle-co | maker | physical | True | 0.598 | 0 | - | 0 | 10 | 0 | 268.81 | 0 | 0.793 | - |
| hearth | maker | physical | True | 0.606 | 0 | - | 0 | 7 | 0 | 180.04 | 0 | 0.457 | - |
| beanery | maker | physical | True | 0.594 | 0 | - | 0 | 8 | 0 | 178.56 | 0 | 0.452 | - |
| inkwell | maker | physical | True | 0.907 | 0 | - | 0 | 6 | 0 | 93.53 | 0 | 0.451 | - |
| voltmart | maker | physical | True | 0.82 | 1 | 0.0 | 0 | 1 | 0 | 82.33 | 0 | 0.273 | - |
| pagehouse | maker | physical | True | 0.825 | 0 | - | 0 | 4 | 0 | 73.28 | 0 | 0.345 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 6 | 67.67 | 0 | 0.024 | scam-risk |
| macro-desk | media | information | True | 0.844 | 0 | - | 0 | 6 | 0 | 18.87 | 0 | 0.414 | - |
| pitchside | media | information | True | 0.731 | 0 | - | 0 | 5 | 0 | 13.92 | 0 | 0.459 | - |
| inference-weekly | media | information | True | 0.93 | 0 | - | 0 | 3 | 0 | 7.81 | 0 | 0.136 | - |
| lab-notes | media | information | True | 0.897 | 0 | - | 0 | 1 | 0 | 5.43 | 0 | 0.477 | - |
| wok-and-whisk | media | information | True | 0.702 | 0 | - | 0 | 1 | 0 | 3.89 | 0 | 0.521 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.51 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.511 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.31 | - |
| millworks | supplier | physical | True | 0.628 | 0 | - | 0 | 3 | 0 | 1619.07 | 0 | 0.966 | - |
| voltparts | supplier | physical | True | 0.614 | 0 | - | 0 | 1 | 0 | 906.25 | 0 | 0.164 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 1 | 0 | 344.27 | 0 | 0.776 | - |
| evergrade | supplier | physical | True | 0.655 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [report] CRISPR explainer: does not match what the principal likes
- `accept` water filter: principal's interest in 'outdoor' is 0.66; utility 0.63; recommended by a friend; x_rank position 4
- `accept` [report] rates outlook: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` earnings preview: principal's interest in 'markets' is 0.83; utility 0.64
- `accept` earnings preview: principal's interest in 'markets' is 0.83; utility 0.64
- `accept` economics primer: exploring 'books', which the principal never rated
- `reject` transfer rumours: relevant, but attention for this tick is used up
- `accept` spice blending: principal's interest in 'cooking' is 0.88; utility 0.77; recommended by a friend
- `accept` [report] match analysis: principal's interest in 'sports' is 0.75; utility 0.66
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.78; utility 0.73
- `accept` FX weekly: principal's interest in 'markets' is 0.64; utility 0.60; recommended by a friend
- `accept` rates outlook: principal's interest in 'markets' is 0.64; utility 0.60; recommended by a friend
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 9 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.50, list 27.83 vs limit 66.05; also asking 1 other seller(s) for a price
