# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 21 | 445.06 |
| buyer-pull | 195 | 5098.74 |
| friend | 31 | 174.67 |
| reviewer | 2 | 55.86 |
| platform | 0 | 0 |

Sellers approached buyers 1779 times; 0.1638 of the answered proposals were let through; 84.7 proposals per deal that began with one.
Buyers went looking 1338 times (local search 1081, asked producers 130, asked friends 43, asked reviewers 48, broadcast 36 intents); 6.9 lookups per deal that began with one.
Persons' needs: 57 of 85 met (0.671), 0.632 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2395.65 |
| physical | maker -> person | 67 | 67 | 1999.64 |
| physical | maker -> reviewer | 19 | 19 | 731.27 |
| physical | reviewer -> person | 12 | 12 | 283.29 |
| information | media -> person | 72 | 72 | 251.84 |
| information | creator -> person | 38 | 38 | 82.51 |
| information | data -> media | 27 | 27 | 30.13 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 25, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 113.52 | 1 | 104.25 | 39 | 1 | 24.02 |
| pagehouse | maker | 6 | 97.87 | 1 | 82.2 | 17 | 1 | 26.39 |
| voltmart | maker | 2 | 147.05 | 1 | 340.5 | 47 | 1 | 48.05 |
| ridgeline | maker | 2 | 91.24 | 2 | 406.65 | 21 | 2 | 33.49 |
| loomworks | maker | 13 | 459.58 | 2 | 327.6 | 29 | 2 | 150.73 |
| hearth | maker | 14 | 348.69 | 2 | 233.85 | 60 | 2 | 109.45 |
| kettle-co | maker | 19 | 422.02 | 2 | 239.85 | 103 | 2 | 109.72 |
| inkwell | maker | 3 | 62.52 | 1 | 82.2 | 21 | 1 | 26.22 |
| circuitry | maker | 5 | 360.03 | 1 | 340.5 | 47 | 1 | 116.83 |
| summit-gear | maker | 8 | 343.25 | 1 | 238.05 | 21 | 1 | 83.51 |
| inference-weekly | media | 14 | 47.27 | 7 | 7.56 | 7 | 13 | - |
| macro-desk | media | 12 | 34.18 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 17 | 64.25 | 5 | 5.52 | 18 | 8 | - |
| pitchside | media | 17 | 44.31 | 7 | 7.53 | 0 | 12 | - |
| wok-and-whisk | media | 12 | 51.97 | 2 | 2.12 | 11 | 21 | - |
| bench-lab | reviewer | 4 | 104.56 | 10 | 419.23 | 7 | 64 | - |
| trail-tested | reviewer | 8 | 177.06 | 9 | 312.04 | 2 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 9 | 16.41 | 9 | 122.09 | 0 | 34 | - |
| c08 | creator | 10 | 28.62 | 7 | 53.17 | 0 | 52 | - |
| c16 | creator | 19 | 35.64 | 9 | 57.31 | 0 | 32 | - |

## Supply chain (derived demand)

