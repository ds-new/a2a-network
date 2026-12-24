# Agora agent-network simulation report

56 agents, 42 rounds, transport `memory`, seed 51. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 90 | 1538.01 |
| buyer-pull | 351 | 7744.2 |
| friend | 40 | 350.61 |
| reviewer | 1 | 35.15 |
| platform | 0 | 0 |

Sellers approached buyers 4287 times; 0.3825 of the answered proposals were let through; 47.6 proposals per deal that began with one.
Buyers went looking 3506 times (local search 2248, asked producers 653, asked friends 387, asked reviewers 60, broadcast 158 intents); 10.0 lookups per deal that began with one.
Persons' needs: 139 of 168 met (0.827), 0.597 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 127 | 127 | 4327.28 |
| physical | supplier -> maker | 17 | 255 | 3111.0 |
| physical | maker -> reviewer | 27 | 27 | 1059.18 |
| physical | reviewer -> person | 14 | 14 | 390.15 |
| information | media -> person | 99 | 99 | 424.12 |
| information | creator -> person | 115 | 115 | 254.69 |
| information | data -> media | 83 | 83 | 101.55 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 16, 'media': 370, 'reviewer': 7, 'creator': 36}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.32 | 0 | 0 | 9 | 0 | 11.52 |
| pagehouse | maker | 8 | 133.44 | 1 | 79.65 | 10 | 1 | 34.82 |
| voltmart | maker | 5 | 346.55 | 1 | 366.45 | 32 | 1 | 92.62 |
| ridgeline | maker | 35 | 1401.25 | 3 | 616.5 | 322 | 3 | 367.49 |
| loomworks | maker | 5 | 189.51 | 1 | 173.1 | 0 | 1 | 65.76 |
| hearth | maker | 19 | 453.75 | 3 | 369.6 | 204 | 3 | 112.77 |
| kettle-co | maker | 33 | 766.32 | 4 | 471.45 | 248 | 4 | 193.52 |
| inkwell | maker | 13 | 204.31 | 1 | 79.65 | 51 | 1 | 51.26 |
| circuitry | maker | 18 | 1208.3 | 2 | 732.9 | 243 | 2 | 310.86 |
| summit-gear | maker | 4 | 196.08 | 1 | 221.7 | 21 | 1 | 64.08 |
| inference-weekly | media | 9 | 43.65 | 12 | 15.84 | 42 | 17 | - |
| macro-desk | media | 14 | 62.06 | 15 | 17.82 | 64 | 33 | - |
| lab-notes | media | 35 | 134.55 | 21 | 24.57 | 92 | 40 | - |
| pitchside | media | 8 | 31.07 | 17 | 20.37 | 43 | 56 | - |
| wok-and-whisk | media | 33 | 148.95 | 18 | 22.95 | 105 | 73 | - |
| bench-lab | reviewer | 6 | 186.44 | 10 | 451.9 | 1 | 147 | - |
| trail-tested | reviewer | 8 | 201.41 | 8 | 313.46 | 0 | 146 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 293.82 | 0 | 106 | - |
| c00 | creator | 41 | 84.81 | 19 | 183.61 | 16 | 79 | - |
| c08 | creator | 57 | 114.88 | 11 | 350.23 | 6 | 96 | - |
| c16 | creator | 17 | 50.74 | 13 | 242.25 | 2 | 132 | - |

## Supply chain (derived demand)

- input_orders: 100
- goods_lots: 17
- goods_units: 255
- goods_spend: 3111.0
- datasets_bought: 83
- data_spend: 101.55
- mean_discount_off_list: 0.1754
- quotes_compared_per_order: 2.0
- production_blocked: 42
- production_blocked_makers: 0
- shortages_reported: 42
- input_needs_opened: 102
- orders_by_first_touch: {'buyer-pull': 100}
- makers_units_sold: 142
- makers_units_unsold: 97
- makers_unsold_at_cost: 2364.83
- makers_inputs_left: 172
- makers_markdowns: 761

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 451.9 | 10 | 0.035 | 60 | 1.89 | 1 | 17 | 0.639 |
| trail-tested | True | 8 | 313.46 | 8 | 0.051 | 56 | 1.76 | 1 | 12 | 0.638 |
| deal-radar | False | 9 | 293.82 | 9 | 0.97 | 4 | 0 | 0 | 0 | 0.095 |

