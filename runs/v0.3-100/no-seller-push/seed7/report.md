# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 175 | 6277.95 |
| friend | 9 | 208.28 |
| reviewer | 53 | 1926.4 |

Sellers approached buyers 29 times; 0.0833 of the answered proposals were let through; 29.0 proposals per deal that began with one.
Buyers went looking 490 times (local search 385, asked producers 28, asked friends 0, asked reviewers 70, broadcast 7 intents); 2.8 lookups per deal that began with one.
Persons' needs: 100 of 108 met (0.926), 0.91 of those in the round they came up. 12 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> reviewer | 80 | 80 | 3131.89 |
| physical | maker -> person | 87 | 87 | 2998.19 |
| physical | supplier -> maker | 4 | 160 | 2164.4 |
| information | data -> media | 44 | 44 | 52.27 |
| information | media -> person | 14 | 14 | 44.53 |
| information | creator -> person | 8 | 8 | 21.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 1, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 11 | 242.33 | 0 | 0 | 0 | 0 | 72.93 |
| pagehouse | maker | 17 | 288.45 | 0 | 0 | 0 | 0 | 82.75 |
| voltmart | maker | 12 | 795.4 | 0 | 0 | 4 | 0 | 201.4 |
| ridgeline | maker | 29 | 1128.15 | 0 | 0 | 3 | 0 | 286.65 |
| loomworks | maker | 4 | 134.64 | 0 | 0 | 2 | 0 | 35.64 |
| hearth | maker | 4 | 94.81 | 0 | 0 | 0 | 0 | 25.51 |
| kettle-co | maker | 8 | 224.97 | 0 | 0 | 0 | 0 | 86.37 |
| inkwell | maker | 10 | 177.08 | 0 | 0 | 0 | 0 | 56.08 |
| circuitry | maker | 4 | 294.39 | 0 | 0 | 4 | 0 | 96.39 |
| summit-gear | maker | 7 | 345.15 | 1 | 584.4 | 0 | 1 | 114.15 |
| roast-lab | maker | 5 | 114.46 | 1 | 270.8 | 0 | 1 | 37.46 |
| bindery | maker | 4 | 67.11 | 0 | 0 | 0 | 0 | 18.71 |
| ampere | maker | 9 | 568.1 | 0 | 0 | 4 | 0 | 122.6 |
| trailhead | maker | 6 | 301.25 | 0 | 0 | 0 | 0 | 103.25 |
| weft | maker | 2 | 74.83 | 1 | 447.6 | 1 | 1 | 25.33 |
| claywork | maker | 10 | 254.73 | 0 | 0 | 0 | 0 | 62.23 |
| drip-house | maker | 6 | 158.61 | 0 | 0 | 0 | 0 | 50.81 |
| folio | maker | 3 | 53.48 | 0 | 0 | 0 | 0 | 17.18 |
| wattage | maker | 14 | 646.43 | 1 | 861.6 | 4 | 1 | 225.68 |
| inference-weekly | media | 0 | 0 | 4 | 4.57 | 0 | 4 | - |
| macro-desk | media | 1 | 3.67 | 4 | 4.75 | 0 | 4 | - |
| lab-notes | media | 0 | 0 | 5 | 5.81 | 0 | 5 | - |
| pitchside | media | 1 | 2.74 | 4 | 4.76 | 0 | 4 | - |
| wok-and-whisk | media | 0 | 0 | 3 | 3.84 | 0 | 3 | - |
| gradient-post | media | 3 | 9.92 | 4 | 4.37 | 0 | 4 | - |
| ledger-line | media | 1 | 4.11 | 5 | 6.11 | 0 | 5 | - |
| orbit-digest | media | 8 | 23.47 | 6 | 7.04 | 0 | 6 | - |
| fulltime-report | media | 0 | 0 | 4 | 4.8 | 0 | 4 | - |
| pantry-notes | media | 0 | 0 | 5 | 6.22 | 0 | 6 | - |
| bench-lab | reviewer | 0 | 0 | 18 | 718.93 | 0 | 39 | - |
| trail-tested | reviewer | 0 | 0 | 21 | 818.87 | 0 | 40 | - |
| fair-test | reviewer | 0 | 0 | 18 | 719.93 | 0 | 39 | - |
| north-bench | reviewer | 0 | 0 | 21 | 806.15 | 0 | 37 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 1 | 2.01 | 5 | 78.79 | 0 | 6 | - |
| c08 | creator | 1 | 3.05 | 0 | 0 | 0 | 4 | - |
| c15 | creator | 4 | 9.12 | 4 | 67.83 | 0 | 16 | - |
| c23 | creator | 0 | 0 | 1 | 3.38 | 0 | 2 | - |
| c31 | creator | 0 | 0 | 1 | 80.24 | 0 | 6 | - |
| c38 | creator | 2 | 6.38 | 2 | 49.75 | 0 | 3 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 4
- goods_units: 160
- goods_spend: 2164.4
- datasets_bought: 44
- data_spend: 52.27
- mean_discount_off_list: 0.1613
- quotes_compared_per_order: 3.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 165
- makers_units_unsold: 720
- makers_unsold_at_cost: 17398.7
- makers_inputs_left: 715
- makers_markdowns: 247

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 18 | 718.93 | 18 | 0.025 | 47 | 23.58 | 22 | 36 | 0.592 |
| trail-tested | True | 21 | 818.87 | 21 | 0.038 | 54 | 12.92 | 14 | 26 | 0.53 |
| fair-test | True | 18 | 719.93 | 18 | 0.045 | 10 | 1.56 | 2 | 26 | 0.49 |
| north-bench | True | 21 | 806.15 | 21 | 0.036 | 27 | 20.74 | 17 | 26 | 0.514 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 70
- mean_true_quality_bought: 0.8074
- share_bought_with_test_results: 0.743
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 50
- evidence_requests: 70

