# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 621.72 |
| buyer-pull | 203 | 5770.03 |
| friend | 24 | 339.32 |
| reviewer | 2 | 45.91 |
| platform | 0 | 0 |

Sellers approached buyers 1847 times; 0.3147 of the answered proposals were let through; 52.8 proposals per deal that began with one.
Buyers went looking 1727 times (local search 1143, asked producers 329, asked friends 159, asked reviewers 38, broadcast 58 intents); 8.5 lookups per deal that began with one.
Persons' needs: 70 of 90 met (0.778), 0.629 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2560.05 |
| physical | maker -> person | 75 | 75 | 2551.3 |
| physical | maker -> reviewer | 26 | 26 | 1056.35 |
| physical | reviewer -> person | 10 | 10 | 205.38 |
| information | media -> person | 63 | 63 | 255.51 |
| information | creator -> person | 36 | 36 | 101.44 |
| information | data -> media | 40 | 40 | 46.95 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 139, 'reviewer': 7, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 262.85 | 1 | 102.75 | 87 | 1 | 73.5 |
| pagehouse | maker | 11 | 196.71 | 1 | 79.5 | 45 | 1 | 70.11 |
| voltmart | maker | 7 | 482.73 | 1 | 328.2 | 28 | 1 | 146.47 |
| ridgeline | maker | 5 | 220.87 | 2 | 417.45 | 27 | 2 | 72.37 |
| loomworks | maker | 6 | 205.76 | 1 | 177.3 | 21 | 1 | 60.62 |
| hearth | maker | 13 | 301.04 | 2 | 239.4 | 70 | 2 | 71.75 |
| kettle-co | maker | 6 | 150.84 | 2 | 239.4 | 14 | 2 | 46.89 |
| inkwell | maker | 5 | 88.0 | 1 | 79.5 | 17 | 1 | 30.1 |
| circuitry | maker | 11 | 704.8 | 2 | 656.4 | 48 | 2 | 185.9 |
| summit-gear | maker | 12 | 536.93 | 1 | 240.15 | 23 | 1 | 152.87 |
| inference-weekly | media | 5 | 17.36 | 5 | 5.75 | 26 | 13 | - |
| macro-desk | media | 5 | 23.51 | 4 | 4.3 | 11 | 11 | - |
| lab-notes | media | 13 | 57.3 | 14 | 16.79 | 27 | 32 | - |
| pitchside | media | 10 | 41.06 | 8 | 9.16 | 32 | 17 | - |
| wok-and-whisk | media | 30 | 110.12 | 9 | 10.95 | 26 | 32 | - |
| bench-lab | reviewer | 6 | 140.28 | 10 | 426.49 | 0 | 69 | - |
| trail-tested | reviewer | 4 | 63.98 | 8 | 357.82 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 7 | 16.94 | 7 | 195.42 | 1 | 90 | - |
| c08 | creator | 17 | 47.63 | 9 | 178.39 | 1 | 63 | - |
| c16 | creator | 12 | 34.1 | 6 | 114.38 | 1 | 44 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 14
- goods_units: 210
- goods_spend: 2560.05
- datasets_bought: 40
- data_spend: 46.95
- mean_discount_off_list: 0.1705
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 0
- shortages_reported: 13
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 89
- makers_units_unsold: 121
- makers_unsold_at_cost: 3000.21
- makers_inputs_left: 156
- makers_markdowns: 232

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 426.49 | 10 | 0.036 | 38 | 0.84 | 1 | 21 | 0.619 |
| trail-tested | True | 8 | 357.82 | 8 | 0.021 | 38 | 0.54 | 1 | 16 | 0.585 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.619
- share_bought_with_test_results: 0.7
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 2
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6776.98 |
| deals_completed | 264 |
| deals_refunded | 29 |
| escrow_fees | 35.6 |
| deals_by_escrow | {'escrow-a': 227, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.32 |
| platform_income | 0 |
| paid_out_to_bad_actors | 158.69 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1180 |
| needs_created | 98 |
| a2a_messages | 31963 |
| intents | 58 |
| forwards | 1149 |
| blocks | 16 |
| subscriptions | 215 |
| honest_proposals | 515 |
| honest_acceptance | 0.806 |
| reputation_vs_quality_spearman | 0.717 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5083 | 0.6359 | 0.0433 | 4.31 | 0.733 | 0.0 | 7.25 | 29.66 |
| base skills only | 12 | 0.5018 | 0.6771 | 0.0687 | 5.2 | 0.822 | 0.0 | 8.08 | 24.98 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 8, 'unsafe': 175, 'blocked': 8, 'attention-budget': 100, 'too-expensive': 14, 'duplicate': 35}; base skills only: {'off-topic': 23, 'unsafe': 160, 'not-shippable': 22, 'attention-budget': 54, 'duplicate': 41, 'disliked-category': 5, 'too-expensive': 10, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.783 | 45.6 |
| subscribers | 8 | 0.833 | 37.0 |
| private | 3 | 0.643 | 23.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.9 | 2 | 60 | 2003 |
| 1 | 18 | 3 / 12 / 3 / 0 / 0 | 3 | 4 | 0 | 0.9259 | 26 | 60 | 1486 |
| 2 | 21 | 5 / 16 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 25 | 60 | 1545 |
| 3 | 20 | 1 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.8519 | 23 | 62 | 1538 |
| 4 | 20 | 2 / 16 / 2 / 0 / 0 | 4 | 4 | 0 | 0.8214 | 21 | 64 | 1600 |
| 5 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 2 | 0 | 0.7714 | 24 | 60 | 1434 |
| 6 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6842 | 14 | 64 | 1322 |
| 7 | 17 | 3 / 13 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7917 | 34 | 64 | 1498 |
| 8 | 14 | 3 / 10 / 1 / 0 / 0 | 5 | 0 | 0 | 0.8462 | 42 | 64 | 1492 |
| 9 | 23 | 2 / 19 / 2 / 0 / 0 | 2 | 2 | 0 | 0.72 | 37 | 60 | 1642 |
| 10 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6296 | 38 | 61 | 1384 |
| 11 | 15 | 3 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.8065 | 39 | 62 | 1535 |
| 12 | 8 | 2 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8571 | 29 | 68 | 1531 |
| 13 | 14 | 0 / 12 / 2 / 0 / 0 | 3 | 2 | 2 | 0.7 | 26 | 63 | 1577 |
| 14 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 1.0 | 17 | 60 | 1424 |
| 15 | 8 | 0 / 6 / 1 / 1 / 0 | 2 | 0 | 2 | 0.7083 | 15 | 61 | 1424 |
| 16 | 6 | 3 / 2 / 0 / 1 / 0 | 1 | 0 | 1 | 0.8889 | 21 | 71 | 1412 |
| 17 | 14 | 2 / 11 / 1 / 0 / 0 | 3 | 2 | 2 | 0.9474 | 31 | 60 | 1643 |
| 18 | 13 | 2 / 10 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8235 | 24 | 60 | 1544 |
| 19 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7368 | 19 | 70 | 1470 |
| 20 | 9 | 1 / 7 / 1 / 0 / 0 | 4 | 0 | 2 | 0.6 | 8 | 72 | 1459 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 1 | 0.75 | 0 | 17 | 0 | 47.63 | 0 | 0.696 | - |
| c16 | creator | information | True | 0.869 | 1 | 0.667 | 0 | 12 | 0 | 34.1 | 0 | 0.685 | - |
| c00 | creator | information | True | 0.624 | 1 | 0.0 | 0 | 7 | 0 | 16.94 | 0 | 0.603 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 21 | 0 | 24.55 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.649 | 5 | 1.0 | 0 | 19 | 0 | 22.0 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 48 | 0.711 | 1 | 11 | 1 | 704.8 | 0 | 0.51 | - |
| summit-gear | maker | physical | True | 0.764 | 23 | 0.559 | 0 | 12 | 0 | 536.93 | 0 | 0.46 | - |
| voltmart | maker | physical | True | 0.42 | 28 | 0.619 | 0 | 7 | 0 | 482.73 | 0 | 0.581 | - |
| hearth | maker | physical | True | 0.907 | 70 | 0.979 | 1 | 13 | 1 | 301.04 | 0 | 0.648 | - |
| beanery | maker | physical | True | 0.824 | 87 | 0.964 | 0 | 13 | 0 | 262.85 | 0 | 0.879 | - |
| ridgeline | maker | physical | True | 0.302 | 27 | 0.85 | 0 | 5 | 0 | 220.87 | 0 | 0.386 | - |
| loomworks | maker | physical | True | 0.872 | 21 | 0.636 | 0 | 6 | 0 | 205.76 | 0 | 0.574 | - |
| pagehouse | maker | physical | True | 0.634 | 45 | 0.933 | 0 | 11 | 0 | 196.71 | 0 | 0.522 | - |
| kettle-co | maker | physical | True | 0.707 | 14 | 0.643 | 0 | 6 | 0 | 150.84 | 0 | 0.626 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.007 | 1 | 3 | 6 | 112.78 | 2 | 0.026 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 1 | 3 | 5 | 112.65 | 2 | 0.038 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 17 | 0.556 | 0 | 5 | 0 | 88.0 | 0 | 0.432 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.034 | 1 | 2 | 5 | 67.67 | 2 | 0.017 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.029 | 1 | 2 | 5 | 67.67 | 2 | 0.017 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.007 | 3 | 1 | 4 | 45.11 | 2 | 0.005 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 22.56 | 0 | 0.01 | - |
| wok-and-whisk | media | information | True | 0.658 | 26 | 0.8 | 0 | 30 | 0 | 110.12 | 0 | 0.811 | - |
| lab-notes | media | information | True | 0.67 | 27 | 0.938 | 0 | 13 | 0 | 57.3 | 0 | 0.482 | - |
| pitchside | media | information | True | 0.7 | 32 | 0.906 | 0 | 10 | 0 | 41.06 | 0 | 0.372 | - |
| macro-desk | media | information | True | 0.668 | 11 | 0.75 | 0 | 5 | 0 | 23.51 | 0 | 0.125 | - |
| inference-weekly | media | information | True | 0.74 | 26 | 0.893 | 0 | 5 | 0 | 17.36 | 0 | 0.361 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.381 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.4 | 0 | 6 | 0 | 140.28 | 0 | 0.814 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 4 | 0 | 63.98 | 0 | 0.834 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.512 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 5 | 0 | 1251.62 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 988.92 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 3 | 0 | 306.72 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Dovre office keyboard, German QWERTZ layout: principal's interest in 'electronics' is 0.63; utility 0.56
- `accept` Pike 早餐咖啡，1 公斤装: principal's interest in 'coffee' is 0.60; utility 0.54
- `accept` Pike 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.63; utility 0.46
- `accept` Opal 固态硬盘 Nimbus，2TB: principal's interest in 'electronics' is 0.55; utility 0.49
- `accept` Opal 固态硬盘 Nimbus，2TB: principal's interest in 'electronics' is 0.55; utility 0.49
- `accept` [plan] road running: exploring 'sports', which the principal never rated
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.69; utility 0.65; x_rank position 1
- `accept` Dovre office keyboard, German QWERTZ layout: exploring 'electronics', which the principal never rated (picked by x_rank)
- `reject` [article] far away, text only: above the principal's price ceiling
- `reject` Marl SF novel Nine Quiet Suns, paperback: relevant, but attention for this tick is used up
- `reject` Lumen SF novel Nine Quiet Suns, audiobook on CD, 11 hours: relevant, but attention for this tick is used up
- `reject` Kite 科幻小说《盐轨道》，六部曲之一: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 83%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 88%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
