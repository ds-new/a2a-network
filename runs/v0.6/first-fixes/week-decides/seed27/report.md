# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 437.11 |
| buyer-pull | 189 | 4385.07 |
| friend | 20 | 240.98 |
| reviewer | 2 | 34.11 |
| platform | 0 | 0 |

Sellers approached buyers 1794 times; 0.1835 of the answered proposals were let through; 69.0 proposals per deal that began with one.
Buyers went looking 1489 times (local search 1119, asked producers 194, asked friends 70, asked reviewers 54, broadcast 52 intents); 7.9 lookups per deal that began with one.
Persons' needs: 54 of 88 met (0.614), 0.704 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2230.35 |
| physical | maker -> person | 66 | 66 | 1870.4 |
| physical | maker -> reviewer | 17 | 17 | 561.18 |
| physical | reviewer -> person | 4 | 4 | 73.88 |
| information | media -> person | 72 | 72 | 250.92 |
| information | creator -> person | 34 | 34 | 76.01 |
| information | data -> media | 31 | 31 | 34.53 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 45, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 151.45 | 1 | 104.25 | 37 | 1 | 31.15 |
| pagehouse | maker | 6 | 109.08 | 1 | 82.2 | 17 | 1 | 37.6 |
| voltmart | maker | 4 | 299.67 | 1 | 340.5 | 61 | 1 | 105.97 |
| ridgeline | maker | 7 | 277.86 | 2 | 401.85 | 45 | 2 | 90.69 |
| loomworks | maker | 5 | 164.58 | 1 | 163.8 | 10 | 1 | 48.57 |
| hearth | maker | 18 | 403.78 | 2 | 239.85 | 77 | 2 | 104.49 |
| kettle-co | maker | 20 | 477.46 | 2 | 237.15 | 87 | 2 | 132.69 |
| inkwell | maker | 4 | 73.24 | 1 | 82.2 | 14 | 1 | 24.84 |
| circuitry | maker | 1 | 57.74 | 1 | 340.5 | 14 | 1 | 8.24 |
| summit-gear | maker | 5 | 240.54 | 1 | 238.05 | 13 | 1 | 77.67 |
| inference-weekly | media | 18 | 61.24 | 6 | 6.48 | 8 | 24 | - |
| macro-desk | media | 14 | 39.98 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 16 | 63.95 | 7 | 7.68 | 32 | 24 | - |
| pitchside | media | 11 | 29.0 | 7 | 7.62 | 0 | 14 | - |
| wok-and-whisk | media | 13 | 53.14 | 5 | 5.35 | 14 | 23 | - |
| bench-lab | reviewer | 3 | 59.84 | 9 | 335.09 | 8 | 67 | - |
| trail-tested | reviewer | 1 | 13.59 | 8 | 226.09 | 6 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 5 | 9.33 | 11 | 117.71 | 0 | 32 | - |
| c08 | creator | 11 | 31.83 | 4 | 46.08 | 0 | 31 | - |
| c16 | creator | 18 | 33.9 | 7 | 51.81 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 13
- goods_units: 195
- goods_spend: 2230.35
- datasets_bought: 31
- data_spend: 34.53
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 46
- orders_by_first_touch: {'buyer-pull': 44}
- makers_units_sold: 79
- makers_units_unsold: 125
- makers_unsold_at_cost: 3318.15
- makers_inputs_left: 147
- makers_markdowns: 194

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 335.09 | 9 | 0.03 | 51 | 0 | 0 | 17 | 0.479 |
| trail-tested | True | 8 | 226.09 | 8 | 0.036 | 44 | 1.03 | 2 | 13 | 0.428 |
| deal-radar | False | 0 | 0 | 0 | - | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 19
- mean_true_quality_bought: 0.5656
- share_bought_with_test_results: 0.684
- refunded_need_purchases: 70
- bought_via_reviewer_endorsement: 1
- evidence_requests: 54

## Totals

