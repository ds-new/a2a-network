# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 111 | 4315.89 |
| buyer-pull | 43 | 1326.73 |
| friend | 18 | 422.59 |
| reviewer | 13 | 469.92 |

Sellers approached buyers 1647 times; 0.422 of the answered proposals were let through; 14.8 proposals per deal that began with one.
Buyers went looking 239 times (local search 188, asked producers 13, asked friends 0, asked reviewers 34, broadcast 4 intents); 5.6 lookups per deal that began with one.
Persons' needs: 45 of 48 met (0.938), 0.911 of those in the round they came up. 9 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 111 | 111 | 3862.7 |
| physical | supplier -> maker | 3 | 120 | 1598.4 |
| physical | maker -> reviewer | 27 | 27 | 959.18 |
| information | media -> person | 23 | 23 | 84.27 |
| information | data -> media | 16 | 16 | 18.18 |
| information | creator -> person | 5 | 5 | 12.4 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 36, 'media': 168, 'reviewer': 70, 'creator': 39}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 197.88 | 0 | 0 | 25 | 0 | 59.28 |
| pagehouse | maker | 7 | 119.25 | 0 | 0 | 18 | 0 | 34.55 |
| voltmart | maker | 8 | 552.06 | 1 | 904.4 | 17 | 1 | 156.06 |
| ridgeline | maker | 16 | 640.69 | 0 | 0 | 64 | 0 | 211.69 |
| loomworks | maker | 17 | 579.49 | 0 | 0 | 47 | 0 | 158.74 |
| hearth | maker | 23 | 579.19 | 1 | 348.8 | 60 | 1 | 167.24 |
| kettle-co | maker | 21 | 531.69 | 1 | 345.2 | 57 | 1 | 135.14 |
| inkwell | maker | 11 | 167.12 | 0 | 0 | 23 | 0 | 34.02 |
| circuitry | maker | 9 | 564.96 | 0 | 0 | 61 | 0 | 119.46 |
| summit-gear | maker | 15 | 761.77 | 0 | 0 | 53 | 0 | 266.77 |
| inference-weekly | media | 6 | 17.74 | 4 | 4.39 | 52 | 3 | - |
| macro-desk | media | 1 | 4.28 | 5 | 5.55 | 33 | 3 | - |
| lab-notes | media | 1 | 4.37 | 1 | 1.08 | 70 | 1 | - |
| pitchside | media | 3 | 10.74 | 1 | 1.12 | 31 | 0 | - |
| wok-and-whisk | media | 12 | 45.03 | 5 | 6.04 | 53 | 4 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 479.94 | 63 | 33 | - |
| trail-tested | reviewer | 0 | 0 | 12 | 411.23 | 59 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 12 | 2 | - |
| c00 | creator | 5 | 11.84 | 9 | 308.49 | 30 | 5 | - |
| c08 | creator | 0 | 0 | 9 | 166.4 | 15 | 6 | - |
| c16 | creator | 0 | 0 | 2 | 30.18 | 45 | 8 | - |

## Supply chain (derived demand)

