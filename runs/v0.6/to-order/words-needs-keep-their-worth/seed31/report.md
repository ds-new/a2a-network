# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 46 | 814.85 |
| buyer-pull | 228 | 5488.15 |
| friend | 30 | 536.19 |
| reviewer | 3 | 110.66 |
| platform | 0 | 0 |

Sellers approached buyers 1973 times; 0.3345 of the answered proposals were let through; 42.9 proposals per deal that began with one.
Buyers went looking 1822 times (local search 1174, asked producers 360, asked friends 186, asked reviewers 38, broadcast 64 intents); 8.0 lookups per deal that began with one.
Persons' needs: 70 of 90 met (0.778), 0.557 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 82 | 82 | 2753.22 |
| physical | supplier -> maker | 15 | 225 | 2417.4 |
| physical | maker -> reviewer | 28 | 28 | 1026.56 |
| physical | reviewer -> person | 10 | 10 | 254.83 |
| information | media -> person | 64 | 64 | 245.72 |
| information | creator -> person | 69 | 69 | 204.98 |
| information | data -> media | 39 | 39 | 47.14 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 124, 'reviewer': 9, 'creator': 84}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 173.11 | 1 | 99.45 | 66 | 1 | 51.68 |
| pagehouse | maker | 5 | 85.48 | 1 | 81.3 | 13 | 1 | 24.98 |
| voltmart | maker | 9 | 591.89 | 1 | 324.9 | 30 | 1 | 157.07 |
| ridgeline | maker | 15 | 607.34 | 2 | 382.05 | 91 | 2 | 172.71 |
| loomworks | maker | 11 | 385.13 | 2 | 330 | 20 | 2 | 127.88 |
| hearth | maker | 13 | 280.22 | 3 | 351.15 | 58 | 3 | 65.42 |
| kettle-co | maker | 18 | 426.38 | 2 | 225.3 | 76 | 2 | 125.8 |
| inkwell | maker | 6 | 97.07 | 1 | 81.3 | 14 | 1 | 26.83 |
| circuitry | maker | 5 | 331.25 | 1 | 324.9 | 42 | 1 | 89.09 |
| summit-gear | maker | 6 | 276.03 | 1 | 217.05 | 40 | 1 | 85.09 |
| inference-weekly | media | 5 | 23.28 | 7 | 9.24 | 15 | 17 | - |
| macro-desk | media | 2 | 8.31 | 7 | 7.91 | 26 | 21 | - |
| lab-notes | media | 16 | 54.74 | 8 | 9.43 | 13 | 25 | - |
| pitchside | media | 9 | 47.27 | 5 | 6.14 | 15 | 15 | - |
| wok-and-whisk | media | 32 | 107.11 | 12 | 14.42 | 27 | 35 | - |
| bench-lab | reviewer | 3 | 61.23 | 9 | 337.83 | 0 | 64 | - |
| trail-tested | reviewer | 7 | 192.33 | 11 | 416.69 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 16 | 52.42 | 13 | 146.75 | 45 | 43 | - |
| c08 | creator | 34 | 83.73 | 5 | 83.1 | 2 | 82 | - |
| c16 | creator | 19 | 66.02 | 10 | 116.92 | 28 | 58 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 15
- goods_units: 225
- goods_spend: 2417.4
- datasets_bought: 39
- data_spend: 47.14
- mean_discount_off_list: 0.1477
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 1
- shortages_reported: 16
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 96
- makers_units_unsold: 140
- makers_unsold_at_cost: 3404.61
- makers_inputs_left: 145
- makers_markdowns: 283

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 337.83 | 9 | 0.036 | 36 | 3.53 | 2 | 20 | 0.601 |
| trail-tested | True | 11 | 416.69 | 11 | 0.029 | 37 | 0 | 0 | 16 | 0.581 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 1 | 0.68 | 1 | 0 | 0.109 |

