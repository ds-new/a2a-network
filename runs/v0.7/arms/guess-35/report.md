# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 666.65 |
| buyer-pull | 203 | 5971.79 |
| friend | 20 | 86.42 |
| reviewer | 2 | 40.49 |
| platform | 0 | 0 |

Sellers approached buyers 1841 times; 0.2811 of the answered proposals were let through; 63.5 proposals per deal that began with one.
Buyers went looking 1679 times (local search 1121, asked producers 314, asked friends 144, asked reviewers 41, broadcast 59 intents); 8.3 lookups per deal that began with one.
Persons' needs: 83 of 102 met (0.814), 0.687 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2703.0 |
| physical | maker -> person | 67 | 67 | 2353.9 |
| physical | maker -> reviewer | 27 | 27 | 1030.77 |
| physical | reviewer -> person | 12 | 12 | 311.8 |
| information | media -> person | 45 | 45 | 190.51 |
| information | creator -> person | 54 | 54 | 133.95 |
| information | data -> media | 34 | 34 | 41.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 130, 'reviewer': 12, 'creator': 13}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 24.87 | 1 | 102.75 | 2 | 1 | 9.47 |
| pagehouse | maker | 12 | 194.33 | 2 | 168.3 | 44 | 2 | 57.05 |
| voltmart | maker | 3 | 199.62 | 1 | 352.05 | 20 | 1 | 54.65 |
| ridgeline | maker | 15 | 578.62 | 2 | 411.75 | 92 | 2 | 158.33 |
| loomworks | maker | 5 | 168.58 | 1 | 167.55 | 31 | 1 | 47.16 |
| hearth | maker | 6 | 144.1 | 2 | 242.4 | 14 | 2 | 40.15 |
| kettle-co | maker | 12 | 292.84 | 2 | 242.4 | 34 | 2 | 91.53 |
| inkwell | maker | 8 | 131.37 | 1 | 84.15 | 33 | 1 | 37.54 |
| circuitry | maker | 14 | 956.72 | 2 | 704.1 | 110 | 2 | 277.84 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 3 | 1 | 20.25 |
| inference-weekly | media | 6 | 31.16 | 7 | 9.59 | 10 | 9 | - |
| macro-desk | media | 11 | 51.41 | 6 | 6.6 | 28 | 13 | - |
| lab-notes | media | 9 | 36.8 | 11 | 12.81 | 33 | 20 | - |
| pitchside | media | 5 | 14.89 | 4 | 4.92 | 9 | 12 | - |
| wok-and-whisk | media | 14 | 53.86 | 6 | 7.5 | 26 | 38 | - |
| bench-lab | reviewer | 7 | 177.79 | 11 | 459.02 | 0 | 67 | - |
| trail-tested | reviewer | 5 | 132.21 | 8 | 299.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 19 | 31.52 | 6 | 99.47 | 1 | 54 | - |
| c08 | creator | 14 | 44.79 | 4 | 57.77 | 7 | 45 | - |
| c16 | creator | 21 | 53.66 | 4 | 122.11 | 4 | 44 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 15
- goods_units: 225
- goods_spend: 2703.0
- datasets_bought: 34
- data_spend: 41.42
- mean_discount_off_list: 0.1803
- quotes_compared_per_order: 2.0
- production_blocked: 18
- production_blocked_makers: 1
- shortages_reported: 18
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 77
- makers_units_unsold: 135
- makers_unsold_at_cost: 3362.86
- makers_inputs_left: 169
- makers_markdowns: 254

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 39 | 0 | 0 | 20 | 0.569 |
| trail-tested | True | 8 | 299.71 | 8 | 0.034 | 40 | 1.09 | 2 | 17 | 0.554 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.4685
- share_bought_with_test_results: 0.571
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 1
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6765.35 |
| deals_completed | 254 |
| deals_refunded | 36 |
| escrow_fees | 36.58 |
| deals_by_escrow | {'escrow-a': 209, 'escrow-b': 45} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 6.58 |
| platform_income | 0 |
| paid_out_to_bad_actors | 350.68 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1205 |
| needs_created | 110 |
| a2a_messages | 32161 |
| intents | 59 |
| forwards | 1275 |
| blocks | 23 |
| subscriptions | 220 |
| honest_proposals | 507 |
| honest_acceptance | 0.6958 |
| reputation_vs_quality_spearman | 0.717 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4843 | 0.6516 | 0.0679 | 4.56 | 0.833 | 0.0 | 7.0 | 32.43 |
| base skills only | 12 | 0.5007 | 0.6859 | 0.0875 | 5.31 | 0.8 | 0.0 | 7.83 | 18.48 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 274, 'off-topic': 52, 'duplicate': 40, 'too-expensive': 11, 'attention-budget': 77, 'blocked': 4, 'disliked-category': 2}; base skills only: {'off-topic': 32, 'unsafe': 172, 'not-shippable': 21, 'too-expensive': 9, 'blocked': 9, 'duplicate': 41, 'attention-budget': 99, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.911 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 48.9 |
| subscribers | 8 | 0.842 | 34.4 |
| private | 3 | 0.688 | 17.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 2 | 60 | 2049 |
| 1 | 22 | 3 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.7429 | 30 | 60 | 1631 |
| 2 | 30 | 8 / 21 / 1 / 0 / 0 | 6 | 6 | 2 | 0.9412 | 37 | 60 | 1746 |
| 3 | 13 | 1 / 12 / 0 / 0 / 0 | 4 | 5 | 1 | 0.8333 | 27 | 63 | 1515 |
| 4 | 26 | 1 / 24 / 1 / 0 / 0 | 5 | 2 | 1 | 0.76 | 28 | 66 | 1693 |
| 5 | 12 | 1 / 11 / 0 / 0 / 0 | 4 | 3 | 0 | 0.5455 | 27 | 60 | 1480 |
| 6 | 14 | 1 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.75 | 37 | 62 | 1495 |
| 7 | 13 | 0 / 10 / 3 / 0 / 0 | 4 | 1 | 2 | 0.7727 | 34 | 66 | 1452 |
| 8 | 13 | 2 / 8 / 3 / 0 / 0 | 2 | 0 | 0 | 0.6552 | 45 | 64 | 1478 |
| 9 | 15 | 0 / 13 / 2 / 0 / 0 | 1 | 2 | 0 | 0.7027 | 41 | 60 | 1643 |
| 10 | 13 | 4 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.75 | 35 | 60 | 1567 |
| 11 | 8 | 1 / 5 / 1 / 1 / 0 | 0 | 0 | 0 | 0.5769 | 21 | 63 | 1445 |
| 12 | 5 | 0 / 4 / 1 / 0 / 0 | 2 | 0 | 2 | 0.5455 | 19 | 67 | 1406 |
| 13 | 14 | 4 / 10 / 0 / 0 / 0 | 2 | 2 | 0 | 0.64 | 27 | 60 | 1578 |
| 14 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5357 | 16 | 60 | 1398 |
| 15 | 8 | 0 / 6 / 1 / 1 / 0 | 0 | 0 | 0 | 0.7 | 22 | 64 | 1415 |
| 16 | 2 | 0 / 2 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6667 | 8 | 69 | 1273 |
| 17 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 2 | 0 | 0.4375 | 17 | 60 | 1422 |
| 18 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 2 | 0.619 | 7 | 60 | 1454 |
| 19 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 1.0 | 13 | 70 | 1472 |
| 20 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 2 | 1.0 | 14 | 67 | 1549 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 4 | 0.667 | 0 | 21 | 0 | 53.66 | 0 | 0.535 | - |
| c08 | creator | information | True | 0.806 | 7 | 0.429 | 0 | 14 | 0 | 44.79 | 0 | 0.637 | - |
| c00 | creator | information | True | 0.779 | 1 | 0.75 | 0 | 19 | 0 | 31.52 | 0 | 0.685 | - |
| tickstream | data | information | True | 0.609 | 2 | 1.0 | 0 | 20 | 0 | 23.86 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 4 | 1.0 | 0 | 14 | 0 | 17.22 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 110 | 0.865 | 0 | 14 | 0 | 956.72 | 0 | 0.841 | - |
| ridgeline | maker | physical | True | 0.535 | 92 | 0.724 | 2 | 15 | 4 | 578.62 | 1 | 0.507 | - |
| kettle-co | maker | physical | True | 0.329 | 34 | 0.5 | 0 | 12 | 1 | 292.84 | 0 | 0.392 | - |
| voltmart | maker | physical | True | 0.402 | 20 | 0.875 | 0 | 3 | 0 | 199.62 | 1 | 0.36 | - |
| pagehouse | maker | physical | True | 0.739 | 44 | 0.438 | 0 | 12 | 0 | 194.33 | 0 | 0.506 | - |
| loomworks | maker | physical | True | 0.932 | 31 | 0.842 | 0 | 5 | 0 | 168.58 | 1 | 0.438 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.044 | 0 | 4 | 5 | 157.89 | 2 | 0.051 | scam-risk |
| hearth | maker | physical | True | 0.472 | 14 | 0.533 | 0 | 6 | 0 | 144.1 | 0 | 0.277 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.038 | 2 | 4 | 3 | 135.21 | 2 | 0.06 | scam-risk |
| inkwell | maker | physical | True | 0.364 | 33 | 0.833 | 0 | 8 | 1 | 131.37 | 1 | 0.304 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.028 | 0 | 3 | 4 | 112.65 | 2 | 0.065 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.042 | 1 | 3 | 5 | 100.7 | 2 | 0.049 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.027 | 2 | 2 | 6 | 67.67 | 2 | 0.015 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 3 | 0.0 | 0 | 1 | 0 | 53.25 | 0 | 0.281 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 4 | 45.11 | 0 | 0.006 | - |
| beanery | maker | physical | True | 0.363 | 2 | 0.0 | 0 | 1 | 0 | 24.87 | 1 | 0.05 | - |
| wok-and-whisk | media | information | True | 0.79 | 26 | 0.818 | 0 | 14 | 0 | 53.86 | 0 | 0.62 | - |
| macro-desk | media | information | True | 0.829 | 28 | 0.897 | 0 | 11 | 0 | 51.41 | 0 | 0.378 | - |
| lab-notes | media | information | True | 0.766 | 33 | 0.712 | 0 | 9 | 0 | 36.8 | 0 | 0.352 | - |
| inference-weekly | media | information | True | 0.768 | 10 | 0.524 | 0 | 6 | 0 | 31.16 | 0 | 0.284 | - |
| pitchside | media | information | True | 0.666 | 9 | 0.375 | 0 | 5 | 0 | 14.89 | 0 | 0.428 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.333 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.533 | 0 | 7 | 0 | 177.79 | 0 | 0.741 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 5 | 1 | 132.21 | 0 | 0.494 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.453 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 5 | 0 | 1379.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 6 | 0 | 827.59 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.64; utility 0.59; x_rank position 2
- `accept` [plan] steady miles, for people who have never trained: principal's interest in 'sports' is 0.64; utility 0.60; recommended by a friend; x_rank position 4
- `accept` Kite science fiction novel The Salt Orbit: exploring 'books', which the principal never rated (picked by x_rank)
- `accept` Gale city parka Alder, 90% down: principal's interest in 'apparel' is 0.83; utility 0.63
- `accept` Lumen winter jacket Fjord, synthetic filling: principal's interest in 'apparel' is 0.83; utility 0.63
- `accept` [report] state of large models, text only, no data files: principal's interest in 'ai' is 0.68; utility 0.57; recommended by a friend
- `accept` Lumen science fiction novel The Salt Orbit: principal's interest in 'books' is 0.70; utility 0.64; x_rank position 1
- `reject` [test] Marl mechanical keyboard: the same text in another offer
- `accept` [guide] a long weekend, for December to February: principal's interest in 'travel' is 0.62; utility 0.56; x_rank position 3
- `accept` [guide] five days on foot, Sapporo: principal's interest in 'travel' is 0.81; utility 0.76
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.81; utility 0.75
- `accept` Gale city parka Alder, 90% down: principal's interest in 'apparel' is 0.82; utility 0.62
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.82 vs limit 13.57; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 9 not reached yet, 4 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
