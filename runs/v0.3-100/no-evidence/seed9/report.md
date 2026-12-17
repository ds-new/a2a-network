# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=False, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 269 | 11271.01 |
| buyer-pull | 149 | 5222.23 |
| friend | 46 | 920.81 |
| reviewer | 0 | 0 |

Sellers approached buyers 4278 times; 0.3991 of the answered proposals were let through; 15.9 proposals per deal that began with one.
Buyers went looking 535 times (local search 488, asked producers 38, asked friends 0, asked reviewers 0, broadcast 9 intents); 3.6 lookups per deal that began with one.
Persons' needs: 96 of 108 met (0.889), 0.812 of those in the round they came up. 27 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 249 | 249 | 8660.21 |
| physical | supplier -> maker | 11 | 440 | 5128.4 |
| physical | maker -> reviewer | 92 | 92 | 3286.38 |
| information | media -> person | 53 | 53 | 237.26 |
| information | creator -> person | 20 | 20 | 54.74 |
| information | data -> media | 39 | 39 | 47.06 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 100, 'media': 301, 'reviewer': 213, 'creator': 160}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 167.77 | 0 | 0 | 32 | 0 | 44.57 |
| pagehouse | maker | 18 | 280.66 | 1 | 210.4 | 55 | 1 | 62.86 |
| voltmart | maker | 6 | 426.72 | 1 | 1048.4 | 52 | 0 | 129.72 |
| ridgeline | maker | 28 | 1233.13 | 0 | 0 | 133 | 0 | 432.88 |
| loomworks | maker | 13 | 427.0 | 0 | 0 | 78 | 0 | 105.25 |
| hearth | maker | 29 | 705.67 | 1 | 346.8 | 101 | 1 | 178.22 |
| kettle-co | maker | 18 | 498.08 | 1 | 405.2 | 89 | 0 | 166.98 |
| inkwell | maker | 15 | 269.32 | 0 | 0 | 61 | 0 | 87.82 |
| circuitry | maker | 9 | 662.62 | 0 | 0 | 87 | 0 | 217.12 |
| summit-gear | maker | 17 | 964.87 | 1 | 617.2 | 78 | 0 | 403.87 |
| roast-lab | maker | 11 | 251.86 | 1 | 324.8 | 29 | 0 | 82.46 |
| bindery | maker | 6 | 99.45 | 0 | 0 | 33 | 0 | 26.85 |
| ampere | maker | 9 | 649.97 | 0 | 0 | 79 | 0 | 204.47 |
| trailhead | maker | 25 | 1095.5 | 1 | 617.2 | 60 | 0 | 273.07 |
| weft | maker | 17 | 591.9 | 1 | 545.2 | 83 | 0 | 171.15 |
| claywork | maker | 34 | 979.3 | 1 | 405.2 | 81 | 0 | 324.8 |
| drip-house | maker | 33 | 808.64 | 1 | 360 | 78 | 0 | 215.74 |
| folio | maker | 20 | 321.27 | 1 | 248 | 64 | 0 | 79.27 |
| wattage | maker | 23 | 1347.7 | 0 | 0 | 87 | 0 | 360.45 |
| inference-weekly | media | 1 | 5.78 | 3 | 3.87 | 39 | 1 | - |
| macro-desk | media | 1 | 2.53 | 2 | 2.52 | 68 | 1 | - |
| lab-notes | media | 1 | 4.69 | 4 | 4.9 | 64 | 2 | - |
| pitchside | media | 3 | 10.77 | 4 | 4.28 | 70 | 3 | - |
| wok-and-whisk | media | 4 | 23.36 | 3 | 3.98 | 86 | 0 | - |
| gradient-post | media | 12 | 43.33 | 6 | 7.17 | 72 | 1 | - |
| ledger-line | media | 6 | 30.87 | 4 | 4.87 | 94 | 6 | - |
| orbit-digest | media | 2 | 11.09 | 3 | 3.68 | 62 | 0 | - |
| fulltime-report | media | 12 | 49.27 | 7 | 7.97 | 117 | 4 | - |
| pantry-notes | media | 11 | 49.05 | 3 | 3.82 | 90 | 13 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 784.12 | 130 | 44 | - |
| trail-tested | reviewer | 0 | 0 | 23 | 836.74 | 117 | 50 | - |
| fair-test | reviewer | 0 | 0 | 21 | 734.99 | 122 | 47 | - |
| north-bench | reviewer | 0 | 0 | 24 | 862.52 | 132 | 45 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 19 | 2 | - |
| c00 | creator | 1 | 1.84 | 5 | 110.15 | 68 | 2 | - |
| c08 | creator | 7 | 21.35 | 7 | 170.31 | 67 | 7 | - |
| c15 | creator | 3 | 4.38 | 11 | 235.84 | 73 | 8 | - |
| c23 | creator | 1 | 2.36 | 1 | 25.11 | 78 | 14 | - |
| c31 | creator | 3 | 6.5 | 4 | 107.75 | 73 | 6 | - |
| c38 | creator | 5 | 15.92 | 9 | 272.51 | 46 | 8 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 11
- goods_units: 440
- goods_spend: 5128.4
- datasets_bought: 39
- data_spend: 47.06
- mean_discount_off_list: 0.1833
- quotes_compared_per_order: 1.64
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 52
- orders_by_first_touch: {'seller-push': 50}
- makers_units_sold: 339
- makers_units_unsold: 728
- makers_unsold_at_cost: 18935.15
- makers_inputs_left: 813
- makers_markdowns: 205

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 784.12 | 22 | 0.043 | 0 | 0 | 0 | 41 | 0.649 |
| trail-tested | True | 23 | 836.74 | 23 | 0.035 | 0 | 0 | 0 | 30 | 0.614 |
| fair-test | True | 21 | 734.99 | 21 | 0.05 | 0 | 0 | 0 | 30 | 0.595 |
| north-bench | True | 24 | 862.52 | 24 | 0.05 | 0 | 0 | 0 | 30 | 0.614 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 60
- mean_true_quality_bought: 0.8056
- share_bought_with_test_results: 0.617
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 17414.05 |
| deals_completed | 464 |
| deals_refunded | 14 |
| platform_fee | 0.0 |
| escrow_fees | 94.8 |
| deals_by_escrow | {'escrow-a': 368, 'escrow-b': 96} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 37.64 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 749 |
| needs_created | 147 |
| a2a_messages | 21456 |
| intents | 9 |
| forwards | 1258 |
| blocks | 77 |
| subscriptions | 348 |
| honest_proposals | 3453 |
| honest_acceptance | 0.4849 |
| reputation_vs_quality_spearman | 0.27 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6062 | 0.6918 | 0.0161 | 4.28 | 0.941 | 0.0 | 6.91 | 99.92 |
| base skills only | 23 | 0.5889 | 0.7062 | 0.0138 | 3.66 | 0.842 | 0.0 | 7.09 | 99.74 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'attention-budget': 1032, 'off-topic': 115, 'unsafe': 123, 'too-expensive': 113, 'blocked': 4}; base skills only: {'off-topic': 20, 'attention-budget': 615, 'disliked-category': 17, 'too-expensive': 21, 'not-shippable': 10, 'unsafe': 38, 'blocked': 10}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.89 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.839 | 129.3 |
| subscribers | 19 | 0.976 | 34.8 |
| private | 5 | 0.8 | 11.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 27 | 12 / 14 / 1 / 0 | 2 | 9 | 0 | 0.7742 | 62 | 57 | 2536 |
| 1 | 47 | 23 / 20 / 4 / 0 | 4 | 11 | 0 | 0.4075 | 382 | 60 | 2028 |
| 2 | 52 | 28 / 21 / 3 / 0 | 5 | 11 | 0 | 0.4188 | 398 | 60 | 2092 |
| 3 | 51 | 33 / 14 / 4 / 0 | 7 | 11 | 0 | 0.4435 | 371 | 63 | 1985 |
| 4 | 50 | 30 / 16 / 4 / 0 | 1 | 12 | 0 | 0.4613 | 344 | 60 | 1971 |
| 5 | 45 | 24 / 14 / 7 / 0 | 4 | 12 | 0 | 0.4196 | 370 | 62 | 1936 |
| 6 | 40 | 16 / 18 / 6 / 0 | 4 | 11 | 0 | 0.7361 | 148 | 62 | 1311 |
| 7 | 29 | 11 / 16 / 2 / 0 | 3 | 11 | 0 | 0.7586 | 118 | 60 | 1181 |
| 8 | 23 | 12 / 7 / 4 / 0 | 8 | 4 | 0 | 0.725 | 80 | 61 | 998 |
| 9 | 28 | 24 / 3 / 1 / 0 | 3 | 0 | 1 | 0.4439 | 416 | 60 | 1699 |
| 10 | 31 | 21 / 4 / 6 / 0 | 4 | 0 | 0 | 0.4646 | 405 | 60 | 1772 |
| 11 | 41 | 35 / 2 / 4 / 0 | 5 | 0 | 0 | 0.5481 | 359 | 60 | 1947 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.592 | 67 | 0.388 | 0 | 7 | 0 | 21.35 | 0 | 0.361 | - |
| c38 | creator | information | True | 0.793 | 46 | 0.378 | 0 | 5 | 0 | 15.92 | 0 | 0.311 | - |
| c31 | creator | information | True | 0.835 | 73 | 0.479 | 0 | 3 | 0 | 6.5 | 0 | 0.311 | - |
| c15 | creator | information | True | 0.882 | 73 | 0.603 | 0 | 3 | 0 | 4.38 | 0 | 0.389 | - |
| c23 | creator | information | True | 0.878 | 78 | 0.231 | 1 | 1 | 0 | 2.36 | 0 | 0.296 | - |
| c00 | creator | information | True | 0.693 | 68 | 0.294 | 0 | 1 | 0 | 1.84 | 0 | 0.244 | - |
| fieldwire | data | information | True | 0.901 | 34 | 0.903 | 0 | 17 | 0 | 20.45 | 0 | 0.652 | - |
| openfield | data | information | True | 0.66 | 28 | 0.889 | 0 | 11 | 0 | 12.66 | 0 | 0.499 | - |
| signalbase | data | information | True | 0.895 | 34 | 0.912 | 0 | 10 | 0 | 12.37 | 0 | 0.549 | - |
| tickstream | data | information | True | 0.858 | 33 | 0.708 | 0 | 1 | 0 | 1.19 | 0 | 0.062 | - |
| wattage | maker | physical | True | 0.757 | 87 | 0.341 | 4 | 23 | 0 | 1347.7 | 0 | 0.592 | - |
| ridgeline | maker | physical | True | 0.645 | 133 | 0.5 | 2 | 28 | 0 | 1233.13 | 0 | 0.563 | - |
| trailhead | maker | physical | True | 0.86 | 60 | 0.463 | 1 | 25 | 0 | 1095.5 | 0 | 0.693 | - |
| claywork | maker | physical | True | 0.944 | 81 | 0.646 | 0 | 34 | 0 | 979.3 | 0 | 0.705 | - |
| summit-gear | maker | physical | True | 0.823 | 78 | 0.614 | 0 | 17 | 0 | 964.87 | 0 | 0.62 | - |
| drip-house | maker | physical | True | 0.793 | 78 | 0.564 | 0 | 33 | 0 | 808.64 | 0 | 0.689 | - |
| hearth | maker | physical | True | 0.907 | 101 | 0.449 | 3 | 29 | 0 | 705.67 | 0 | 0.583 | - |
| circuitry | maker | physical | True | 0.794 | 87 | 0.369 | 3 | 9 | 0 | 662.62 | 0 | 0.357 | - |
| ampere | maker | physical | True | 0.844 | 79 | 0.231 | 5 | 9 | 0 | 649.97 | 0 | 0.375 | - |
| weft | maker | physical | True | 0.903 | 83 | 0.451 | 3 | 17 | 0 | 591.9 | 0 | 0.495 | - |
| kettle-co | maker | physical | True | 0.749 | 89 | 0.729 | 0 | 18 | 0 | 498.08 | 0 | 0.538 | - |
| loomworks | maker | physical | True | 0.856 | 78 | 0.474 | 0 | 13 | 0 | 427.0 | 0 | 0.425 | - |
| voltmart | maker | physical | True | 0.572 | 52 | 0.423 | 2 | 6 | 0 | 426.72 | 0 | 0.509 | - |
| folio | maker | physical | True | 0.68 | 64 | 0.633 | 0 | 20 | 0 | 321.27 | 0 | 0.366 | - |
| pagehouse | maker | physical | True | 0.687 | 55 | 0.667 | 0 | 18 | 0 | 280.66 | 0 | 0.486 | - |
| inkwell | maker | physical | True | 0.856 | 61 | 0.483 | 0 | 15 | 0 | 269.32 | 0 | 0.313 | - |
| roast-lab | maker | physical | True | 0.948 | 29 | 0.464 | 0 | 11 | 0 | 251.86 | 0 | 0.49 | - |
| beanery | maker | physical | True | 0.585 | 32 | 0.533 | 1 | 8 | 0 | 167.77 | 0 | 0.195 | - |
| bindery | maker | physical | True | 0.93 | 33 | 0.333 | 1 | 6 | 0 | 99.45 | 0 | 0.223 | - |
| brandz-outlet | maker | physical | False | 0.05 | 725 | 0.025 | 29 | 2 | 13 | 67.67 | 0 | 0.005 | scam-risk |
| fulltime-report | media | information | True | 0.619 | 117 | 0.496 | 0 | 12 | 0 | 49.27 | 0 | 0.322 | - |
| pantry-notes | media | information | True | 0.615 | 90 | 0.289 | 2 | 11 | 0 | 49.05 | 0 | 0.364 | - |
| gradient-post | media | information | True | 0.785 | 72 | 0.347 | 0 | 12 | 0 | 43.33 | 0 | 0.313 | - |
| ledger-line | media | information | True | 0.859 | 94 | 0.394 | 1 | 6 | 0 | 30.87 | 0 | 0.327 | - |
| wok-and-whisk | media | information | True | 0.828 | 86 | 0.407 | 0 | 4 | 0 | 23.36 | 0 | 0.325 | - |
| orbit-digest | media | information | True | 0.69 | 62 | 0.419 | 0 | 2 | 0 | 11.09 | 0 | 0.18 | - |
| pitchside | media | information | True | 0.742 | 70 | 0.386 | 1 | 3 | 0 | 10.77 | 0 | 0.184 | - |
| inference-weekly | media | information | True | 0.793 | 39 | 0.487 | 2 | 1 | 0 | 5.78 | 0 | 0.111 | - |
| lab-notes | media | information | True | 0.937 | 64 | 0.328 | 2 | 1 | 0 | 4.69 | 0 | 0.108 | - |
| macro-desk | media | information | True | 0.73 | 68 | 0.176 | 4 | 1 | 0 | 2.53 | 0 | 0.155 | - |
| alpha-leaks | media | information | False | 0.25 | 81 | 0.185 | 4 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.354 | 0 | 0 | 0 | 0 | 0 | 0.458 | - |
| trail-tested | reviewer | information | True | 0.8 | 117 | 0.41 | 0 | 0 | 0 | 0 | 0 | 0.445 | - |
| fair-test | reviewer | information | True | 0.8 | 122 | 0.377 | 0 | 0 | 0 | 0 | 0 | 0.438 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.523 | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| deal-radar | reviewer | information | False | 0.1 | 19 | 0.211 | 0 | 0 | 0 | 0 | 0 | 0.187 | - |
| terra-agri | supplier | physical | True | 0.903 | 50 | 0.96 | 0 | 5 | 0 | 1718.96 | 0 | 1.0 | - |
| siliconyard | supplier | physical | True | 0.854 | 32 | 0.531 | 0 | 2 | 0 | 1228.22 | 0 | 0.804 | - |
| voltparts | supplier | physical | True | 0.614 | 34 | 0.941 | 0 | 1 | 0 | 1043.16 | 0 | 0.511 | - |
| fibreline | supplier | physical | True | 0.871 | 28 | 0.643 | 0 | 1 | 0 | 542.47 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.777 | 44 | 0.818 | 0 | 1 | 0 | 323.18 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.636 | 38 | 0.763 | 0 | 1 | 0 | 246.76 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.628 | 28 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.655 | 42 | 0.829 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` rates outlook: does not match what the principal likes
- `reject` rates outlook: does not match what the principal likes
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` match analysis: principal's interest in 'sports' is 0.70; utility 0.64
- `accept` fusion progress recap: exploring 'science', which the principal never rated
- `reject` [test] rain jacket: relevant, but attention for this tick is used up
- `reject` portable ssd: relevant, but attention for this tick is used up
- `reject` knife skills guide: relevant, but attention for this tick is used up
- `reject` match analysis: relevant, but attention for this tick is used up
- `reject` linen sheets: relevant, but attention for this tick is used up
- `reject` [test] ceramic mug set: relevant, but attention for this tick is used up
- `reject` single-origin beans: above the principal's price ceiling
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 57%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.67, list 6.25 vs limit 12.88; also asking 2 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 32.26 vs limit 59.26; also asking 1 other seller(s) for a price