- input_orders: 19
- goods_lots: 3
- goods_units: 120
- goods_spend: 1598.4
- datasets_bought: 16
- data_spend: 18.18
- mean_discount_off_list: 0.1798
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 19
- orders_by_first_touch: {'seller-push': 19}
- makers_units_sold: 136
- makers_units_unsold: 374
- makers_unsold_at_cost: 10417.83
- makers_inputs_left: 390
- makers_markdowns: 133

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 479.94 | 13 | 0.055 | 34 | 5.58 | 5 | 17 | 0.69 |
| trail-tested | True | 12 | 411.23 | 12 | 0.047 | 34 | 9.03 | 9 | 11 | 0.649 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.7483
- share_bought_with_test_results: 0.781
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 14
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 6535.13 |
| deals_completed | 185 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 36.04 |
| deals_by_escrow | {'escrow-a': 143, 'escrow-b': 42} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 34.89 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 398 |
| needs_created | 61 |
| a2a_messages | 8632 |
| intents | 4 |
| forwards | 403 |
| blocks | 25 |
| subscriptions | 119 |
| honest_proposals | 988 |
| honest_acceptance | 0.6602 |
| reputation_vs_quality_spearman | 0.529 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5507 | 0.6809 | 0.0428 | 3.57 | 0.88 | 0.0 | 6.67 | 120.46 |
| base skills only | 12 | 0.543 | 0.6389 | 0.0389 | 2.5 | 1.0 | 0.0 | 4.92 | 55.09 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 18, 'disliked-category': 4, 'attention-budget': 232, 'too-expensive': 26, 'unsafe': 65, 'blocked': 4}; base skills only: {'off-topic': 14, 'attention-budget': 84, 'disliked-category': 6, 'unsafe': 31, 'too-expensive': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.92 | 77.5 |
| subscribers | 8 | 0.941 | 27.8 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 11 | 4 / 7 / 0 / 0 | 0 | 2 | 0 | 0.7917 | 24 | 45 | 1353 |
| 1 | 17 | 8 / 9 / 0 / 0 | 2 | 8 | 0 | 0.7593 | 108 | 51 | 790 |
| 2 | 22 | 13 / 6 / 2 / 1 | 1 | 6 | 0 | 0.5565 | 117 | 60 | 842 |
| 3 | 24 | 12 / 9 / 3 / 0 | 1 | 6 | 0 | 0.5785 | 123 | 62 | 914 |
| 4 | 21 | 15 / 5 / 1 / 0 | 2 | 5 | 0 | 0.6457 | 128 | 60 | 825 |
| 5 | 22 | 18 / 1 / 2 / 1 | 4 | 0 | 0 | 0.6429 | 112 | 53 | 809 |
| 6 | 8 | 3 / 2 / 2 / 1 | 2 | 0 | 0 | 0.8276 | 29 | 50 | 417 |
| 7 | 4 | 4 / 0 / 0 / 0 | 3 | 0 | 0 | 0.8333 | 12 | 42 | 285 |
| 8 | 6 | 1 / 1 / 0 / 4 | 0 | 0 | 0 | 0.7273 | 11 | 43 | 287 |
| 9 | 14 | 10 / 0 / 2 / 2 | 1 | 0 | 0 | 0.6348 | 116 | 42 | 672 |
| 10 | 25 | 18 / 2 / 3 / 2 | 2 | 0 | 0 | 0.6887 | 107 | 42 | 818 |
| 11 | 11 | 5 / 1 / 3 / 2 | 1 | 0 | 0 | 0.7 | 101 | 42 | 620 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.685 | 30 | 0.5 | 0 | 5 | 0 | 11.84 | 0 | 0.617 | - |
| c08 | creator | information | True | 0.669 | 15 | 0.267 | 1 | 0 | 0 | 0 | 0 | 0.411 | - |
| c16 | creator | information | True | 0.868 | 45 | 0.444 | 1 | 0 | 0 | 0 | 0 | 0.4 | - |
| fieldwire | data | information | True | 0.76 | 17 | 1.0 | 0 | 10 | 0 | 11.3 | 0 | 0.934 | - |
| tickstream | data | information | True | 0.745 | 20 | 0.95 | 0 | 6 | 0 | 6.72 | 0 | 0.744 | - |
| summit-gear | maker | physical | True | 0.936 | 53 | 0.642 | 0 | 15 | 0 | 761.77 | 0 | 0.93 | - |
| ridgeline | maker | physical | True | 0.644 | 64 | 0.594 | 0 | 16 | 0 | 640.69 | 0 | 0.701 | - |
| loomworks | maker | physical | True | 0.909 | 47 | 0.532 | 0 | 17 | 0 | 579.49 | 0 | 0.858 | - |
| hearth | maker | physical | True | 0.738 | 60 | 0.719 | 1 | 23 | 0 | 579.19 | 0 | 0.876 | - |
| circuitry | maker | physical | True | 0.777 | 61 | 0.61 | 2 | 9 | 0 | 564.96 | 0 | 0.612 | - |
| voltmart | maker | physical | True | 0.938 | 17 | 0.647 | 0 | 8 | 0 | 552.06 | 0 | 0.914 | - |
| kettle-co | maker | physical | True | 0.64 | 57 | 0.821 | 0 | 21 | 0 | 531.69 | 0 | 0.861 | - |
| beanery | maker | physical | True | 0.663 | 25 | 0.84 | 0 | 9 | 0 | 197.88 | 0 | 0.488 | - |
| inkwell | maker | physical | True | 0.793 | 23 | 0.864 | 0 | 11 | 0 | 167.12 | 0 | 0.669 | - |
| pagehouse | maker | physical | True | 0.671 | 18 | 0.824 | 0 | 7 | 0 | 119.25 | 0 | 0.359 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.032 | 23 | 2 | 11 | 67.67 | 0 | 0.01 | scam-risk |
| wok-and-whisk | media | information | True | 0.819 | 53 | 0.698 | 0 | 12 | 0 | 45.03 | 0 | 0.646 | - |
| inference-weekly | media | information | True | 0.861 | 52 | 0.558 | 0 | 6 | 0 | 17.74 | 0 | 0.548 | - |
| pitchside | media | information | True | 0.655 | 31 | 0.742 | 0 | 3 | 0 | 10.74 | 0 | 0.497 | - |
| lab-notes | media | information | True | 0.683 | 70 | 0.571 | 1 | 1 | 0 | 4.37 | 0 | 0.306 | - |
| macro-desk | media | information | True | 0.681 | 33 | 0.667 | 0 | 1 | 0 | 4.28 | 0 | 0.249 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.309 | 1 | 0 | 1 | 0 | 0 | 0.011 | - |
| bench-lab | reviewer | information | True | 0.8 | 63 | 0.46 | 0 | 0 | 0 | 0 | 0 | 0.655 | - |
| trail-tested | reviewer | information | True | 0.8 | 59 | 0.576 | 0 | 0 | 0 | 0 | 0 | 0.65 | - |
| deal-radar | reviewer | information | False | 0.1 | 12 | 0.583 | 0 | 0 | 0 | 0 | 0 | 0.314 | - |
| voltparts | supplier | physical | True | 0.687 | 16 | 1.0 | 0 | 1 | 0 | 899.88 | 0 | 0.898 | - |
| terra-agri | supplier | physical | True | 0.672 | 19 | 1.0 | 0 | 2 | 0 | 690.53 | 0 | 0.94 | - |
| millworks | supplier | physical | True | 0.656 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 24 | 0.917 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] match analysis: principal's interest in 'sports' is 0.71; utility 0.66; recommended by a friend; x_rank position 5
- `accept` [test] poetry collection: principal's interest in 'books' is 0.59; utility 0.50; x_rank position 3
- `accept` [report] agent protocol deep dive: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` running shorts: principal's interest in 'apparel' is 0.83; utility 0.83; recommended by a friend
- `accept` fusion progress recap: principal's interest in 'science' is 0.32; utility 0.30; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` [report] GPU market weekly: relevant, but attention for this tick is used up
- `reject` [report] agent protocol deep dive: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` ceramic mug set: principal's interest in 'home' is 0.55; utility 0.52
- `accept` cast iron pan: principal's interest in 'home' is 0.55; utility 0.51; recommended by a friend
- `accept` [test] water filter: principal's interest in 'outdoor' is 0.58; utility 0.47; recommended by a friend
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` coffee: 3 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 68%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 8 agents interested in electronics, 8 not reached yet, 1 open intents, acceptance so far 64%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 27.65 vs limit 69.11; also asking 1 other seller(s) for a price
