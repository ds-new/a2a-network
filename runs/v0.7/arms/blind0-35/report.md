# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 490.38 |
| buyer-pull | 145 | 4523.1 |
| friend | 21 | 215.5 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1867 times; 0.1934 of the answered proposals were let through; 54.9 proposals per deal that began with one.
Buyers went looking 1463 times (local search 1164, asked producers 159, asked friends 30, asked reviewers 59, broadcast 51 intents); 10.1 lookups per deal that began with one.
Persons' needs: 70 of 114 met (0.614), 0.771 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2602.2 |
| physical | maker -> person | 43 | 43 | 1412.58 |
| physical | maker -> reviewer | 16 | 16 | 683.53 |
| physical | reviewer -> person | 5 | 5 | 181.46 |
| information | media -> person | 46 | 46 | 194.38 |
| information | creator -> person | 44 | 44 | 114.72 |
| information | data -> media | 32 | 32 | 40.11 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 92, 'reviewer': 0, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 46.0 | 1 | 102.75 | 10 | 1 | 16.75 |
| pagehouse | maker | 3 | 54.66 | 1 | 84.15 | 31 | 1 | 18.36 |
| voltmart | maker | 1 | 76 | 1 | 352.05 | 11 | 1 | 26.5 |
| ridgeline | maker | 16 | 611.72 | 2 | 395.1 | 123 | 2 | 176.04 |
| loomworks | maker | 5 | 171.56 | 1 | 167.55 | 36 | 1 | 50.14 |
| hearth | maker | 3 | 76.25 | 2 | 242.4 | 12 | 2 | 26.2 |
| kettle-co | maker | 11 | 264.67 | 2 | 242.4 | 60 | 2 | 77.39 |
| inkwell | maker | 5 | 76.05 | 1 | 84.15 | 28 | 1 | 16.54 |
| circuitry | maker | 6 | 456.2 | 2 | 704.1 | 62 | 2 | 159.2 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 3 | 1 | 20.25 |
| inference-weekly | media | 8 | 38.73 | 8 | 10.96 | 23 | 14 | - |
| macro-desk | media | 13 | 53.51 | 9 | 10.2 | 38 | 18 | - |
| lab-notes | media | 8 | 38.41 | 6 | 7.81 | 14 | 6 | - |
| pitchside | media | 10 | 27.49 | 4 | 4.92 | 8 | 11 | - |
| wok-and-whisk | media | 7 | 30.38 | 5 | 6.22 | 17 | 36 | - |
| bench-lab | reviewer | 4 | 146.87 | 10 | 439.65 | 3 | 68 | - |
| trail-tested | reviewer | 1 | 33.62 | 6 | 243.88 | 15 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 10 | 16.49 | 3 | 10.29 | 0 | 46 | - |
| c08 | creator | 14 | 44.48 | 4 | 29.26 | 10 | 47 | - |
| c16 | creator | 20 | 51.34 | 1 | 39.77 | 0 | 54 | - |

## Supply chain (derived demand)

- input_orders: 46
- goods_lots: 14
- goods_units: 210
- goods_spend: 2602.2
- datasets_bought: 32
- data_spend: 40.11
- mean_discount_off_list: 0.1805
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 1
- shortages_reported: 8
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 46}
- makers_units_sold: 53
- makers_units_unsold: 148
- makers_unsold_at_cost: 3754.19
- makers_inputs_left: 165
- makers_markdowns: 246

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 439.65 | 10 | 0.05 | 56 | 0 | 0 | 20 | 0.436 |
| trail-tested | True | 6 | 243.88 | 6 | 0.042 | 57 | 0 | 0 | 17 | 0.38 |
| deal-radar | False | 0 | 0 | 0 | - | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 12
- mean_true_quality_bought: 0.3707
- share_bought_with_test_results: 0.5
- refunded_need_purchases: 56
- bought_via_reviewer_endorsement: 0
- evidence_requests: 59