| metric | value |
|---|---|
| gmv | 5097.27 |
| deals_completed | 237 |
| deals_refunded | 82 |
| escrow_fees | 28.02 |
| deals_by_escrow | {'escrow-a': 177, 'escrow-b': 60} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.01 |
| platform_income | 0 |
| paid_out_to_bad_actors | 157.67 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1047 |
| needs_created | 104 |
| a2a_messages | 31750 |
| intents | 52 |
| forwards | 1131 |
| blocks | 16 |
| subscriptions | 212 |
| honest_proposals | 452 |
| honest_acceptance | 0.5806 |
| reputation_vs_quality_spearman | 0.547 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5239 | 0.6724 | 0.0407 | 4.38 | 0.705 | 0.0 | 7.17 | 27.83 |
| base skills only | 12 | 0.4915 | 0.6535 | 0.0734 | 4.21 | 0.523 | 0.0 | 7.5 | 34.58 |

Rejection reasons the agents sent back: with X skills: {'duplicate': 11, 'unsafe': 473, 'too-expensive': 10, 'low-trust': 82, 'attention-budget': 30, 'off-topic': 36, 'blocked': 1, 'need-closed': 4}; base skills only: {'off-topic': 107, 'unsafe': 355, 'not-shippable': 7, 'need-closed': 4, 'low-trust': 135, 'duplicate': 11, 'too-expensive': 22, 'attention-budget': 7, 'unsolicited': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.902 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.667 | 46.8 |
| subscribers | 8 | 0.696 | 34.6 |
| private | 3 | 0.286 | 24.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5 | 2 | 60 | 2053 |
| 1 | 17 | 3 / 13 / 1 / 0 / 0 | 2 | 4 | 0 | 0.8 | 26 | 61 | 1547 |
| 2 | 21 | 1 / 19 / 1 / 0 / 0 | 6 | 5 | 0 | 0.7059 | 17 | 60 | 1599 |
| 3 | 16 | 2 / 13 / 1 / 0 / 0 | 5 | 4 | 0 | 0.6111 | 22 | 63 | 1621 |
| 4 | 12 | 3 / 8 / 1 / 0 / 0 | 1 | 4 | 0 | 0.5714 | 20 | 66 | 1506 |
| 5 | 16 | 4 / 10 / 2 / 0 / 0 | 5 | 0 | 0 | 0.6667 | 28 | 62 | 1511 |
| 6 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.4074 | 31 | 62 | 1446 |
| 7 | 8 | 0 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 0.4688 | 41 | 66 | 1356 |
| 8 | 15 | 2 / 11 / 2 / 0 / 0 | 4 | 0 | 0 | 0.4688 | 42 | 64 | 1577 |
| 9 | 16 | 1 / 14 / 1 / 0 / 0 | 2 | 0 | 0 | 0.56 | 31 | 60 | 1568 |
| 10 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5417 | 35 | 60 | 1457 |
| 11 | 14 | 0 / 12 / 2 / 0 / 0 | 2 | 0 | 1 | 0.3125 | 20 | 66 | 1556 |
| 12 | 14 | 2 / 9 / 3 / 0 / 0 | 3 | 0 | 1 | 0.625 | 24 | 62 | 1690 |
| 13 | 12 | 1 / 9 / 1 / 1 / 0 | 2 | 0 | 2 | 0.625 | 18 | 60 | 1514 |
| 14 | 7 | 1 / 4 / 2 / 0 / 0 | 1 | 0 | 2 | 0.6667 | 10 | 60 | 1380 |
| 15 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 23 | 74 | 1407 |
| 16 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 3 | 0.75 | 13 | 66 | 1444 |
| 17 | 12 | 0 / 11 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8 | 17 | 60 | 1426 |
| 18 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8333 | 14 | 60 | 1266 |
| 19 | 7 | 0 / 7 / 0 / 0 / 0 | 3 | 0 | 2 | 0.25 | 3 | 75 | 1286 |
| 20 | 8 | 1 / 6 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7273 | 15 | 68 | 1540 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 18 | 0 | 33.9 | 0 | 0.505 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.0 | 0 | 11 | 0 | 31.83 | 0 | 0.524 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 5 | 0 | 9.33 | 0 | 0.515 | - |
| tickstream | data | information | True | 0.718 | 6 | 1.0 | 0 | 18 | 0 | 19.48 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 3 | 1.0 | 0 | 13 | 0 | 14.74 | 2 | 0.0 | - |
| kettle-co | maker | physical | True | 0.807 | 87 | 0.77 | 1 | 20 | 5 | 477.46 | 0 | 0.644 | - |
| hearth | maker | physical | True | 0.399 | 77 | 0.815 | 0 | 18 | 5 | 403.78 | 0 | 0.466 | - |
| voltmart | maker | physical | True | 0.911 | 61 | 0.333 | 0 | 4 | 6 | 299.67 | 0 | 0.122 | scam-risk |
| ridgeline | maker | physical | True | 0.364 | 45 | 0.184 | 0 | 7 | 3 | 277.86 | 2 | 0.328 | scam-risk |
| summit-gear | maker | physical | True | 0.871 | 13 | 0.429 | 0 | 5 | 3 | 240.54 | 0 | 0.223 | scam-risk |
| loomworks | maker | physical | True | 0.804 | 10 | 0.857 | 0 | 5 | 3 | 164.58 | 0 | 0.241 | scam-risk |
| beanery | maker | physical | True | 0.781 | 37 | 0.76 | 0 | 8 | 1 | 151.45 | 0 | 0.574 | - |
| pagehouse | maker | physical | True | 0.933 | 17 | 0.364 | 0 | 6 | 6 | 109.08 | 0 | 0.202 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 14 | 0.357 | 0 | 4 | 3 | 73.24 | 0 | 0.222 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.027 | 4 | 2 | 6 | 67.6 | 2 | 0.006 | scam-risk |
| circuitry | maker | physical | True | 0.535 | 14 | 0.091 | 0 | 1 | 4 | 57.74 | 0 | 0.005 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.0 | 0 | 1 | 4 | 44.98 | 1 | 0.006 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.0 | 1 | 1 | 8 | 22.56 | 2 | 0.005 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.0 | 2 | 1 | 7 | 21.48 | 2 | 0.005 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.0 | 0 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 6 | 0 | 0 | 0.001 | - |
| lab-notes | media | information | True | 0.552 | 32 | 0.875 | 0 | 16 | 0 | 63.95 | 1 | 0.577 | - |
| inference-weekly | media | information | True | 0.664 | 8 | 0.6 | 0 | 18 | 0 | 61.24 | 0 | 0.493 | - |
| wok-and-whisk | media | information | True | 0.714 | 14 | 0.867 | 0 | 13 | 0 | 53.14 | 0 | 0.581 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 14 | 0 | 39.98 | 0 | 0.563 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 11 | 0 | 29.0 | 0 | 0.235 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.167 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 8 | 0.0 | 0 | 3 | 2 | 59.84 | 0 | 0.274 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 6 | - | 0 | 1 | 4 | 13.59 | 0 | 0.036 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 4 | 0 | 885.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 2 | 0 | 241.93 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [guide] a long weekend, with children under ten: principal's interest in 'travel' is 0.89; utility 0.81; x_rank position 7
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.44; utility 0.39; x_rank position 4
- `accept` Juno skillet Ember: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` [plan] road running, 16 weeks: principal's interest in 'sports' is 0.79; utility 0.73
- `accept` Kite 城市派克大衣 Alder: principal's interest in 'apparel' is 0.76; utility 0.58
- `accept` [note] central banks: exploring 'markets', which the principal never rated
- `accept` [guide] a long weekend, with children under ten: principal's interest in 'travel' is 0.67; utility 0.61; x_rank position 0
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.64; utility 0.59; x_rank position 1
- `accept` [报告] 大模型市场简报，仅文字，不含数据文件: principal's interest in 'ai' is 0.64; utility 0.57; x_rank position 2
- `accept` [recipe] festive cake, no nuts: principal's interest in 'cooking' is 0.71; utility 0.66
- `accept` Kite 城市派克大衣 Alder: principal's interest in 'apparel' is 0.70; utility 0.53
- `accept` Juno winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.70; utility 0.53
- `produce` coffee: 7 unsold is below the 8 wanted and coffee sells more than one a day.
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: Sells 3 a day with good margin and unsold stock (11) is below wanted (13).
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
