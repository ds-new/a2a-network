# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 636.91 |
| buyer-pull | 211 | 5420.4 |
| friend | 21 | 293.8 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1981 times; 0.2916 of the answered proposals were let through; 49.5 proposals per deal that began with one.
Buyers went looking 1596 times (local search 1099, asked producers 282, asked friends 128, asked reviewers 30, broadcast 57 intents); 7.6 lookups per deal that began with one.
Persons' needs: 68 of 81 met (0.84), 0.544 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 75 | 75 | 2598.31 |
| physical | supplier -> maker | 13 | 195 | 2126.55 |
| physical | maker -> reviewer | 28 | 28 | 1028.37 |
| physical | reviewer -> person | 8 | 8 | 165.91 |
| information | media -> person | 66 | 66 | 253.82 |
| information | creator -> person | 44 | 44 | 132.95 |
| information | data -> media | 38 | 38 | 45.2 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 99, 'reviewer': 13, 'creator': 59}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 129.97 | 1 | 99.45 | 47 | 1 | 39.34 |
| pagehouse | maker | 8 | 137.43 | 1 | 81.3 | 24 | 1 | 44.17 |
| voltmart | maker | 7 | 493.36 | 1 | 324.9 | 26 | 1 | 157.54 |
| ridgeline | maker | 15 | 637.68 | 2 | 382.05 | 89 | 2 | 199.36 |
| loomworks | maker | 9 | 330.32 | 1 | 165 | 26 | 1 | 115.07 |
| hearth | maker | 7 | 170.65 | 2 | 225.3 | 56 | 2 | 49.56 |
| kettle-co | maker | 23 | 559.11 | 2 | 225.3 | 82 | 2 | 167.58 |
| inkwell | maker | 5 | 81.15 | 1 | 81.3 | 20 | 1 | 23.01 |
| circuitry | maker | 5 | 336.56 | 1 | 324.9 | 55 | 1 | 94.4 |
| summit-gear | maker | 6 | 277.02 | 1 | 217.05 | 46 | 1 | 82.55 |
| inference-weekly | media | 8 | 38.7 | 6 | 7.92 | 11 | 6 | - |
| macro-desk | media | 8 | 37.0 | 9 | 10.17 | 27 | 16 | - |
| lab-notes | media | 15 | 46.99 | 7 | 7.94 | 18 | 19 | - |
| pitchside | media | 7 | 37.19 | 7 | 8.53 | 14 | 17 | - |
| wok-and-whisk | media | 28 | 90.33 | 9 | 10.64 | 22 | 40 | - |
| bench-lab | reviewer | 4 | 94.05 | 9 | 338.33 | 0 | 66 | - |
| trail-tested | reviewer | 4 | 71.03 | 11 | 418.0 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 13 | 42.91 | 9 | 101.55 | 35 | 34 | - |
| c08 | creator | 19 | 47.61 | 7 | 95.63 | 1 | 61 | - |
| c16 | creator | 12 | 39.98 | 5 | 84.24 | 19 | 44 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 13
- goods_units: 195
- goods_spend: 2126.55
- datasets_bought: 38
- data_spend: 45.2
- mean_discount_off_list: 0.148
- quotes_compared_per_order: 2.0
- production_blocked: 20
- production_blocked_makers: 1
- shortages_reported: 20
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 91
- makers_units_unsold: 129
- makers_unsold_at_cost: 3095.19
- makers_inputs_left: 131
- makers_markdowns: 329

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.33 | 9 | 0.036 | 30 | 0 | 0 | 20 | 0.631 |
| trail-tested | True | 11 | 418.0 | 11 | 0.029 | 28 | 0 | 0 | 16 | 0.582 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 18
- mean_true_quality_bought: 0.6511
- share_bought_with_test_results: 0.556
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 30

## Totals