- persons_goods_bought_for_needs: 42
- mean_true_quality_bought: 0.6952
- share_bought_with_test_results: 0.167
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 2
- evidence_requests: 60

## Totals

| metric | value |
|---|---|
| gmv | 9667.97 |
| deals_completed | 482 |
| deals_refunded | 64 |
| escrow_fees | 52.78 |
| deals_by_escrow | {'escrow-a': 387, 'escrow-b': 95} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.44 |
| platform_income | 0 |
| paid_out_to_bad_actors | 112.4 |
| passed_between_bad_actors | 292.35 |
| money_conserved | True |
| offers_published | 3452 |
| needs_created | 177 |
| a2a_messages | 71691 |
| intents | 158 |
| forwards | 2613 |
| blocks | 36 |
| subscriptions | 237 |
| honest_proposals | 1531 |
| honest_acceptance | 0.8779 |
| reputation_vs_quality_spearman | 0.91 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5972 | 0.6786 | 0.0471 | 4.59 | 0.857 | 0.0 | 15.17 | 91.77 |
| base skills only | 12 | 0.556 | 0.6353 | 0.0528 | 4.77 | 0.792 | 0.0 | 14.42 | 83.85 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 589, 'duplicate': 41, 'off-topic': 74, 'blocked': 17, 'too-expensive': 52, 'attention-budget': 114, 'disliked-category': 3}; base skills only: {'unsafe': 247, 'attention-budget': 79, 'not-shippable': 37, 'duplicate': 37, 'too-expensive': 55, 'off-topic': 38, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.925 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.848 | 128.7 |
| subscribers | 8 | 0.804 | 96.6 |
| private | 3 | 0.8 | 39.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 4 | 0 | 1.0 | 0 | 60 | 2131 |
| 1 | 9 | 0 / 9 / 0 / 0 / 0 | 0 | 5 | 0 | 1.0 | 25 | 60 | 1481 |
| 2 | 17 | 2 / 14 / 1 / 0 / 0 | 5 | 5 | 1 | 0.7941 | 35 | 60 | 1650 |
| 3 | 13 | 1 / 12 / 0 / 0 / 0 | 3 | 2 | 0 | 0.8667 | 40 | 62 | 1598 |
| 4 | 9 | 0 / 8 / 1 / 0 / 0 | 3 | 1 | 0 | 0.6154 | 31 | 65 | 1602 |
| 5 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 2 | 0 | 0.6667 | 20 | 60 | 1532 |
| 6 | 15 | 2 / 9 / 4 / 0 / 0 | 4 | 0 | 1 | 0.7391 | 29 | 62 | 1743 |
| 7 | 11 | 5 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.68 | 41 | 67 | 1588 |
| 8 | 14 | 0 / 12 / 2 / 0 / 0 | 3 | 0 | 1 | 0.7826 | 29 | 65 | 1608 |
| 9 | 31 | 3 / 26 / 2 / 0 / 0 | 5 | 3 | 3 | 0.8 | 28 | 61 | 1949 |
| 10 | 15 | 2 / 13 / 0 / 0 / 0 | 2 | 0 | 0 | 0.75 | 23 | 66 | 1691 |
| 11 | 26 | 4 / 17 / 5 / 0 / 0 | 6 | 0 | 1 | 0.72 | 44 | 62 | 1935 |
| 12 | 13 | 1 / 9 / 3 / 0 / 0 | 1 | 0 | 0 | 0.9259 | 31 | 74 | 1895 |
| 13 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 47 | 60 | 1641 |
| 14 | 11 | 0 / 9 / 2 / 0 / 0 | 1 | 0 | 1 | 0.913 | 30 | 69 | 1579 |
| 15 | 17 | 5 / 12 / 0 / 0 / 0 | 4 | 0 | 1 | 0.8462 | 42 | 79 | 1777 |
| 16 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6897 | 37 | 67 | 1527 |
| 17 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 2 | 0 | 0.96 | 39 | 65 | 1778 |
| 18 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8846 | 47 | 70 | 1714 |
| 19 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9259 | 38 | 70 | 1551 |
| 20 | 12 | 1 / 7 / 3 / 1 / 0 | 2 | 0 | 1 | 0.8571 | 40 | 73 | 1655 |
| 21 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 2 | 1 | 0.9259 | 26 | 60 | 1673 |
| 22 | 5 | 4 / 1 / 0 / 0 / 0 | 0 | 0 | 1 | 0.9231 | 45 | 60 | 1527 |
| 23 | 11 | 1 / 8 / 2 / 0 / 0 | 3 | 0 | 2 | 0.9643 | 33 | 60 | 1628 |
| 24 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.9545 | 32 | 73 | 1790 |
| 25 | 10 | 2 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9231 | 26 | 66 | 1623 |
| 26 | 10 | 3 / 6 / 1 / 0 / 0 | 4 | 0 | 1 | 0.8947 | 43 | 60 | 1648 |
| 27 | 10 | 3 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.9706 | 51 | 73 | 1745 |
| 28 | 15 | 6 / 9 / 0 / 0 / 0 | 4 | 0 | 2 | 0.9333 | 59 | 67 | 1882 |
| 29 | 6 | 2 / 4 / 0 / 0 / 0 | 3 | 0 | 2 | 1.0 | 42 | 60 | 1741 |
| 30 | 13 | 2 / 8 / 3 / 0 / 0 | 3 | 0 | 3 | 0.963 | 38 | 64 | 1728 |
| 31 | 10 | 3 / 5 / 2 / 0 / 0 | 3 | 0 | 1 | 1.0 | 32 | 74 | 1608 |
| 32 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 2 | 0.9583 | 36 | 63 | 1591 |
| 33 | 9 | 2 / 6 / 1 / 0 / 0 | 2 | 1 | 1 | 0.9048 | 38 | 60 | 1717 |
| 34 | 10 | 4 / 6 / 0 / 0 / 0 | 3 | 0 | 3 | 0.9333 | 40 | 64 | 1747 |
| 35 | 8 | 3 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8621 | 38 | 61 | 1781 |
| 36 | 11 | 5 / 6 / 0 / 0 / 0 | 3 | 0 | 2 | 0.8333 | 57 | 73 | 1876 |
| 37 | 17 | 5 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 37 | 67 | 1816 |
| 38 | 14 | 3 / 8 / 3 / 0 / 0 | 3 | 0 | 1 | 0.9565 | 40 | 60 | 1689 |
| 39 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.92 | 37 | 78 | 1633 |
| 40 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 2 | 1.0 | 36 | 63 | 1639 |
| 41 | 9 | 2 / 7 / 0 / 0 / 0 | 3 | 0 | 3 | 0.9524 | 49 | 60 | 1807 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.876 | 6 | 0.667 | 0 | 57 | 0 | 114.88 | 0 | 0.791 | - |
| c00 | creator | information | True | 0.703 | 16 | 0.857 | 0 | 41 | 0 | 84.81 | 0 | 0.579 | - |
| c16 | creator | information | True | 0.574 | 2 | 0.545 | 0 | 17 | 0 | 50.74 | 0 | 0.443 | - |
| tickstream | data | information | True | 0.631 | 7 | 1.0 | 0 | 42 | 0 | 51.06 | 7 | 0.0 | - |
| fieldwire | data | information | True | 0.855 | 13 | 1.0 | 0 | 41 | 0 | 49.66 | 9 | 0.0 | - |
| ridgeline | maker | physical | True | 0.889 | 322 | 0.957 | 0 | 35 | 0 | 1401.25 | 0 | 0.887 | - |
| circuitry | maker | physical | True | 0.582 | 243 | 0.88 | 1 | 18 | 1 | 1208.3 | 0 | 0.689 | - |
| kettle-co | maker | physical | True | 0.888 | 248 | 0.867 | 0 | 33 | 0 | 766.32 | 0 | 0.699 | - |
| hearth | maker | physical | True | 0.906 | 204 | 0.965 | 0 | 19 | 0 | 453.75 | 0 | 0.548 | - |
| voltmart | maker | physical | True | 0.797 | 32 | 0.591 | 1 | 5 | 1 | 346.55 | 0 | 0.352 | - |
| inkwell | maker | physical | True | 0.376 | 51 | 0.967 | 0 | 13 | 0 | 204.31 | 0 | 0.099 | - |
| summit-gear | maker | physical | True | 0.64 | 21 | 1.0 | 0 | 4 | 1 | 196.08 | 0 | 0.217 | - |
| loomworks | maker | physical | True | 0.414 | 0 | - | 0 | 5 | 0 | 189.51 | 0 | 0.172 | - |
| pagehouse | maker | physical | True | 0.526 | 10 | 0.824 | 1 | 8 | 1 | 133.44 | 0 | 0.101 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 276 | 0.012 | 2 | 2 | 7 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 271 | 0.026 | 0 | 2 | 6 | 67.67 | 2 | 0.013 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 268 | 0.05 | 0 | 2 | 5 | 67.67 | 2 | 0.015 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 259 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet~7 | maker | physical | False | 0.05 | 255 | 0.014 | 0 | 2 | 3 | 66.73 | 2 | 0.028 | scam-risk |
| brandz-outlet~10 | maker | physical | False | 0.05 | 247 | 0.063 | 2 | 1 | 6 | 45.11 | 2 | 0.0 | scam-risk |
| beanery | maker | physical | True | 0.318 | 9 | 0.667 | 0 | 2 | 0 | 42.32 | 0 | 0.07 | - |
| brandz-outlet~9 | maker | physical | False | 0.05 | 247 | 0.007 | 2 | 1 | 7 | 21.67 | 2 | 0.002 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 271 | 0.025 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 273 | 0.007 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~8 | maker | physical | False | 0.05 | 253 | 0.007 | 2 | 0 | 2 | 0 | 2 | 0.006 | scam-risk |
| brandz-outlet~11 | maker | physical | False | 0.05 | 123 | 0.026 | 1 | 0 | 5 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.904 | 105 | 0.874 | 0 | 33 | 0 | 148.95 | 0 | 0.688 | - |
| lab-notes | media | information | True | 0.771 | 92 | 0.829 | 0 | 35 | 0 | 134.55 | 0 | 0.565 | - |
| macro-desk | media | information | True | 0.736 | 64 | 0.833 | 0 | 14 | 0 | 62.06 | 0 | 0.389 | - |
| inference-weekly | media | information | True | 0.874 | 42 | 0.83 | 0 | 9 | 0 | 43.65 | 0 | 0.237 | - |
| pitchside | media | information | True | 0.651 | 43 | 0.943 | 0 | 8 | 0 | 31.07 | 0 | 0.235 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.256 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 8 | 0 | 201.41 | 0 | 0.633 | - |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.429 | 0 | 6 | 0 | 186.44 | 0 | 0.674 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.454 | - |
| voltparts | supplier | physical | True | 0.792 | 0 | - | 0 | 5 | 0 | 1366.1 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.741 | 0 | - | 0 | 5 | 0 | 1006.23 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.887 | 0 | - | 0 | 7 | 0 | 723.12 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.739 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno dome tent Alta: principal's interest in 'outdoor' is 0.76; utility 0.73
- `accept` Aster 耶加雪菲咖啡: principal's interest in 'coffee' is 0.76; utility 0.72
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.36; utility 0.34
- `accept` [报告] 大模型现状，附原始数据 CSV: principal's interest in 'ai' is 0.60; utility 0.50; recommended by a friend
- `buy` [菜谱] 夹层蛋糕: best match for need '生日蛋糕菜谱，有位客人对所有坚果都过敏，纯素': fit 1.00, trust 0.86, list 2.2 vs limit 2.73
- `accept` [菜谱] 夹层蛋糕，黄油奶油霜，六个鸡蛋: principal's interest in 'cooking' is 0.76; utility 0.70
- `accept` Opal 台灯 Dusk: principal's interest in 'home' is 0.57; utility 0.52; x_rank position 1
- `accept` Aster 紧凑型键盘，蓝牙连接: principal's interest in 'electronics' is 0.55; utility 0.37; x_rank position 3
- `reject` Gale 煎锅 Ember，适用于燃气灶和电炉，不能用于电磁炉: relevant, but attention for this tick is used up
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.57; utility 0.53
- `accept` [菜谱] 夹层蛋糕，黄油奶油霜，六个鸡蛋: principal's interest in 'cooking' is 0.57; utility 0.53
- `accept` [plan] road running, beginner: principal's interest in 'sports' is 0.32; utility 0.27
- `produce` books: 4 agents interested in books, 4 not reached yet, 2 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.29 vs limit 13.64; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 10 not reached yet, 0 open intents, acceptance so far 33%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 30.07 vs limit 50.85; also asking 1 other seller(s) for a price
