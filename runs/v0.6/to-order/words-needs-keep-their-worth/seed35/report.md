# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 634.79 |
| buyer-pull | 220 | 5895.96 |
| friend | 33 | 187.15 |
| reviewer | 1 | 53.97 |
| platform | 0 | 0 |

Sellers approached buyers 1894 times; 0.309 of the answered proposals were let through; 49.8 proposals per deal that began with one.
Buyers went looking 1874 times (local search 1215, asked producers 374, asked friends 177, asked reviewers 38, broadcast 70 intents); 8.5 lookups per deal that began with one.
Persons' needs: 76 of 102 met (0.745), 0.539 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2618.85 |
| physical | maker -> person | 75 | 75 | 2588.34 |
| physical | maker -> reviewer | 22 | 22 | 858.29 |
| physical | reviewer -> person | 9 | 9 | 223.77 |
| information | media -> person | 63 | 63 | 264.6 |
| information | creator -> person | 64 | 64 | 162.42 |
| information | data -> media | 45 | 45 | 55.6 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 150, 'reviewer': 8, 'creator': 14}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.76 | 1 | 102.75 | 3 | 1 | 11.96 |
| pagehouse | maker | 7 | 113.74 | 1 | 84.15 | 25 | 1 | 31.02 |
| voltmart | maker | 3 | 206.02 | 1 | 352.05 | 18 | 1 | 61.05 |
| ridgeline | maker | 19 | 720.07 | 2 | 411.75 | 108 | 2 | 187.11 |
| loomworks | maker | 4 | 139.46 | 1 | 167.55 | 33 | 1 | 42.79 |
| hearth | maker | 2 | 58.65 | 2 | 242.4 | 10 | 2 | 24.0 |
| kettle-co | maker | 20 | 471.76 | 2 | 242.4 | 39 | 2 | 123.04 |
| inkwell | maker | 9 | 146.39 | 1 | 84.15 | 44 | 1 | 42.44 |
| circuitry | maker | 15 | 977.76 | 2 | 704.1 | 102 | 2 | 256.44 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 4 | 1 | 20.25 |
| inference-weekly | media | 11 | 51.29 | 7 | 9.59 | 18 | 13 | - |
| macro-desk | media | 9 | 39.35 | 9 | 10.05 | 43 | 16 | - |
| lab-notes | media | 7 | 29.18 | 13 | 16.07 | 35 | 21 | - |
| pitchside | media | 7 | 19.2 | 5 | 6.11 | 12 | 12 | - |
| wok-and-whisk | media | 29 | 120.37 | 11 | 13.78 | 22 | 66 | - |
| bench-lab | reviewer | 3 | 73.83 | 11 | 459.02 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 148.68 | 7 | 263.25 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 39 | - |
| c00 | creator | 21 | 34.68 | 6 | 100.66 | 2 | 63 | - |
| c08 | creator | 19 | 62.88 | 5 | 59.76 | 11 | 51 | - |
| c16 | creator | 24 | 61.4 | 5 | 106.21 | 4 | 48 | - |

## Supply chain (derived demand)