## Totals

| metric | value |
|---|---|
| gmv | 5228.98 |
| deals_completed | 200 |
| deals_refunded | 75 |
| escrow_fees | 27.75 |
| deals_by_escrow | {'escrow-a': 169, 'escrow-b': 31} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.13 |
| platform_income | 0 |
| paid_out_to_bad_actors | 194.54 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1157 |
| needs_created | 124 |
| a2a_messages | 30552 |
| intents | 51 |
| forwards | 1056 |
| blocks | 24 |
| subscriptions | 171 |
| honest_proposals | 512 |
| honest_acceptance | 0.5874 |
| reputation_vs_quality_spearman | 0.737 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4862 | 0.6415 | 0.0527 | 3.69 | 0.464 | 0.0 | 4.75 | 20.36 |
| base skills only | 12 | 0.5014 | 0.6886 | 0.0725 | 4.82 | 0.759 | 0.0 | 6.75 | 14.96 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 816, 'blocked': 3, 'off-topic': 30, 'duplicate': 1, 'too-expensive': 8, 'attention-budget': 12}; base skills only: {'unsafe': 380, 'not-shippable': 6, 'attention-budget': 39, 'too-expensive': 4, 'off-topic': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.534 | 50.9 |
| subscribers | 8 | 0.769 | 33.1 |
| private | 3 | 0.529 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2009 |
| 1 | 24 | 4 / 19 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9412 | 26 | 60 | 1606 |
| 2 | 19 | 3 / 16 / 0 / 0 / 0 | 6 | 6 | 0 | 0.8333 | 30 | 60 | 1631 |
| 3 | 19 | 3 / 15 / 1 / 0 / 0 | 6 | 4 | 0 | 0.4706 | 39 | 63 | 1659 |
| 4 | 18 | 5 / 12 / 1 / 0 / 0 | 6 | 1 | 0 | 0.5769 | 31 | 66 | 1696 |
| 5 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 1 | 0 | 0.7826 | 32 | 60 | 1388 |
| 6 | 8 | 1 / 5 / 2 / 0 / 0 | 3 | 0 | 0 | 0.32 | 30 | 62 | 1376 |
| 7 | 5 | 1 / 2 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5 | 25 | 64 | 1273 |
| 8 | 14 | 2 / 9 / 3 / 0 / 0 | 3 | 0 | 0 | 0.5417 | 40 | 63 | 1581 |
| 9 | 14 | 1 / 10 / 3 / 0 / 0 | 4 | 0 | 0 | 0.6061 | 50 | 60 | 1501 |
| 10 | 11 | 2 / 6 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8636 | 35 | 60 | 1441 |
| 11 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.4211 | 28 | 66 | 1266 |
| 12 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5294 | 24 | 65 | 1406 |
| 13 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 1 | 0.4 | 14 | 60 | 1355 |
| 14 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.2667 | 20 | 60 | 1332 |
| 15 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5 | 16 | 72 | 1281 |
| 16 | 8 | 2 / 6 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6429 | 20 | 71 | 1433 |
| 17 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 3 | 60 | 1257 |
| 18 | 8 | 1 / 7 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6923 | 23 | 60 | 1313 |
| 19 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5 | 19 | 75 | 1365 |
| 20 | 6 | 0 / 4 / 2 / 0 / 0 | 1 | 0 | 0 | 1.0 | 5 | 78 | 1383 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 0 | - | 0 | 20 | 0 | 51.34 | 0 | 0.638 | - |
| c08 | creator | information | True | 0.806 | 10 | 1.0 | 0 | 14 | 0 | 44.48 | 0 | 0.754 | - |
| c00 | creator | information | True | 0.779 | 0 | - | 0 | 10 | 0 | 16.49 | 0 | 0.556 | - |
| tickstream | data | information | True | 0.609 | 3 | 1.0 | 0 | 19 | 0 | 24.05 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 5 | 1.0 | 0 | 13 | 0 | 15.74 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.535 | 123 | 0.468 | 1 | 16 | 8 | 611.72 | 0 | 0.405 | scam-risk |
| circuitry | maker | physical | True | 0.743 | 62 | 0.306 | 1 | 6 | 3 | 456.2 | 0 | 0.343 | scam-risk |
| kettle-co | maker | physical | True | 0.329 | 60 | 0.73 | 0 | 11 | 5 | 264.67 | 0 | 0.224 | scam-risk |
| loomworks | maker | physical | True | 0.932 | 36 | 0.207 | 0 | 5 | 3 | 171.56 | 0 | 0.18 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.014 | 1 | 2 | 4 | 90.09 | 2 | 0.007 | scam-risk |
| hearth | maker | physical | True | 0.472 | 12 | 0.571 | 0 | 3 | 3 | 76.25 | 0 | 0.1 | scam-risk |
| inkwell | maker | physical | True | 0.364 | 28 | 0.417 | 0 | 5 | 3 | 76.05 | 0 | 0.085 | scam-risk |
| voltmart | maker | physical | True | 0.402 | 11 | 0.667 | 0 | 1 | 2 | 76 | 0 | 0.072 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.0 | 4 | 2 | 6 | 58.23 | 1 | 0.026 | scam-risk |
| pagehouse | maker | physical | True | 0.739 | 31 | 0.44 | 0 | 3 | 4 | 54.66 | 0 | 0.057 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 3 | 0.0 | 0 | 1 | 2 | 53.25 | 0 | 0.075 | scam-risk |
| beanery | maker | physical | True | 0.363 | 10 | 0.7 | 0 | 2 | 1 | 46.0 | 3 | 0.094 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.0 | 3 | 1 | 5 | 22.56 | 2 | 0.004 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.0 | 1 | 1 | 6 | 22.56 | 2 | 0.004 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.0 | 4 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 66 | 0.0 | 0 | 0 | 6 | 0 | 0 | 0.0 | - |
| macro-desk | media | information | True | 0.829 | 38 | 0.973 | 0 | 13 | 0 | 53.51 | 0 | 0.521 | - |
| inference-weekly | media | information | True | 0.768 | 23 | 1.0 | 0 | 8 | 0 | 38.73 | 0 | 0.341 | - |
| lab-notes | media | information | True | 0.766 | 14 | 1.0 | 0 | 8 | 0 | 38.41 | 0 | 0.322 | - |
| wok-and-whisk | media | information | True | 0.79 | 17 | 1.0 | 0 | 7 | 0 | 30.38 | 0 | 0.502 | - |
| pitchside | media | information | True | 0.666 | 8 | 0.75 | 0 | 10 | 0 | 27.49 | 0 | 0.548 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.625 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 3 | 0.0 | 0 | 4 | 2 | 146.87 | 0 | 0.478 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 15 | 0.0 | 0 | 1 | 4 | 33.62 | 0 | 0.032 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 6 | 0 | 1605.93 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 4 | 0 | 500.88 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.79; utility 0.72
- `accept` [plan] road running, 16 weeks: principal's interest in 'sports' is 0.66; utility 0.63
- `accept` [plan] road running, for runners with 60 km a week behind them: principal's interest in 'sports' is 0.66; utility 0.61
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.72; utility 0.67
- `accept` [report] state of large models: principal's interest in 'ai' is 0.60; utility 0.56
- `accept` [recipe] festive cake: exploring 'cooking', which the principal never rated
- `reject` Calla house blend coffee: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `accept` [guide] a long weekend, bars and night life: principal's interest in 'travel' is 0.57; utility 0.52
- `accept` Dovre 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.47; utility 0.32
- `accept` Opal winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.75; utility 0.50
- `accept` [报告] 大模型市场简报: principal's interest in 'ai' is 0.32; utility 0.29; recommended by a friend
- `reject` [plan] road running: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 44%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 8 not reached yet, 3 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
