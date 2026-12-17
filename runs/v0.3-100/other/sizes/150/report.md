# Agora agent-network simulation report

150 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 458 | 19338.79 |
| buyer-pull | 147 | 4365.24 |
| friend | 104 | 1713.13 |
| reviewer | 70 | 2501.25 |

Sellers approached buyers 7124 times; 0.4515 of the answered proposals were let through; 15.6 proposals per deal that began with one.
Buyers went looking 863 times (local search 680, asked producers 34, asked friends 0, asked reviewers 140, broadcast 9 intents); 5.9 lookups per deal that began with one.
Persons' needs: 230 of 237 met (0.97), 0.826 of those in the round they came up. 37 of 47 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 398 | 398 | 14589.91 |
| physical | supplier -> maker | 16 | 640 | 9245.2 |
| physical | maker -> reviewer | 84 | 84 | 3216.29 |
| information | media -> person | 124 | 124 | 510.15 |
| information | creator -> person | 119 | 119 | 312.3 |
| information | data -> media | 38 | 38 | 44.56 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 98, 'media': 829, 'reviewer': 266, 'creator': 585}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 35 | 846.23 | 1 | 302.4 | 119 | 0 | 316.47 |
| pagehouse | maker | 17 | 315.16 | 0 | 0 | 50 | 0 | 109.46 |
| voltmart | maker | 22 | 1671.43 | 1 | 911.6 | 147 | 0 | 595.06 |
| ridgeline | maker | 41 | 1606.42 | 1 | 590 | 181 | 1 | 410.17 |
| loomworks | maker | 20 | 691.29 | 1 | 448 | 78 | 1 | 205.49 |
| hearth | maker | 21 | 477.41 | 0 | 0 | 96 | 0 | 138.61 |
| kettle-co | maker | 39 | 1003.96 | 1 | 330.4 | 178 | 0 | 334.06 |
| inkwell | maker | 37 | 694.64 | 1 | 211.2 | 133 | 1 | 252.22 |
| circuitry | maker | 19 | 1266.84 | 1 | 869.2 | 142 | 0 | 326.34 |
| summit-gear | maker | 21 | 921.53 | 1 | 635.2 | 138 | 0 | 228.53 |
| roast-lab | maker | 16 | 325.48 | 1 | 311.6 | 87 | 0 | 79.08 |
| bindery | maker | 18 | 289.22 | 0 | 0 | 72 | 0 | 71.42 |
| ampere | maker | 17 | 1099.33 | 1 | 1080.8 | 163 | 0 | 257.83 |
| trailhead | maker | 19 | 925.23 | 1 | 736 | 118 | 0 | 298.23 |
| weft | maker | 8 | 278.08 | 1 | 538 | 70 | 0 | 80.08 |
| claywork | maker | 18 | 467.54 | 1 | 335.2 | 114 | 1 | 123.16 |
| drip-house | maker | 15 | 343.78 | 0 | 0 | 116 | 0 | 93.53 |
| folio | maker | 9 | 145.07 | 0 | 0 | 45 | 0 | 36.17 |
| wattage | maker | 35 | 2095.58 | 1 | 864.8 | 163 | 1 | 635.33 |
| basecamp | maker | 53 | 2046.64 | 2 | 1080.8 | 188 | 0 | 594.64 |
| inference-weekly | media | 11 | 26.64 | 3 | 3.18 | 157 | 0 | - |
| macro-desk | media | 4 | 22.58 | 3 | 3.58 | 157 | 2 | - |
| lab-notes | media | 8 | 28.66 | 3 | 3.18 | 203 | 2 | - |
| pitchside | media | 6 | 26.99 | 4 | 4.76 | 129 | 4 | - |
| wok-and-whisk | media | 6 | 34.67 | 3 | 3.7 | 213 | 1 | - |
| gradient-post | media | 18 | 54.28 | 5 | 5.74 | 189 | 3 | - |
| ledger-line | media | 3 | 12.47 | 2 | 2.42 | 148 | 2 | - |
| orbit-digest | media | 27 | 85.35 | 6 | 7.28 | 170 | 1 | - |
| fulltime-report | media | 19 | 79.88 | 4 | 4.94 | 164 | 3 | - |
| pantry-notes | media | 22 | 122.61 | 5 | 5.78 | 184 | 12 | - |
| bench-lab | reviewer | 0 | 0 | 18 | 703.05 | 131 | 48 | - |
| trail-tested | reviewer | 0 | 0 | 22 | 822.02 | 132 | 47 | - |
| fair-test | reviewer | 0 | 0 | 19 | 757.34 | 120 | 44 | - |
| north-bench | reviewer | 0 | 0 | 23 | 865.87 | 132 | 47 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 38 | 2 | - |
| c00 | creator | 2 | 5.7 | 3 | 50.51 | 90 | 3 | - |
| c08 | creator | 12 | 37.25 | 4 | 59.42 | 89 | 3 | - |
| c16 | creator | 12 | 38.79 | 7 | 194.9 | 90 | 19 | - |
| c24 | creator | 10 | 31.38 | 4 | 29.13 | 89 | 6 | - |
| c32 | creator | 14 | 29.23 | 3 | 98.98 | 96 | 6 | - |
| c40 | creator | 4 | 11.11 | 1 | 3.02 | 92 | 7 | - |
| c48 | creator | 5 | 16.6 | 7 | 384.94 | 92 | 6 | - |
| c55 | creator | 8 | 12.89 | 2 | 101.07 | 95 | 5 | - |
| c63 | creator | 9 | 14.4 | 10 | 286.73 | 96 | 5 | - |
| c71 | creator | 10 | 23.63 | 7 | 210.83 | 96 | 5 | - |
| c79 | creator | 17 | 26.69 | 4 | 62.75 | 96 | 11 | - |
| c87 | creator | 16 | 50.78 | 7 | 195.03 | 96 | 8 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 16
- goods_units: 640
- goods_spend: 9245.2
- datasets_bought: 38
- data_spend: 44.56
- mean_discount_off_list: 0.1742
- quotes_compared_per_order: 1.75
- production_blocked: 3
- shortages_reported: 3
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 7, 'seller-push': 47}
- makers_units_sold: 480
- makers_units_unsold: 725
- makers_unsold_at_cost: 19360.84
- makers_inputs_left: 995
- makers_markdowns: 204

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 18 | 703.05 | 18 | 0.025 | 79 | 25.67 | 30 | 76 | 0.637 |
| trail-tested | True | 22 | 822.02 | 22 | 0.038 | 51 | 14.5 | 19 | 50 | 0.534 |
| fair-test | True | 19 | 757.34 | 19 | 0.044 | 39 | 9.41 | 10 | 50 | 0.554 |
| north-bench | True | 23 | 865.87 | 23 | 0.034 | 103 | 39.67 | 32 | 50 | 0.55 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 8 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 138
- mean_true_quality_bought: 0.7532
- share_bought_with_test_results: 0.703
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 80
- evidence_requests: 140

