# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 226 | 8769.45 |
| buyer-pull | 115 | 3480.13 |
| friend | 49 | 1097.32 |
| reviewer | 24 | 997.5 |

Sellers approached buyers 4084 times; 0.3794 of the answered proposals were let through; 18.1 proposals per deal that began with one.
Buyers went looking 508 times (local search 415, asked producers 27, asked friends 0, asked reviewers 58, broadcast 8 intents); 4.4 lookups per deal that began with one.
Persons' needs: 103 of 107 met (0.963), 0.854 of those in the round they came up. 22 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 192 | 192 | 6721.34 |
| physical | supplier -> maker | 8 | 320 | 4168.0 |
| physical | maker -> reviewer | 86 | 86 | 3058.53 |
| information | media -> person | 70 | 70 | 295.1 |
| information | creator -> person | 21 | 21 | 56.63 |
| information | data -> media | 37 | 37 | 44.8 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 101, 'media': 358, 'reviewer': 232, 'creator': 143}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 373.69 | 1 | 269.2 | 62 | 1 | 127.29 |
| pagehouse | maker | 8 | 145.25 | 0 | 0 | 60 | 0 | 48.45 |
| voltmart | maker | 17 | 1134.41 | 1 | 943.6 | 50 | 0 | 292.91 |
| ridgeline | maker | 28 | 1156.99 | 0 | 0 | 97 | 0 | 315.49 |
| loomworks | maker | 10 | 354.08 | 0 | 0 | 34 | 0 | 106.58 |
| hearth | maker | 35 | 893.27 | 0 | 0 | 102 | 0 | 284.97 |
| kettle-co | maker | 18 | 402.0 | 0 | 0 | 79 | 0 | 105.55 |
| inkwell | maker | 14 | 232.29 | 1 | 214 | 62 | 1 | 62.89 |
| circuitry | maker | 4 | 315.71 | 1 | 917.2 | 26 | 0 | 117.71 |
| summit-gear | maker | 25 | 1172.01 | 1 | 591.6 | 79 | 1 | 356.64 |
| roast-lab | maker | 9 | 177.92 | 0 | 0 | 76 | 0 | 39.32 |
| bindery | maker | 16 | 266.51 | 1 | 212 | 73 | 1 | 72.91 |
| ampere | maker | 16 | 1032.71 | 0 | 0 | 51 | 0 | 240.71 |
| trailhead | maker | 10 | 425.3 | 1 | 587.2 | 31 | 1 | 95.3 |
| weft | maker | 2 | 68.95 | 1 | 433.2 | 11 | 1 | 19.45 |
| claywork | maker | 11 | 295.67 | 0 | 0 | 71 | 0 | 83.92 |
| drip-house | maker | 12 | 296.38 | 0 | 0 | 67 | 0 | 80.78 |
| folio | maker | 13 | 224.82 | 0 | 0 | 66 | 0 | 67.52 |
| wattage | maker | 12 | 620.74 | 0 | 0 | 51 | 0 | 208.24 |
| inference-weekly | media | 14 | 51.33 | 6 | 6.95 | 82 | 3 | - |
| macro-desk | media | 12 | 47.43 | 3 | 3.59 | 103 | 2 | - |
| lab-notes | media | 5 | 20.71 | 4 | 4.46 | 84 | 1 | - |
| pitchside | media | 1 | 5.32 | 1 | 1.1 | 35 | 0 | - |
| wok-and-whisk | media | 4 | 13.78 | 3 | 3.84 | 85 | 2 | - |
| gradient-post | media | 5 | 22.34 | 5 | 5.69 | 77 | 2 | - |
| ledger-line | media | 0 | 0 | 1 | 1.14 | 100 | 1 | - |
| orbit-digest | media | 7 | 34.07 | 4 | 4.38 | 79 | 1 | - |
| fulltime-report | media | 12 | 45.43 | 5 | 6.59 | 77 | 2 | - |
| pantry-notes | media | 10 | 45.26 | 5 | 7.06 | 64 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 21 | 775.62 | 132 | 39 | - |
| trail-tested | reviewer | 0 | 0 | 22 | 750.04 | 132 | 44 | - |
| fair-test | reviewer | 0 | 0 | 20 | 725.59 | 132 | 46 | - |
| north-bench | reviewer | 0 | 0 | 21 | 739.27 | 127 | 48 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 2 | 6.35 | 5 | 116.13 | 62 | 5 | - |
| c08 | creator | 4 | 6.36 | 10 | 266.29 | 70 | 5 | - |
| c15 | creator | 0 | 0 | 7 | 198.03 | 67 | 4 | - |
| c23 | creator | 1 | 3.11 | 3 | 34.43 | 73 | 3 | - |
| c31 | creator | 7 | 17.75 | 12 | 182.55 | 28 | 7 | - |
| c38 | creator | 7 | 21.13 | 11 | 174.17 | 83 | 6 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 8
- goods_units: 320
- goods_spend: 4168.0
- datasets_bought: 37
- data_spend: 44.8
- mean_discount_off_list: 0.1597
- quotes_compared_per_order: 2.75
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 45
- orders_by_first_touch: {'seller-push': 43, 'buyer-pull': 2}
- makers_units_sold: 276
- makers_units_unsold: 738
- makers_unsold_at_cost: 19223.55
- makers_inputs_left: 746
- makers_markdowns: 230

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 21 | 775.62 | 21 | 0.035 | 49 | 17.06 | 15 | 34 | 0.595 |
| trail-tested | True | 22 | 750.04 | 22 | 0.031 | 29 | 9.1 | 8 | 23 | 0.579 |
| fair-test | True | 20 | 725.59 | 20 | 0.026 | 14 | 2.65 | 3 | 23 | 0.546 |
| north-bench | True | 21 | 739.27 | 21 | 0.036 | 24 | 9.13 | 8 | 23 | 0.547 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 56
- mean_true_quality_bought: 0.8138
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 30
- evidence_requests: 58

