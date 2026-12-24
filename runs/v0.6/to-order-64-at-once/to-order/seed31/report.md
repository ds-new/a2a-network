# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 803.59 |
| buyer-pull | 235 | 5457.96 |
| friend | 26 | 356.03 |
| reviewer | 1 | 39.12 |
| platform | 0 | 0 |

Sellers approached buyers 1905 times; 0.3017 of the answered proposals were let through; 56.0 proposals per deal that began with one.
Buyers went looking 1641 times (local search 1124, asked producers 294, asked friends 125, asked reviewers 35, broadcast 63 intents); 7.0 lookups per deal that began with one.
Persons' needs: 82 of 89 met (0.921), 0.439 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 80 | 80 | 2752.08 |
| physical | supplier -> maker | 14 | 210 | 2252.4 |
| physical | maker -> reviewer | 26 | 26 | 960.69 |
| physical | reviewer -> person | 9 | 9 | 223.26 |
| information | media -> person | 67 | 67 | 251.55 |
| information | creator -> person | 57 | 57 | 164.67 |
| information | data -> media | 43 | 43 | 52.05 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 97, 'reviewer': 15, 'creator': 56}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 133.67 | 1 | 99.45 | 51 | 1 | 43.04 |
| pagehouse | maker | 8 | 135.2 | 1 | 81.3 | 14 | 1 | 40.76 |
| voltmart | maker | 8 | 544.92 | 1 | 324.9 | 23 | 1 | 170.28 |
| ridgeline | maker | 18 | 694.3 | 2 | 382.05 | 81 | 2 | 200.14 |
| loomworks | maker | 8 | 273.97 | 1 | 165 | 33 | 1 | 88.47 |
| hearth | maker | 10 | 247.76 | 2 | 225.3 | 38 | 2 | 63.33 |
| kettle-co | maker | 21 | 502.55 | 3 | 351.15 | 91 | 3 | 147.76 |
| inkwell | maker | 4 | 67.41 | 1 | 81.3 | 13 | 1 | 20.19 |
| circuitry | maker | 7 | 455.44 | 1 | 324.9 | 31 | 1 | 124.96 |
| summit-gear | maker | 8 | 362.02 | 1 | 217.05 | 38 | 1 | 105.08 |
| inference-weekly | media | 5 | 23.24 | 7 | 9.24 | 16 | 13 | - |
| macro-desk | media | 3 | 14.47 | 5 | 5.65 | 7 | 13 | - |
| lab-notes | media | 15 | 54.16 | 9 | 10.75 | 16 | 14 | - |
| pitchside | media | 5 | 23.31 | 8 | 9.89 | 19 | 22 | - |
| wok-and-whisk | media | 39 | 134.87 | 14 | 16.52 | 23 | 43 | - |
| bench-lab | reviewer | 4 | 113.64 | 9 | 338.9 | 0 | 64 | - |
| trail-tested | reviewer | 5 | 108.51 | 11 | 417.76 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 28 | - |
| c00 | creator | 17 | 52.73 | 13 | 167.49 | 35 | 32 | - |
| c08 | creator | 32 | 79.58 | 5 | 73.46 | 2 | 56 | - |
| c16 | creator | 8 | 28.69 | 10 | 155.68 | 13 | 60 | - |

## Supply chain (derived demand)

