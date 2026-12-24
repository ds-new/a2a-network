# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 25 | 427.48 |
| buyer-pull | 197 | 5425.62 |
| friend | 33 | 403.35 |
| reviewer | 2 | 32.88 |
| platform | 0 | 0 |

Sellers approached buyers 1865 times; 0.309 of the answered proposals were let through; 74.6 proposals per deal that began with one.
Buyers went looking 1498 times (local search 1056, asked producers 255, asked friends 95, asked reviewers 40, broadcast 52 intents); 7.6 lookups per deal that began with one.
Persons' needs: 66 of 77 met (0.857), 0.636 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 74 | 74 | 2345.57 |
| physical | supplier -> maker | 13 | 195 | 2233.05 |
| physical | maker -> reviewer | 26 | 26 | 1028.92 |
| physical | reviewer -> person | 13 | 13 | 313.79 |
| information | media -> person | 72 | 72 | 273.19 |
| information | creator -> person | 25 | 25 | 57.02 |
| information | data -> media | 34 | 34 | 37.79 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 84, 'reviewer': 18, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 43.4 | 1 | 104.25 | 26 | 1 | 12.6 |
| pagehouse | maker | 3 | 50.85 | 1 | 82.2 | 13 | 1 | 15.67 |
| voltmart | maker | 9 | 592.48 | 1 | 340.5 | 50 | 1 | 168.48 |
| ridgeline | maker | 3 | 119.98 | 2 | 401.85 | 19 | 2 | 40.06 |
| loomworks | maker | 10 | 334.21 | 1 | 163.8 | 32 | 1 | 94.45 |
| hearth | maker | 19 | 452.77 | 2 | 239.85 | 83 | 2 | 128.95 |
| kettle-co | maker | 21 | 476.49 | 2 | 239.85 | 104 | 2 | 133.91 |
| inkwell | maker | 7 | 120.11 | 1 | 82.2 | 15 | 1 | 38.77 |
| circuitry | maker | 5 | 346.63 | 1 | 340.5 | 68 | 1 | 103.43 |
| summit-gear | maker | 8 | 359.62 | 1 | 238.05 | 33 | 1 | 104.14 |
| inference-weekly | media | 13 | 42.56 | 6 | 6.48 | 8 | 22 | - |
| macro-desk | media | 11 | 31.59 | 7 | 8.7 | 0 | 13 | - |
| lab-notes | media | 26 | 111.49 | 10 | 10.84 | 34 | 31 | - |
| pitchside | media | 10 | 26.3 | 7 | 7.53 | 0 | 12 | - |
| wok-and-whisk | media | 12 | 54.62 | 4 | 4.24 | 22 | 14 | - |
| bench-lab | reviewer | 6 | 147.34 | 10 | 430.65 | 0 | 68 | - |
| trail-tested | reviewer | 7 | 164.39 | 10 | 394.24 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 5 | 8.76 | 10 | 143.59 | 0 | 40 | - |
| c08 | creator | 8 | 23.36 | 8 | 65.88 | 0 | 34 | - |
| c16 | creator | 12 | 23.43 | 5 | 47.12 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 13
- goods_units: 195
- goods_spend: 2233.05
- datasets_bought: 34
- data_spend: 37.79
- mean_discount_off_list: 0.1746
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 47
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 87
- makers_units_unsold: 121
- makers_unsold_at_cost: 3053.62
- makers_inputs_left: 143
- makers_markdowns: 254

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 37 | 0.48 | 1 | 17 | 0.597 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 35 | 0.5 | 1 | 13 | 0.582 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 7 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.732
- share_bought_with_test_results: 0.645
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 2
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6289.33 |
| deals_completed | 257 |
| deals_refunded | 29 |
| escrow_fees | 34.8 |
| deals_by_escrow | {'escrow-a': 194, 'escrow-b': 63} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.74 |
| platform_income | 0 |
| paid_out_to_bad_actors | 246.64 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1222 |
| needs_created | 89 |
| a2a_messages | 31675 |
| intents | 52 |
| forwards | 1335 |
| blocks | 21 |
| subscriptions | 217 |
| honest_proposals | 518 |
| honest_acceptance | 0.7923 |
| reputation_vs_quality_spearman | 0.609 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5352 | 0.6656 | 0.0342 | 4.98 | 0.872 | 0.0 | 7.25 | 31.47 |
| base skills only | 12 | 0.5105 | 0.6669 | 0.0645 | 5.23 | 0.842 | 4.0 | 8.08 | 43.85 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 317, 'disliked-category': 2, 'off-topic': 22, 'attention-budget': 106, 'too-expensive': 14, 'blocked': 5, 'duplicate': 16}; base skills only: {'unsafe': 177, 'off-topic': 7, 'not-shippable': 18, 'attention-budget': 48, 'duplicate': 22, 'blocked': 3, 'disliked-category': 2, 'too-expensive': 10}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.867 | 52.8 |
| subscribers | 8 | 0.905 | 32.9 |
| private | 3 | 0.727 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2034 |
| 1 | 18 | 3 / 14 / 1 / 0 / 0 | 4 | 4 | 0 | 0.92 | 26 | 60 | 1565 |
| 2 | 22 | 1 / 18 / 3 / 0 / 0 | 4 | 6 | 0 | 0.7273 | 17 | 60 | 1545 |
| 3 | 37 | 3 / 31 / 3 / 0 / 0 | 10 | 5 | 3 | 0.7857 | 31 | 65 | 1915 |
| 4 | 12 | 1 / 10 / 1 / 0 / 0 | 1 | 5 | 0 | 0.5152 | 26 | 67 | 1487 |
| 5 | 16 | 2 / 12 / 2 / 0 / 0 | 4 | 2 | 0 | 0.5652 | 17 | 60 | 1536 |
| 6 | 13 | 1 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7714 | 35 | 62 | 1457 |
| 7 | 3 | 1 / 1 / 1 / 0 / 0 | 0 | 0 | 0 | 0.76 | 30 | 66 | 1224 |
| 8 | 13 | 0 / 12 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7368 | 31 | 64 | 1417 |
| 9 | 12 | 1 / 6 / 5 / 0 / 0 | 2 | 2 | 0 | 0.9 | 30 | 60 | 1550 |
| 10 | 11 | 2 / 5 / 4 / 0 / 0 | 1 | 0 | 0 | 0.8125 | 38 | 60 | 1470 |
| 11 | 17 | 1 / 13 / 3 / 0 / 0 | 2 | 0 | 3 | 0.8824 | 40 | 63 | 1546 |
| 12 | 12 | 0 / 11 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8929 | 44 | 70 | 1613 |
| 13 | 12 | 2 / 9 / 0 / 1 / 0 | 3 | 0 | 4 | 0.871 | 31 | 60 | 1480 |
| 14 | 9 | 1 / 6 / 1 / 1 / 0 | 1 | 0 | 1 | 0.8182 | 29 | 61 | 1360 |
| 15 | 11 | 0 / 8 / 3 / 0 / 0 | 1 | 0 | 0 | 0.7895 | 20 | 71 | 1407 |
| 16 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7037 | 21 | 63 | 1345 |
| 17 | 8 | 0 / 7 / 1 / 0 / 0 | 2 | 2 | 0 | 0.8333 | 12 | 60 | 1346 |
| 18 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7692 | 8 | 60 | 1359 |
| 19 | 7 | 0 / 7 / 0 / 0 / 0 | 3 | 0 | 2 | 1.0 | 19 | 75 | 1473 |
| 20 | 6 | 4 / 2 / 0 / 0 / 0 | 1 | 0 | 0 | 0.9286 | 11 | 73 | 1546 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | 0.8 | 0 | 12 | 0 | 23.43 | 0 | 0.454 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.5 | 0 | 8 | 0 | 23.36 | 0 | 0.53 | - |
| c00 | creator | information | True | 0.835 | 0 | 0.5 | 0 | 5 | 0 | 8.76 | 0 | 0.464 | - |
| tickstream | data | information | True | 0.718 | 7 | 1.0 | 0 | 21 | 0 | 22.88 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 4 | 1.0 | 0 | 13 | 0 | 14.57 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.911 | 50 | 0.674 | 0 | 9 | 0 | 592.48 | 0 | 0.621 | - |
| kettle-co | maker | physical | True | 0.807 | 104 | 0.843 | 0 | 21 | 0 | 476.49 | 0 | 0.968 | - |
| hearth | maker | physical | True | 0.399 | 83 | 0.79 | 0 | 19 | 0 | 452.77 | 0 | 0.803 | - |
| summit-gear | maker | physical | True | 0.871 | 33 | 0.879 | 0 | 8 | 0 | 359.62 | 0 | 0.698 | - |
| circuitry | maker | physical | True | 0.535 | 68 | 0.617 | 0 | 5 | 0 | 346.63 | 0 | 0.401 | - |
| loomworks | maker | physical | True | 0.804 | 32 | 1.0 | 0 | 10 | 0 | 334.21 | 0 | 0.585 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.007 | 1 | 5 | 5 | 199.01 | 2 | 0.04 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 15 | 0.941 | 0 | 7 | 0 | 120.11 | 0 | 0.498 | - |
| ridgeline | maker | physical | True | 0.364 | 19 | 0.737 | 0 | 3 | 0 | 119.98 | 0 | 0.355 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.019 | 2 | 3 | 8 | 90.23 | 2 | 0.019 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.044 | 2 | 3 | 2 | 90.16 | 2 | 0.029 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 0 | 2 | 4 | 67.67 | 2 | 0.018 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 13 | 0.9 | 0 | 3 | 0 | 50.85 | 0 | 0.318 | - |
| beanery | maker | physical | True | 0.781 | 26 | 0.6 | 0 | 2 | 0 | 43.4 | 0 | 0.322 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.552 | 34 | 0.935 | 0 | 26 | 0 | 111.49 | 0 | 0.6 | - |
| wok-and-whisk | media | information | True | 0.714 | 22 | 0.879 | 0 | 12 | 0 | 54.62 | 0 | 0.591 | - |
| inference-weekly | media | information | True | 0.664 | 8 | 0.692 | 0 | 13 | 0 | 42.56 | 0 | 0.528 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 11 | 0 | 31.59 | 0 | 0.4 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 10 | 0 | 26.3 | 0 | 0.259 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.214 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.9 | 0 | 7 | 0 | 164.39 | 0 | 0.922 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.643 | 0 | 6 | 1 | 147.34 | 0 | 0.549 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.381 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 2 | 0 | 269.84 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Pike compact keyboard, Bluetooth: principal's interest in 'electronics' is 0.75; utility 0.55
- `accept` [report] state of large models: principal's interest in 'ai' is 0.36; utility 0.32
- `accept` [报告] 大模型现状，2024 年数据: principal's interest in 'ai' is 0.36; utility 0.32
- `accept` Opal trail shoe Kestrel, waterproof membrane: principal's interest in 'outdoor' is 0.58; utility 0.51
- `accept` [open box] Opal trail shoe Kestrel, waterproof membrane: principal's interest in 'outdoor' is 0.58; utility 0.49
- `accept` Pike city parka Alder, with a hood: principal's interest in 'apparel' is 0.61; utility 0.46
- `accept` Calla frying pan Hearth, 20 cm: principal's interest in 'home' is 0.87; utility 0.83; x_rank position 2
- `accept` [报告] 大模型市场简报，各家推理成本对比: principal's interest in 'ai' is 0.72; utility 0.66; x_rank position 1
- `accept` Marl skillet Ember, works on induction: principal's interest in 'home' is 0.87; utility 0.82; x_rank position 4
- `accept` Juno frying pan Hearth: principal's interest in 'home' is 0.62; utility 0.56
- `accept` Pike city parka Alder, with a hood: principal's interest in 'apparel' is 0.71; utility 0.54
- `accept` Kite city parka Alder, black: principal's interest in 'apparel' is 0.71; utility 0.54
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 64.81; also asking 1 other seller(s) for a price