## Totals

| metric | value |
|---|---|
| gmv | 27918.41 |
| deals_completed | 779 |
| deals_refunded | 25 |
| platform_fee | 0.0 |
| escrow_fees | 150.48 |
| deals_by_escrow | {'escrow-a': 628, 'escrow-b': 151} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 153.68 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 824 |
| needs_created | 272 |
| a2a_messages | 36985 |
| intents | 9 |
| forwards | 2777 |
| blocks | 103 |
| subscriptions | 799 |
| honest_proposals | 6167 |
| honest_acceptance | 0.51 |
| reputation_vs_quality_spearman | 0.539 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 48 | 0.5587 | 0.6903 | 0.0123 | 3.95 | 0.958 | 0.0 | 6.38 | 62.92 |
| base skills only | 47 | 0.5643 | 0.6972 | 0.0179 | 4.25 | 0.983 | 0.0 | 7.13 | 74.81 |

Rejection reasons the agents sent back: with X skills: {'too-expensive': 119, 'disliked-category': 10, 'off-topic': 119, 'unsafe': 268, 'attention-budget': 1446, 'blocked': 1}; base skills only: {'disliked-category': 15, 'too-expensive': 179, 'attention-budget': 1496, 'off-topic': 33, 'not-shippable': 40, 'unsafe': 117, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.898 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 52 | 0.982 | 109.4 |
| subscribers | 32 | 0.978 | 25.5 |
| private | 11 | 0.914 | 5.9 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 27 | 6 / 19 / 2 / 0 | 3 | 6 | 0 | 0.7687 | 148 | 60 | 4198 |
| 1 | 76 | 44 / 25 / 7 / 0 | 3 | 11 | 0 | 0.4453 | 643 | 60 | 3365 |
| 2 | 68 | 40 / 17 / 7 / 4 | 4 | 11 | 0 | 0.4317 | 698 | 60 | 3355 |
| 3 | 72 | 42 / 15 / 10 / 5 | 3 | 9 | 0 | 0.4242 | 670 | 62 | 3349 |
| 4 | 90 | 52 / 19 / 12 / 7 | 7 | 13 | 0 | 0.4492 | 666 | 60 | 3479 |
| 5 | 70 | 48 / 13 / 5 / 4 | 6 | 11 | 0 | 0.4943 | 622 | 60 | 3048 |
| 6 | 67 | 37 / 14 / 10 / 6 | 6 | 9 | 0 | 0.6405 | 398 | 62 | 2672 |
| 7 | 65 | 31 / 10 / 14 / 10 | 7 | 8 | 0 | 0.7169 | 276 | 60 | 2485 |
| 8 | 43 | 12 / 7 / 9 / 15 | 3 | 5 | 1 | 0.6591 | 221 | 63 | 1910 |
| 9 | 82 | 59 / 4 / 10 / 9 | 6 | 1 | 0 | 0.507 | 656 | 60 | 3460 |
| 10 | 68 | 49 / 3 / 12 / 4 | 4 | 0 | 1 | 0.5032 | 626 | 60 | 3055 |
| 11 | 51 | 38 / 1 / 6 / 6 | 2 | 0 | 1 | 0.563 | 543 | 61 | 2609 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c87 | creator | information | True | 0.801 | 96 | 0.562 | 0 | 16 | 0 | 50.78 | 0 | 0.507 | - |
| c16 | creator | information | True | 0.562 | 90 | 0.578 | 0 | 12 | 0 | 38.79 | 0 | 0.362 | - |
| c08 | creator | information | True | 0.638 | 89 | 0.607 | 0 | 12 | 0 | 37.25 | 0 | 0.392 | - |
| c24 | creator | information | True | 0.552 | 89 | 0.528 | 0 | 10 | 0 | 31.38 | 0 | 0.327 | - |
| c32 | creator | information | True | 0.889 | 96 | 0.562 | 0 | 14 | 0 | 29.23 | 0 | 0.418 | - |
| c79 | creator | information | True | 0.827 | 96 | 0.559 | 0 | 17 | 0 | 26.69 | 0 | 0.447 | - |
| c71 | creator | information | True | 0.522 | 96 | 0.542 | 0 | 10 | 0 | 23.63 | 0 | 0.4 | - |
| c48 | creator | information | True | 0.591 | 92 | 0.604 | 0 | 5 | 0 | 16.6 | 0 | 0.391 | - |
| c63 | creator | information | True | 0.507 | 96 | 0.646 | 0 | 9 | 0 | 14.4 | 0 | 0.383 | - |
| c55 | creator | information | True | 0.604 | 95 | 0.411 | 0 | 8 | 0 | 12.89 | 0 | 0.302 | - |
| c40 | creator | information | True | 0.646 | 92 | 0.308 | 0 | 4 | 0 | 11.11 | 0 | 0.19 | - |
| c00 | creator | information | True | 0.578 | 90 | 0.4 | 0 | 2 | 0 | 5.7 | 0 | 0.3 | - |
| openfield | data | information | True | 0.618 | 31 | 0.774 | 0 | 14 | 0 | 15.86 | 0 | 0.711 | - |
| fieldwire | data | information | True | 0.74 | 26 | 0.875 | 0 | 8 | 0 | 10.46 | 0 | 0.607 | - |
| signalbase | data | information | True | 0.624 | 34 | 0.697 | 0 | 10 | 0 | 10.42 | 0 | 0.735 | - |
| tickstream | data | information | True | 0.619 | 35 | 0.938 | 0 | 6 | 0 | 7.44 | 0 | 0.526 | - |
| wattage | maker | physical | True | 0.744 | 163 | 0.481 | 0 | 35 | 0 | 2095.58 | 0 | 0.826 | - |
| basecamp | maker | physical | True | 0.764 | 188 | 0.454 | 0 | 53 | 0 | 2046.64 | 0 | 0.905 | - |
| voltmart | maker | physical | True | 0.822 | 147 | 0.597 | 0 | 22 | 0 | 1671.43 | 0 | 0.794 | - |
| ridgeline | maker | physical | True | 0.919 | 181 | 0.429 | 0 | 41 | 0 | 1606.42 | 0 | 0.794 | - |
| circuitry | maker | physical | True | 0.69 | 142 | 0.324 | 4 | 19 | 0 | 1266.84 | 0 | 0.66 | - |
| ampere | maker | physical | True | 0.926 | 163 | 0.481 | 4 | 17 | 0 | 1099.33 | 0 | 0.566 | - |
| kettle-co | maker | physical | True | 0.687 | 178 | 0.555 | 0 | 39 | 0 | 1003.96 | 0 | 0.653 | - |
| trailhead | maker | physical | True | 0.574 | 118 | 0.362 | 0 | 19 | 0 | 925.23 | 0 | 0.681 | - |
| summit-gear | maker | physical | True | 0.587 | 138 | 0.471 | 1 | 21 | 0 | 921.53 | 0 | 0.637 | - |
| beanery | maker | physical | True | 0.783 | 119 | 0.443 | 0 | 35 | 0 | 846.23 | 0 | 0.705 | - |
| inkwell | maker | physical | True | 0.773 | 133 | 0.662 | 0 | 37 | 0 | 694.64 | 0 | 0.69 | - |
| loomworks | maker | physical | True | 0.583 | 78 | 0.583 | 1 | 20 | 0 | 691.29 | 0 | 0.495 | - |
| hearth | maker | physical | True | 0.665 | 96 | 0.462 | 2 | 21 | 0 | 477.41 | 0 | 0.535 | - |
| claywork | maker | physical | True | 0.711 | 114 | 0.386 | 3 | 18 | 0 | 467.54 | 0 | 0.522 | - |
| drip-house | maker | physical | True | 0.833 | 116 | 0.234 | 7 | 15 | 0 | 343.78 | 0 | 0.388 | - |
| roast-lab | maker | physical | True | 0.842 | 87 | 0.593 | 2 | 16 | 0 | 325.48 | 0 | 0.481 | - |
| pagehouse | maker | physical | True | 0.835 | 50 | 0.571 | 0 | 17 | 0 | 315.16 | 0 | 0.52 | - |
| bindery | maker | physical | True | 0.664 | 72 | 0.58 | 0 | 18 | 0 | 289.22 | 0 | 0.412 | - |
| weft | maker | physical | True | 0.706 | 70 | 0.406 | 4 | 8 | 0 | 278.08 | 0 | 0.403 | - |
| folio | maker | physical | True | 0.583 | 45 | 0.545 | 0 | 9 | 0 | 145.07 | 0 | 0.223 | - |
| brandz-outlet | maker | physical | False | 0.05 | 728 | 0.058 | 32 | 2 | 20 | 67.67 | 0 | 0.002 | scam-risk |
| pantry-notes | media | information | True | 0.757 | 184 | 0.511 | 0 | 22 | 0 | 122.61 | 0 | 0.529 | - |
| orbit-digest | media | information | True | 0.609 | 170 | 0.581 | 0 | 27 | 0 | 85.35 | 0 | 0.395 | - |
| fulltime-report | media | information | True | 0.941 | 164 | 0.466 | 1 | 19 | 0 | 79.88 | 0 | 0.549 | - |
| gradient-post | media | information | True | 0.846 | 189 | 0.505 | 0 | 18 | 0 | 54.28 | 0 | 0.421 | - |
| wok-and-whisk | media | information | True | 0.742 | 213 | 0.469 | 0 | 6 | 0 | 34.67 | 0 | 0.411 | - |
| lab-notes | media | information | True | 0.932 | 203 | 0.414 | 0 | 8 | 0 | 28.66 | 0 | 0.499 | - |
| pitchside | media | information | True | 0.599 | 129 | 0.457 | 0 | 6 | 0 | 26.99 | 0 | 0.377 | - |
| inference-weekly | media | information | True | 0.765 | 157 | 0.478 | 1 | 11 | 0 | 26.64 | 0 | 0.329 | - |
| macro-desk | media | information | True | 0.578 | 157 | 0.439 | 2 | 4 | 0 | 22.58 | 0 | 0.22 | - |
| ledger-line | media | information | True | 0.757 | 148 | 0.392 | 0 | 3 | 0 | 12.47 | 0 | 0.246 | - |
| alpha-leaks | media | information | False | 0.25 | 191 | 0.115 | 10 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 131 | 0.458 | 0 | 0 | 0 | 0 | 0 | 0.438 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.515 | 0 | 0 | 0 | 0 | 0 | 0.445 | - |
| fair-test | reviewer | information | True | 0.8 | 120 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.485 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.515 | - |
| deal-radar | reviewer | information | False | 0.1 | 38 | 0.316 | 0 | 0 | 0 | 0 | 0 | 0.184 | - |
| evergrade | supplier | physical | True | 0.678 | 37 | 0.784 | 0 | 4 | 0 | 2861.21 | 0 | 0.987 | - |
| siliconyard | supplier | physical | True | 0.886 | 40 | 0.825 | 0 | 2 | 0 | 1982.44 | 0 | 0.695 | - |
| millworks | supplier | physical | True | 0.778 | 38 | 0.974 | 0 | 3 | 0 | 1332.5 | 0 | 0.726 | - |
| terra-agri | supplier | physical | True | 0.625 | 44 | 0.955 | 0 | 3 | 0 | 972.31 | 0 | 0.604 | - |
| fibreline | supplier | physical | True | 0.616 | 24 | 0.792 | 0 | 2 | 0 | 889.13 | 0 | 0.742 | - |
| voltparts | supplier | physical | True | 0.624 | 38 | 0.892 | 0 | 1 | 0 | 860.48 | 0 | 0.67 | - |
| highland-coop | supplier | physical | True | 0.802 | 42 | 0.878 | 0 | 1 | 0 | 300.89 | 0 | 0.647 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 34 | 0.706 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.75; utility 0.72; recommended by a friend
- `accept` [test] ceramic mug set: principal's interest in 'home' is 0.84; utility 0.70
- `accept` night train guide: principal's interest in 'travel' is 0.75; utility 0.66
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.52; utility 0.44; x_rank position 3
- `accept` spice blending: principal's interest in 'cooking' is 0.52; utility 0.43; x_rank position 4
- `reject` [report] sourdough troubleshooting: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` earnings preview: relevant, but attention for this tick is used up
- `reject` [test] pour-over kit: relevant, but attention for this tick is used up
- `reject` mechanical keyboard: relevant, but attention for this tick is used up
- `reject` [report] battery chemistry: relevant, but attention for this tick is used up
- `produce` coffee: 20 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 43%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 9.31 vs limit 20.02
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 15 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 41%
- `produce` electronics: 22 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 57%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 27.84 vs limit 70.6
