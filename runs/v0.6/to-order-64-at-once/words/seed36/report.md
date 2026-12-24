# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 550.62 |
| buyer-pull | 182 | 5145.05 |
| friend | 29 | 506.63 |
| reviewer | 3 | 80.49 |
| platform | 0 | 0 |

Sellers approached buyers 1806 times; 0.3132 of the answered proposals were let through; 53.1 proposals per deal that began with one.
Buyers went looking 1717 times (local search 1138, asked producers 328, asked friends 156, asked reviewers 36, broadcast 59 intents); 9.4 lookups per deal that began with one.
Persons' needs: 71 of 89 met (0.798), 0.69 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 68 | 68 | 2346.66 |
| physical | supplier -> maker | 13 | 195 | 2231.1 |
| physical | maker -> reviewer | 24 | 24 | 986.1 |
| physical | reviewer -> person | 12 | 12 | 332.55 |
| information | media -> person | 67 | 67 | 256.95 |
| information | creator -> person | 32 | 32 | 91.74 |
| information | data -> media | 32 | 32 | 37.69 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 122, 'reviewer': 9, 'creator': 19}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 148.38 | 1 | 102.75 | 47 | 1 | 43.68 |
| pagehouse | maker | 10 | 177.42 | 1 | 79.5 | 42 | 1 | 57.72 |
| voltmart | maker | 9 | 566.67 | 1 | 328.2 | 48 | 1 | 141.65 |
| ridgeline | maker | 4 | 187.68 | 2 | 417.45 | 31 | 2 | 63.93 |
| loomworks | maker | 8 | 258.65 | 1 | 177.3 | 22 | 1 | 65.69 |
| hearth | maker | 15 | 345.28 | 2 | 245.55 | 64 | 2 | 86.99 |
| kettle-co | maker | 7 | 169.29 | 2 | 245.55 | 17 | 2 | 51.49 |
| inkwell | maker | 5 | 76.51 | 1 | 79.5 | 16 | 1 | 19.91 |
| circuitry | maker | 10 | 694.3 | 1 | 328.2 | 32 | 1 | 224.9 |
| summit-gear | maker | 8 | 356.11 | 1 | 227.1 | 19 | 1 | 92.11 |
| inference-weekly | media | 4 | 17.01 | 5 | 5.75 | 25 | 15 | - |
| macro-desk | media | 2 | 10.49 | 4 | 4.29 | 4 | 11 | - |
| lab-notes | media | 8 | 33.3 | 6 | 7.14 | 17 | 7 | - |
| pitchside | media | 7 | 25.29 | 6 | 7.14 | 22 | 11 | - |
| wok-and-whisk | media | 46 | 169.1 | 11 | 13.37 | 27 | 38 | - |
| bench-lab | reviewer | 7 | 209.78 | 10 | 425.37 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 120.88 | 8 | 356.7 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 11 | 26.38 | 7 | 205.29 | 0 | 91 | - |
| c08 | creator | 12 | 34.42 | 9 | 168.16 | 0 | 99 | - |
| c16 | creator | 9 | 28.98 | 7 | 234.71 | 10 | 58 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 13
- goods_units: 195
- goods_spend: 2231.1
- datasets_bought: 32
- data_spend: 37.69
- mean_discount_off_list: 0.1712
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 0
- shortages_reported: 13
- input_needs_opened: 47
- orders_by_first_touch: {'buyer-pull': 45}
- makers_units_sold: 83
- makers_units_unsold: 135
- makers_unsold_at_cost: 3231.01
- makers_inputs_left: 133
- makers_markdowns: 225

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 425.37 | 10 | 0.031 | 36 | 0.67 | 1 | 21 | 0.66 |
| trail-tested | True | 8 | 356.7 | 8 | 0.018 | 36 | 3.32 | 3 | 16 | 0.63 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6514
- share_bought_with_test_results: 0.68
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 3
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 6282.79 |
| deals_completed | 248 |
| deals_refunded | 30 |
| escrow_fees | 32.81 |
| deals_by_escrow | {'escrow-a': 220, 'escrow-b': 28} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.34 |
| platform_income | 0 |
| paid_out_to_bad_actors | 121.0 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1133 |
| needs_created | 97 |
| a2a_messages | 31340 |
| intents | 59 |
| forwards | 1313 |
| blocks | 16 |
| subscriptions | 215 |
| honest_proposals | 450 |
| honest_acceptance | 0.8337 |
| reputation_vs_quality_spearman | 0.736 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4933 | 0.6584 | 0.0557 | 4.35 | 0.766 | 0.0 | 7.33 | 32.23 |
| base skills only | 12 | 0.4966 | 0.6985 | 0.0762 | 5.16 | 0.833 | 0.0 | 7.58 | 36.04 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 188, 'off-topic': 3, 'blocked': 10, 'attention-budget': 79, 'too-expensive': 15, 'duplicate': 18}; base skills only: {'off-topic': 23, 'unsafe': 128, 'not-shippable': 30, 'duplicate': 17, 'attention-budget': 39, 'too-expensive': 8, 'disliked-category': 4, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.906 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.778 | 43.3 |
| subscribers | 8 | 0.897 | 37.0 |
| private | 3 | 0.667 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8571 | 2 | 60 | 2113 |
| 1 | 14 | 2 / 10 / 2 / 0 / 0 | 5 | 4 | 0 | 0.931 | 26 | 60 | 1449 |
| 2 | 17 | 1 / 16 / 0 / 0 / 0 | 3 | 6 | 0 | 1.0 | 19 | 60 | 1431 |
| 3 | 23 | 4 / 18 / 0 / 1 / 0 | 5 | 4 | 0 | 0.76 | 15 | 63 | 1624 |
| 4 | 15 | 2 / 11 / 2 / 0 / 0 | 4 | 4 | 0 | 0.85 | 19 | 65 | 1528 |
| 5 | 14 | 1 / 11 / 2 / 0 / 0 | 2 | 2 | 0 | 0.8519 | 19 | 60 | 1548 |
| 6 | 13 | 1 / 11 / 1 / 0 / 0 | 5 | 0 | 0 | 0.6818 | 16 | 64 | 1389 |
| 7 | 11 | 2 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.85 | 26 | 64 | 1355 |
| 8 | 17 | 3 / 13 / 1 / 0 / 0 | 3 | 0 | 0 | 0.85 | 27 | 64 | 1464 |
| 9 | 15 | 2 / 11 / 2 / 0 / 0 | 3 | 2 | 1 | 0.8696 | 42 | 60 | 1557 |
| 10 | 20 | 4 / 15 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8889 | 35 | 63 | 1598 |
| 11 | 8 | 2 / 4 / 2 / 0 / 0 | 1 | 0 | 1 | 0.8824 | 21 | 63 | 1379 |
| 12 | 8 | 0 / 5 / 2 / 1 / 0 | 1 | 0 | 2 | 0.5769 | 17 | 69 | 1456 |
| 13 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 2 | 0.8125 | 20 | 63 | 1361 |
| 14 | 9 | 0 / 8 / 1 / 0 / 0 | 1 | 0 | 2 | 0.9333 | 26 | 61 | 1441 |
| 15 | 11 | 1 / 7 / 3 / 0 / 0 | 3 | 0 | 1 | 0.9412 | 23 | 71 | 1455 |
| 16 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 1 | 0.7778 | 20 | 63 | 1325 |
| 17 | 15 | 2 / 10 / 2 / 1 / 0 | 1 | 2 | 1 | 0.9375 | 16 | 60 | 1551 |
| 18 | 11 | 3 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8947 | 22 | 60 | 1541 |
| 19 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8667 | 23 | 70 | 1401 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 16 | 72 | 1374 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 0 | 1.0 | 0 | 12 | 0 | 34.42 | 0 | 0.719 | - |
| c16 | creator | information | True | 0.869 | 10 | 1.0 | 0 | 9 | 0 | 28.98 | 0 | 0.679 | - |
| c00 | creator | information | True | 0.624 | 0 | 1.0 | 0 | 11 | 0 | 26.38 | 0 | 0.556 | - |
| fieldwire | data | information | True | 0.649 | 4 | 1.0 | 0 | 18 | 0 | 20.95 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 3 | 1.0 | 0 | 14 | 0 | 16.42 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 32 | 0.893 | 1 | 10 | 1 | 694.3 | 0 | 0.423 | - |
| voltmart | maker | physical | True | 0.42 | 48 | 0.811 | 0 | 9 | 0 | 566.67 | 0 | 0.615 | - |
| summit-gear | maker | physical | True | 0.764 | 19 | 0.72 | 1 | 8 | 1 | 356.11 | 0 | 0.528 | - |
| hearth | maker | physical | True | 0.907 | 64 | 0.978 | 0 | 15 | 0 | 345.28 | 1 | 0.838 | - |
| loomworks | maker | physical | True | 0.872 | 22 | 0.733 | 0 | 8 | 0 | 258.65 | 0 | 0.615 | - |
| ridgeline | maker | physical | True | 0.302 | 31 | 0.81 | 0 | 4 | 0 | 187.68 | 1 | 0.399 | - |
| pagehouse | maker | physical | True | 0.634 | 42 | 0.788 | 0 | 10 | 0 | 177.42 | 0 | 0.468 | - |
| kettle-co | maker | physical | True | 0.707 | 17 | 0.667 | 0 | 7 | 0 | 169.29 | 2 | 0.592 | - |
| beanery | maker | physical | True | 0.824 | 47 | 0.708 | 1 | 7 | 1 | 148.38 | 1 | 0.407 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.015 | 0 | 3 | 4 | 112.78 | 2 | 0.067 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 16 | 0.542 | 0 | 5 | 0 | 76.51 | 3 | 0.451 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.041 | 3 | 2 | 7 | 67.67 | 2 | 0.022 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.014 | 1 | 2 | 5 | 67.67 | 2 | 0.022 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.007 | 3 | 1 | 4 | 45.11 | 2 | 0.006 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 30.17 | 0 | 0.022 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.037 | 2 | 0 | 2 | 0 | 2 | 0.002 | scam-risk |
| wok-and-whisk | media | information | True | 0.658 | 27 | 0.886 | 0 | 46 | 0 | 169.1 | 1 | 0.846 | - |
| lab-notes | media | information | True | 0.67 | 17 | 1.0 | 0 | 8 | 0 | 33.3 | 0 | 0.37 | - |
| pitchside | media | information | True | 0.7 | 22 | 0.923 | 0 | 7 | 0 | 25.29 | 0 | 0.449 | - |
| inference-weekly | media | information | True | 0.74 | 25 | 0.88 | 0 | 4 | 0 | 17.01 | 0 | 0.262 | - |
| macro-desk | media | information | True | 0.668 | 4 | 0.75 | 0 | 2 | 0 | 10.49 | 0 | 0.095 | - |
| alpha-leaks | media | information | False | 0.25 | 21 | 0.387 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 7 | 0 | 209.78 | 0 | 0.828 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 5 | 1 | 120.88 | 0 | 0.573 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.483 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 5 | 0 | 749.97 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 1 | 0 | 225.96 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Pike USB-C charger, US plug: principal's interest in 'electronics' is 0.54; utility 0.47
- `accept` Kite 机械键盘: principal's interest in 'electronics' is 0.54; utility 0.37
- `reject` [报告] 大模型市场简报: above the principal's price ceiling
- `accept` Lumen USB-C charger, US plug: principal's interest in 'electronics' is 0.51; utility 0.45
- `accept` Lumen USB-C charger, US plug: principal's interest in 'electronics' is 0.51; utility 0.45
- `accept` Kite 机械键盘: principal's interest in 'electronics' is 0.51; utility 0.39
- `intent` need-5eaf4e0f3e: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `reject` [test] Marl USB-C 旅行充电器: the same text in another offer
- `reject` Faro frying pan Hearth, 11 inch (28 cm): above the principal's price ceiling
- `reject` Gale science fiction novel The Salt Orbit: relevant, but attention for this tick is used up
- `reject` Lumen SF novel Nine Quiet Suns: relevant, but attention for this tick is used up
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 69%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