## Totals

| metric | value |
|---|---|
| gmv | 14344.4 |
| deals_completed | 414 |
| deals_refunded | 18 |
| platform_fee | 0.0 |
| escrow_fees | 79.4 |
| deals_by_escrow | {'escrow-a': 309, 'escrow-b': 105} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 76.69 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 748 |
| needs_created | 131 |
| a2a_messages | 20057 |
| intents | 8 |
| forwards | 1257 |
| blocks | 78 |
| subscriptions | 333 |
| honest_proposals | 3244 |
| honest_acceptance | 0.4629 |
| reputation_vs_quality_spearman | 0.322 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5684 | 0.7184 | 0.0036 | 3.99 | 1.0 | 0.0 | 6.74 | 85.36 |
| base skills only | 23 | 0.5755 | 0.6834 | 0.0178 | 3.46 | 0.925 | 0.0 | 5.57 | 65.84 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 2, 'off-topic': 36, 'too-expensive': 46, 'unsafe': 131, 'attention-budget': 917, 'blocked': 8}; base skills only: {'off-topic': 12, 'too-expensive': 63, 'not-shippable': 6, 'attention-budget': 602, 'disliked-category': 4, 'unsafe': 33, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.879 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.943 | 125.8 |
| subscribers | 19 | 0.978 | 29.7 |
| private | 5 | 1.0 | 5.4 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 26 | 5 / 19 / 2 / 0 | 0 | 13 | 0 | 0.875 | 40 | 48 | 2415 |
| 1 | 28 | 21 / 5 / 2 / 0 | 4 | 5 | 0 | 0.3825 | 409 | 60 | 1831 |
| 2 | 52 | 33 / 16 / 3 / 0 | 7 | 12 | 0 | 0.3913 | 379 | 60 | 2019 |
| 3 | 43 | 22 / 14 / 3 / 4 | 2 | 12 | 0 | 0.4075 | 348 | 61 | 1847 |
| 4 | 38 | 18 / 16 / 3 / 1 | 4 | 12 | 0 | 0.4065 | 370 | 61 | 1785 |
| 5 | 43 | 24 / 11 / 8 / 0 | 5 | 10 | 0 | 0.41 | 345 | 63 | 1786 |
| 6 | 36 | 14 / 14 / 4 / 4 | 7 | 12 | 0 | 0.7965 | 114 | 60 | 1252 |
| 7 | 24 | 7 / 11 / 4 / 2 | 3 | 10 | 0 | 0.6939 | 98 | 63 | 1018 |
| 8 | 19 | 9 / 4 / 4 / 2 | 3 | 0 | 0 | 0.7935 | 92 | 60 | 891 |
| 9 | 37 | 27 / 1 / 5 / 4 | 5 | 0 | 0 | 0.4598 | 371 | 60 | 1829 |
| 10 | 28 | 18 / 1 / 6 / 3 | 1 | 0 | 0 | 0.4657 | 356 | 60 | 1648 |
| 11 | 40 | 28 / 3 / 5 / 4 | 4 | 0 | 0 | 0.4921 | 322 | 60 | 1736 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.893 | 83 | 0.634 | 0 | 7 | 0 | 21.13 | 0 | 0.477 | - |
| c31 | creator | information | True | 0.631 | 28 | 0.536 | 0 | 7 | 0 | 17.75 | 0 | 0.399 | - |
| c08 | creator | information | True | 0.793 | 70 | 0.414 | 0 | 4 | 0 | 6.36 | 0 | 0.503 | - |
| c00 | creator | information | True | 0.707 | 62 | 0.29 | 0 | 2 | 0 | 6.35 | 0 | 0.363 | - |
| c23 | creator | information | True | 0.79 | 73 | 0.274 | 0 | 1 | 0 | 3.11 | 0 | 0.187 | - |
| c15 | creator | information | True | 0.655 | 67 | 0.134 | 4 | 0 | 0 | 0 | 0 | 0.3 | - |
| openfield | data | information | True | 0.877 | 38 | 0.865 | 0 | 16 | 0 | 18.36 | 0 | 0.74 | - |
| fieldwire | data | information | True | 0.886 | 27 | 0.958 | 0 | 10 | 0 | 13.45 | 0 | 0.632 | - |
| signalbase | data | information | True | 0.642 | 30 | 0.897 | 0 | 9 | 0 | 10.15 | 0 | 0.657 | - |
| tickstream | data | information | True | 0.775 | 32 | 0.741 | 0 | 2 | 0 | 2.47 | 0 | 0.418 | - |
| summit-gear | maker | physical | True | 0.657 | 79 | 0.486 | 1 | 25 | 0 | 1172.01 | 0 | 0.731 | - |
| ridgeline | maker | physical | True | 0.894 | 97 | 0.4 | 1 | 28 | 0 | 1156.99 | 0 | 0.781 | - |
| voltmart | maker | physical | True | 0.928 | 50 | 0.468 | 0 | 17 | 0 | 1134.41 | 0 | 0.797 | - |
| ampere | maker | physical | True | 0.857 | 51 | 0.469 | 1 | 16 | 0 | 1032.71 | 0 | 0.643 | - |
| hearth | maker | physical | True | 0.791 | 102 | 0.604 | 2 | 35 | 0 | 893.27 | 0 | 0.784 | - |
| wattage | maker | physical | True | 0.606 | 51 | 0.319 | 0 | 12 | 0 | 620.74 | 0 | 0.455 | - |
| trailhead | maker | physical | True | 0.687 | 31 | 0.552 | 0 | 10 | 0 | 425.3 | 0 | 0.358 | - |
| kettle-co | maker | physical | True | 0.751 | 79 | 0.403 | 1 | 18 | 0 | 402.0 | 0 | 0.537 | - |
| beanery | maker | physical | True | 0.827 | 62 | 0.581 | 0 | 16 | 0 | 373.69 | 0 | 0.526 | - |
| loomworks | maker | physical | True | 0.693 | 34 | 0.273 | 1 | 10 | 0 | 354.08 | 0 | 0.377 | - |
| circuitry | maker | physical | True | 0.688 | 26 | 0.4 | 0 | 4 | 0 | 315.71 | 0 | 0.563 | - |
| drip-house | maker | physical | True | 0.593 | 67 | 0.284 | 1 | 12 | 0 | 296.38 | 0 | 0.39 | - |
| claywork | maker | physical | True | 0.578 | 71 | 0.435 | 3 | 11 | 0 | 295.67 | 0 | 0.343 | - |
| bindery | maker | physical | True | 0.616 | 73 | 0.417 | 2 | 16 | 0 | 266.51 | 0 | 0.552 | - |
| inkwell | maker | physical | True | 0.813 | 62 | 0.311 | 2 | 14 | 0 | 232.29 | 0 | 0.584 | - |
| folio | maker | physical | True | 0.609 | 66 | 0.391 | 4 | 13 | 0 | 224.82 | 0 | 0.364 | - |
| roast-lab | maker | physical | True | 0.832 | 76 | 0.288 | 3 | 9 | 0 | 177.92 | 0 | 0.253 | - |
| pagehouse | maker | physical | True | 0.633 | 60 | 0.161 | 4 | 8 | 0 | 145.25 | 0 | 0.248 | - |
| weft | maker | physical | True | 0.714 | 11 | 0.4 | 0 | 2 | 0 | 68.95 | 0 | 0.436 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.024 | 36 | 2 | 18 | 67.67 | 0 | 0.003 | scam-risk |
| inference-weekly | media | information | True | 0.782 | 82 | 0.388 | 2 | 14 | 0 | 51.33 | 0 | 0.369 | - |
| macro-desk | media | information | True | 0.838 | 103 | 0.456 | 1 | 12 | 0 | 47.43 | 0 | 0.559 | - |
| fulltime-report | media | information | True | 0.553 | 77 | 0.571 | 0 | 12 | 0 | 45.43 | 0 | 0.441 | - |
| pantry-notes | media | information | True | 0.847 | 64 | 0.5 | 1 | 10 | 0 | 45.26 | 0 | 0.288 | - |
| orbit-digest | media | information | True | 0.751 | 79 | 0.316 | 2 | 7 | 0 | 34.07 | 0 | 0.336 | - |
| gradient-post | media | information | True | 0.812 | 77 | 0.351 | 2 | 5 | 0 | 22.34 | 0 | 0.301 | - |
| lab-notes | media | information | True | 0.776 | 84 | 0.325 | 1 | 5 | 0 | 20.71 | 0 | 0.264 | - |
| wok-and-whisk | media | information | True | 0.634 | 85 | 0.506 | 0 | 4 | 0 | 13.78 | 0 | 0.361 | - |
| pitchside | media | information | True | 0.64 | 35 | 0.571 | 1 | 1 | 0 | 5.32 | 0 | 0.227 | - |
| ledger-line | media | information | True | 0.941 | 100 | 0.31 | 1 | 0 | 0 | 0 | 0 | 0.278 | - |
| alpha-leaks | media | information | False | 0.25 | 114 | 0.277 | 0 | 0 | 0 | 0 | 0 | 0.101 | - |
| bench-lab | reviewer | information | True | 0.8 | 132 | 0.462 | 0 | 0 | 0 | 0 | 0 | 0.548 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.402 | 0 | 0 | 0 | 0 | 0 | 0.591 | - |
| fair-test | reviewer | information | True | 0.8 | 132 | 0.455 | 0 | 0 | 0 | 0 | 0 | 0.533 | - |
| north-bench | reviewer | information | True | 0.8 | 127 | 0.441 | 0 | 0 | 0 | 0 | 0 | 0.588 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.2 | 0 | 0 | 0 | 0 | 0 | 0.225 | - |
| siliconyard | supplier | physical | True | 0.831 | 30 | 0.7 | 0 | 3 | 0 | 2440.13 | 0 | 1.0 | - |
| millworks | supplier | physical | True | 0.673 | 29 | 0.931 | 0 | 2 | 0 | 1015.29 | 0 | 0.463 | - |
| terra-agri | supplier | physical | True | 0.847 | 39 | 0.872 | 0 | 2 | 0 | 423.87 | 0 | 0.641 | - |
| highland-coop | supplier | physical | True | 0.743 | 42 | 0.762 | 0 | 1 | 0 | 267.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 36 | 0.971 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.682 | 36 | 0.75 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.64 | 26 | 0.923 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.622 | 39 | 0.615 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` desk lamp: principal's interest in 'home' is 0.82; utility 0.73; x_rank position 0
- `accept` poetry collection: exploring 'books', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` commodities note: principal's interest in 'markets' is 0.79; utility 0.79; recommended by a friend
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.80; utility 0.75; recommended by a friend
- `accept` single-origin beans: principal's interest in 'coffee' is 0.53; utility 0.50; recommended by a friend
- `reject` spice blending: relevant, but attention for this tick is used up
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `reject` [report] RL fine-tuning tricks: relevant, but attention for this tick is used up
- `accept` [test] ceramic mug set: principal's interest in 'home' is 0.90; utility 0.76
- `accept` training science: principal's interest in 'sports' is 0.47; utility 0.42; recommended by a friend
- `accept` [report] earnings preview: principal's interest in 'markets' is 0.64; utility 0.40
- `produce` coffee: 10 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 58%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.68, list 7.76 vs limit 19.16; also asking 2 other seller(s) for a price
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 42%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.78, list 29.04 vs limit 61.41; also asking 1 other seller(s) for a price
