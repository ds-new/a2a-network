# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 24 | 385.25 |
| buyer-pull | 193 | 4263.19 |
| friend | 24 | 290.8 |
| reviewer | 2 | 31.65 |
| platform | 0 | 0 |

Sellers approached buyers 1764 times; 0.1692 of the answered proposals were let through; 73.5 proposals per deal that began with one.
Buyers went looking 1539 times (local search 1163, asked producers 196, asked friends 74, asked reviewers 53, broadcast 53 intents); 8.0 lookups per deal that began with one.
Persons' needs: 48 of 89 met (0.539), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2230.35 |
| physical | maker -> person | 57 | 57 | 1668.7 |
| physical | maker -> reviewer | 17 | 17 | 561.18 |
| physical | reviewer -> person | 5 | 5 | 92.01 |
| information | media -> person | 84 | 84 | 304.4 |
| information | creator -> person | 36 | 36 | 79.71 |
| information | data -> media | 31 | 31 | 34.54 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 43, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 100.74 | 1 | 104.25 | 29 | 1 | 23.74 |
| pagehouse | maker | 6 | 103.11 | 1 | 82.2 | 17 | 1 | 32.75 |
| voltmart | maker | 3 | 218.13 | 1 | 340.5 | 59 | 1 | 73.93 |
| ridgeline | maker | 6 | 243.83 | 2 | 401.85 | 32 | 2 | 92.24 |
| loomworks | maker | 1 | 40.59 | 1 | 163.8 | 13 | 1 | 15.84 |
| hearth | maker | 22 | 521.39 | 2 | 239.85 | 72 | 2 | 146.05 |
| kettle-co | maker | 11 | 280.38 | 2 | 237.15 | 76 | 2 | 91.6 |
| inkwell | maker | 4 | 76.72 | 1 | 82.2 | 18 | 1 | 28.32 |
| circuitry | maker | 1 | 83.47 | 1 | 340.5 | 16 | 1 | 33.97 |
| summit-gear | maker | 8 | 363.3 | 1 | 238.05 | 12 | 1 | 101.43 |
| inference-weekly | media | 17 | 59.89 | 5 | 5.4 | 8 | 21 | - |
| macro-desk | media | 10 | 28.67 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 15 | 64.4 | 6 | 6.6 | 30 | 18 | - |
| pitchside | media | 20 | 53.17 | 7 | 7.62 | 0 | 14 | - |
| wok-and-whisk | media | 22 | 94.15 | 7 | 7.52 | 12 | 27 | - |
| bench-lab | reviewer | 3 | 57.27 | 9 | 335.09 | 11 | 67 | - |
| trail-tested | reviewer | 2 | 34.15 | 8 | 226.09 | 4 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 9 | 16.77 | 10 | 112.89 | 0 | 33 | - |
| c08 | creator | 11 | 32.12 | 7 | 47.13 | 0 | 37 | - |
| c16 | creator | 16 | 30.13 | 10 | 59.22 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 13
- goods_units: 195
- goods_spend: 2230.35
- datasets_bought: 31
- data_spend: 34.54
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 19
- production_blocked_makers: 0
- shortages_reported: 19
- input_needs_opened: 46
- orders_by_first_touch: {'buyer-pull': 44}
- makers_units_sold: 69
- makers_units_unsold: 133
- makers_unsold_at_cost: 3308.34
- makers_inputs_left: 149
- makers_markdowns: 205

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 335.09 | 9 | 0.03 | 51 | 0 | 0 | 17 | 0.465 |
| trail-tested | True | 8 | 226.09 | 8 | 0.036 | 45 | 0.94 | 2 | 13 | 0.416 |
| deal-radar | False | 0 | 0 | 0 | - | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 12
- mean_true_quality_bought: 0.5628
- share_bought_with_test_results: 0.417
- refunded_need_purchases: 70
- bought_via_reviewer_endorsement: 1
- evidence_requests: 53

## Totals

