# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 32 | 394.64 |
| buyer-pull | 222 | 6082.16 |
| friend | 27 | 286.98 |
| reviewer | 1 | 32.92 |
| platform | 0 | 0 |

Sellers approached buyers 1988 times; 0.3095 of the answered proposals were let through; 62.1 proposals per deal that began with one.
Buyers went looking 1971 times (local search 1225, asked producers 409, asked friends 210, asked reviewers 50, broadcast 77 intents); 8.9 lookups per deal that began with one.
Persons' needs: 89 of 111 met (0.802), 0.528 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2617.8 |
| physical | maker -> person | 69 | 69 | 2542.07 |
| physical | maker -> reviewer | 24 | 24 | 925.82 |
| physical | reviewer -> person | 9 | 9 | 218.44 |
| information | media -> person | 68 | 68 | 280.81 |
| information | creator -> person | 55 | 55 | 158.7 |
| information | data -> media | 43 | 43 | 53.06 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 151, 'reviewer': 11, 'creator': 22}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 60.65 | 1 | 102.75 | 5 | 1 | 14.45 |
| pagehouse | maker | 8 | 130.28 | 1 | 84.15 | 35 | 1 | 37.44 |
| voltmart | maker | 5 | 330.27 | 1 | 352.05 | 23 | 1 | 82.77 |
| ridgeline | maker | 18 | 728.39 | 2 | 402.9 | 142 | 2 | 225.39 |
| loomworks | maker | 9 | 307.9 | 1 | 175.35 | 58 | 1 | 88.77 |
| hearth | maker | 3 | 84.98 | 2 | 242.4 | 9 | 2 | 32.45 |
| kettle-co | maker | 14 | 345.4 | 2 | 242.4 | 37 | 2 | 112.44 |
| inkwell | maker | 7 | 127.65 | 1 | 84.15 | 24 | 1 | 43.94 |
| circuitry | maker | 12 | 817.88 | 2 | 704.1 | 123 | 2 | 252.12 |
| summit-gear | maker | 2 | 108.62 | 1 | 227.55 | 4 | 1 | 45.45 |
| inference-weekly | media | 8 | 40.0 | 7 | 9.59 | 13 | 17 | - |
| macro-desk | media | 16 | 73.65 | 7 | 7.8 | 39 | 16 | - |
| lab-notes | media | 10 | 41.9 | 14 | 17.03 | 40 | 27 | - |
| pitchside | media | 11 | 30.26 | 6 | 7.38 | 15 | 19 | - |
| wok-and-whisk | media | 23 | 89.38 | 9 | 11.26 | 24 | 55 | - |
| bench-lab | reviewer | 3 | 82.8 | 11 | 458.54 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 134.36 | 7 | 263.25 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 8 | 13.43 | 8 | 107.0 | 1 | 48 | - |
| c08 | creator | 21 | 74.05 | 6 | 67.63 | 13 | 68 | - |
| c16 | creator | 26 | 67.44 | 7 | 133.6 | 5 | 96 | - |

## Supply chain (derived demand)

- input_orders: 57
- goods_lots: 14
- goods_units: 210
- goods_spend: 2617.8
- datasets_bought: 43
- data_spend: 53.06
- mean_discount_off_list: 0.1852
- quotes_compared_per_order: 2.0
- production_blocked: 30
- production_blocked_makers: 0
- shortages_reported: 30
- input_needs_opened: 62
- orders_by_first_touch: {'buyer-pull': 57}
- makers_units_sold: 82
- makers_units_unsold: 126
- makers_unsold_at_cost: 3183.14
- makers_inputs_left: 158
- makers_markdowns: 274

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 458.54 | 11 | 0.048 | 48 | 0 | 0 | 20 | 0.564 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 49 | 0.99 | 1 | 17 | 0.573 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 38
- mean_true_quality_bought: 0.5047
- share_bought_with_test_results: 0.737
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 50

## Totals

