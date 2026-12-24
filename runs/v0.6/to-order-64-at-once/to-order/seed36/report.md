# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 31 | 569.55 |
| buyer-pull | 198 | 5833.51 |
| friend | 28 | 216.65 |
| reviewer | 1 | 25.93 |
| platform | 0 | 0 |

Sellers approached buyers 1857 times; 0.3255 of the answered proposals were let through; 59.9 proposals per deal that began with one.
Buyers went looking 1717 times (local search 1134, asked producers 322, asked friends 160, asked reviewers 35, broadcast 66 intents); 8.7 lookups per deal that began with one.
Persons' needs: 72 of 88 met (0.818), 0.486 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2626.5 |
| physical | maker -> person | 69 | 69 | 2347.91 |
| physical | maker -> reviewer | 26 | 26 | 1054.11 |
| physical | reviewer -> person | 8 | 8 | 202.59 |
| information | media -> person | 66 | 66 | 267.14 |
| information | creator -> person | 39 | 39 | 106.91 |
| information | data -> media | 35 | 35 | 40.48 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 129, 'reviewer': 12, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 152.04 | 1 | 102.75 | 57 | 1 | 45.79 |
| pagehouse | maker | 12 | 196.7 | 2 | 159.0 | 58 | 2 | 56.7 |
| voltmart | maker | 14 | 955.48 | 2 | 656.4 | 61 | 2 | 303.44 |
| ridgeline | maker | 4 | 177.39 | 2 | 417.45 | 28 | 2 | 61.89 |
| loomworks | maker | 4 | 139.04 | 1 | 177.3 | 16 | 1 | 41.72 |
| hearth | maker | 13 | 289.85 | 2 | 239.4 | 80 | 2 | 70.88 |
| kettle-co | maker | 9 | 220.74 | 2 | 239.4 | 25 | 2 | 65.67 |
| inkwell | maker | 7 | 116.76 | 1 | 79.5 | 8 | 1 | 34.66 |
| circuitry | maker | 5 | 340.76 | 1 | 328.2 | 45 | 1 | 98.38 |
| summit-gear | maker | 10 | 428.48 | 1 | 227.1 | 19 | 1 | 115.64 |
| inference-weekly | media | 3 | 13.62 | 7 | 8.05 | 26 | 13 | - |
| macro-desk | media | 6 | 28.11 | 3 | 3.24 | 7 | 15 | - |
| lab-notes | media | 7 | 29.99 | 9 | 10.59 | 21 | 16 | - |
| pitchside | media | 12 | 46.99 | 8 | 9.16 | 30 | 20 | - |
| wok-and-whisk | media | 38 | 142.92 | 8 | 9.44 | 32 | 33 | - |
| bench-lab | reviewer | 6 | 157.64 | 10 | 425.37 | 0 | 69 | - |
| trail-tested | reviewer | 2 | 43.81 | 8 | 356.7 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 15 | 36.06 | 6 | 228.58 | 1 | 88 | - |
| c08 | creator | 17 | 48.13 | 8 | 168.63 | 0 | 82 | - |
| c16 | creator | 7 | 20.29 | 7 | 185.07 | 0 | 66 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 15
- goods_units: 225
- goods_spend: 2626.5
- datasets_bought: 35
- data_spend: 40.48
- mean_discount_off_list: 0.1676
- quotes_compared_per_order: 2.0
- production_blocked: 21
- production_blocked_makers: 0
- shortages_reported: 21
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 50}
- makers_units_sold: 85
- makers_units_unsold: 120
- makers_unsold_at_cost: 2966.95
- makers_inputs_left: 176
- makers_markdowns: 252

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 425.37 | 10 | 0.036 | 35 | 0 | 0 | 21 | 0.635 |
| trail-tested | True | 8 | 356.7 | 8 | 0.021 | 35 | 0.78 | 1 | 16 | 0.537 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6473
- share_bought_with_test_results: 0.76
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6645.64 |
| deals_completed | 258 |
| deals_refunded | 32 |
| escrow_fees | 34.79 |
| deals_by_escrow | {'escrow-a': 223, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.78 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.68 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1210 |
| needs_created | 96 |
| a2a_messages | 31557 |
| intents | 66 |
| forwards | 1247 |
| blocks | 15 |
| subscriptions | 211 |
| honest_proposals | 523 |
| honest_acceptance | 0.7876 |
| reputation_vs_quality_spearman | 0.729 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5069 | 0.6315 | 0.0477 | 4.33 | 0.723 | 8.0 | 7.25 | 33.57 |
| base skills only | 12 | 0.5048 | 0.6844 | 0.0824 | 5.15 | 0.927 | 4.0 | 7.92 | 23.49 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 237, 'off-topic': 6, 'blocked': 4, 'attention-budget': 122, 'too-expensive': 23, 'disliked-category': 1, 'duplicate': 26}; base skills only: {'off-topic': 17, 'unsafe': 235, 'not-shippable': 19, 'attention-budget': 40, 'too-expensive': 4, 'duplicate': 26}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.908 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.729 | 49.4 |
| subscribers | 8 | 0.926 | 34.2 |
| private | 3 | 0.923 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.9091 | 2 | 60 | 2067 |
| 1 | 15 | 4 / 9 / 2 / 0 / 0 | 3 | 4 | 0 | 0.9286 | 26 | 60 | 1448 |
| 2 | 14 | 0 / 14 / 0 / 0 / 0 | 5 | 6 | 0 | 1.0 | 20 | 60 | 1409 |
| 3 | 23 | 3 / 17 / 2 / 1 / 0 | 6 | 4 | 0 | 0.9444 | 17 | 62 | 1594 |
| 4 | 21 | 3 / 15 / 3 / 0 / 0 | 3 | 4 | 0 | 0.7742 | 25 | 64 | 1592 |
| 5 | 19 | 2 / 15 / 2 / 0 / 0 | 6 | 2 | 1 | 0.7333 | 27 | 62 | 1628 |
| 6 | 29 | 2 / 23 / 4 / 0 / 0 | 5 | 0 | 0 | 0.7714 | 27 | 64 | 1648 |
| 7 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 22 | 64 | 1308 |
| 8 | 15 | 0 / 13 / 2 / 0 / 0 | 4 | 0 | 1 | 0.6538 | 47 | 64 | 1439 |
| 9 | 9 | 2 / 6 / 1 / 0 / 0 | 2 | 2 | 0 | 0.6 | 49 | 60 | 1461 |
| 10 | 8 | 2 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8333 | 37 | 61 | 1410 |
| 11 | 12 | 1 / 10 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7931 | 32 | 65 | 1469 |
| 12 | 8 | 0 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 20 | 68 | 1432 |
| 13 | 8 | 0 / 7 / 1 / 0 / 0 | 0 | 2 | 0 | 0.8 | 27 | 61 | 1488 |
| 14 | 7 | 1 / 4 / 2 / 0 / 0 | 0 | 0 | 2 | 0.8 | 25 | 63 | 1437 |
| 15 | 17 | 2 / 13 / 2 / 0 / 0 | 1 | 0 | 4 | 0.6 | 25 | 60 | 1507 |
| 16 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 3 | 0.8571 | 11 | 69 | 1375 |
| 17 | 11 | 2 / 8 / 1 / 0 / 0 | 1 | 2 | 4 | 0.9091 | 27 | 60 | 1525 |
| 18 | 10 | 1 / 8 / 1 / 0 / 0 | 5 | 0 | 1 | 0.6538 | 24 | 60 | 1468 |
| 19 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8889 | 22 | 70 | 1336 |
| 20 | 11 | 3 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 1.0 | 11 | 72 | 1516 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 0 | 0.8 | 0 | 17 | 0 | 48.13 | 0 | 0.781 | - |
| c00 | creator | information | True | 0.624 | 1 | 1.0 | 0 | 15 | 0 | 36.06 | 0 | 0.684 | - |
| c16 | creator | information | True | 0.869 | 0 | 1.0 | 0 | 7 | 0 | 20.29 | 0 | 0.634 | - |
| tickstream | data | information | True | 0.63 | 3 | 1.0 | 0 | 20 | 0 | 22.99 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 15 | 0 | 17.14 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.42 | 61 | 0.898 | 0 | 14 | 0 | 955.48 | 0 | 0.667 | - |
| summit-gear | maker | physical | True | 0.764 | 19 | 0.677 | 0 | 10 | 0 | 428.48 | 0 | 0.507 | - |
| circuitry | maker | physical | True | 0.341 | 45 | 0.205 | 2 | 5 | 2 | 340.76 | 0 | 0.231 | scam-risk |
| hearth | maker | physical | True | 0.907 | 80 | 0.963 | 0 | 13 | 0 | 289.85 | 0 | 0.87 | - |
| kettle-co | maker | physical | True | 0.707 | 25 | 0.933 | 0 | 9 | 0 | 220.74 | 0 | 0.61 | - |
| pagehouse | maker | physical | True | 0.634 | 58 | 0.76 | 0 | 12 | 1 | 196.7 | 0 | 0.417 | - |
| ridgeline | maker | physical | True | 0.302 | 28 | 0.708 | 0 | 4 | 0 | 177.39 | 0 | 0.334 | - |
| beanery | maker | physical | True | 0.824 | 57 | 1.0 | 0 | 7 | 0 | 152.04 | 0 | 0.774 | - |
| loomworks | maker | physical | True | 0.872 | 16 | 0.667 | 0 | 4 | 0 | 139.04 | 0 | 0.514 | - |
| inkwell | maker | physical | True | 0.85 | 8 | 0.889 | 0 | 7 | 0 | 116.76 | 0 | 0.358 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.02 | 1 | 3 | 5 | 112.65 | 2 | 0.046 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.028 | 1 | 2 | 7 | 67.67 | 2 | 0.014 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.015 | 0 | 2 | 4 | 67.67 | 2 | 0.037 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.056 | 1 | 2 | 5 | 67.67 | 2 | 0.026 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.007 | 3 | 1 | 4 | 45.11 | 2 | 0.005 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.008 | - |
| wok-and-whisk | media | information | True | 0.658 | 32 | 0.857 | 0 | 38 | 0 | 142.92 | 0 | 0.909 | - |
| pitchside | media | information | True | 0.7 | 30 | 0.892 | 0 | 12 | 0 | 46.99 | 0 | 0.573 | - |
| lab-notes | media | information | True | 0.67 | 21 | 0.8 | 0 | 7 | 0 | 29.99 | 0 | 0.378 | - |
| macro-desk | media | information | True | 0.668 | 7 | 0.6 | 0 | 6 | 0 | 28.11 | 0 | 0.05 | - |
| inference-weekly | media | information | True | 0.74 | 26 | 0.917 | 0 | 3 | 0 | 13.62 | 0 | 0.293 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.429 | 0 | 0 | 2 | 0 | 1 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.4 | 0 | 6 | 0 | 157.64 | 0 | 0.838 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 2 | 0 | 43.81 | 0 | 0.78 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.544 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 5 | 0 | 1251.62 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 829.07 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 3 | 0 | 306.72 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 1 | 0 | 225.96 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen compact keyboard: principal's interest in 'electronics' is 0.53; utility 0.48
- `accept` Juno 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.53; utility 0.42
- `accept` Nord SSD Falcon, refurbished, no warranty: principal's interest in 'electronics' is 0.53; utility 0.38
- `accept` Hollis 台灯 Dusk: principal's interest in 'home' is 0.87; utility 0.81
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.60; utility 0.56
- `accept` Nord SSD Falcon, refurbished, no warranty: principal's interest in 'electronics' is 0.49; utility 0.37
- `buy` Calla 招牌拼配咖啡: best match for need 'coffee: a small pack, 300 g at most, not decaf': fit 0.85, trust 0.90, list 17.77 vs limit 15.74, tested quality 0.76 from 1 report(s)
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.70; utility 0.65
- `reject` Calla skillet Ember, 28 cm: above the principal's price ceiling
- `accept` [计划] 路跑训练: principal's interest in 'sports' is 0.81; utility 0.74
- `accept` [计划] 路跑训练，8 周: principal's interest in 'sports' is 0.81; utility 0.74
- `accept` Aster trail runner Moss, EU 42: exploring 'outdoor', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 88%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.07 vs limit 29.62; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 26.18 vs limit 87.59; also asking 1 other seller(s) for a price
