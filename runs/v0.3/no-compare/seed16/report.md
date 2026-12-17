# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 16. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 118 | 5965.61 |
| buyer-pull | 47 | 1256.47 |
| friend | 24 | 613.91 |
| reviewer | 15 | 450.42 |

Sellers approached buyers 1722 times; 0.4012 of the answered proposals were let through; 14.6 proposals per deal that began with one.
Buyers went looking 328 times (local search 250, asked producers 29, asked friends 0, asked reviewers 43, broadcast 6 intents); 7.0 lookups per deal that began with one.
Persons' needs: 57 of 62 met (0.919), 0.86 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 115 | 115 | 4218.24 |
| physical | supplier -> maker | 5 | 200 | 3012.8 |
| physical | maker -> reviewer | 24 | 24 | 861.01 |
| information | media -> person | 33 | 33 | 143.33 |
| information | creator -> person | 9 | 9 | 28.61 |
| information | data -> media | 18 | 18 | 22.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 165, 'reviewer': 65, 'creator': 81}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 19 | 405.53 | 1 | 305.2 | 47 | 0 | 112.93 |
| pagehouse | maker | 12 | 209.33 | 0 | 0 | 30 | 0 | 64.13 |
| voltmart | maker | 15 | 1027.94 | 1 | 860 | 57 | 1 | 290.94 |
| ridgeline | maker | 19 | 884.87 | 1 | 672.4 | 51 | 0 | 274.37 |
| loomworks | maker | 9 | 285.77 | 0 | 0 | 23 | 0 | 63.02 |
| hearth | maker | 12 | 286.12 | 0 | 0 | 47 | 0 | 70.52 |
| kettle-co | maker | 20 | 460.67 | 1 | 323.6 | 62 | 0 | 133.42 |
| inkwell | maker | 8 | 134.45 | 0 | 0 | 34 | 0 | 37.65 |
| circuitry | maker | 11 | 724.88 | 1 | 851.6 | 55 | 1 | 180.38 |
| summit-gear | maker | 12 | 525.22 | 0 | 0 | 30 | 0 | 129.22 |
| inference-weekly | media | 3 | 10.79 | 3 | 4.23 | 67 | 1 | - |
| macro-desk | media | 9 | 28.45 | 3 | 3.38 | 72 | 17 | - |
| lab-notes | media | 7 | 37.55 | 3 | 3.42 | 73 | 5 | - |
| pitchside | media | 7 | 36.85 | 3 | 3.77 | 45 | 16 | - |
| wok-and-whisk | media | 7 | 23.96 | 6 | 7.62 | 26 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 311.25 | 40 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 481.75 | 82 | 34 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 11 | 2 | - |
| c00 | creator | 2 | 6.6 | 9 | 272.38 | 8 | 7 | - |
| c08 | creator | 5 | 16.57 | 11 | 388.02 | 56 | 8 | - |
| c16 | creator | 2 | 4.63 | 5 | 228.8 | 52 | 8 | - |

## Supply chain (derived demand)

- input_orders: 23
- goods_lots: 5
- goods_units: 200
- goods_spend: 3012.8
- datasets_bought: 18
- data_spend: 22.42
- mean_discount_off_list: 0.1687
- quotes_compared_per_order: 1.0
- production_blocked: 3
- shortages_reported: 3
- input_needs_opened: 26
- orders_by_first_touch: {'seller-push': 21, 'buyer-pull': 2}
- makers_units_sold: 137
- makers_units_unsold: 367
- makers_unsold_at_cost: 10663.27
- makers_inputs_left: 476
- makers_markdowns: 121

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 311.25 | 9 | 0.046 | 43 | 13.66 | 13 | 20 | 0.653 |
| trail-tested | True | 13 | 481.75 | 13 | 0.042 | 41 | 9.29 | 8 | 15 | 0.654 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.7433
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 18
- evidence_requests: 43