- input_orders: 57
- goods_lots: 14
- goods_units: 210
- goods_spend: 2252.4
- datasets_bought: 43
- data_spend: 52.05
- mean_discount_off_list: 0.1483
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 0
- shortages_reported: 22
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 57}
- makers_units_sold: 98
- makers_units_unsold: 123
- makers_unsold_at_cost: 3023.27
- makers_inputs_left: 145
- makers_markdowns: 230

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.9 | 9 | 0.036 | 35 | 0.78 | 1 | 20 | 0.665 |
| trail-tested | True | 11 | 417.76 | 11 | 0.029 | 34 | 0 | 0 | 16 | 0.594 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.7056
- share_bought_with_test_results: 0.621
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6656.7 |
| deals_completed | 296 |
| deals_refunded | 29 |
| escrow_fees | 35.39 |
| deals_by_escrow | {'escrow-a': 260, 'escrow-b': 36} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.28 |
| platform_income | 0 |
| paid_out_to_bad_actors | 63.15 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1251 |
| needs_created | 98 |
| a2a_messages | 32092 |
| intents | 63 |
| forwards | 1265 |
| blocks | 17 |
| subscriptions | 198 |
| honest_proposals | 553 |
| honest_acceptance | 0.7247 |
| reputation_vs_quality_spearman | 0.723 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5228 | 0.6676 | 0.0522 | 4.49 | 0.957 | 8.0 | 8.92 | 56.07 |
| base skills only | 12 | 0.5214 | 0.6276 | 0.0454 | 5.24 | 0.884 | 12.0 | 8.83 | 54.09 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 221, 'off-topic': 40, 'duplicate': 35, 'attention-budget': 151, 'too-expensive': 23, 'blocked': 1}; base skills only: {'off-topic': 26, 'unsafe': 168, 'not-shippable': 19, 'too-expensive': 24, 'attention-budget': 58, 'duplicate': 29, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.885 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.941 | 53.5 |
| subscribers | 8 | 0.897 | 32.0 |
| private | 3 | 0.889 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.9 | 3 | 60 | 2061 |
| 1 | 19 | 7 / 12 / 0 / 0 / 0 | 3 | 4 | 0 | 1.0 | 32 | 60 | 1584 |
| 2 | 23 | 3 / 19 / 1 / 0 / 0 | 9 | 5 | 1 | 0.8966 | 37 | 61 | 1705 |
| 3 | 26 | 1 / 25 / 0 / 0 / 0 | 6 | 6 | 0 | 0.931 | 33 | 62 | 1734 |
| 4 | 29 | 2 / 25 / 2 / 0 / 0 | 6 | 4 | 1 | 0.6571 | 26 | 64 | 1775 |
| 5 | 15 | 2 / 11 / 2 / 0 / 0 | 2 | 3 | 1 | 0.4186 | 25 | 60 | 1527 |
| 6 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7083 | 21 | 64 | 1382 |
| 7 | 13 | 1 / 12 / 0 / 0 / 0 | 4 | 0 | 2 | 0.8077 | 24 | 66 | 1331 |
| 8 | 14 | 2 / 11 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6897 | 35 | 67 | 1469 |
| 9 | 14 | 1 / 11 / 1 / 1 / 0 | 2 | 2 | 0 | 0.6207 | 38 | 60 | 1552 |
| 10 | 17 | 1 / 13 / 3 / 0 / 0 | 2 | 0 | 1 | 0.8095 | 35 | 60 | 1512 |
| 11 | 16 | 2 / 12 / 2 / 0 / 0 | 2 | 0 | 0 | 0.75 | 34 | 66 | 1492 |
| 12 | 9 | 4 / 3 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6429 | 33 | 69 | 1509 |
| 13 | 13 | 1 / 10 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7727 | 28 | 63 | 1393 |
| 14 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 26 | 60 | 1355 |
| 15 | 18 | 2 / 14 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6364 | 19 | 72 | 1536 |
| 16 | 10 | 0 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.75 | 11 | 63 | 1431 |
| 17 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 18 | 60 | 1421 |
| 18 | 8 | 1 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 0.8571 | 28 | 60 | 1403 |
| 19 | 15 | 2 / 11 / 2 / 0 / 0 | 2 | 0 | 2 | 0.7778 | 26 | 80 | 1470 |
| 20 | 6 | 0 / 5 / 1 / 0 / 0 | 0 | 0 | 1 | 0.5769 | 21 | 64 | 1450 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 2 | 0.385 | 0 | 32 | 0 | 79.58 | 0 | 0.754 | - |
| c00 | creator | information | True | 0.694 | 35 | 1.0 | 0 | 17 | 0 | 52.73 | 0 | 0.616 | - |
| c16 | creator | information | True | 0.608 | 13 | 0.714 | 0 | 8 | 0 | 28.69 | 0 | 0.585 | - |
| fieldwire | data | information | True | 0.894 | 7 | 1.0 | 0 | 24 | 0 | 28.75 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 2 | 1.0 | 0 | 19 | 0 | 22.87 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 81 | 0.902 | 0 | 18 | 0 | 694.3 | 0 | 0.942 | - |
| voltmart | maker | physical | True | 0.771 | 23 | 0.783 | 0 | 8 | 0 | 544.92 | 0 | 0.836 | - |
| kettle-co | maker | physical | True | 0.515 | 91 | 0.643 | 0 | 21 | 0 | 502.55 | 0 | 0.837 | - |
| circuitry | maker | physical | True | 0.925 | 31 | 0.76 | 0 | 7 | 0 | 455.44 | 0 | 0.799 | - |
| summit-gear | maker | physical | True | 0.883 | 38 | 0.828 | 0 | 8 | 0 | 362.02 | 0 | 0.574 | - |
| loomworks | maker | physical | True | 0.817 | 33 | 0.636 | 0 | 8 | 0 | 273.97 | 0 | 0.563 | - |
| hearth | maker | physical | True | 0.723 | 38 | 0.708 | 0 | 10 | 0 | 247.76 | 0 | 0.775 | - |
| pagehouse | maker | physical | True | 0.434 | 14 | 0.5 | 0 | 8 | 0 | 135.2 | 0 | 0.426 | - |
| beanery | maker | physical | True | 0.313 | 51 | 0.515 | 0 | 6 | 0 | 133.67 | 0 | 0.299 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.0 | 1 | 3 | 8 | 111.42 | 2 | 0.019 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.0 | 5 | 2 | 8 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.0 | 0 | 2 | 5 | 67.67 | 2 | 0.026 | scam-risk |
| inkwell | maker | physical | True | 0.517 | 13 | 0.571 | 0 | 4 | 0 | 67.41 | 0 | 0.366 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.007 | 2 | 1 | 2 | 19.08 | 2 | 0.044 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.015 | 1 | 0 | 2 | 0 | 1 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.002 | - |
| wok-and-whisk | media | information | True | 0.74 | 23 | 0.812 | 0 | 39 | 0 | 134.87 | 0 | 0.652 | - |
| lab-notes | media | information | True | 0.59 | 16 | 0.615 | 0 | 15 | 0 | 54.16 | 0 | 0.429 | - |
| pitchside | media | information | True | 0.934 | 19 | 1.0 | 0 | 5 | 0 | 23.31 | 0 | 0.34 | - |
| inference-weekly | media | information | True | 0.732 | 16 | 0.727 | 0 | 5 | 0 | 23.24 | 0 | 0.281 | - |
| macro-desk | media | information | True | 0.711 | 7 | 0.389 | 0 | 3 | 0 | 14.47 | 0 | 0.375 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.333 | 0 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.889 | 0 | 4 | 0 | 113.64 | 0 | 0.805 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 5 | 0 | 108.51 | 0 | 0.834 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.527 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno winter jacket Fjord: principal's interest in 'apparel' is 0.63; utility 0.59; x_rank position 4
- `accept` Marl science fiction novel The Salt Orbit, English edition: principal's interest in 'books' is 0.65; utility 0.56; x_rank position 5
- `accept` [test] Marl science fiction novel The Salt Orbit, English edition: principal's interest in 'books' is 0.65; utility 0.60; x_rank position 7
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.49; utility 0.44; recommended by a friend
- `accept` [note] central banks, the People's Bank of China: principal's interest in 'markets' is 0.49; utility 0.43
- `reject` [note] rates outlook, for the coming week: relevant, but attention for this tick is used up
- `accept` Elm trail runner Moss, EU 42: principal's interest in 'outdoor' is 0.69; utility 0.63; x_rank position 2
- `reject` [test] Marl compact keyboard, clicky blue switches: the same text in another offer
- `reject` [攻略] 五日步行: relevant, but attention for this tick is used up
- `accept` Iven Yirgacheffe coffee: exploring 'coffee', which the principal never rated
- `reject` [菜谱] 夹层蛋糕，40 分钟完成: above the principal's price ceiling
- `reject` [note] rates outlook, for the coming week: relevant, but attention for this tick is used up
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 55%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 71%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