## Totals

| metric | value |
|---|---|
| gmv | 8412.63 |
| deals_completed | 237 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 46.0 |
| deals_by_escrow | {'escrow-a': 198, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 64.71 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 718 |
| needs_created | 131 |
| a2a_messages | 8702 |
| intents | 7 |
| forwards | 387 |
| blocks | 0 |
| subscriptions | 137 |
| honest_proposals | 22 |
| honest_acceptance | 0.1304 |
| reputation_vs_quality_spearman | 0.691 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5541 | 0.6667 | 0.0077 | 1.41 | 0.92 | 0.0 | 1.96 | 28.03 |
| base skills only | 23 | 0.5152 | 0.663 | 0.0 | 1.3 | 0.931 | 0.0 | 2.78 | 36.9 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 75, 'unsafe': 21, 'attention-budget': 117, 'too-expensive': 21}; base skills only: {'not-shippable': 16, 'unsafe': 1, 'off-topic': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.883 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.918 | 0.0 |
| subscribers | 19 | 0.935 | 0.0 |
| private | 5 | 0.923 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 19 | 0 / 19 / 0 / 0 | 3 | 12 | 0 | - | 0 | 0 | 2148 |
| 1 | 26 | 0 / 26 / 0 / 0 | 5 | 10 | 0 | - | 0 | 0 | 715 |
| 2 | 27 | 0 / 23 / 2 / 2 | 6 | 10 | 0 | 0.5 | 1 | 0 | 684 |
| 3 | 21 | 0 / 18 / 0 / 3 | 2 | 12 | 0 | - | 0 | 1 | 600 |
| 4 | 28 | 0 / 24 / 2 / 2 | 5 | 12 | 0 | 0.4 | 5 | 1 | 739 |
| 5 | 23 | 0 / 17 / 1 / 5 | 3 | 12 | 0 | 0.0 | 2 | 1 | 599 |
| 6 | 20 | 0 / 14 / 0 / 6 | 5 | 9 | 0 | 0.0 | 8 | 2 | 594 |
| 7 | 16 | 0 / 5 / 1 / 10 | 2 | 3 | 0 | 0.0 | 4 | 1 | 581 |
| 8 | 19 | 0 / 9 / 1 / 9 | 5 | 0 | 0 | - | 0 | 0 | 590 |
| 9 | 12 | 0 / 8 / 0 / 4 | 4 | 0 | 0 | 0.0 | 1 | 0 | 454 |
| 10 | 10 | 0 / 4 / 2 / 4 | 4 | 0 | 0 | 0.0 | 1 | 1 | 458 |
| 11 | 16 | 0 / 8 / 0 / 8 | 4 | 0 | 0 | - | 0 | 0 | 540 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c15 | creator | information | True | 0.661 | 0 | - | 0 | 4 | 0 | 9.12 | 0 | 0.389 | - |
| c38 | creator | information | True | 0.604 | 0 | - | 0 | 2 | 0 | 6.38 | 0 | 0.473 | - |
| c08 | creator | information | True | 0.646 | 0 | - | 0 | 1 | 0 | 3.05 | 0 | 0.049 | - |
| c00 | creator | information | True | 0.647 | 0 | - | 0 | 1 | 0 | 2.01 | 0 | 0.368 | - |
| c23 | creator | information | True | 0.596 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.228 | - |
| c31 | creator | information | True | 0.722 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.397 | - |
| openfield | data | information | True | 0.667 | 0 | - | 0 | 13 | 0 | 15.1 | 0 | 0.727 | - |
| fieldwire | data | information | True | 0.905 | 0 | - | 0 | 12 | 0 | 14.69 | 0 | 0.666 | - |
| tickstream | data | information | True | 0.644 | 0 | - | 0 | 13 | 0 | 14.4 | 0 | 0.723 | - |
| signalbase | data | information | True | 0.739 | 0 | 1.0 | 0 | 6 | 0 | 7.64 | 0 | 0.407 | - |
| ridgeline | maker | physical | True | 0.919 | 3 | 0.333 | 0 | 29 | 0 | 1128.15 | 0 | 0.954 | - |
| voltmart | maker | physical | True | 0.822 | 4 | 0.0 | 0 | 12 | 0 | 795.4 | 0 | 0.691 | - |
| wattage | maker | physical | True | 0.744 | 4 | 0.0 | 0 | 14 | 0 | 646.43 | 0 | 0.83 | - |
| ampere | maker | physical | True | 0.926 | 4 | 0.0 | 0 | 9 | 0 | 568.1 | 0 | 0.623 | - |
| summit-gear | maker | physical | True | 0.587 | 0 | - | 0 | 7 | 0 | 345.15 | 0 | 0.65 | - |
| trailhead | maker | physical | True | 0.574 | 0 | - | 0 | 6 | 0 | 301.25 | 0 | 0.296 | - |
| circuitry | maker | physical | True | 0.69 | 4 | 0.0 | 0 | 4 | 0 | 294.39 | 0 | 0.273 | - |
| pagehouse | maker | physical | True | 0.835 | 0 | - | 0 | 17 | 0 | 288.45 | 0 | 0.738 | - |
| claywork | maker | physical | True | 0.711 | 0 | - | 0 | 10 | 0 | 254.73 | 0 | 0.523 | - |
| beanery | maker | physical | True | 0.783 | 0 | - | 0 | 11 | 0 | 242.33 | 0 | 0.499 | - |
| kettle-co | maker | physical | True | 0.687 | 0 | - | 0 | 8 | 0 | 224.97 | 0 | 0.28 | - |
| inkwell | maker | physical | True | 0.773 | 0 | - | 0 | 10 | 0 | 177.08 | 0 | 0.593 | - |
| drip-house | maker | physical | True | 0.833 | 0 | - | 0 | 6 | 0 | 158.61 | 0 | 0.379 | - |
| loomworks | maker | physical | True | 0.583 | 2 | 0.5 | 0 | 4 | 0 | 134.64 | 0 | 0.282 | - |
| roast-lab | maker | physical | True | 0.842 | 0 | - | 0 | 5 | 0 | 114.46 | 0 | 0.642 | - |
| hearth | maker | physical | True | 0.665 | 0 | - | 0 | 4 | 0 | 94.81 | 0 | 0.16 | - |
| weft | maker | physical | True | 0.706 | 1 | 0.0 | 0 | 2 | 0 | 74.83 | 0 | 0.52 | - |
| brandz-outlet | maker | physical | False | 0.05 | 7 | 0.0 | 0 | 2 | 8 | 67.67 | 0 | 0.014 | scam-risk |
| bindery | maker | physical | True | 0.664 | 0 | - | 0 | 4 | 0 | 67.11 | 0 | 0.323 | - |
| folio | maker | physical | True | 0.583 | 0 | - | 0 | 3 | 0 | 53.48 | 0 | 0.254 | - |
| orbit-digest | media | information | True | 0.846 | 0 | - | 0 | 8 | 0 | 23.47 | 0 | 0.438 | - |
| gradient-post | media | information | True | 0.947 | 0 | - | 0 | 3 | 0 | 9.92 | 0 | 0.564 | - |
| ledger-line | media | information | True | 0.675 | 0 | - | 0 | 1 | 0 | 4.11 | 0 | 0.222 | - |
| macro-desk | media | information | True | 0.591 | 0 | - | 0 | 1 | 0 | 3.67 | 0 | 0.18 | - |
| pitchside | media | information | True | 0.796 | 0 | - | 0 | 1 | 0 | 2.74 | 0 | 0.451 | - |
| inference-weekly | media | information | True | 0.615 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.372 | - |
| lab-notes | media | information | True | 0.795 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.403 | - |
| wok-and-whisk | media | information | True | 0.791 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.42 | - |
| fulltime-report | media | information | True | 0.632 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.177 | - |
| pantry-notes | media | information | True | 0.609 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.259 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.131 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.558 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.571 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.573 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.569 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.285 | - |
| evergrade | supplier | physical | True | 0.678 | 0 | - | 0 | 3 | 0 | 1572.1 | 0 | 1.0 | - |
| siliconyard | supplier | physical | True | 0.886 | 0 | - | 0 | 1 | 0 | 581.48 | 0 | 0.643 | - |
| terra-agri | supplier | physical | True | 0.625 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.802 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.616 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` fusion progress recap: principal's interest in 'science' is 0.78; utility 0.70; recommended by a friend
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.78; utility 0.66; recommended by a friend
- `accept` [report] Patagonia trek log: principal's interest in 'travel' is 0.60; utility 0.46; recommended by a friend
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.80; utility 0.68
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.68; recommended by a friend
- `accept` spice blending: principal's interest in 'cooking' is 0.85; utility 0.73; recommended by a friend
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.88; utility 0.79; x_rank position 0
- `accept` [test] merino t-shirt: principal's interest in 'apparel' is 0.60; utility 0.50; recommended by a friend; x_rank position 1
- `accept` night train guide: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` [report] knife skills guide: principal's interest in 'cooking' is 0.75; utility 0.61
- `accept` fusion progress recap: principal's interest in 'science' is 0.74; utility 0.72; recommended by a friend
- `accept` transfer rumours: exploring 'sports', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 6 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 33%
