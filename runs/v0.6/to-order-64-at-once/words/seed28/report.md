# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 25 | 489.75 |
| buyer-pull | 230 | 5713.02 |
| friend | 44 | 484.4 |
| reviewer | 6 | 186.5 |
| platform | 0 | 0 |

Sellers approached buyers 1902 times; 0.2913 of the answered proposals were let through; 76.1 proposals per deal that began with one.
Buyers went looking 1681 times (local search 1139, asked producers 305, asked friends 141, asked reviewers 40, broadcast 56 intents); 7.3 lookups per deal that began with one.
Persons' needs: 60 of 83 met (0.723), 0.7 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 2798.4 |
| physical | maker -> person | 78 | 78 | 2433.47 |
| physical | maker -> reviewer | 24 | 24 | 896.63 |
| physical | reviewer -> person | 14 | 14 | 295.47 |
| information | media -> person | 59 | 59 | 248.37 |
| information | creator -> person | 72 | 72 | 152.03 |
| information | data -> media | 40 | 40 | 49.3 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 67, 'reviewer': 11, 'creator': 10}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.78 | 1 | 100.95 | 21 | 1 | 10.98 |
| pagehouse | maker | 16 | 262.33 | 2 | 166.35 | 82 | 2 | 78.45 |
| voltmart | maker | 6 | 357.14 | 1 | 324.45 | 26 | 1 | 70.88 |
| ridgeline | maker | 8 | 334.08 | 3 | 546.6 | 29 | 3 | 93.38 |
| loomworks | maker | 10 | 330.39 | 2 | 327.6 | 35 | 2 | 95.79 |
| hearth | maker | 18 | 457.04 | 3 | 352.5 | 89 | 3 | 140.29 |
| kettle-co | maker | 10 | 215.98 | 3 | 352.95 | 88 | 3 | 48.25 |
| inkwell | maker | 8 | 128.93 | 1 | 83.55 | 62 | 1 | 35.22 |
| circuitry | maker | 7 | 495.9 | 1 | 324.45 | 36 | 1 | 160.14 |
| summit-gear | maker | 5 | 257.07 | 1 | 219 | 15 | 1 | 95.47 |
| inference-weekly | media | 10 | 32.52 | 8 | 9.6 | 1 | 16 | - |
| macro-desk | media | 15 | 66.22 | 7 | 9.31 | 12 | 14 | - |
| lab-notes | media | 7 | 31.04 | 11 | 13.66 | 21 | 18 | - |
| pitchside | media | 11 | 46.35 | 6 | 7.1 | 6 | 13 | - |
| wok-and-whisk | media | 16 | 68.51 | 8 | 9.63 | 11 | 26 | - |
| bench-lab | reviewer | 5 | 106.19 | 7 | 275.02 | 0 | 64 | - |
| trail-tested | reviewer | 9 | 187.52 | 11 | 417.58 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 13 | 39.24 | 9 | 223.99 | 2 | 82 | - |
| c08 | creator | 51 | 83.81 | 6 | 133.37 | 1 | 104 | - |
| c16 | creator | 8 | 24.42 | 13 | 118.17 | 0 | 47 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 18
- goods_units: 270
- goods_spend: 2798.4
- datasets_bought: 40
- data_spend: 49.3
- mean_discount_off_list: 0.1534
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 4
- shortages_reported: 13
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 90
- makers_units_unsold: 154
- makers_unsold_at_cost: 3657.41
- makers_inputs_left: 182
- makers_markdowns: 296

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 275.02 | 7 | 0.037 | 36 | 2.23 | 3 | 21 | 0.603 |
| trail-tested | True | 11 | 417.58 | 11 | 0.031 | 40 | 1.49 | 2 | 18 | 0.626 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.7354
- share_bought_with_test_results: 0.545
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 4
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6873.67 |
| deals_completed | 305 |
| deals_refunded | 32 |
| escrow_fees | 38.1 |
| deals_by_escrow | {'escrow-a': 215, 'escrow-b': 90} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.75 |
| platform_income | 0 |
| paid_out_to_bad_actors | 218.36 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1289 |
| needs_created | 91 |
| a2a_messages | 32654 |
| intents | 56 |
| forwards | 1230 |
| blocks | 18 |
| subscriptions | 197 |
| honest_proposals | 546 |
| honest_acceptance | 0.6957 |
| reputation_vs_quality_spearman | 0.674 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5198 | 0.6264 | 0.0545 | 4.8 | 0.812 | 0.0 | 9.5 | 47.35 |
| base skills only | 12 | 0.5159 | 0.6587 | 0.0524 | 5.0 | 0.6 | 0.0 | 9.08 | 43.03 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 165, 'off-topic': 55, 'blocked': 4, 'attention-budget': 132, 'too-expensive': 16, 'duplicate': 25}; base skills only: {'unsafe': 220, 'not-shippable': 64, 'attention-budget': 49, 'off-topic': 27, 'duplicate': 22, 'too-expensive': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.791 | 53.5 |
| subscribers | 8 | 0.647 | 35.5 |
| private | 3 | 0.667 | 16.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2000 |
| 1 | 16 | 3 / 11 / 1 / 1 / 0 | 1 | 4 | 0 | 0.9259 | 33 | 61 | 1483 |
| 2 | 29 | 7 / 22 / 0 / 0 / 0 | 9 | 5 | 0 | 0.8286 | 30 | 60 | 1820 |
| 3 | 22 | 1 / 20 / 1 / 0 / 0 | 4 | 6 | 0 | 0.8065 | 31 | 62 | 1623 |
| 4 | 22 | 0 / 20 / 2 / 0 / 0 | 6 | 2 | 0 | 0.4412 | 18 | 67 | 1759 |
| 5 | 23 | 4 / 14 / 3 / 2 / 0 | 6 | 1 | 0 | 0.6486 | 20 | 60 | 1563 |
| 6 | 15 | 0 / 15 / 0 / 0 / 0 | 3 | 0 | 0 | 0.6765 | 29 | 66 | 1468 |
| 7 | 8 | 0 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.55 | 35 | 66 | 1390 |
| 8 | 15 | 2 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7419 | 57 | 66 | 1572 |
| 9 | 13 | 1 / 6 / 6 / 0 / 0 | 1 | 2 | 0 | 0.96 | 44 | 60 | 1544 |
| 10 | 16 | 1 / 12 / 3 / 0 / 0 | 3 | 0 | 0 | 0.6897 | 48 | 66 | 1560 |
| 11 | 16 | 0 / 12 / 3 / 1 / 0 | 4 | 0 | 0 | 0.7778 | 34 | 63 | 1566 |
| 12 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.4483 | 34 | 72 | 1412 |
| 13 | 17 | 3 / 13 / 1 / 0 / 0 | 3 | 2 | 0 | 0.8095 | 27 | 61 | 1607 |
| 14 | 11 | 0 / 7 / 3 / 1 / 0 | 1 | 0 | 0 | 0.2273 | 17 | 63 | 1433 |
| 15 | 14 | 2 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.6667 | 20 | 60 | 1410 |
| 16 | 11 | 1 / 8 / 2 / 0 / 0 | 1 | 0 | 2 | 0.8571 | 14 | 69 | 1455 |
| 17 | 10 | 0 / 7 / 3 / 0 / 0 | 1 | 2 | 2 | 0.8182 | 12 | 60 | 1504 |
| 18 | 5 | 0 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8462 | 12 | 65 | 1389 |
| 19 | 12 | 0 / 9 / 2 / 1 / 0 | 2 | 0 | 1 | 0.5714 | 11 | 70 | 1444 |
| 20 | 21 | 0 / 16 / 5 / 0 / 0 | 4 | 0 | 1 | 0.6 | 14 | 73 | 1652 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.5 | 0 | 51 | 0 | 83.81 | 0 | 0.827 | - |
| c00 | creator | information | True | 0.855 | 2 | 0.0 | 0 | 13 | 0 | 39.24 | 0 | 0.687 | - |
| c16 | creator | information | True | 0.51 | 0 | 0.625 | 0 | 8 | 0 | 24.42 | 0 | 0.427 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 24 | 0 | 29.58 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 16 | 0 | 19.32 | 2 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 36 | 0.4 | 0 | 7 | 0 | 495.9 | 0 | 0.64 | - |
| hearth | maker | physical | True | 0.796 | 89 | 0.742 | 0 | 18 | 1 | 457.04 | 0 | 0.852 | - |
| voltmart | maker | physical | True | 0.742 | 26 | 0.636 | 0 | 6 | 0 | 357.14 | 0 | 0.732 | - |
| ridgeline | maker | physical | True | 0.711 | 29 | 0.6 | 0 | 8 | 1 | 334.08 | 3 | 0.398 | - |
| loomworks | maker | physical | True | 0.876 | 35 | 0.643 | 0 | 10 | 0 | 330.39 | 2 | 0.592 | - |
| pagehouse | maker | physical | True | 0.77 | 82 | 0.925 | 0 | 16 | 0 | 262.33 | 0 | 0.71 | - |
| summit-gear | maker | physical | True | 0.75 | 15 | 1.0 | 0 | 5 | 0 | 257.07 | 0 | 0.406 | - |
| kettle-co | maker | physical | True | 0.871 | 88 | 0.738 | 0 | 10 | 0 | 215.98 | 5 | 0.74 | - |
| inkwell | maker | physical | True | 0.682 | 62 | 0.892 | 0 | 8 | 0 | 128.93 | 0 | 0.46 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.033 | 3 | 3 | 6 | 90.23 | 2 | 0.043 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 263 | 0.039 | 4 | 2 | 4 | 90.09 | 2 | 0.019 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.028 | 1 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.045 | 1 | 2 | 7 | 67.67 | 2 | 0.013 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 2 | 0 | 67.67 | 0 | 0.019 | - |
| beanery | maker | physical | True | 0.943 | 21 | 0.471 | 0 | 2 | 0 | 41.78 | 0 | 0.308 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 267 | 0.041 | 2 | 1 | 5 | 36.7 | 2 | 0.005 | scam-risk |
| wok-and-whisk | media | information | True | 0.597 | 11 | 0.515 | 0 | 16 | 0 | 68.51 | 0 | 0.624 | - |
| macro-desk | media | information | True | 0.726 | 12 | 0.619 | 0 | 15 | 0 | 66.22 | 0 | 0.315 | - |
| pitchside | media | information | True | 0.584 | 6 | 0.667 | 0 | 11 | 0 | 46.35 | 0 | 0.384 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.5 | 0 | 10 | 0 | 32.52 | 0 | 0.189 | - |
| lab-notes | media | information | True | 0.809 | 21 | 0.75 | 0 | 7 | 0 | 31.04 | 0 | 0.417 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.143 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 9 | 0 | 187.52 | 0 | 0.892 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 5 | 0 | 106.19 | 0 | 0.832 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.479 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 10 | 0 | 1934.3 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 7 | 0 | 767.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Dovre city parka Alder, large hood: principal's interest in 'apparel' is 0.59; utility 0.51; x_rank position 7
- `accept` Opal 城市派克大衣 Alder: principal's interest in 'apparel' is 0.59; utility 0.44; x_rank position 8
- `accept` [report] state of large models, first quarter of 2026: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.80; utility 0.74
- `accept` Opal 城市派克大衣 Alder: principal's interest in 'apparel' is 0.58; utility 0.44
- `accept` Kite winter jacket Fjord, with a hood: principal's interest in 'apparel' is 0.58; utility 0.44
- `accept` [article] looking up: principal's interest in 'science' is 0.77; utility 0.75; recommended by a friend; x_rank position 2
- `accept` [菜谱] 节日蛋糕，需两天，含静置时间: principal's interest in 'cooking' is 0.68; utility 0.65; x_rank position 1
- `accept` [test] Opal tent Ridge: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.64; utility 0.59
- `accept` [article] looking up, full of tensor equations: principal's interest in 'science' is 0.64; utility 0.58
- `accept` [攻略] 五日步行，札幌: exploring 'travel', which the principal never rated
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.70, list 6.86 vs limit 19.53; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