- input_orders: 59
- goods_lots: 14
- goods_units: 210
- goods_spend: 2618.85
- datasets_bought: 45
- data_spend: 55.6
- mean_discount_off_list: 0.1806
- quotes_compared_per_order: 2.0
- production_blocked: 23
- production_blocked_makers: 1
- shortages_reported: 23
- input_needs_opened: 62
- orders_by_first_touch: {'buyer-pull': 59}
- makers_units_sold: 82
- makers_units_unsold: 121
- makers_unsold_at_cost: 3063.25
- makers_inputs_left: 163
- makers_markdowns: 209

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 37 | 2.7 | 1 | 20 | 0.575 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 36 | 0 | 0 | 17 | 0.533 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.4361
- share_bought_with_test_results: 0.6
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 1
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6771.87 |
| deals_completed | 292 |
| deals_refunded | 33 |
| escrow_fees | 36.81 |
| deals_by_escrow | {'escrow-a': 249, 'escrow-b': 43} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.69 |
| platform_income | 0 |
| paid_out_to_bad_actors | 360.5 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1180 |
| needs_created | 106 |
| a2a_messages | 33402 |
| intents | 70 |
| forwards | 1226 |
| blocks | 26 |
| subscriptions | 242 |
| honest_proposals | 546 |
| honest_acceptance | 0.7421 |
| reputation_vs_quality_spearman | 0.757 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4701 | 0.6215 | 0.0804 | 4.54 | 0.682 | 8.0 | 8.83 | 27.62 |
| base skills only | 12 | 0.4782 | 0.6697 | 0.1061 | 5.31 | 0.793 | 0.0 | 8.75 | 19.85 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 268, 'off-topic': 51, 'duplicate': 29, 'too-expensive': 16, 'attention-budget': 79, 'blocked': 2, 'disliked-category': 1}; base skills only: {'off-topic': 31, 'unsafe': 132, 'not-shippable': 22, 'too-expensive': 16, 'duplicate': 18, 'blocked': 4, 'attention-budget': 84, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.925 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.796 | 56.5 |
| subscribers | 8 | 0.73 | 38.1 |
| private | 3 | 0.625 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 2 | 60 | 2049 |
| 1 | 22 | 3 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.7429 | 30 | 60 | 1631 |
| 2 | 23 | 6 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.9375 | 34 | 60 | 1629 |
| 3 | 15 | 0 / 15 / 0 / 0 / 0 | 5 | 5 | 1 | 0.8182 | 20 | 63 | 1560 |
| 4 | 26 | 1 / 23 / 2 / 0 / 0 | 6 | 2 | 1 | 0.8438 | 27 | 66 | 1764 |
| 5 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 3 | 0 | 0.6087 | 19 | 60 | 1580 |
| 6 | 19 | 2 / 14 / 3 / 0 / 0 | 5 | 0 | 0 | 0.8095 | 29 | 62 | 1562 |
| 7 | 15 | 3 / 11 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8214 | 30 | 66 | 1468 |
| 8 | 12 | 1 / 8 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8095 | 41 | 64 | 1571 |
| 9 | 19 | 3 / 14 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6389 | 40 | 60 | 1628 |
| 10 | 5 | 0 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8077 | 38 | 64 | 1536 |
| 11 | 14 | 3 / 7 / 4 / 0 / 0 | 1 | 0 | 1 | 0.75 | 38 | 62 | 1604 |
| 12 | 15 | 2 / 10 / 3 / 0 / 0 | 2 | 0 | 2 | 0.6957 | 22 | 62 | 1604 |
| 13 | 17 | 3 / 10 / 3 / 1 / 0 | 1 | 0 | 2 | 0.7917 | 24 | 60 | 1688 |
| 14 | 11 | 1 / 8 / 2 / 0 / 0 | 1 | 0 | 1 | 0.5172 | 10 | 61 | 1515 |
| 15 | 6 | 3 / 2 / 1 / 0 / 0 | 0 | 0 | 1 | 0.7 | 17 | 71 | 1404 |
| 16 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.625 | 18 | 63 | 1443 |
| 17 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 2 | 2 | 0.55 | 23 | 60 | 1501 |
| 18 | 12 | 2 / 10 / 0 / 0 / 0 | 4 | 0 | 3 | 0.7391 | 23 | 60 | 1614 |
| 19 | 11 | 2 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.9167 | 27 | 70 | 1527 |
| 20 | 16 | 2 / 11 / 3 / 0 / 0 | 3 | 0 | 3 | 0.7857 | 34 | 72 | 1524 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.806 | 11 | 0.667 | 0 | 19 | 0 | 62.88 | 0 | 0.584 | - |
| c16 | creator | information | True | 0.521 | 4 | 0.6 | 0 | 24 | 0 | 61.4 | 0 | 0.561 | - |
| c00 | creator | information | True | 0.779 | 2 | 0.6 | 0 | 21 | 0 | 34.68 | 0 | 0.652 | - |
| fieldwire | data | information | True | 0.863 | 9 | 1.0 | 0 | 23 | 0 | 28.27 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.609 | 4 | 1.0 | 0 | 22 | 0 | 26.88 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 102 | 0.842 | 1 | 15 | 1 | 977.76 | 0 | 0.746 | - |
| ridgeline | maker | physical | True | 0.535 | 108 | 0.79 | 2 | 19 | 2 | 720.07 | 1 | 0.653 | - |
| kettle-co | maker | physical | True | 0.329 | 39 | 0.634 | 1 | 20 | 3 | 471.76 | 0 | 0.381 | - |
| voltmart | maker | physical | True | 0.402 | 18 | 0.692 | 0 | 3 | 0 | 206.02 | 1 | 0.34 | - |
| inkwell | maker | physical | True | 0.364 | 44 | 0.829 | 0 | 9 | 1 | 146.39 | 1 | 0.256 | - |
| loomworks | maker | physical | True | 0.932 | 33 | 0.833 | 0 | 4 | 0 | 139.46 | 1 | 0.476 | - |
| pagehouse | maker | physical | True | 0.739 | 25 | 0.536 | 0 | 7 | 0 | 113.74 | 0 | 0.387 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.038 | 1 | 4 | 6 | 112.79 | 2 | 0.031 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.045 | 2 | 3 | 4 | 112.65 | 2 | 0.048 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.014 | 2 | 3 | 3 | 111.42 | 2 | 0.062 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.056 | 1 | 3 | 5 | 88.02 | 2 | 0.052 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 2 | 0 | 66.86 | 0 | 0.02 | - |
| hearth | maker | physical | True | 0.472 | 10 | 0.3 | 0 | 2 | 1 | 58.65 | 0 | 0.094 | - |
| summit-gear | maker | physical | True | 0.811 | 4 | 0.0 | 0 | 1 | 0 | 53.25 | 0 | 0.293 | - |
| beanery | maker | physical | True | 0.363 | 3 | 0.0 | 0 | 2 | 0 | 42.76 | 1 | 0.083 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.02 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.79 | 22 | 0.943 | 0 | 29 | 0 | 120.37 | 0 | 0.718 | - |
| inference-weekly | media | information | True | 0.768 | 18 | 0.76 | 0 | 11 | 0 | 51.29 | 0 | 0.39 | - |
| macro-desk | media | information | True | 0.829 | 43 | 0.812 | 0 | 9 | 0 | 39.35 | 0 | 0.348 | - |
| lab-notes | media | information | True | 0.766 | 35 | 0.804 | 0 | 7 | 0 | 29.18 | 0 | 0.355 | - |
| pitchside | media | information | True | 0.666 | 12 | 0.455 | 0 | 7 | 0 | 19.2 | 0 | 0.451 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.243 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 6 | 2 | 148.68 | 0 | 0.429 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.273 | 0 | 3 | 0 | 73.83 | 0 | 0.733 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.4 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 5 | 0 | 1379.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 5 | 0 | 743.86 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [计划] 路跑训练，16 周: principal's interest in 'sports' is 0.64; utility 0.59; recommended by a friend; x_rank position 3
- `accept` Hollis 招牌拼配咖啡，已磨成滤泡粉: exploring 'coffee', which the principal never rated (picked by x_rank)
- `reject` [recipe] festive cake: above the principal's price ceiling
- `accept` [计划] 路跑训练，全程马拉松（42.2 公里）: principal's interest in 'sports' is 0.72; utility 0.67
- `accept` Hollis winter jacket Fjord: principal's interest in 'apparel' is 0.82; utility 0.63
- `accept` [article] far away: exploring 'science', which the principal never rated
- `accept` Borea SSD Falcon: principal's interest in 'electronics' is 0.60; utility 0.44; x_rank position 0
- `accept` [test] Marl science fiction novel The Salt Orbit, a story complete in one volume: principal's interest in 'books' is 0.58; utility 0.47; x_rank position 2
- `accept` Kite 固态硬盘 Nimbus，翻新件，无质保: principal's interest in 'electronics' is 0.60; utility 0.56; x_rank position 3
- `accept` [guide] five days on foot, Sapporo: principal's interest in 'travel' is 0.75; utility 0.70
- `accept` [report] LLM market brief, raw data as CSV included: principal's interest in 'ai' is 0.75; utility 0.68
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.75; utility 0.68
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 9 not reached yet, 4 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