- persons_goods_bought_for_needs: 21
- mean_true_quality_bought: 0.538
- share_bought_with_test_results: 0.619
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 3
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6949.85 |
| deals_completed | 307 |
| deals_refunded | 29 |
| escrow_fees | 36.75 |
| deals_by_escrow | {'escrow-a': 274, 'escrow-b': 33} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 23.61 |
| platform_income | 0 |
| paid_out_to_bad_actors | 219.82 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1354 |
| needs_created | 101 |
| a2a_messages | 33090 |
| intents | 64 |
| forwards | 1224 |
| blocks | 19 |
| subscriptions | 221 |
| honest_proposals | 632 |
| honest_acceptance | 0.7322 |
| reputation_vs_quality_spearman | 0.737 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5184 | 0.6598 | 0.0691 | 4.6 | 0.667 | 0.0 | 9.33 | 59.11 |
| base skills only | 12 | 0.518 | 0.6461 | 0.067 | 5.21 | 0.905 | 0.0 | 9.42 | 41.36 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 234, 'off-topic': 62, 'too-expensive': 32, 'duplicate': 38, 'attention-budget': 134, 'blocked': 1}; base skills only: {'off-topic': 24, 'unsafe': 172, 'duplicate': 57, 'not-shippable': 25, 'too-expensive': 27, 'attention-budget': 38, 'blocked': 6, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.922 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.717 | 59.8 |
| subscribers | 8 | 0.897 | 36.9 |
| private | 3 | 0.75 | 18.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 3 / 17 / 1 / 0 / 0 | 3 | 4 | 0 | 0.9697 | 32 | 60 | 1572 |
| 2 | 19 | 0 / 17 / 2 / 0 / 0 | 9 | 5 | 0 | 0.84 | 34 | 61 | 1686 |
| 3 | 26 | 3 / 22 / 1 / 0 / 0 | 8 | 6 | 0 | 0.92 | 20 | 62 | 1731 |
| 4 | 24 | 1 / 21 / 2 / 0 / 0 | 1 | 4 | 0 | 0.5952 | 27 | 64 | 1780 |
| 5 | 23 | 4 / 16 / 3 / 0 / 0 | 4 | 3 | 1 | 0.4792 | 23 | 60 | 1735 |
| 6 | 10 | 3 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7619 | 31 | 62 | 1369 |
| 7 | 11 | 1 / 7 / 3 / 0 / 0 | 3 | 0 | 1 | 0.7037 | 33 | 66 | 1370 |
| 8 | 19 | 4 / 13 / 2 / 0 / 0 | 4 | 0 | 0 | 0.6154 | 37 | 64 | 1567 |
| 9 | 18 | 4 / 12 / 1 / 1 / 0 | 5 | 0 | 0 | 0.7059 | 42 | 60 | 1556 |
| 10 | 12 | 4 / 6 / 2 / 0 / 0 | 1 | 0 | 0 | 0.875 | 48 | 60 | 1513 |
| 11 | 22 | 6 / 13 / 2 / 1 / 0 | 2 | 0 | 0 | 0.7381 | 45 | 66 | 1679 |
| 12 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8182 | 43 | 62 | 1520 |
| 13 | 12 | 3 / 8 / 1 / 0 / 0 | 0 | 2 | 2 | 0.7083 | 28 | 62 | 1537 |
| 14 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 37 | 62 | 1466 |
| 15 | 13 | 0 / 12 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7667 | 29 | 60 | 1481 |
| 16 | 16 | 2 / 13 / 1 / 0 / 0 | 4 | 0 | 1 | 0.7143 | 25 | 69 | 1538 |
| 17 | 19 | 2 / 13 / 3 / 1 / 0 | 3 | 2 | 2 | 0.6757 | 31 | 60 | 1594 |
| 18 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8947 | 18 | 60 | 1381 |
| 19 | 11 | 3 / 6 / 2 / 0 / 0 | 1 | 0 | 3 | 0.875 | 22 | 70 | 1480 |
| 20 | 8 | 1 / 6 / 1 / 0 / 0 | 1 | 0 | 3 | 0.6923 | 24 | 72 | 1509 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 2 | 0.471 | 0 | 34 | 0 | 83.73 | 0 | 0.719 | - |
| c16 | creator | information | True | 0.608 | 28 | 0.861 | 0 | 19 | 0 | 66.02 | 0 | 0.638 | - |
| c00 | creator | information | True | 0.694 | 45 | 0.865 | 0 | 16 | 0 | 52.42 | 0 | 0.565 | - |
| fieldwire | data | information | True | 0.894 | 5 | 1.0 | 0 | 21 | 0 | 25.09 | 2 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 6 | 1.0 | 0 | 18 | 0 | 21.66 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 91 | 0.758 | 0 | 15 | 0 | 607.34 | 1 | 0.783 | - |
| voltmart | maker | physical | True | 0.771 | 30 | 0.967 | 0 | 9 | 0 | 591.89 | 0 | 0.84 | - |
| kettle-co | maker | physical | True | 0.515 | 76 | 0.724 | 0 | 18 | 0 | 426.38 | 0 | 0.69 | - |
| loomworks | maker | physical | True | 0.817 | 20 | 0.368 | 0 | 11 | 0 | 385.13 | 0 | 0.649 | - |
| circuitry | maker | physical | True | 0.925 | 42 | 0.759 | 0 | 5 | 0 | 331.25 | 2 | 0.617 | - |
| hearth | maker | physical | True | 0.723 | 58 | 0.707 | 0 | 13 | 0 | 280.22 | 3 | 0.768 | - |
| summit-gear | maker | physical | True | 0.883 | 40 | 0.806 | 0 | 6 | 0 | 276.03 | 0 | 0.385 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 257 | 0.054 | 1 | 5 | 5 | 202.87 | 2 | 0.032 | scam-risk |
| beanery | maker | physical | True | 0.313 | 66 | 0.595 | 0 | 8 | 0 | 173.11 | 0 | 0.392 | - |
| inkwell | maker | physical | True | 0.517 | 14 | 0.611 | 0 | 6 | 0 | 97.07 | 0 | 0.445 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 3 | 5 | 89.55 | 2 | 0.038 | scam-risk |
| pagehouse | maker | physical | True | 0.434 | 13 | 0.455 | 0 | 5 | 0 | 85.48 | 0 | 0.35 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.049 | 1 | 3 | 6 | 83.38 | 2 | 0.036 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.007 | 1 | 2 | 6 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.014 | 1 | 1 | 2 | 43.62 | 2 | 0.012 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.012 | - |
| wok-and-whisk | media | information | True | 0.74 | 27 | 0.8 | 0 | 32 | 0 | 107.11 | 0 | 0.622 | - |
| lab-notes | media | information | True | 0.59 | 13 | 0.839 | 0 | 16 | 0 | 54.74 | 0 | 0.366 | - |
| pitchside | media | information | True | 0.934 | 15 | 1.0 | 0 | 9 | 0 | 47.27 | 0 | 0.526 | - |
| inference-weekly | media | information | True | 0.732 | 15 | 0.625 | 0 | 5 | 0 | 23.28 | 0 | 0.22 | - |
| macro-desk | media | information | True | 0.711 | 26 | 0.711 | 0 | 2 | 0 | 8.31 | 0 | 0.207 | - |
| alpha-leaks | media | information | False | 0.25 | 19 | 0.143 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 7 | 1 | 192.33 | 0 | 0.675 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.455 | 1 | 3 | 1 | 61.23 | 0 | 0.428 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.563 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 7 | 0 | 1086.24 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [test] Lumen 城市派克大衣 Alder，黑色: the same text in another offer
- `accept` [open box] Elm SF novel Nine Quiet Suns: principal's interest in 'books' is 0.59; utility 0.52; x_rank position 5
- `accept` Pike 冬季外套 Fjord: principal's interest in 'apparel' is 0.67; utility 0.60; x_rank position 6
- `accept` [test] Dovre science fiction novel The Salt Orbit: principal's interest in 'books' is 0.55; utility 0.47
- `accept` [test] Dovre science fiction novel The Salt Orbit: principal's interest in 'books' is 0.55; utility 0.46
- `reject` [简报] 央行动向，展望未来十二个月: relevant, but attention for this tick is used up
- `accept` Iven 越野跑鞋 Kestrel，透气网布，无防水膜: principal's interest in 'outdoor' is 0.66; utility 0.59; x_rank position 2
- `accept` [test] Hollis USB-C 旅行充电器: exploring 'electronics', which the principal never rated (picked by x_rank)
- `reject` Borea dome tent Alta, 5.8 kg: relevant, but attention for this tick is used up
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.53; utility 0.48
- `reject` [test] Opal city parka Alder, navy blue: the same text in another offer
- `reject` [菜谱] 节日蛋糕: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 47%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 2 open intents, acceptance so far 89%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
