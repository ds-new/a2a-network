# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 41. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 24 | 643.67 |
| buyer-pull | 215 | 5744.47 |
| friend | 19 | 119.05 |
| reviewer | 3 | 143.77 |
| platform | 0 | 0 |

Sellers approached buyers 1851 times; 0.2366 of the answered proposals were let through; 77.1 proposals per deal that began with one.
Buyers went looking 1361 times (local search 1092, asked producers 136, asked friends 38, asked reviewers 52, broadcast 43 intents); 6.3 lookups per deal that began with one.
Persons' needs: 78 of 102 met (0.765), 0.641 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 84 | 84 | 2833.86 |
| physical | supplier -> maker | 14 | 210 | 2309.7 |
| physical | maker -> reviewer | 23 | 23 | 835.9 |
| physical | reviewer -> person | 11 | 11 | 279.82 |
| information | media -> person | 70 | 70 | 288.81 |
| information | creator -> person | 27 | 27 | 66.86 |
| information | data -> media | 32 | 32 | 36.01 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 32, 'reviewer': 3, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 168.13 | 1 | 103.35 | 25 | 1 | 61.84 |
| pagehouse | maker | 9 | 141.35 | 1 | 79.65 | 8 | 1 | 33.74 |
| voltmart | maker | 1 | 78.55 | 1 | 326.55 | 19 | 1 | 29.05 |
| ridgeline | maker | 19 | 781.0 | 2 | 402.6 | 137 | 2 | 239.13 |
| loomworks | maker | 1 | 39.21 | 1 | 179.1 | 10 | 1 | 14.46 |
| hearth | maker | 14 | 327.22 | 2 | 230.7 | 86 | 2 | 90.2 |
| kettle-co | maker | 19 | 462.66 | 3 | 358.05 | 82 | 3 | 135.09 |
| inkwell | maker | 3 | 46.94 | 1 | 79.65 | 5 | 1 | 10.64 |
| circuitry | maker | 10 | 673.92 | 1 | 326.55 | 51 | 1 | 194.61 |
| summit-gear | maker | 12 | 540.42 | 1 | 223.5 | 49 | 1 | 150.62 |
| inference-weekly | media | 9 | 40.51 | 7 | 7.98 | 13 | 16 | - |
| macro-desk | media | 12 | 46.44 | 5 | 5.35 | 5 | 11 | - |
| lab-notes | media | 13 | 44.41 | 8 | 8.82 | 8 | 15 | - |
| pitchside | media | 16 | 62.1 | 6 | 6.7 | 1 | 11 | - |
| wok-and-whisk | media | 20 | 91.29 | 6 | 7.16 | 10 | 25 | - |
| bench-lab | reviewer | 5 | 132.19 | 10 | 369.68 | 6 | 67 | - |
| trail-tested | reviewer | 6 | 145.99 | 9 | 330.2 | 7 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 1 | 1.65 | 11 | 171.35 | 0 | 48 | - |
| c08 | creator | 14 | 34.86 | 8 | 171.42 | 0 | 45 | - |
| c16 | creator | 12 | 28.99 | 5 | 106.83 | 0 | 41 | - |

## Supply chain (derived demand)

- input_orders: 46
- goods_lots: 14
- goods_units: 210
- goods_spend: 2309.7
- datasets_bought: 32
- data_spend: 36.01
- mean_discount_off_list: 0.169
- quotes_compared_per_order: 2.0
- production_blocked: 5
- production_blocked_makers: 1
- shortages_reported: 5
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 46}
- makers_units_sold: 99
- makers_units_unsold: 126
- makers_unsold_at_cost: 2933.03
- makers_inputs_left: 138
- makers_markdowns: 182

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 369.68 | 10 | 0.038 | 52 | 2.33 | 1 | 20 | 0.579 |
| trail-tested | True | 9 | 330.2 | 9 | 0.045 | 48 | 3.05 | 1 | 15 | 0.574 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.5629
- share_bought_with_test_results: 0.63
- refunded_need_purchases: 103
- bought_via_reviewer_endorsement: 1
- evidence_requests: 52

## Totals