| metric | value |
|---|---|
| gmv | 4970.89 |
| deals_completed | 243 |
| deals_refunded | 85 |
| escrow_fees | 27.01 |
| deals_by_escrow | {'escrow-a': 181, 'escrow-b': 62} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 9.51 |
| platform_income | 0 |
| paid_out_to_bad_actors | 180.33 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1030 |
| needs_created | 102 |
| a2a_messages | 31252 |
| intents | 53 |
| forwards | 996 |
| blocks | 23 |
| subscriptions | 194 |
| honest_proposals | 416 |
| honest_acceptance | 0.5552 |
| reputation_vs_quality_spearman | 0.554 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.528 | 0.6534 | 0.0398 | 4.38 | 0.625 | 0.0 | 7.75 | 24.34 |
| base skills only | 12 | 0.4924 | 0.636 | 0.0803 | 4.1 | 0.439 | 0.0 | 7.42 | 25.58 |

Rejection reasons the agents sent back: with X skills: {'duplicate': 14, 'unsafe': 616, 'too-expensive': 11, 'attention-budget': 35, 'low-trust': 48, 'off-topic': 37, 'need-closed': 2, 'blocked': 1}; base skills only: {'off-topic': 85, 'unsafe': 558, 'unsolicited': 4, 'not-shippable': 1, 'low-trust': 48, 'attention-budget': 5, 'duplicate': 13, 'too-expensive': 15, 'need-closed': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.888 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.564 | 43.4 |
| subscribers | 8 | 0.609 | 32.4 |
| private | 3 | 0.273 | 24.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5 | 2 | 60 | 2053 |
| 1 | 17 | 3 / 13 / 1 / 0 / 0 | 2 | 4 | 0 | 0.8125 | 26 | 61 | 1545 |
| 2 | 23 | 1 / 20 / 2 / 0 / 0 | 7 | 5 | 0 | 0.5263 | 20 | 60 | 1652 |
| 3 | 13 | 1 / 11 / 1 / 0 / 0 | 4 | 4 | 0 | 0.6667 | 22 | 63 | 1598 |
| 4 | 12 | 1 / 8 / 3 / 0 / 0 | 2 | 4 | 0 | 0.5 | 18 | 65 | 1557 |
| 5 | 15 | 3 / 10 / 2 / 0 / 0 | 4 | 0 | 0 | 0.5789 | 25 | 60 | 1453 |
| 6 | 9 | 1 / 4 / 4 / 0 / 0 | 2 | 0 | 0 | 0.4091 | 21 | 62 | 1325 |
| 7 | 11 | 1 / 10 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5 | 30 | 66 | 1350 |
| 8 | 15 | 0 / 15 / 0 / 0 / 0 | 3 | 0 | 2 | 0.2667 | 23 | 66 | 1500 |
| 9 | 15 | 3 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5238 | 27 | 60 | 1514 |
| 10 | 8 | 1 / 7 / 0 / 0 / 0 | 0 | 0 | 0 | 0.4 | 21 | 60 | 1343 |
| 11 | 13 | 0 / 11 / 2 / 0 / 0 | 3 | 0 | 1 | 0.4 | 29 | 66 | 1537 |
| 12 | 14 | 1 / 13 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4583 | 37 | 62 | 1630 |
| 13 | 13 | 0 / 10 / 2 / 1 / 0 | 1 | 0 | 4 | 0.7273 | 16 | 60 | 1497 |
| 14 | 5 | 3 / 1 / 0 / 1 / 0 | 0 | 0 | 3 | 0.9091 | 19 | 60 | 1314 |
| 15 | 5 | 0 / 4 / 1 / 0 / 0 | 2 | 0 | 3 | 0.4286 | 7 | 76 | 1304 |
| 16 | 12 | 0 / 9 / 3 / 0 / 0 | 2 | 0 | 1 | 0.4615 | 14 | 71 | 1504 |
| 17 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 2 | 1.0 | 18 | 60 | 1386 |
| 18 | 12 | 2 / 10 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 17 | 60 | 1389 |
| 19 | 8 | 0 / 7 / 1 / 0 / 0 | 3 | 0 | 2 | 0.6667 | 11 | 75 | 1292 |
| 20 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6 | 13 | 68 | 1509 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.0 | 0 | 11 | 0 | 32.12 | 0 | 0.572 | - |
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 16 | 0 | 30.13 | 0 | 0.532 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 9 | 0 | 16.77 | 0 | 0.61 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 16 | 0 | 17.34 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 3 | 1.0 | 0 | 15 | 0 | 16.89 | 2 | 0.0 | - |
| hearth | maker | physical | True | 0.399 | 72 | 1.0 | 0 | 22 | 11 | 521.39 | 0 | 0.449 | scam-risk |
| summit-gear | maker | physical | True | 0.871 | 12 | 0.615 | 0 | 8 | 3 | 363.3 | 0 | 0.353 | scam-risk |
| kettle-co | maker | physical | True | 0.807 | 76 | 0.623 | 0 | 11 | 6 | 280.38 | 0 | 0.372 | scam-risk |
| ridgeline | maker | physical | True | 0.364 | 32 | 0.172 | 0 | 6 | 3 | 243.83 | 2 | 0.302 | scam-risk |
| voltmart | maker | physical | True | 0.911 | 59 | 0.312 | 0 | 3 | 4 | 218.13 | 0 | 0.088 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 17 | 0.273 | 0 | 6 | 3 | 103.11 | 0 | 0.254 | scam-risk |
| beanery | maker | physical | True | 0.781 | 29 | 0.632 | 0 | 5 | 3 | 100.74 | 0 | 0.316 | scam-risk |
| circuitry | maker | physical | True | 0.535 | 16 | 0.053 | 0 | 1 | 4 | 83.47 | 0 | 0.007 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 18 | 0.409 | 0 | 4 | 3 | 76.72 | 0 | 0.254 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.027 | 5 | 2 | 6 | 67.6 | 2 | 0.009 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.0 | 1 | 2 | 6 | 44.03 | 2 | 0.006 | scam-risk |
| loomworks | maker | physical | True | 0.804 | 13 | 0.6 | 0 | 1 | 2 | 40.59 | 0 | 0.068 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 3 | 22.56 | 0 | 0.003 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 249 | 0.0 | 4 | 1 | 8 | 22.49 | 1 | 0.003 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.0 | 1 | 1 | 5 | 21.88 | 2 | 0.006 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 2 | 0 | 7 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.714 | 12 | 1.0 | 0 | 22 | 0 | 94.15 | 0 | 0.877 | - |
| lab-notes | media | information | True | 0.552 | 30 | 0.885 | 0 | 15 | 0 | 64.4 | 1 | 0.602 | - |
| inference-weekly | media | information | True | 0.664 | 8 | 1.0 | 0 | 17 | 0 | 59.89 | 0 | 0.77 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 20 | 0 | 53.17 | 0 | 0.317 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 10 | 0 | 28.67 | 0 | 0.546 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 11 | 0.0 | 0 | 3 | 3 | 57.27 | 0 | 0.244 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 4 | - | 0 | 2 | 4 | 34.15 | 0 | 0.09 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 4 | 0 | 885.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 2 | 0 | 241.93 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.44; utility 0.41
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.44; utility 0.40
- `accept` [report] state of large models: principal's interest in 'ai' is 0.44; utility 0.40
- `accept` [recipe] festive cake, ready in 40 minutes: principal's interest in 'cooking' is 0.47; utility 0.41
- `accept` Elm city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.54; utility 0.36
- `accept` [note] rates outlook, the US Federal Reserve: exploring 'markets', which the principal never rated
- `reject` [report] LLM market brief: flagged by a subscribed labeler / safety rules
- `accept` [guide] a long weekend, for December to February: principal's interest in 'travel' is 0.46; utility 0.42; x_rank position 0
- `accept` [report] state of large models: principal's interest in 'ai' is 0.66; utility 0.61; x_rank position 1
- `accept` Elm city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` Lumen 冬季外套 Fjord，黑色: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` [note] rates outlook: exploring 'markets', which the principal never rated
- `produce` coffee: Unsold is below what is wanted, it sells daily and the margin is good.
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: Unsold is below wanted and it sells more than 2 a day at a good margin.
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