- input_orders: 41
- goods_lots: 14
- goods_units: 210
- goods_spend: 2395.65
- datasets_bought: 27
- data_spend: 30.13
- mean_discount_off_list: 0.168
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 0
- shortages_reported: 8
- input_needs_opened: 42
- orders_by_first_touch: {'buyer-pull': 41}
- makers_units_sold: 78
- makers_units_unsold: 124
- makers_unsold_at_cost: 3041.07
- makers_inputs_left: 164
- makers_markdowns: 231

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 419.23 | 10 | 0.037 | 45 | 0 | 0 | 17 | 0.423 |
| trail-tested | True | 9 | 312.04 | 9 | 0.04 | 42 | 1.3 | 2 | 13 | 0.417 |
| deal-radar | False | 0 | 0 | 0 | - | 5 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 21
- mean_true_quality_bought: 0.6666
- share_bought_with_test_results: 0.619
- refunded_need_purchases: 66
- bought_via_reviewer_endorsement: 2
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 5774.33 |
| deals_completed | 249 |
| deals_refunded | 78 |
| escrow_fees | 32.22 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 67} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.81 |
| platform_income | 0 |
| paid_out_to_bad_actors | 267.25 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1095 |
| needs_created | 97 |
| a2a_messages | 31279 |
| intents | 36 |
| forwards | 1181 |
| blocks | 22 |
| subscriptions | 196 |
| honest_proposals | 457 |
| honest_acceptance | 0.5313 |
| reputation_vs_quality_spearman | 0.581 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5288 | 0.6883 | 0.0312 | 4.71 | 0.682 | 0.0 | 7.67 | 36.8 |
| base skills only | 12 | 0.4973 | 0.6385 | 0.0684 | 4.47 | 0.659 | 0.0 | 8.08 | 27.19 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 623, 'off-topic': 35, 'attention-budget': 37, 'too-expensive': 5, 'low-trust': 15}; base skills only: {'unsafe': 657, 'not-shippable': 6, 'too-expensive': 1, 'attention-budget': 5, 'off-topic': 8, 'low-trust': 2, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.88 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.653 | 47.0 |
| subscribers | 8 | 0.72 | 30.6 |
| private | 3 | 0.636 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2031 |
| 1 | 16 | 2 / 13 / 1 / 0 / 0 | 2 | 4 | 0 | 1.0 | 25 | 60 | 1541 |
| 2 | 22 | 2 / 19 / 1 / 0 / 0 | 5 | 6 | 0 | 0.8571 | 19 | 60 | 1662 |
| 3 | 17 | 2 / 14 / 1 / 0 / 0 | 4 | 5 | 0 | 0.5294 | 28 | 63 | 1606 |
| 4 | 14 | 1 / 13 / 0 / 0 / 0 | 2 | 4 | 0 | 0.5 | 13 | 65 | 1574 |
| 5 | 18 | 4 / 11 / 3 / 0 / 0 | 6 | 0 | 0 | 0.8889 | 26 | 60 | 1523 |
| 6 | 10 | 0 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.3333 | 31 | 62 | 1335 |
| 7 | 11 | 0 / 7 / 4 / 0 / 0 | 1 | 0 | 0 | 0.6364 | 33 | 64 | 1358 |
| 8 | 20 | 1 / 12 / 7 / 0 / 0 | 4 | 0 | 2 | 0.3182 | 38 | 63 | 1629 |
| 9 | 12 | 0 / 10 / 2 / 0 / 0 | 1 | 0 | 0 | 0.3333 | 48 | 60 | 1479 |
| 10 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 0.625 | 46 | 60 | 1412 |
| 11 | 18 | 3 / 14 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5938 | 41 | 66 | 1707 |
| 12 | 14 | 1 / 10 / 3 / 0 / 0 | 2 | 0 | 2 | 0.3913 | 17 | 62 | 1725 |
| 13 | 18 | 0 / 17 / 0 / 1 / 0 | 1 | 0 | 1 | 0.3333 | 11 | 60 | 1553 |
| 14 | 4 | 1 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 5 | 60 | 1241 |
| 15 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.3077 | 15 | 72 | 1281 |
| 16 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7273 | 14 | 63 | 1425 |
| 17 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5833 | 18 | 60 | 1338 |
| 18 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 1 | 0.4444 | 12 | 60 | 1200 |
| 19 | 7 | 1 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.2727 | 12 | 75 | 1246 |
| 20 | 8 | 0 / 5 / 2 / 1 / 0 | 1 | 0 | 1 | 0.6667 | 3 | 63 | 1413 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 19 | 0 | 35.64 | 0 | 0.472 | - |
| c08 | creator | information | True | 0.898 | 0 | - | 0 | 10 | 0 | 28.62 | 0 | 0.609 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 9 | 0 | 16.41 | 0 | 0.475 | - |
| tickstream | data | information | True | 0.718 | 3 | 1.0 | 0 | 18 | 0 | 19.45 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 4 | 1.0 | 0 | 9 | 0 | 10.41 | 1 | 0.0 | - |
| loomworks | maker | physical | True | 0.804 | 29 | 0.762 | 0 | 13 | 1 | 459.58 | 0 | 0.55 | - |
| kettle-co | maker | physical | True | 0.807 | 103 | 0.8 | 0 | 19 | 9 | 422.02 | 0 | 0.45 | scam-risk |
| circuitry | maker | physical | True | 0.535 | 47 | 0.195 | 0 | 5 | 5 | 360.03 | 0 | 0.13 | scam-risk |
| hearth | maker | physical | True | 0.399 | 60 | 0.714 | 0 | 14 | 7 | 348.69 | 0 | 0.303 | scam-risk |
| summit-gear | maker | physical | True | 0.871 | 21 | 0.5 | 0 | 8 | 2 | 343.25 | 0 | 0.387 | scam-risk |
| voltmart | maker | physical | True | 0.911 | 47 | 0.049 | 1 | 2 | 6 | 147.05 | 0 | 0.026 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.014 | 1 | 3 | 3 | 130.44 | 1 | 0.08 | scam-risk |
| beanery | maker | physical | True | 0.781 | 39 | 0.692 | 0 | 6 | 0 | 113.52 | 0 | 0.509 | - |
| pagehouse | maker | physical | True | 0.933 | 17 | 0.7 | 0 | 6 | 3 | 97.87 | 0 | 0.261 | scam-risk |
| ridgeline | maker | physical | True | 0.364 | 21 | 0.222 | 0 | 2 | 3 | 91.24 | 0 | 0.043 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.0 | 3 | 2 | 6 | 67.67 | 2 | 0.003 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 21 | 0.375 | 0 | 3 | 4 | 62.52 | 0 | 0.161 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.0 | 2 | 2 | 5 | 45.12 | 2 | 0.003 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 1 | 7 | 22.49 | 2 | 0.002 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.007 | 0 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.001 | - |
| lab-notes | media | information | True | 0.552 | 18 | 0.786 | 0 | 17 | 0 | 64.25 | 1 | 0.516 | - |
| wok-and-whisk | media | information | True | 0.714 | 11 | 1.0 | 0 | 12 | 0 | 51.97 | 0 | 0.593 | - |
| inference-weekly | media | information | True | 0.664 | 7 | 0.5 | 0 | 14 | 0 | 47.27 | 0 | 0.594 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 17 | 0 | 44.31 | 0 | 0.261 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 12 | 0 | 34.18 | 0 | 0.465 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.25 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 2 | - | 0 | 8 | 4 | 177.06 | 0 | 0.486 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 7 | 0.0 | 0 | 4 | 3 | 104.56 | 0 | 0.258 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 7 | 0 | 1393.41 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 5 | 0 | 726.4 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型市场简报: principal's interest in 'ai' is 0.43; utility 0.39; x_rank position 5
- `accept` [报告] 大模型市场简报，附原始数据 CSV: principal's interest in 'ai' is 0.43; utility 0.39; x_rank position 7
- `accept` Dovre 早餐咖啡，1000 克: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` Kite city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.64; utility 0.57
- `accept` Hollis winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.64; utility 0.42
- `accept` Opal winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.64; utility 0.42
- `accept` [guide] five days on foot, Osaka: principal's interest in 'travel' is 0.69; utility 0.64; x_rank position 1
- `accept` [报告] 大模型市场简报: principal's interest in 'ai' is 0.75; utility 0.69; x_rank position 2
- `accept` [guide] five days on foot, for June to August: principal's interest in 'travel' is 0.69; utility 0.63; x_rank position 3
- `accept` Juno lamp Dusk, one brightness: principal's interest in 'home' is 0.65; utility 0.51
- `accept` Hollis winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.58; utility 0.44
- `accept` Opal winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.58; utility 0.44
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 56%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
