# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 33 | 550.11 |
| buyer-pull | 189 | 5249.83 |
| friend | 23 | 276.62 |
| reviewer | 3 | 59.54 |
| platform | 0 | 0 |

Sellers approached buyers 1793 times; 0.3011 of the answered proposals were let through; 54.3 proposals per deal that began with one.
Buyers went looking 1765 times (local search 1156, asked producers 338, asked friends 177, asked reviewers 33, broadcast 61 intents); 9.3 lookups per deal that began with one.
Persons' needs: 63 of 85 met (0.741), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2323.65 |
| physical | maker -> person | 62 | 62 | 2107.39 |
| physical | maker -> reviewer | 22 | 22 | 913.29 |
| physical | reviewer -> person | 14 | 14 | 389.69 |
| information | media -> person | 61 | 61 | 246.36 |
| information | creator -> person | 37 | 37 | 111.4 |
| information | data -> media | 38 | 38 | 44.32 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 133, 'reviewer': 11, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 126.0 | 1 | 102.75 | 44 | 1 | 36.7 |
| pagehouse | maker | 14 | 226.27 | 2 | 159.0 | 58 | 2 | 62.07 |
| voltmart | maker | 7 | 513.69 | 1 | 328.2 | 25 | 1 | 177.43 |
| ridgeline | maker | 9 | 364.76 | 2 | 417.45 | 33 | 2 | 104.12 |
| loomworks | maker | 4 | 137.14 | 1 | 177.3 | 19 | 1 | 41.5 |
| hearth | maker | 13 | 290.59 | 2 | 245.55 | 66 | 2 | 73.67 |
| kettle-co | maker | 5 | 120.38 | 2 | 245.55 | 16 | 2 | 35.68 |
| inkwell | maker | 3 | 50.19 | 1 | 79.5 | 13 | 1 | 15.19 |
| circuitry | maker | 9 | 602.37 | 1 | 328.2 | 34 | 1 | 172.23 |
| summit-gear | maker | 9 | 384.75 | 1 | 240.15 | 18 | 1 | 93.72 |
| inference-weekly | media | 5 | 21.39 | 7 | 8.05 | 24 | 13 | - |
| macro-desk | media | 6 | 29.8 | 5 | 5.37 | 11 | 13 | - |
| lab-notes | media | 9 | 36.76 | 10 | 11.84 | 26 | 17 | - |
| pitchside | media | 7 | 28.07 | 6 | 6.96 | 28 | 16 | - |
| wok-and-whisk | media | 34 | 124.93 | 10 | 12.1 | 26 | 35 | - |
| bench-lab | reviewer | 7 | 210.21 | 10 | 422.97 | 0 | 65 | - |
| trail-tested | reviewer | 7 | 177.0 | 8 | 354.3 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 6 | 14.28 | 6 | 182.25 | 1 | 82 | - |
| c08 | creator | 18 | 57.16 | 7 | 159.17 | 15 | 73 | - |
| c16 | creator | 13 | 37.28 | 8 | 212.93 | 0 | 55 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2323.65
- datasets_bought: 38
- data_spend: 44.32
- mean_discount_off_list: 0.1681
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 54
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 79
- makers_units_unsold: 125
- makers_unsold_at_cost: 2934.21
- makers_inputs_left: 162
- makers_markdowns: 202

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 422.97 | 10 | 0.031 | 33 | 1.48 | 2 | 21 | 0.607 |
| trail-tested | True | 8 | 354.3 | 8 | 0.018 | 32 | 0.56 | 1 | 16 | 0.563 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.6814
- share_bought_with_test_results: 0.625
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 3
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 6136.1 |
| deals_completed | 248 |
| deals_refunded | 27 |
| escrow_fees | 32.27 |
| deals_by_escrow | {'escrow-a': 213, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.38 |
| platform_income | 0 |
| paid_out_to_bad_actors | 45.34 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1085 |
| needs_created | 94 |
| a2a_messages | 31087 |
| intents | 61 |
| forwards | 1156 |
| blocks | 20 |
| subscriptions | 207 |
| honest_proposals | 468 |
| honest_acceptance | 0.8135 |
| reputation_vs_quality_spearman | 0.75 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5051 | 0.6516 | 0.0479 | 4.23 | 0.761 | 0.0 | 7.17 | 29.43 |
| base skills only | 12 | 0.4952 | 0.6833 | 0.0687 | 5.02 | 0.718 | 0.0 | 7.33 | 30.8 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 169, 'off-topic': 3, 'attention-budget': 90, 'duplicate': 13, 'blocked': 8, 'too-expensive': 9}; base skills only: {'off-topic': 13, 'unsafe': 146, 'not-shippable': 8, 'attention-budget': 38, 'duplicate': 10, 'too-expensive': 3, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.906 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.674 | 46.5 |
| subscribers | 8 | 0.862 | 32.6 |
| private | 3 | 0.7 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 2 | 60 | 2026 |
| 1 | 20 | 3 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.8889 | 26 | 60 | 1570 |
| 2 | 14 | 2 / 12 / 0 / 0 / 0 | 4 | 6 | 0 | 1.0 | 20 | 60 | 1434 |
| 3 | 17 | 2 / 13 / 2 / 0 / 0 | 4 | 4 | 0 | 0.875 | 18 | 62 | 1533 |
| 4 | 20 | 1 / 17 / 2 / 0 / 0 | 6 | 4 | 0 | 0.75 | 28 | 63 | 1593 |
| 5 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6538 | 19 | 62 | 1408 |
| 6 | 12 | 1 / 11 / 0 / 0 / 0 | 4 | 0 | 0 | 0.5882 | 24 | 64 | 1326 |
| 7 | 16 | 3 / 10 / 3 / 0 / 0 | 0 | 0 | 0 | 0.6667 | 22 | 64 | 1473 |
| 8 | 12 | 1 / 10 / 1 / 0 / 0 | 5 | 0 | 0 | 0.75 | 39 | 64 | 1481 |
| 9 | 8 | 1 / 5 / 2 / 0 / 0 | 2 | 0 | 0 | 0.88 | 45 | 60 | 1397 |
| 10 | 12 | 1 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.9091 | 32 | 60 | 1426 |
| 11 | 18 | 3 / 14 / 0 / 1 / 0 | 2 | 0 | 2 | 0.9 | 46 | 63 | 1571 |
| 12 | 10 | 3 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7143 | 19 | 61 | 1457 |
| 13 | 16 | 1 / 13 / 2 / 0 / 0 | 4 | 2 | 2 | 0.85 | 22 | 60 | 1567 |
| 14 | 7 | 1 / 5 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8077 | 17 | 60 | 1365 |
| 15 | 6 | 1 / 3 / 1 / 1 / 0 | 1 | 0 | 3 | 0.7 | 9 | 60 | 1307 |
| 16 | 3 | 0 / 3 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7778 | 9 | 68 | 1358 |
| 17 | 17 | 5 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 0.931 | 37 | 60 | 1570 |
| 18 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8889 | 15 | 60 | 1321 |
| 19 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8 | 12 | 76 | 1359 |
| 20 | 13 | 1 / 9 / 2 / 1 / 0 | 4 | 0 | 0 | 0.7 | 7 | 72 | 1545 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 15 | 0.842 | 0 | 18 | 0 | 57.16 | 0 | 0.697 | - |
| c16 | creator | information | True | 0.869 | 0 | 1.0 | 0 | 13 | 0 | 37.28 | 0 | 0.783 | - |
| c00 | creator | information | True | 0.624 | 1 | 0.0 | 0 | 6 | 0 | 14.28 | 0 | 0.593 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 19 | 0 | 22.02 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 19 | 0 | 21.92 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 34 | 0.692 | 1 | 9 | 1 | 602.37 | 0 | 0.489 | - |
| voltmart | maker | physical | True | 0.42 | 25 | 0.762 | 0 | 7 | 1 | 513.69 | 0 | 0.43 | - |
| summit-gear | maker | physical | True | 0.764 | 18 | 0.833 | 1 | 9 | 1 | 384.75 | 0 | 0.447 | - |
| ridgeline | maker | physical | True | 0.302 | 33 | 0.846 | 0 | 9 | 0 | 364.76 | 1 | 0.503 | - |
| hearth | maker | physical | True | 0.907 | 66 | 0.905 | 0 | 13 | 0 | 290.59 | 1 | 0.887 | - |
| pagehouse | maker | physical | True | 0.634 | 58 | 0.83 | 0 | 14 | 0 | 226.27 | 0 | 0.47 | - |
| loomworks | maker | physical | True | 0.872 | 19 | 0.909 | 0 | 4 | 0 | 137.14 | 0 | 0.623 | - |
| beanery | maker | physical | True | 0.824 | 44 | 0.875 | 0 | 6 | 0 | 126.0 | 1 | 0.609 | - |
| kettle-co | maker | physical | True | 0.707 | 16 | 0.538 | 0 | 5 | 0 | 120.38 | 2 | 0.611 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.02 | 2 | 3 | 4 | 112.78 | 2 | 0.107 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.007 | 2 | 2 | 7 | 67.67 | 2 | 0.016 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 13 | 0.5 | 0 | 3 | 0 | 50.19 | 1 | 0.341 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.033 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.658 | 26 | 0.9 | 0 | 34 | 0 | 124.93 | 1 | 0.81 | - |
| lab-notes | media | information | True | 0.67 | 26 | 0.9 | 0 | 9 | 0 | 36.76 | 0 | 0.391 | - |
| macro-desk | media | information | True | 0.668 | 11 | 0.533 | 0 | 6 | 0 | 29.8 | 0 | 0.115 | - |
| pitchside | media | information | True | 0.7 | 28 | 1.0 | 0 | 7 | 0 | 28.07 | 0 | 0.512 | - |
| inference-weekly | media | information | True | 0.74 | 24 | 0.852 | 0 | 5 | 0 | 21.39 | 0 | 0.286 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.45 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 7 | 0 | 210.21 | 0 | 0.89 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.833 | 0 | 7 | 0 | 177.0 | 0 | 0.903 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 7 | 0 | 1068.02 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] state of large models, GPU supply and lead times: principal's interest in 'ai' is 0.57; utility 0.49
- `accept` [报告] 大模型现状，2024 年数据: principal's interest in 'ai' is 0.58; utility 0.53; recommended by a friend
- `accept` Opal USB-C travel charger, 30 W: principal's interest in 'electronics' is 0.55; utility 0.40
- `accept` [recipe] layer cake, no nuts: principal's interest in 'cooking' is 0.93; utility 0.87
- `accept` [article] looking up, richly illustrated: principal's interest in 'science' is 0.72; utility 0.64
- `accept` Opal USB-C travel charger, 30 W: principal's interest in 'electronics' is 0.43; utility 0.33
- `accept` [plan] road running: principal's interest in 'sports' is 0.33; utility 0.28; x_rank position 1
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.33; utility 0.28; x_rank position 2
- `accept` [plan] road running: principal's interest in 'sports' is 0.33; utility 0.28; x_rank position 3
- `reject` Pike 科幻小说《盐轨道》，系列第一部，结局未完: relevant, but attention for this tick is used up
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 5 not reached yet, 1 open intents, acceptance so far 77%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.28 vs limit 24.89; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.07 vs limit 24.73; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