## Totals

| metric | value |
|---|---|
| gmv | 8286.41 |
| deals_completed | 204 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 43.35 |
| deals_by_escrow | {'escrow-a': 180, 'escrow-b': 24} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 45.24 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 375 |
| needs_created | 78 |
| a2a_messages | 9360 |
| intents | 6 |
| forwards | 564 |
| blocks | 29 |
| subscriptions | 132 |
| honest_proposals | 1071 |
| honest_acceptance | 0.6124 |
| reputation_vs_quality_spearman | 0.443 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5679 | 0.6937 | 0.0282 | 3.94 | 0.938 | 0.0 | 7.58 | 111.43 |
| base skills only | 12 | 0.5482 | 0.6154 | 0.0288 | 2.89 | 0.9 | 0.0 | 5.5 | 57.3 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 39, 'too-expensive': 19, 'attention-budget': 284, 'unsafe': 82}; base skills only: {'off-topic': 13, 'not-shippable': 55, 'disliked-category': 2, 'attention-budget': 60, 'too-expensive': 5, 'unsafe': 32, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.908 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.917 | 79.9 |
| subscribers | 8 | 0.889 | 33.1 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 2 / 8 / 0 / 0 | 0 | 4 | 0 | 0.963 | 27 | 39 | 1266 |
| 1 | 15 | 7 / 7 / 1 / 0 | 1 | 6 | 0 | 0.594 | 133 | 60 | 882 |
| 2 | 26 | 13 / 8 / 4 / 1 | 3 | 6 | 0 | 0.5726 | 124 | 52 | 914 |
| 3 | 25 | 13 / 11 / 1 / 0 | 3 | 5 | 0 | 0.5328 | 122 | 60 | 870 |
| 4 | 22 | 14 / 5 / 2 / 1 | 3 | 3 | 0 | 0.6129 | 124 | 62 | 854 |
| 5 | 21 | 15 / 2 / 1 / 3 | 2 | 0 | 0 | 0.584 | 125 | 60 | 877 |
| 6 | 12 | 6 / 1 / 2 / 3 | 2 | 0 | 1 | 0.6 | 30 | 48 | 524 |
| 7 | 8 | 4 / 1 / 3 / 0 | 3 | 0 | 0 | 0.6316 | 19 | 43 | 382 |
| 8 | 9 | 3 / 0 / 2 / 4 | 0 | 0 | 0 | 0.7647 | 17 | 42 | 398 |
| 9 | 17 | 11 / 3 / 3 / 0 | 3 | 0 | 0 | 0.6532 | 124 | 42 | 792 |
| 10 | 13 | 7 / 0 / 4 / 2 | 1 | 0 | 2 | 0.5862 | 117 | 42 | 676 |
| 11 | 26 | 23 / 1 / 1 / 1 | 2 | 0 | 0 | 0.6729 | 109 | 42 | 925 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.695 | 56 | 0.732 | 0 | 5 | 0 | 16.57 | 0 | 0.528 | - |
| c00 | creator | information | True | 0.687 | 8 | 1.0 | 0 | 2 | 0 | 6.6 | 0 | 0.369 | - |
| c16 | creator | information | True | 0.526 | 52 | 0.615 | 1 | 2 | 0 | 4.63 | 0 | 0.364 | - |
| fieldwire | data | information | True | 0.625 | 14 | 0.857 | 0 | 11 | 0 | 13.73 | 0 | 0.757 | - |
| tickstream | data | information | True | 0.811 | 23 | 0.913 | 0 | 7 | 0 | 8.51 | 0 | 0.777 | - |
| voltmart | maker | physical | True | 0.695 | 57 | 0.661 | 0 | 15 | 0 | 1027.94 | 0 | 0.785 | - |
| ridgeline | maker | physical | True | 0.719 | 51 | 0.706 | 0 | 19 | 0 | 884.87 | 0 | 0.845 | - |
| circuitry | maker | physical | True | 0.883 | 55 | 0.582 | 1 | 11 | 0 | 724.88 | 0 | 0.772 | - |
| summit-gear | maker | physical | True | 0.608 | 30 | 0.667 | 0 | 12 | 0 | 525.22 | 0 | 0.618 | - |
| kettle-co | maker | physical | True | 0.616 | 62 | 0.5 | 0 | 20 | 0 | 460.67 | 0 | 0.7 | - |
| beanery | maker | physical | True | 0.907 | 47 | 0.702 | 0 | 19 | 0 | 405.53 | 0 | 0.785 | - |
| hearth | maker | physical | True | 0.644 | 47 | 0.489 | 2 | 12 | 0 | 286.12 | 0 | 0.532 | - |
| loomworks | maker | physical | True | 0.663 | 23 | 0.739 | 0 | 9 | 0 | 285.77 | 0 | 0.471 | - |
| pagehouse | maker | physical | True | 0.733 | 30 | 0.5 | 0 | 12 | 0 | 209.33 | 0 | 0.524 | - |
| inkwell | maker | physical | True | 0.556 | 34 | 0.588 | 0 | 8 | 0 | 134.45 | 0 | 0.249 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.01 | 25 | 2 | 10 | 67.67 | 0 | 0.012 | scam-risk |
| lab-notes | media | information | True | 0.926 | 73 | 0.411 | 0 | 7 | 0 | 37.55 | 0 | 0.391 | - |
| pitchside | media | information | True | 0.91 | 45 | 0.533 | 0 | 7 | 0 | 36.85 | 0 | 0.486 | - |
| macro-desk | media | information | True | 0.8 | 72 | 0.542 | 0 | 9 | 0 | 28.45 | 0 | 0.577 | - |
| wok-and-whisk | media | information | True | 0.646 | 26 | 0.577 | 0 | 7 | 0 | 23.96 | 0 | 0.42 | - |
| inference-weekly | media | information | True | 0.767 | 67 | 0.537 | 0 | 3 | 0 | 10.79 | 0 | 0.302 | - |
| alpha-leaks | media | information | False | 0.25 | 48 | 0.438 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 40 | 0.425 | 0 | 0 | 0 | 0 | 0 | 0.455 | - |
| trail-tested | reviewer | information | True | 0.8 | 82 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.547 | - |
| deal-radar | reviewer | information | False | 0.1 | 11 | 0.636 | 0 | 0 | 0 | 0 | 0 | 0.239 | - |
| voltparts | supplier | physical | True | 0.717 | 16 | 1.0 | 0 | 2 | 0 | 1703.04 | 0 | 0.9 | - |
| millworks | supplier | physical | True | 0.822 | 16 | 1.0 | 0 | 1 | 0 | 669.04 | 0 | 0.825 | - |
| terra-agri | supplier | physical | True | 0.756 | 25 | 1.0 | 0 | 2 | 0 | 625.65 | 0 | 0.949 | - |
| evergrade | supplier | physical | True | 0.935 | 20 | 0.9 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` pour-over kit: principal's interest in 'coffee' is 0.60; utility 0.54; x_rank position 5
- `accept` [test] wool socks: principal's interest in 'apparel' is 0.41; utility 0.35; x_rank position 10
- `accept` desk lamp: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.77; utility 0.74
- `accept` league preview: principal's interest in 'sports' is 0.80; utility 0.73
- `accept` [report] match analysis: principal's interest in 'sports' is 0.80; utility 0.70; recommended by a friend
- `reject` espresso blend: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `reject` earnings preview: relevant, but attention for this tick is used up
- `accept` poetry collection: exploring 'books', which the principal never rated
- `reject` rates outlook: relevant, but attention for this tick is used up
- `reject` pour-over kit: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 56%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 9.39 vs limit 21.04
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 66%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.68, list 24.89 vs limit 60.51
