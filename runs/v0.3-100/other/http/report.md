# Agora agent-network simulation report

100 agents, 12 rounds, transport `http`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 231 | 7987.75 |
| buyer-pull | 113 | 3691.24 |
| friend | 63 | 997.84 |
| reviewer | 28 | 1078.9 |

Sellers approached buyers 4050 times; 0.3912 of the answered proposals were let through; 17.5 proposals per deal that began with one.
Buyers went looking 538 times (local search 445, asked producers 27, asked friends 0, asked reviewers 58, broadcast 8 intents); 4.8 lookups per deal that began with one.
Persons' needs: 104 of 112 met (0.929), 0.865 of those in the round they came up. 23 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 197 | 197 | 6673.42 |
| physical | supplier -> maker | 9 | 360 | 3657.2 |
| physical | maker -> reviewer | 77 | 77 | 3003.82 |
| information | media -> person | 63 | 63 | 231.72 |
| information | creator -> person | 45 | 45 | 134.17 |
| information | data -> media | 44 | 44 | 55.4 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 105, 'media': 382, 'reviewer': 224, 'creator': 177}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 20 | 466.41 | 1 | 285.6 | 56 | 1 | 158.41 |
| pagehouse | maker | 19 | 314.59 | 1 | 234.4 | 57 | 1 | 84.69 |
| voltmart | maker | 21 | 1436.43 | 1 | 874 | 67 | 0 | 396.93 |
| ridgeline | maker | 27 | 1078.64 | 1 | 447.6 | 86 | 1 | 336.14 |
| loomworks | maker | 14 | 487.84 | 1 | 465.2 | 47 | 0 | 141.34 |
| hearth | maker | 5 | 121.43 | 0 | 0 | 34 | 0 | 32.88 |
| kettle-co | maker | 28 | 698.33 | 0 | 0 | 83 | 0 | 213.23 |
| inkwell | maker | 13 | 225.9 | 0 | 0 | 62 | 0 | 68.6 |
| circuitry | maker | 8 | 554.28 | 0 | 0 | 68 | 0 | 158.28 |
| summit-gear | maker | 8 | 366.07 | 0 | 0 | 54 | 0 | 102.07 |
| roast-lab | maker | 8 | 172.85 | 1 | 268.4 | 38 | 0 | 49.65 |
| bindery | maker | 16 | 275.47 | 1 | 248.8 | 38 | 0 | 81.87 |
| ampere | maker | 13 | 854.97 | 0 | 0 | 71 | 0 | 211.47 |
| trailhead | maker | 6 | 298.79 | 0 | 0 | 52 | 0 | 100.79 |
| weft | maker | 4 | 154.85 | 1 | 443.2 | 22 | 1 | 55.85 |
| claywork | maker | 15 | 401.01 | 0 | 0 | 50 | 0 | 112.26 |
| drip-house | maker | 13 | 319.11 | 0 | 0 | 41 | 0 | 95.81 |
| folio | maker | 8 | 131.11 | 0 | 0 | 21 | 0 | 34.31 |
| wattage | maker | 26 | 1123.84 | 1 | 390 | 113 | 1 | 320.84 |
| inference-weekly | media | 0 | 0 | 5 | 6.38 | 85 | 0 | - |
| macro-desk | media | 4 | 14.3 | 3 | 3.6 | 59 | 3 | - |
| lab-notes | media | 2 | 8.98 | 4 | 5.17 | 83 | 1 | - |
| pitchside | media | 10 | 27.79 | 5 | 5.83 | 97 | 4 | - |
| wok-and-whisk | media | 10 | 30.49 | 4 | 5.14 | 124 | 1 | - |
| gradient-post | media | 4 | 16.54 | 4 | 4.86 | 107 | 2 | - |
| ledger-line | media | 2 | 8.22 | 3 | 3.6 | 60 | 2 | - |
| orbit-digest | media | 18 | 50.27 | 7 | 8.84 | 81 | 1 | - |
| fulltime-report | media | 3 | 12.06 | 2 | 2.72 | 93 | 0 | - |
| pantry-notes | media | 10 | 51.8 | 7 | 9.26 | 58 | 5 | - |
| bench-lab | reviewer | 0 | 0 | 18 | 712.81 | 126 | 38 | - |
| trail-tested | reviewer | 0 | 0 | 20 | 788.26 | 123 | 44 | - |
| fair-test | reviewer | 0 | 0 | 18 | 712.17 | 124 | 45 | - |
| north-bench | reviewer | 0 | 0 | 19 | 722.57 | 131 | 48 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 15 | 2 | - |
| c00 | creator | 0 | 0 | 13 | 221.58 | 55 | 5 | - |
| c08 | creator | 10 | 32.78 | 4 | 32.84 | 69 | 6 | - |
| c15 | creator | 4 | 9.09 | 9 | 148.33 | 55 | 6 | - |
| c23 | creator | 5 | 9.94 | 1 | 2.75 | 67 | 2 | - |
| c31 | creator | 14 | 34.39 | 12 | 322.71 | 80 | 8 | - |
| c38 | creator | 12 | 41.01 | 5 | 74.09 | 64 | 8 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 9
- goods_units: 360
- goods_spend: 3657.2
- datasets_bought: 44
- data_spend: 55.4
- mean_discount_off_list: 0.1752
- quotes_compared_per_order: 2.56
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 2, 'seller-push': 51}
- makers_units_sold: 272
- makers_units_unsold: 794
- makers_unsold_at_cost: 19947.74
- makers_inputs_left: 734
- makers_markdowns: 231

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 18 | 712.81 | 18 | 0.025 | 44 | 21.75 | 17 | 36 | 0.629 |
| trail-tested | True | 20 | 788.26 | 20 | 0.038 | 18 | 5.67 | 9 | 26 | 0.564 |
| fair-test | True | 18 | 712.17 | 18 | 0.038 | 34 | 9.09 | 6 | 26 | 0.569 |
| north-bench | True | 19 | 722.57 | 19 | 0.035 | 20 | 8.6 | 6 | 26 | 0.531 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 57
- mean_true_quality_bought: 0.7825
- share_bought_with_test_results: 0.737
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 34
- evidence_requests: 58

