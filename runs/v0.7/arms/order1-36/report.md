# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 753.95 |
| buyer-pull | 185 | 5566.28 |
| friend | 30 | 415.59 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1865 times; 0.3078 of the answered proposals were let through; 49.1 proposals per deal that began with one.
Buyers went looking 1682 times (local search 1123, asked producers 312, asked friends 147, asked reviewers 36, broadcast 64 intents); 9.1 lookups per deal that began with one.
Persons' needs: 73 of 88 met (0.83), 0.603 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 74 | 74 | 2647.69 |
| physical | supplier -> maker | 14 | 210 | 2560.05 |
| physical | maker -> reviewer | 22 | 22 | 920.33 |
| physical | reviewer -> person | 10 | 10 | 228.21 |
| information | media -> person | 56 | 56 | 218.76 |
| information | creator -> person | 44 | 44 | 122.53 |
| information | data -> media | 33 | 33 | 38.25 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 133, 'reviewer': 8, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 12 | 258.56 | 1 | 102.75 | 65 | 1 | 83.06 |
| pagehouse | maker | 11 | 189.08 | 1 | 79.5 | 66 | 1 | 62.48 |
| voltmart | maker | 7 | 485.12 | 1 | 328.2 | 38 | 1 | 143.74 |
| ridgeline | maker | 6 | 283.81 | 2 | 417.45 | 27 | 2 | 104.3 |
| loomworks | maker | 3 | 119.55 | 1 | 177.3 | 15 | 1 | 45.3 |
| hearth | maker | 13 | 287.67 | 2 | 239.4 | 71 | 2 | 63.46 |
| kettle-co | maker | 6 | 158.54 | 2 | 239.4 | 20 | 2 | 55.98 |
| inkwell | maker | 6 | 103.27 | 1 | 79.5 | 17 | 1 | 33.27 |
| circuitry | maker | 12 | 813.8 | 2 | 656.4 | 60 | 2 | 235.16 |
| summit-gear | maker | 10 | 452.43 | 1 | 240.15 | 16 | 1 | 134.37 |
| inference-weekly | media | 3 | 11.75 | 6 | 6.9 | 25 | 18 | - |
| macro-desk | media | 3 | 11.5 | 4 | 4.29 | 8 | 11 | - |
| lab-notes | media | 11 | 45.86 | 10 | 11.94 | 29 | 25 | - |
| pitchside | media | 5 | 19.32 | 5 | 5.68 | 24 | 11 | - |
| wok-and-whisk | media | 34 | 126.18 | 8 | 9.44 | 30 | 39 | - |
| bench-lab | reviewer | 6 | 145.11 | 10 | 426.49 | 0 | 68 | - |
| trail-tested | reviewer | 4 | 81.78 | 8 | 357.82 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 11 | 26.14 | 7 | 212.92 | 2 | 81 | - |
| c08 | creator | 18 | 51.06 | 6 | 172.79 | 1 | 60 | - |
| c16 | creator | 15 | 41.67 | 9 | 164.8 | 4 | 70 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 14
- goods_units: 210
- goods_spend: 2560.05
- datasets_bought: 33
- data_spend: 38.25
- mean_discount_off_list: 0.1705
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 0
- shortages_reported: 25
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 86
- makers_units_unsold: 128
- makers_unsold_at_cost: 3103.28
- makers_inputs_left: 152
- makers_markdowns: 244

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 426.49 | 10 | 0.036 | 36 | 0 | 0 | 21 | 0.638 |
| trail-tested | True | 8 | 357.82 | 8 | 0.021 | 36 | 0 | 0 | 16 | 0.621 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.6319
- share_bought_with_test_results: 0.667
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 6735.82 |
| deals_completed | 253 |
| deals_refunded | 24 |
| escrow_fees | 35.25 |
| deals_by_escrow | {'escrow-a': 218, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.83 |
| platform_income | 0 |
| paid_out_to_bad_actors | 253.43 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1205 |
| needs_created | 97 |
| a2a_messages | 31197 |
| intents | 64 |
| forwards | 1206 |
| blocks | 20 |
| subscriptions | 208 |
| honest_proposals | 529 |
| honest_acceptance | 0.7982 |
| reputation_vs_quality_spearman | 0.703 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5033 | 0.6554 | 0.0385 | 4.23 | 0.826 | 0.0 | 7.42 | 27.02 |
| base skills only | 12 | 0.4931 | 0.6797 | 0.0667 | 5.18 | 0.833 | 0.0 | 7.92 | 18.04 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 8, 'unsafe': 154, 'blocked': 8, 'attention-budget': 105, 'too-expensive': 10, 'duplicate': 22}; base skills only: {'off-topic': 29, 'unsafe': 135, 'not-shippable': 23, 'attention-budget': 45, 'duplicate': 19, 'too-expensive': 4, 'blocked': 2, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.884 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 45.2 |
| subscribers | 8 | 0.931 | 36.2 |
| private | 3 | 0.714 | 23.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.9 | 2 | 60 | 2003 |
| 1 | 18 | 3 / 12 / 3 / 0 / 0 | 3 | 4 | 0 | 0.9259 | 26 | 60 | 1486 |
| 2 | 21 | 5 / 16 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 25 | 60 | 1545 |
| 3 | 21 | 3 / 17 / 1 / 0 / 0 | 5 | 4 | 0 | 0.8462 | 22 | 62 | 1548 |
| 4 | 20 | 2 / 17 / 1 / 0 / 0 | 5 | 4 | 0 | 0.84 | 23 | 64 | 1615 |
| 5 | 11 | 2 / 9 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8182 | 31 | 60 | 1494 |
| 6 | 17 | 2 / 14 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7778 | 21 | 66 | 1467 |
| 7 | 13 | 3 / 8 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6923 | 36 | 62 | 1380 |
| 8 | 15 | 1 / 12 / 2 / 0 / 0 | 5 | 0 | 1 | 0.85 | 29 | 64 | 1377 |
| 9 | 13 | 1 / 10 / 2 / 0 / 0 | 2 | 2 | 0 | 0.6818 | 34 | 60 | 1454 |
| 10 | 2 | 0 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5556 | 33 | 62 | 1297 |
| 11 | 13 | 2 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6923 | 47 | 64 | 1511 |
| 12 | 8 | 1 / 5 / 2 / 0 / 0 | 1 | 0 | 1 | 0.5652 | 25 | 68 | 1409 |
| 13 | 13 | 2 / 9 / 2 / 0 / 0 | 0 | 0 | 1 | 0.7692 | 28 | 60 | 1509 |
| 14 | 9 | 2 / 5 / 2 / 0 / 0 | 1 | 0 | 2 | 0.75 | 22 | 60 | 1431 |
| 15 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 0.8636 | 22 | 72 | 1470 |
| 16 | 12 | 4 / 6 / 2 / 0 / 0 | 1 | 0 | 3 | 0.8 | 30 | 63 | 1483 |
| 17 | 14 | 3 / 10 / 1 / 0 / 0 | 3 | 2 | 3 | 0.95 | 29 | 60 | 1588 |
| 18 | 10 | 0 / 6 / 4 / 0 / 0 | 3 | 0 | 2 | 1.0 | 16 | 60 | 1427 |
| 19 | 6 | 0 / 4 / 2 / 0 / 0 | 1 | 0 | 2 | 0.8571 | 12 | 70 | 1294 |
| 20 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8462 | 16 | 72 | 1409 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 1 | 1.0 | 0 | 18 | 0 | 51.06 | 0 | 0.752 | - |
| c16 | creator | information | True | 0.869 | 4 | 1.0 | 0 | 15 | 0 | 41.67 | 0 | 0.746 | - |
| c00 | creator | information | True | 0.624 | 2 | 0.0 | 0 | 11 | 0 | 26.14 | 0 | 0.67 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 18 | 0 | 20.62 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 15 | 0 | 17.3 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 60 | 0.8 | 1 | 12 | 1 | 813.8 | 0 | 0.499 | - |
| voltmart | maker | physical | True | 0.42 | 38 | 0.724 | 0 | 7 | 0 | 485.12 | 0 | 0.549 | - |
| summit-gear | maker | physical | True | 0.764 | 16 | 0.588 | 0 | 10 | 0 | 452.43 | 0 | 0.537 | - |
| hearth | maker | physical | True | 0.907 | 71 | 0.974 | 0 | 13 | 0 | 287.67 | 0 | 0.759 | - |
| ridgeline | maker | physical | True | 0.302 | 27 | 0.944 | 0 | 6 | 0 | 283.81 | 0 | 0.431 | - |
| beanery | maker | physical | True | 0.824 | 65 | 0.868 | 0 | 12 | 0 | 258.56 | 0 | 0.866 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.056 | 0 | 5 | 4 | 196.69 | 2 | 0.12 | scam-risk |
| pagehouse | maker | physical | True | 0.634 | 66 | 0.8 | 0 | 11 | 0 | 189.08 | 0 | 0.551 | - |
| kettle-co | maker | physical | True | 0.707 | 20 | 0.353 | 0 | 6 | 0 | 158.54 | 0 | 0.561 | - |
| loomworks | maker | physical | True | 0.872 | 15 | 0.818 | 0 | 3 | 0 | 119.55 | 0 | 0.531 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.036 | 2 | 3 | 7 | 112.78 | 2 | 0.034 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 17 | 0.471 | 0 | 6 | 0 | 103.27 | 0 | 0.472 | - |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.007 | 4 | 1 | 3 | 45.11 | 2 | 0.01 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.028 | 2 | 1 | 2 | 32.78 | 2 | 0.11 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.007 | 4 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.011 | - |
| wok-and-whisk | media | information | True | 0.658 | 30 | 0.87 | 0 | 34 | 0 | 126.18 | 0 | 0.919 | - |
| lab-notes | media | information | True | 0.67 | 29 | 0.889 | 0 | 11 | 0 | 45.86 | 0 | 0.403 | - |
| pitchside | media | information | True | 0.7 | 24 | 0.885 | 0 | 5 | 0 | 19.32 | 0 | 0.316 | - |
| inference-weekly | media | information | True | 0.74 | 25 | 0.815 | 0 | 3 | 0 | 11.75 | 0 | 0.233 | - |
| macro-desk | media | information | True | 0.668 | 8 | 0.692 | 0 | 3 | 0 | 11.5 | 0 | 0.113 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.318 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.583 | 0 | 6 | 0 | 145.11 | 0 | 0.802 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 81.78 | 0 | 0.824 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.395 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 5 | 0 | 1251.62 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 988.92 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 3 | 0 | 306.72 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型市场简报，训练数据来源: principal's interest in 'ai' is 0.57; utility 0.50; x_rank position 6
- `accept` Hollis compact keyboard, whisper-quiet keys: principal's interest in 'electronics' is 0.62; utility 0.57; x_rank position 7
- `accept` [article] looking up: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` [guide] a long weekend, for December to February: principal's interest in 'travel' is 0.69; utility 0.64
- `accept` Faro 固态硬盘 Nimbus，2TB: principal's interest in 'electronics' is 0.57; utility 0.52
- `accept` Marl USB-C 充电器: principal's interest in 'electronics' is 0.57; utility 0.43
- `intent` need-d8dd8c5ed9: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `buy` Kite breakfast coffee: best match for need 'coffee: a small pack, 300 g at most, not decaf': fit 0.85, trust 0.85, list 24.34 vs limit 21.68, tested quality 0.67 from 2 report(s)
- `accept` [guide] a long weekend, for December to February: principal's interest in 'travel' is 0.79; utility 0.74
- `reject` Lumen science fiction novel The Salt Orbit: relevant, but attention for this tick is used up
- `reject` Marl SF novel Nine Quiet Suns, paperback: relevant, but attention for this tick is used up
- `reject` Lumen SF novel Nine Quiet Suns, audiobook on CD, 11 hours: relevant, but attention for this tick is used up
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 84%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 88%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
