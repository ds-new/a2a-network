# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 33 | 640.98 |
| buyer-pull | 192 | 5502.83 |
| friend | 25 | 292.59 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1892 times; 0.3328 of the answered proposals were let through; 57.3 proposals per deal that began with one.
Buyers went looking 1680 times (local search 1121, asked producers 313, asked friends 150, asked reviewers 34, broadcast 62 intents); 8.8 lookups per deal that began with one.
Persons' needs: 70 of 85 met (0.824), 0.586 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2543.48 |
| physical | supplier -> maker | 14 | 210 | 2311.35 |
| physical | maker -> reviewer | 24 | 24 | 988.34 |
| physical | reviewer -> person | 10 | 10 | 228.21 |
| information | media -> person | 49 | 49 | 198.73 |
| information | creator -> person | 45 | 45 | 126.01 |
| information | data -> media | 35 | 35 | 40.28 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 147, 'reviewer': 9, 'creator': 14}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 216.35 | 1 | 102.75 | 73 | 1 | 70.1 |
| pagehouse | maker | 13 | 215.03 | 2 | 159.0 | 71 | 2 | 66.83 |
| voltmart | maker | 8 | 549.46 | 1 | 328.2 | 33 | 1 | 179.06 |
| ridgeline | maker | 8 | 373.57 | 2 | 417.45 | 28 | 2 | 128.06 |
| loomworks | maker | 4 | 147.34 | 1 | 177.3 | 17 | 1 | 50.02 |
| hearth | maker | 12 | 274.64 | 2 | 239.4 | 79 | 2 | 67.06 |
| kettle-co | maker | 5 | 135.04 | 2 | 239.4 | 21 | 2 | 50.34 |
| inkwell | maker | 7 | 115.23 | 1 | 79.5 | 16 | 1 | 33.13 |
| circuitry | maker | 10 | 690.3 | 1 | 328.2 | 45 | 1 | 205.54 |
| summit-gear | maker | 9 | 387.12 | 1 | 240.15 | 20 | 1 | 100.07 |
| inference-weekly | media | 2 | 8.49 | 5 | 5.75 | 23 | 20 | - |
| macro-desk | media | 4 | 18.26 | 6 | 6.44 | 23 | 16 | - |
| lab-notes | media | 8 | 32.85 | 9 | 10.59 | 33 | 30 | - |
| pitchside | media | 4 | 15.94 | 7 | 8.06 | 26 | 13 | - |
| wok-and-whisk | media | 31 | 120.03 | 8 | 9.44 | 29 | 41 | - |
| bench-lab | reviewer | 6 | 145.11 | 10 | 426.49 | 0 | 68 | - |
| trail-tested | reviewer | 4 | 81.78 | 8 | 357.82 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 12 | 28.8 | 4 | 165.23 | 1 | 82 | - |
| c08 | creator | 22 | 62.22 | 8 | 191.18 | 2 | 66 | - |
| c16 | creator | 11 | 30.87 | 7 | 100.94 | 4 | 71 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 14
- goods_units: 210
- goods_spend: 2311.35
- datasets_bought: 35
- data_spend: 40.28
- mean_discount_off_list: 0.1678
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 0
- shortages_reported: 25
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 87
- makers_units_unsold: 133
- makers_unsold_at_cost: 3081.95
- makers_inputs_left: 146
- makers_markdowns: 247

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 426.49 | 10 | 0.036 | 34 | 0 | 0 | 21 | 0.616 |
| trail-tested | True | 8 | 357.82 | 8 | 0.021 | 34 | 0 | 0 | 16 | 0.564 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.5816
- share_bought_with_test_results: 0.615
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 6436.4 |
| deals_completed | 250 |
| deals_refunded | 27 |
| escrow_fees | 33.72 |
| deals_by_escrow | {'escrow-a': 217, 'escrow-b': 33} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.39 |
| platform_income | 0 |
| paid_out_to_bad_actors | 202.18 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1238 |
| needs_created | 92 |
| a2a_messages | 31310 |
| intents | 62 |
| forwards | 1175 |
| blocks | 15 |
| subscriptions | 213 |
| honest_proposals | 557 |
| honest_acceptance | 0.8048 |
| reputation_vs_quality_spearman | 0.737 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5151 | 0.637 | 0.0399 | 4.27 | 0.804 | 0.0 | 7.58 | 37.56 |
| base skills only | 12 | 0.4978 | 0.6619 | 0.0717 | 5.26 | 0.846 | 0.0 | 7.17 | 22.41 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 6, 'unsafe': 155, 'blocked': 6, 'attention-budget': 122, 'too-expensive': 13, 'duplicate': 27}; base skills only: {'off-topic': 41, 'unsafe': 149, 'not-shippable': 18, 'attention-budget': 46, 'duplicate': 25, 'too-expensive': 5, 'blocked': 3, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.902 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.814 | 49.5 |
| subscribers | 8 | 0.857 | 39.4 |
| private | 3 | 0.786 | 25.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.9 | 2 | 60 | 2003 |
| 1 | 18 | 3 / 12 / 3 / 0 / 0 | 3 | 4 | 0 | 0.9259 | 26 | 60 | 1486 |
| 2 | 21 | 5 / 16 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 25 | 60 | 1545 |
| 3 | 21 | 3 / 17 / 1 / 0 / 0 | 5 | 4 | 0 | 0.8462 | 22 | 62 | 1548 |
| 4 | 20 | 2 / 17 / 1 / 0 / 0 | 5 | 4 | 0 | 0.84 | 23 | 64 | 1615 |
| 5 | 11 | 2 / 9 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8182 | 31 | 60 | 1492 |
| 6 | 17 | 2 / 14 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7778 | 21 | 66 | 1467 |
| 7 | 11 | 2 / 8 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7037 | 36 | 62 | 1348 |
| 8 | 15 | 0 / 13 / 2 / 0 / 0 | 5 | 0 | 1 | 0.875 | 29 | 64 | 1392 |
| 9 | 13 | 1 / 11 / 1 / 0 / 0 | 2 | 2 | 0 | 0.7727 | 34 | 60 | 1475 |
| 10 | 5 | 0 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 0.64 | 33 | 62 | 1328 |
| 11 | 15 | 1 / 11 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8333 | 47 | 61 | 1529 |
| 12 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7619 | 21 | 67 | 1441 |
| 13 | 12 | 1 / 10 / 1 / 0 / 0 | 0 | 2 | 1 | 0.8125 | 28 | 60 | 1541 |
| 14 | 4 | 2 / 2 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5833 | 29 | 60 | 1438 |
| 15 | 10 | 0 / 6 / 4 / 0 / 0 | 1 | 0 | 1 | 0.75 | 22 | 61 | 1443 |
| 16 | 11 | 3 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 0.76 | 30 | 71 | 1475 |
| 17 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 2 | 2 | 0.7308 | 30 | 60 | 1445 |
| 18 | 7 | 1 / 6 / 0 / 0 / 0 | 3 | 0 | 3 | 1.0 | 19 | 60 | 1382 |
| 19 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 0 | 3 | 0.875 | 21 | 72 | 1453 |
| 20 | 5 | 0 / 3 / 2 / 0 / 0 | 2 | 0 | 2 | 0.8235 | 28 | 76 | 1464 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 2 | 1.0 | 0 | 22 | 0 | 62.22 | 0 | 0.78 | - |
| c16 | creator | information | True | 0.869 | 4 | 1.0 | 0 | 11 | 0 | 30.87 | 0 | 0.73 | - |
| c00 | creator | information | True | 0.624 | 1 | 0.0 | 0 | 12 | 0 | 28.8 | 0 | 0.692 | - |
| fieldwire | data | information | True | 0.649 | 7 | 1.0 | 0 | 18 | 0 | 20.29 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 6 | 1.0 | 0 | 17 | 0 | 19.64 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 45 | 0.727 | 2 | 10 | 2 | 690.3 | 0 | 0.408 | - |
| voltmart | maker | physical | True | 0.42 | 33 | 0.615 | 0 | 8 | 1 | 549.46 | 0 | 0.566 | - |
| summit-gear | maker | physical | True | 0.764 | 20 | 0.72 | 0 | 9 | 0 | 387.12 | 0 | 0.52 | - |
| ridgeline | maker | physical | True | 0.302 | 28 | 0.864 | 0 | 8 | 1 | 373.57 | 0 | 0.422 | - |
| hearth | maker | physical | True | 0.907 | 79 | 0.933 | 0 | 12 | 0 | 274.64 | 0 | 0.757 | - |
| beanery | maker | physical | True | 0.824 | 73 | 0.825 | 0 | 10 | 0 | 216.35 | 0 | 0.888 | - |
| pagehouse | maker | physical | True | 0.634 | 71 | 0.842 | 0 | 13 | 0 | 215.03 | 0 | 0.58 | - |
| loomworks | maker | physical | True | 0.872 | 17 | 0.818 | 0 | 4 | 0 | 147.34 | 0 | 0.585 | - |
| kettle-co | maker | physical | True | 0.707 | 21 | 0.5 | 0 | 5 | 0 | 135.04 | 0 | 0.591 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.04 | 0 | 4 | 4 | 134.43 | 2 | 0.111 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 16 | 0.632 | 0 | 7 | 0 | 115.23 | 0 | 0.474 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.048 | 2 | 3 | 6 | 112.78 | 2 | 0.046 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.049 | 0 | 3 | 5 | 110.81 | 2 | 0.05 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.007 | 3 | 1 | 3 | 45.11 | 2 | 0.011 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.007 | 4 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 0 | 0 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.658 | 29 | 0.896 | 0 | 31 | 0 | 120.03 | 0 | 0.929 | - |
| lab-notes | media | information | True | 0.67 | 33 | 0.857 | 0 | 8 | 0 | 32.85 | 0 | 0.476 | - |
| macro-desk | media | information | True | 0.668 | 23 | 0.852 | 0 | 4 | 0 | 18.26 | 0 | 0.11 | - |
| pitchside | media | information | True | 0.7 | 26 | 0.821 | 0 | 4 | 0 | 15.94 | 0 | 0.29 | - |
| inference-weekly | media | information | True | 0.74 | 23 | 0.8 | 0 | 2 | 0 | 8.49 | 0 | 0.218 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.4 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.727 | 0 | 6 | 0 | 145.11 | 0 | 0.865 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 81.78 | 0 | 0.835 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.457 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 7 | 0 | 1068.02 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 4 | 0 | 925.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 3 | 0 | 306.72 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] LLM market brief, first quarter of 2026: principal's interest in 'ai' is 0.54; utility 0.45; x_rank position 4
- `accept` [报告] 大模型现状，2024 年数据: principal's interest in 'ai' is 0.54; utility 0.53; recommended by a friend; x_rank position 5
- `accept` Kite breakfast coffee: principal's interest in 'coffee' is 0.55; utility 0.51; x_rank position 6
- `accept` Iven 固态硬盘 Nimbus，全新，两年质保: principal's interest in 'electronics' is 0.56; utility 0.48
- `accept` Opal solid state drive Nimbus: principal's interest in 'electronics' is 0.56; utility 0.42
- `accept` [report] LLM market brief: exploring 'ai', which the principal never rated
- `accept` Aster breakfast coffee, 1 kg bag: principal's interest in 'coffee' is 0.60; utility 0.57
- `accept` [guide] a long weekend, for December to February: principal's interest in 'travel' is 0.77; utility 0.73
- `accept` Kite breakfast coffee: principal's interest in 'coffee' is 0.54; utility 0.51
- `accept` Marl SF novel Nine Quiet Suns, paperback: principal's interest in 'books' is 0.70; utility 0.63
- `accept` Aster trail runner Moss, EU 42: exploring 'outdoor', which the principal never rated
- `reject` Kite house blend coffee: relevant, but attention for this tick is used up
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 84%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.07 vs limit 22.97; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