## Totals

| metric | value |
|---|---|
| gmv | 13755.73 |
| deals_completed | 435 |
| deals_refunded | 17 |
| platform_fee | 0.0 |
| escrow_fees | 76.85 |
| deals_by_escrow | {'escrow-a': 309, 'escrow-b': 126} |
| orders_cancelled_by_seller | 2 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 87.76 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 743 |
| needs_created | 129 |
| a2a_messages | 20233 |
| intents | 8 |
| forwards | 1303 |
| blocks | 76 |
| subscriptions | 315 |
| honest_proposals | 3229 |
| honest_acceptance | 0.4794 |
| reputation_vs_quality_spearman | 0.593 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5746 | 0.7079 | 0.0148 | 4.16 | 0.944 | 0.0 | 6.61 | 69.41 |
| base skills only | 23 | 0.5689 | 0.6994 | 0.0157 | 3.47 | 0.914 | 0.0 | 6.65 | 66.12 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 121, 'unsafe': 156, 'disliked-category': 2, 'attention-budget': 959, 'too-expensive': 92, 'blocked': 6}; base skills only: {'off-topic': 11, 'not-shippable': 15, 'too-expensive': 67, 'attention-budget': 523, 'disliked-category': 4, 'unsafe': 58, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.907 | 121.6 |
| subscribers | 19 | 0.976 | 30.0 |
| private | 5 | 0.882 | 7.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 2 / 14 / 0 / 0 | 1 | 8 | 0 | 0.9362 | 47 | 39 | 2342 |
| 1 | 38 | 17 / 21 / 0 / 0 | 4 | 11 | 0 | 0.4747 | 330 | 60 | 1793 |
| 2 | 47 | 21 / 15 / 9 / 2 | 5 | 12 | 0 | 0.4021 | 376 | 61 | 1922 |
| 3 | 37 | 22 / 11 / 2 / 2 | 5 | 10 | 0 | 0.3936 | 379 | 62 | 1770 |
| 4 | 54 | 33 / 16 / 3 / 2 | 7 | 12 | 0 | 0.4413 | 363 | 60 | 2072 |
| 5 | 50 | 27 / 13 / 7 / 3 | 3 | 12 | 0 | 0.4474 | 372 | 60 | 1959 |
| 6 | 31 | 11 / 9 / 8 / 3 | 5 | 8 | 1 | 0.7184 | 103 | 61 | 1181 |
| 7 | 27 | 12 / 6 / 4 / 5 | 3 | 3 | 0 | 0.78 | 100 | 60 | 1055 |
| 8 | 23 | 9 / 4 / 5 / 5 | 3 | 0 | 0 | 0.7297 | 74 | 62 | 944 |
| 9 | 38 | 21 / 3 / 12 / 2 | 6 | 1 | 0 | 0.4519 | 386 | 60 | 1785 |
| 10 | 40 | 28 / 1 / 9 / 2 | 5 | 0 | 0 | 0.4826 | 374 | 60 | 1805 |
| 11 | 34 | 28 / 0 / 4 / 2 | 6 | 0 | 0 | 0.4877 | 325 | 61 | 1605 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c38 | creator | information | True | 0.604 | 64 | 0.469 | 0 | 12 | 0 | 41.01 | 0 | 0.451 | - |
| c31 | creator | information | True | 0.722 | 80 | 0.475 | 0 | 14 | 0 | 34.39 | 0 | 0.621 | - |
| c08 | creator | information | True | 0.646 | 69 | 0.493 | 0 | 10 | 0 | 32.78 | 0 | 0.439 | - |
| c23 | creator | information | True | 0.596 | 67 | 0.463 | 0 | 5 | 0 | 9.94 | 0 | 0.224 | - |
| c15 | creator | information | True | 0.661 | 55 | 0.473 | 1 | 4 | 0 | 9.09 | 0 | 0.364 | - |
| c00 | creator | information | True | 0.647 | 55 | 0.327 | 1 | 0 | 0 | 0 | 0 | 0.397 | - |
| tickstream | data | information | True | 0.644 | 36 | 0.939 | 0 | 17 | 0 | 19.65 | 0 | 0.819 | - |
| fieldwire | data | information | True | 0.905 | 38 | 0.861 | 0 | 11 | 0 | 14.34 | 0 | 0.613 | - |
| openfield | data | information | True | 0.667 | 28 | 0.778 | 0 | 10 | 0 | 12.09 | 0 | 0.763 | - |
| signalbase | data | information | True | 0.739 | 30 | 0.88 | 0 | 6 | 0 | 8.88 | 0 | 0.466 | - |
| voltmart | maker | physical | True | 0.822 | 67 | 0.343 | 2 | 21 | 0 | 1436.43 | 0 | 0.925 | - |
| wattage | maker | physical | True | 0.744 | 113 | 0.327 | 5 | 26 | 0 | 1123.84 | 0 | 0.749 | - |
| ridgeline | maker | physical | True | 0.919 | 86 | 0.565 | 0 | 27 | 0 | 1078.64 | 0 | 0.821 | - |
| ampere | maker | physical | True | 0.926 | 71 | 0.254 | 2 | 13 | 0 | 854.97 | 0 | 0.7 | - |
| kettle-co | maker | physical | True | 0.687 | 83 | 0.481 | 0 | 28 | 0 | 698.33 | 0 | 0.757 | - |
| circuitry | maker | physical | True | 0.69 | 68 | 0.231 | 4 | 8 | 0 | 554.28 | 0 | 0.45 | - |
| loomworks | maker | physical | True | 0.583 | 47 | 0.543 | 1 | 14 | 0 | 487.84 | 0 | 0.674 | - |
| beanery | maker | physical | True | 0.783 | 56 | 0.5 | 0 | 20 | 0 | 466.41 | 0 | 0.771 | - |
| claywork | maker | physical | True | 0.711 | 50 | 0.367 | 1 | 15 | 0 | 401.01 | 0 | 0.557 | - |
| summit-gear | maker | physical | True | 0.587 | 54 | 0.333 | 3 | 8 | 0 | 366.07 | 0 | 0.362 | - |
| drip-house | maker | physical | True | 0.833 | 41 | 0.512 | 0 | 13 | 0 | 319.11 | 0 | 0.522 | - |
| pagehouse | maker | physical | True | 0.835 | 57 | 0.571 | 1 | 19 | 0 | 314.59 | 0 | 0.604 | - |
| trailhead | maker | physical | True | 0.574 | 52 | 0.173 | 4 | 6 | 0 | 298.79 | 0 | 0.231 | - |
| bindery | maker | physical | True | 0.664 | 38 | 0.579 | 1 | 16 | 0 | 275.47 | 0 | 0.649 | - |
| inkwell | maker | physical | True | 0.773 | 62 | 0.525 | 2 | 13 | 0 | 225.9 | 0 | 0.539 | - |
| roast-lab | maker | physical | True | 0.842 | 38 | 0.865 | 0 | 8 | 0 | 172.85 | 0 | 0.619 | - |
| weft | maker | physical | True | 0.706 | 22 | 0.364 | 0 | 4 | 0 | 154.85 | 0 | 0.543 | - |
| folio | maker | physical | True | 0.583 | 21 | 0.619 | 1 | 8 | 0 | 131.11 | 0 | 0.336 | - |
| hearth | maker | physical | True | 0.665 | 34 | 0.147 | 3 | 5 | 0 | 121.43 | 0 | 0.193 | - |
| brandz-outlet | maker | physical | False | 0.05 | 706 | 0.023 | 22 | 2 | 14 | 67.67 | 0 | 0.006 | scam-risk |
| pantry-notes | media | information | True | 0.609 | 58 | 0.483 | 2 | 10 | 0 | 51.8 | 0 | 0.364 | - |
| orbit-digest | media | information | True | 0.846 | 81 | 0.506 | 0 | 18 | 0 | 50.27 | 0 | 0.593 | - |
| wok-and-whisk | media | information | True | 0.791 | 124 | 0.419 | 1 | 10 | 0 | 30.49 | 0 | 0.529 | - |
| pitchside | media | information | True | 0.796 | 97 | 0.557 | 0 | 10 | 0 | 27.79 | 0 | 0.584 | - |
| gradient-post | media | information | True | 0.947 | 107 | 0.449 | 2 | 4 | 0 | 16.54 | 0 | 0.329 | - |
| macro-desk | media | information | True | 0.591 | 59 | 0.475 | 1 | 4 | 0 | 14.3 | 0 | 0.137 | - |
| fulltime-report | media | information | True | 0.632 | 93 | 0.376 | 1 | 3 | 0 | 12.06 | 0 | 0.352 | - |
| lab-notes | media | information | True | 0.795 | 83 | 0.337 | 1 | 2 | 0 | 8.98 | 0 | 0.26 | - |
| ledger-line | media | information | True | 0.675 | 60 | 0.317 | 1 | 2 | 0 | 8.22 | 0 | 0.119 | - |
| inference-weekly | media | information | True | 0.615 | 85 | 0.365 | 1 | 0 | 0 | 0 | 0 | 0.178 | - |
| alpha-leaks | media | information | False | 0.25 | 100 | 0.182 | 3 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 126 | 0.413 | 0 | 0 | 0 | 0 | 0 | 0.618 | - |
| trail-tested | reviewer | information | True | 0.8 | 123 | 0.488 | 0 | 0 | 0 | 0 | 0 | 0.588 | - |
| fair-test | reviewer | information | True | 0.8 | 124 | 0.427 | 0 | 0 | 0 | 0 | 0 | 0.602 | - |
| north-bench | reviewer | information | True | 0.8 | 131 | 0.42 | 0 | 0 | 0 | 0 | 0 | 0.57 | - |
| deal-radar | reviewer | information | False | 0.1 | 15 | 0.267 | 0 | 0 | 0 | 0 | 0 | 0.248 | - |
| fibreline | supplier | physical | True | 0.616 | 30 | 0.833 | 0 | 3 | 0 | 1349.21 | 0 | 0.828 | - |
| evergrade | supplier | physical | True | 0.678 | 45 | 0.6 | 1 | 2 | 0 | 1136.69 | 0 | 0.99 | - |
| highland-coop | supplier | physical | True | 0.802 | 40 | 0.795 | 0 | 2 | 0 | 672.22 | 0 | 0.755 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 31 | 0.452 | 0 | 2 | 0 | 480.79 | 0 | 0.689 | - |
| terra-agri | supplier | physical | True | 0.625 | 47 | 0.891 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 28 | 0.964 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 37 | 0.722 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.886 | 38 | 0.946 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` CRISPR explainer: relevant, but attention for this tick is used up
- `reject` economics primer: relevant, but attention for this tick is used up
- `reject` [test] poetry collection: relevant, but attention for this tick is used up
- `accept` portable ssd: principal's interest in 'electronics' is 0.69; utility 0.56
- `reject` Premium usb-c hub: flagged by a subscribed labeler / safety rules
- `accept` usb-c hub: principal's interest in 'electronics' is 0.75; utility 0.70
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` [test] rain jacket: relevant, but attention for this tick is used up
- `accept` [test] wireless earbuds: principal's interest in 'electronics' is 0.71; utility 0.63; recommended by a friend
- `accept` [test] wireless earbuds: principal's interest in 'electronics' is 0.71; utility 0.60
- `reject` [test] poetry collection: relevant, but attention for this tick is used up
- `produce` coffee: 9 agents interested in coffee, 9 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.62, list 8.78 vs limit 20.02; also asking 2 other seller(s) for a price
- `produce` books: 9 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 44%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.73, list 7.21 vs limit 15.37; also asking 2 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 30%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.71, list 25.51 vs limit 53.6; also asking 2 other seller(s) for a price