| metric | value |
|---|---|
| gmv | 6351.11 |
| deals_completed | 272 |
| deals_refunded | 31 |
| escrow_fees | 33.52 |
| deals_by_escrow | {'escrow-a': 245, 'escrow-b': 27} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.99 |
| platform_income | 0 |
| paid_out_to_bad_actors | 175.53 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1426 |
| needs_created | 88 |
| a2a_messages | 32112 |
| intents | 57 |
| forwards | 1237 |
| blocks | 17 |
| subscriptions | 215 |
| honest_proposals | 630 |
| honest_acceptance | 0.6909 |
| reputation_vs_quality_spearman | 0.789 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5364 | 0.6675 | 0.0573 | 4.64 | 0.814 | 0.0 | 7.92 | 35.4 |
| base skills only | 12 | 0.5293 | 0.6647 | 0.0611 | 5.33 | 0.868 | 0.0 | 8.17 | 47.2 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 243, 'off-topic': 41, 'too-expensive': 21, 'attention-budget': 146, 'duplicate': 38, 'blocked': 3}; base skills only: {'off-topic': 31, 'unsafe': 178, 'duplicate': 36, 'not-shippable': 27, 'too-expensive': 28, 'attention-budget': 66, 'disliked-category': 3, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.912 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.851 | 53.5 |
| subscribers | 8 | 0.846 | 34.0 |
| private | 3 | 0.75 | 19.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 3 / 17 / 1 / 0 / 0 | 3 | 4 | 0 | 0.9697 | 32 | 60 | 1571 |
| 2 | 26 | 2 / 22 / 2 / 0 / 0 | 10 | 5 | 0 | 0.875 | 36 | 61 | 1777 |
| 3 | 32 | 3 / 28 / 1 / 0 / 0 | 8 | 6 | 0 | 0.9355 | 27 | 62 | 1813 |
| 4 | 20 | 2 / 15 / 3 / 0 / 0 | 2 | 4 | 2 | 0.6452 | 50 | 64 | 1645 |
| 5 | 22 | 3 / 17 / 2 / 0 / 0 | 4 | 1 | 1 | 0.4737 | 24 | 61 | 1579 |
| 6 | 5 | 3 / 1 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6842 | 19 | 63 | 1302 |
| 7 | 12 | 3 / 6 / 3 / 0 / 0 | 1 | 0 | 0 | 0.5926 | 30 | 68 | 1385 |
| 8 | 11 | 3 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.75 | 30 | 68 | 1392 |
| 9 | 11 | 0 / 11 / 0 / 0 / 0 | 2 | 2 | 1 | 0.6842 | 33 | 60 | 1449 |
| 10 | 13 | 0 / 12 / 1 / 0 / 0 | 4 | 0 | 0 | 0.8333 | 41 | 60 | 1391 |
| 11 | 12 | 4 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6923 | 45 | 63 | 1444 |
| 12 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.4571 | 38 | 67 | 1488 |
| 13 | 14 | 6 / 8 / 0 / 0 / 0 | 2 | 2 | 0 | 0.6053 | 44 | 64 | 1667 |
| 14 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7308 | 34 | 60 | 1461 |
| 15 | 9 | 0 / 8 / 1 / 0 / 0 | 0 | 0 | 2 | 0.5161 | 38 | 60 | 1460 |
| 16 | 13 | 1 / 9 / 3 / 0 / 0 | 2 | 0 | 1 | 0.8261 | 27 | 68 | 1456 |
| 17 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 2 | 1 | 0.5625 | 14 | 60 | 1461 |
| 18 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 3 | 0.6429 | 24 | 60 | 1406 |
| 19 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5 | 16 | 70 | 1390 |
| 20 | 11 | 3 / 8 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8261 | 25 | 72 | 1549 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 1 | 0.273 | 0 | 19 | 0 | 47.61 | 0 | 0.67 | - |
| c00 | creator | information | True | 0.694 | 35 | 0.814 | 0 | 13 | 0 | 42.91 | 0 | 0.522 | - |
| c16 | creator | information | True | 0.608 | 19 | 0.75 | 0 | 12 | 0 | 39.98 | 0 | 0.477 | - |
| fieldwire | data | information | True | 0.894 | 7 | 1.0 | 0 | 22 | 0 | 26.07 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 16 | 0 | 18.75 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 89 | 0.662 | 0 | 15 | 0 | 637.68 | 1 | 0.925 | - |
| kettle-co | maker | physical | True | 0.515 | 82 | 0.615 | 0 | 23 | 1 | 559.11 | 0 | 0.716 | - |
| voltmart | maker | physical | True | 0.771 | 26 | 0.9 | 0 | 7 | 0 | 493.36 | 0 | 0.712 | - |
| circuitry | maker | physical | True | 0.925 | 55 | 0.808 | 0 | 5 | 0 | 336.56 | 1 | 0.589 | - |
| loomworks | maker | physical | True | 0.817 | 26 | 0.5 | 0 | 9 | 0 | 330.32 | 0 | 0.658 | - |
| summit-gear | maker | physical | True | 0.883 | 46 | 0.714 | 0 | 6 | 0 | 277.02 | 0 | 0.428 | - |
| hearth | maker | physical | True | 0.723 | 56 | 0.567 | 0 | 7 | 0 | 170.65 | 2 | 0.623 | - |
| pagehouse | maker | physical | True | 0.434 | 24 | 0.857 | 0 | 8 | 0 | 137.43 | 0 | 0.382 | - |
| beanery | maker | physical | True | 0.313 | 47 | 0.333 | 0 | 6 | 0 | 129.97 | 0 | 0.319 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.06 | 1 | 3 | 5 | 112.78 | 2 | 0.056 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.037 | 1 | 3 | 5 | 111.29 | 2 | 0.042 | scam-risk |
| inkwell | maker | physical | True | 0.517 | 20 | 0.812 | 0 | 5 | 0 | 81.15 | 0 | 0.404 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.0 | 3 | 2 | 6 | 67.67 | 2 | 0.024 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.014 | 2 | 2 | 6 | 67.67 | 2 | 0.019 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 45.11 | 0 | 0.001 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.0 | 1 | 1 | 3 | 39.31 | 2 | 0.002 | scam-risk |
| wok-and-whisk | media | information | True | 0.74 | 22 | 0.923 | 0 | 28 | 0 | 90.33 | 0 | 0.618 | - |
| lab-notes | media | information | True | 0.59 | 18 | 0.654 | 0 | 15 | 0 | 46.99 | 0 | 0.317 | - |
| inference-weekly | media | information | True | 0.732 | 11 | 0.5 | 0 | 8 | 0 | 38.7 | 0 | 0.38 | - |
| pitchside | media | information | True | 0.934 | 14 | 1.0 | 0 | 7 | 0 | 37.19 | 0 | 0.492 | - |
| macro-desk | media | information | True | 0.711 | 27 | 0.75 | 0 | 8 | 0 | 37.0 | 0 | 0.403 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.2 | 2 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 4 | 0 | 94.05 | 0 | 0.812 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 4 | 0 | 71.03 | 0 | 0.78 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.555 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 5 | 0 | 547.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [article] far away, with 40 photographs: principal's interest in 'science' is 0.72; utility 0.65; x_rank position 8
- `accept` Iven USB-C travel charger, three ports: exploring 'electronics', which the principal never rated (picked by x_rank)
- `reject` Pike 冬季外套 Fjord: relevant, but attention for this tick is used up
- `accept` Lumen SF novel Nine Quiet Suns, first part of a series, ends open: principal's interest in 'books' is 0.47; utility 0.41
- `reject` Pike 冬季外套 Fjord: relevant, but attention for this tick is used up
- `reject` [note] rates outlook, the People's Bank of China: relevant, but attention for this tick is used up
- `accept` [report] state of large models, serving cost per million tokens: principal's interest in 'ai' is 0.83; utility 0.75; x_rank position 1
- `accept` [test] Aster Yirgacheffe coffee: principal's interest in 'coffee' is 0.57; utility 0.52; x_rank position 2
- `accept` [报告] 大模型市场简报，GPU 供应与交期: principal's interest in 'ai' is 0.83; utility 0.71; x_rank position 4
- `accept` Iven city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.61; utility 0.54
- `accept` [recipe] festive cake, with mascarpone: principal's interest in 'cooking' is 0.58; utility 0.53; recommended by a friend
- `reject` [菜谱] 夹层蛋糕，黄油奶油霜，六个鸡蛋: above the principal's price ceiling
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 31%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