| metric | value |
|---|---|
| gmv | 6796.7 |
| deals_completed | 282 |
| deals_refunded | 31 |
| escrow_fees | 36.72 |
| deals_by_escrow | {'escrow-a': 245, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.85 |
| platform_income | 0 |
| paid_out_to_bad_actors | 194.7 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1347 |
| needs_created | 118 |
| a2a_messages | 33321 |
| intents | 77 |
| forwards | 1208 |
| blocks | 18 |
| subscriptions | 219 |
| honest_proposals | 624 |
| honest_acceptance | 0.714 |
| reputation_vs_quality_spearman | 0.759 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4789 | 0.6121 | 0.0621 | 4.6 | 0.784 | 4.0 | 8.67 | 32.15 |
| base skills only | 12 | 0.5046 | 0.6568 | 0.0934 | 5.23 | 0.817 | 0.0 | 8.08 | 23.8 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 276, 'off-topic': 42, 'too-expensive': 29, 'duplicate': 38, 'attention-budget': 117, 'blocked': 3, 'disliked-category': 1}; base skills only: {'off-topic': 25, 'unsafe': 131, 'not-shippable': 26, 'attention-budget': 89, 'too-expensive': 10, 'duplicate': 26, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.906 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.804 | 50.0 |
| subscribers | 8 | 0.85 | 34.4 |
| private | 3 | 0.667 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 2 | 60 | 1990 |
| 1 | 20 | 3 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.9118 | 30 | 60 | 1600 |
| 2 | 26 | 2 / 23 / 1 / 0 / 0 | 7 | 6 | 2 | 1.0 | 30 | 62 | 1713 |
| 3 | 21 | 4 / 15 / 2 / 0 / 0 | 4 | 5 | 0 | 0.8636 | 31 | 64 | 1633 |
| 4 | 25 | 1 / 21 / 3 / 0 / 0 | 5 | 2 | 1 | 0.8519 | 35 | 69 | 1704 |
| 5 | 19 | 2 / 16 / 1 / 0 / 0 | 5 | 3 | 1 | 0.6471 | 26 | 60 | 1657 |
| 6 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6562 | 36 | 62 | 1506 |
| 7 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.72 | 32 | 66 | 1512 |
| 8 | 17 | 5 / 8 / 4 / 0 / 0 | 4 | 0 | 0 | 0.75 | 38 | 64 | 1569 |
| 9 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 2 | 2 | 0.5938 | 40 | 60 | 1604 |
| 10 | 12 | 5 / 6 / 0 / 1 / 0 | 1 | 0 | 0 | 0.6897 | 37 | 66 | 1575 |
| 11 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 3 | 0.619 | 35 | 62 | 1424 |
| 12 | 14 | 0 / 11 / 3 / 0 / 0 | 4 | 0 | 4 | 0.4242 | 39 | 69 | 1587 |
| 13 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7037 | 27 | 60 | 1586 |
| 14 | 13 | 2 / 8 / 3 / 0 / 0 | 1 | 0 | 1 | 0.4615 | 28 | 65 | 1510 |
| 15 | 8 | 1 / 5 / 2 / 0 / 0 | 0 | 0 | 3 | 0.8095 | 23 | 71 | 1510 |
| 16 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8 | 19 | 64 | 1484 |
| 17 | 8 | 0 / 8 / 0 / 0 / 0 | 3 | 2 | 1 | 0.4286 | 25 | 60 | 1524 |
| 18 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8148 | 31 | 60 | 1508 |
| 19 | 14 | 3 / 11 / 0 / 0 / 0 | 4 | 0 | 3 | 0.9565 | 31 | 70 | 1550 |
| 20 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9333 | 29 | 72 | 1575 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.806 | 13 | 0.75 | 0 | 21 | 0 | 74.05 | 0 | 0.623 | - |
| c16 | creator | information | True | 0.521 | 5 | 0.889 | 0 | 26 | 0 | 67.44 | 0 | 0.557 | - |
| c00 | creator | information | True | 0.779 | 1 | 0.4 | 0 | 8 | 0 | 13.43 | 0 | 0.504 | - |
| tickstream | data | information | True | 0.609 | 6 | 1.0 | 0 | 22 | 0 | 26.79 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 8 | 1.0 | 0 | 21 | 0 | 25.84 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 123 | 0.643 | 0 | 12 | 0 | 817.88 | 0 | 0.837 | - |
| ridgeline | maker | physical | True | 0.535 | 142 | 0.826 | 1 | 18 | 3 | 728.39 | 0 | 0.733 | - |
| kettle-co | maker | physical | True | 0.329 | 37 | 0.548 | 0 | 14 | 0 | 345.4 | 0 | 0.469 | - |
| voltmart | maker | physical | True | 0.402 | 23 | 0.467 | 0 | 5 | 0 | 330.27 | 0 | 0.358 | - |
| loomworks | maker | physical | True | 0.932 | 58 | 0.974 | 0 | 9 | 0 | 307.9 | 0 | 0.646 | - |
| pagehouse | maker | physical | True | 0.739 | 35 | 0.645 | 0 | 8 | 0 | 130.28 | 0 | 0.324 | - |
| inkwell | maker | physical | True | 0.364 | 24 | 0.929 | 0 | 7 | 0 | 127.65 | 0 | 0.153 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.041 | 0 | 3 | 5 | 112.65 | 2 | 0.051 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 4 | 0.2 | 0 | 2 | 0 | 108.62 | 0 | 0.372 | - |
| brandz-outlet | maker | physical | False | 0.05 | 263 | 0.043 | 2 | 3 | 3 | 90.23 | 2 | 0.045 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.014 | 1 | 3 | 6 | 90.23 | 2 | 0.016 | scam-risk |
| hearth | maker | physical | True | 0.472 | 9 | 0.267 | 0 | 3 | 0 | 84.98 | 0 | 0.131 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 266 | 0.027 | 1 | 2 | 6 | 67.67 | 2 | 0.021 | scam-risk |
| beanery | maker | physical | True | 0.363 | 5 | 0.286 | 0 | 3 | 0 | 60.65 | 0 | 0.081 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 253 | 0.021 | 3 | 1 | 4 | 35.72 | 2 | 0.005 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.011 | - |
| wok-and-whisk | media | information | True | 0.79 | 24 | 0.941 | 0 | 23 | 0 | 89.38 | 0 | 0.698 | - |
| macro-desk | media | information | True | 0.829 | 39 | 0.884 | 0 | 16 | 0 | 73.65 | 0 | 0.4 | - |
| lab-notes | media | information | True | 0.766 | 40 | 0.672 | 0 | 10 | 0 | 41.9 | 0 | 0.405 | - |
| inference-weekly | media | information | True | 0.768 | 13 | 0.536 | 0 | 8 | 0 | 40.0 | 0 | 0.255 | - |
| pitchside | media | information | True | 0.666 | 15 | 0.875 | 0 | 11 | 0 | 30.26 | 0 | 0.455 | - |
| alpha-leaks | media | information | False | 0.25 | 18 | 0.407 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 6 | 0 | 134.36 | 0 | 0.719 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.333 | 0 | 3 | 0 | 82.8 | 0 | 0.628 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.464 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 8 | 0 | 1954.87 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 2 | 0 | 167.46 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen 圆顶帐篷 Alta: principal's interest in 'outdoor' is 0.81; utility 0.71
- `accept` [计划] 稳步积累，入门级: principal's interest in 'sports' is 0.65; utility 0.59
- `accept` Hollis SSD Falcon, M.2 NVMe: principal's interest in 'electronics' is 0.75; utility 0.54
- `accept` [report] state of large models: principal's interest in 'ai' is 0.76; utility 0.54
- `reject` [计划] 稳步积累: relevant, but attention for this tick is used up
- `reject` [plan] road running, for a marathon (42.2 km): relevant, but attention for this tick is used up
- `accept` [test] Opal 科幻小说《盐轨道》: principal's interest in 'books' is 0.46; utility 0.41; x_rank position 2
- `accept` [article] looking up: principal's interest in 'science' is 0.46; utility 0.40; x_rank position 3
- `reject` Borea house blend coffee: does not match what the principal likes
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.79; utility 0.74
- `accept` [guide] five days on foot, Osaka: principal's interest in 'travel' is 0.79; utility 0.74
- `accept` Iven 煎锅 Ember，适用于燃气灶和电炉，不能用于电磁炉: exploring 'home', which the principal never rated
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 1 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