| metric | value |
|---|---|
| gmv | 6650.96 |
| deals_completed | 261 |
| deals_refunded | 125 |
| escrow_fees | 34.88 |
| deals_by_escrow | {'escrow-a': 223, 'escrow-b': 38} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.65 |
| platform_income | 0 |
| paid_out_to_bad_actors | 248.87 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1140 |
| needs_created | 113 |
| a2a_messages | 32535 |
| intents | 43 |
| forwards | 1252 |
| blocks | 22 |
| subscriptions | 221 |
| honest_proposals | 532 |
| honest_acceptance | 0.7869 |
| reputation_vs_quality_spearman | 0.768 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5132 | 0.657 | 0.0525 | 4.77 | 0.741 | 0.0 | 7.58 | 39.79 |
| base skills only | 12 | 0.5167 | 0.6568 | 0.0412 | 4.82 | 0.792 | 0.0 | 8.42 | 12.2 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 26, 'unsafe': 192, 'attention-budget': 89, 'too-expensive': 8, 'duplicate': 19}; base skills only: {'unsafe': 124, 'not-shippable': 22, 'blocked': 5, 'duplicate': 11, 'attention-budget': 34, 'too-expensive': 2, 'off-topic': 16}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.917 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.759 | 44.5 |
| subscribers | 8 | 0.75 | 31.5 |
| private | 3 | 0.833 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7778 | 3 | 60 | 2130 |
| 1 | 27 | 7 / 18 / 2 / 0 / 0 | 6 | 4 | 0 | 0.92 | 23 | 60 | 1757 |
| 2 | 21 | 1 / 18 / 1 / 1 / 0 | 5 | 6 | 0 | 1.0 | 24 | 61 | 1718 |
| 3 | 19 | 1 / 17 / 1 / 0 / 0 | 3 | 4 | 0 | 0.8571 | 31 | 62 | 1627 |
| 4 | 18 | 2 / 15 / 1 / 0 / 0 | 5 | 3 | 0 | 0.75 | 28 | 65 | 1719 |
| 5 | 4 | 1 / 3 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6316 | 24 | 60 | 1365 |
| 6 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 2 | 0 | 0.4737 | 23 | 64 | 1335 |
| 7 | 17 | 1 / 15 / 1 / 0 / 0 | 5 | 0 | 0 | 0.6875 | 27 | 62 | 1446 |
| 8 | 12 | 0 / 11 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7273 | 38 | 63 | 1508 |
| 9 | 9 | 0 / 9 / 0 / 0 / 0 | 1 | 2 | 0 | 0.8824 | 23 | 60 | 1590 |
| 10 | 17 | 0 / 16 / 1 / 0 / 0 | 3 | 0 | 0 | 1.0 | 33 | 60 | 1643 |
| 11 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9 | 20 | 60 | 1481 |
| 12 | 7 | 0 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6923 | 23 | 66 | 1464 |
| 13 | 14 | 1 / 13 / 0 / 0 / 0 | 0 | 2 | 0 | 1.0 | 14 | 60 | 1587 |
| 14 | 9 | 0 / 8 / 1 / 0 / 0 | 3 | 0 | 3 | 0.9231 | 18 | 60 | 1336 |
| 15 | 12 | 1 / 8 / 3 / 0 / 0 | 2 | 0 | 1 | 1.0 | 24 | 60 | 1436 |
| 16 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 26 | 68 | 1386 |
| 17 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.4762 | 37 | 60 | 1456 |
| 18 | 8 | 1 / 5 / 1 / 1 / 0 | 0 | 0 | 0 | 0.8947 | 34 | 60 | 1469 |
| 19 | 14 | 4 / 9 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8462 | 31 | 75 | 1493 |
| 20 | 16 | 1 / 13 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7778 | 28 | 68 | 1589 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.868 | 0 | - | 0 | 14 | 0 | 34.86 | 0 | 0.551 | - |
| c16 | creator | information | True | 0.861 | 0 | 0.0 | 0 | 12 | 0 | 28.99 | 0 | 0.509 | - |
| c00 | creator | information | True | 0.721 | 0 | 0.0 | 0 | 1 | 0 | 1.65 | 0 | 0.484 | - |
| tickstream | data | information | True | 0.902 | 4 | 1.0 | 0 | 23 | 0 | 24.97 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.911 | 6 | 1.0 | 0 | 9 | 0 | 10.72 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.735 | 137 | 0.895 | 0 | 19 | 16 | 781.0 | 0 | 0.964 | - |
| circuitry | maker | physical | True | 0.773 | 51 | 0.735 | 0 | 10 | 5 | 673.92 | 0 | 0.825 | - |
| summit-gear | maker | physical | True | 0.318 | 49 | 0.879 | 0 | 12 | 14 | 540.42 | 1 | 0.404 | - |
| kettle-co | maker | physical | True | 0.395 | 82 | 0.88 | 0 | 19 | 8 | 462.66 | 0 | 0.754 | - |
| hearth | maker | physical | True | 0.676 | 86 | 0.863 | 0 | 14 | 14 | 327.22 | 0 | 0.772 | - |
| beanery | maker | physical | True | 0.467 | 25 | 0.769 | 0 | 7 | 2 | 168.13 | 0 | 0.29 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 249 | 0.014 | 0 | 5 | 12 | 157.9 | 2 | 0.057 | scam-risk |
| pagehouse | maker | physical | True | 0.81 | 8 | 0.714 | 0 | 9 | 4 | 141.35 | 1 | 0.488 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.022 | 1 | 4 | 6 | 117.05 | 2 | 0.063 | scam-risk |
| voltmart | maker | physical | True | 0.347 | 19 | 0.75 | 0 | 1 | 4 | 78.55 | 0 | 0.142 | - |
| inkwell | maker | physical | True | 0.45 | 5 | 0.667 | 0 | 3 | 2 | 46.94 | 2 | 0.18 | - |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.034 | 2 | 1 | 3 | 45.11 | 2 | 0.012 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 1 | 1 | 3 | 40.17 | 2 | 0.013 | scam-risk |
| loomworks | maker | physical | True | 0.335 | 10 | 0.143 | 0 | 1 | 1 | 39.21 | 1 | 0.117 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 2 | 1 | 3 | 22.56 | 2 | 0.006 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.661 | 10 | 1.0 | 0 | 20 | 0 | 91.29 | 0 | 0.449 | - |
| pitchside | media | information | True | 0.583 | 1 | - | 0 | 16 | 0 | 62.1 | 0 | 0.394 | - |
| macro-desk | media | information | True | 0.935 | 5 | 0.714 | 0 | 12 | 0 | 46.44 | 0 | 0.359 | - |
| lab-notes | media | information | True | 0.822 | 8 | 0.727 | 0 | 13 | 0 | 44.41 | 0 | 0.471 | - |
| inference-weekly | media | information | True | 0.794 | 13 | 0.571 | 0 | 9 | 0 | 40.51 | 0 | 0.392 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.2 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 7 | 0.75 | 0 | 6 | 13 | 145.99 | 0 | 0.774 | - |
| bench-lab | reviewer | information | True | 0.8 | 6 | 0.0 | 0 | 5 | 12 | 132.19 | 0 | 0.8 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.419 | - |
| evergrade | supplier | physical | True | 0.652 | 0 | - | 0 | 6 | 0 | 1451.0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.92 | 0 | - | 0 | 8 | 0 | 847.12 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.734 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.873 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型市场简报，附原始数据 CSV: principal's interest in 'ai' is 0.74; utility 0.67; x_rank position 5
- `accept` Dovre 台灯 Dusk，内置充电电池: principal's interest in 'home' is 0.48; utility 0.47; recommended by a friend; x_rank position 3
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.66; utility 0.61; x_rank position 6
- `accept` Aster 固态硬盘 Falcon: principal's interest in 'electronics' is 0.59; utility 0.54
- `accept` Faro 机械键盘: principal's interest in 'electronics' is 0.59; utility 0.49
- `accept` Faro SF novel Nine Quiet Suns: exploring 'books', which the principal never rated
- `accept` [简报] 央行动向: principal's interest in 'markets' is 0.71; utility 0.65
- `accept` Opal winter jacket Fjord: principal's interest in 'apparel' is 0.78; utility 0.57
- `accept` Hollis winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.78; utility 0.57
- `accept` Nord Yirgacheffe coffee, Swiss water process, 99.9% caffeine-free: principal's interest in 'coffee' is 0.66; utility 0.55
- `accept` Juno 早餐咖啡，脱咖啡因: principal's interest in 'coffee' is 0.66; utility 0.55
- `accept` Iven tent Ridge, 1.4 kg: principal's interest in 'outdoor' is 0.61; utility 0.54
- `produce` coffee: 4 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.37 vs limit 20.1; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.29 vs limit 12.36; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 25.68 vs limit 57.32; also asking 1 other seller(s) for a price
