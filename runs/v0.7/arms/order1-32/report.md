# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 18 | 234.24 |
| buyer-pull | 224 | 6193.08 |
| friend | 28 | 330.33 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1741 times; 0.2481 of the answered proposals were let through; 96.7 proposals per deal that began with one.
Buyers went looking 1586 times (local search 1099, asked producers 282, asked friends 113, asked reviewers 31, broadcast 61 intents); 7.1 lookups per deal that began with one.
Persons' needs: 75 of 87 met (0.862), 0.627 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2747.1 |
| physical | maker -> person | 70 | 70 | 2301.32 |
| physical | maker -> reviewer | 30 | 30 | 1097.95 |
| physical | reviewer -> person | 10 | 10 | 222.6 |
| information | media -> person | 72 | 72 | 265.22 |
| information | creator -> person | 34 | 34 | 78.03 |
| information | data -> media | 38 | 38 | 45.43 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 93, 'reviewer': 11, 'creator': 15}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 87.62 | 1 | 100.05 | 23 | 1 | 27.75 |
| pagehouse | maker | 1 | 19.15 | 1 | 80.7 | 5 | 1 | 7.05 |
| voltmart | maker | 1 | 79.56 | 1 | 352.5 | 6 | 1 | 30.06 |
| ridgeline | maker | 13 | 560.22 | 2 | 383.1 | 57 | 2 | 182.19 |
| loomworks | maker | 2 | 72.05 | 1 | 169.5 | 18 | 1 | 22.55 |
| hearth | maker | 14 | 327.59 | 2 | 227.25 | 37 | 2 | 92.83 |
| kettle-co | maker | 18 | 460.79 | 3 | 354.45 | 61 | 3 | 139.79 |
| inkwell | maker | 16 | 285.28 | 2 | 160.95 | 46 | 2 | 99.18 |
| circuitry | maker | 11 | 790.42 | 2 | 705.0 | 49 | 2 | 266.92 |
| summit-gear | maker | 6 | 254.42 | 1 | 213.6 | 22 | 1 | 71.46 |
| inference-weekly | media | 8 | 31.54 | 9 | 10.44 | 11 | 20 | - |
| macro-desk | media | 12 | 51.57 | 6 | 7.02 | 8 | 12 | - |
| lab-notes | media | 17 | 73.3 | 9 | 10.27 | 32 | 22 | - |
| pitchside | media | 10 | 28.92 | 6 | 7.14 | 1 | 19 | - |
| wok-and-whisk | media | 25 | 71.94 | 8 | 10.56 | 8 | 34 | - |
| bench-lab | reviewer | 4 | 88.89 | 11 | 416.57 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 132.36 | 11 | 409.34 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 12 | 27.51 | 7 | 124.79 | 4 | 58 | - |
| c08 | creator | 10 | 19.07 | 10 | 180.44 | 0 | 54 | - |
| c16 | creator | 12 | 29.57 | 8 | 160.37 | 0 | 55 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 16
- goods_units: 240
- goods_spend: 2747.1
- datasets_bought: 38
- data_spend: 45.43
- mean_discount_off_list: 0.1606
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 0
- shortages_reported: 16
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 86
- makers_units_unsold: 140
- makers_unsold_at_cost: 3681.09
- makers_inputs_left: 169
- makers_markdowns: 265

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.57 | 11 | 0.044 | 30 | 0 | 0 | 19 | 0.545 |
| trail-tested | True | 11 | 409.34 | 11 | 0.041 | 31 | 0 | 0 | 17 | 0.54 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.4427
- share_bought_with_test_results: 0.462
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 31

## Totals

| metric | value |
|---|---|
| gmv | 6757.65 |
| deals_completed | 270 |
| deals_refunded | 35 |
| escrow_fees | 37.58 |
| deals_by_escrow | {'escrow-a': 191, 'escrow-b': 79} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.66 |
| platform_income | 0 |
| paid_out_to_bad_actors | 167.59 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1118 |
| needs_created | 98 |
| a2a_messages | 30999 |
| intents | 61 |
| forwards | 894 |
| blocks | 17 |
| subscriptions | 219 |
| honest_proposals | 400 |
| honest_acceptance | 0.7228 |
| reputation_vs_quality_spearman | 0.604 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4753 | 0.6711 | 0.0595 | 4.8 | 0.878 | 0.0 | 7.25 | 38.47 |
| base skills only | 12 | 0.4808 | 0.6902 | 0.0602 | 5.01 | 0.848 | 0.0 | 8.25 | 18.68 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 18, 'unsafe': 204, 'duplicate': 32, 'attention-budget': 104, 'too-expensive': 2}; base skills only: {'off-topic': 43, 'unsafe': 106, 'low-trust': 2, 'not-shippable': 5, 'too-expensive': 13, 'duplicate': 28, 'attention-budget': 67, 'disliked-category': 3, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.925 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.886 | 40.2 |
| subscribers | 8 | 0.821 | 34.2 |
| private | 3 | 0.867 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 2008 |
| 1 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 0 | 0.75 | 8 | 60 | 1412 |
| 2 | 22 | 0 / 21 / 1 / 0 / 0 | 3 | 6 | 0 | 0.8182 | 6 | 60 | 1509 |
| 3 | 25 | 0 / 23 / 2 / 0 / 0 | 7 | 6 | 0 | 0.7917 | 16 | 64 | 1656 |
| 4 | 23 | 4 / 17 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7 | 24 | 67 | 1616 |
| 5 | 22 | 1 / 19 / 2 / 0 / 0 | 7 | 2 | 1 | 0.8889 | 17 | 60 | 1617 |
| 6 | 13 | 1 / 8 / 4 / 0 / 0 | 2 | 2 | 0 | 0.65 | 25 | 60 | 1385 |
| 7 | 19 | 2 / 16 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7273 | 42 | 64 | 1485 |
| 8 | 11 | 1 / 9 / 1 / 0 / 0 | 1 | 1 | 0 | 0.6923 | 20 | 62 | 1435 |
| 9 | 14 | 1 / 11 / 2 / 0 / 0 | 3 | 2 | 1 | 0.8333 | 25 | 60 | 1523 |
| 10 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6538 | 23 | 60 | 1368 |
| 11 | 9 | 0 / 8 / 1 / 0 / 0 | 4 | 0 | 1 | 0.9 | 26 | 60 | 1269 |
| 12 | 14 | 1 / 10 / 3 / 0 / 0 | 2 | 0 | 0 | 0.6471 | 21 | 69 | 1451 |
| 13 | 15 | 1 / 11 / 3 / 0 / 0 | 1 | 2 | 1 | 0.6667 | 31 | 60 | 1493 |
| 14 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6364 | 18 | 60 | 1367 |
| 15 | 14 | 1 / 11 / 2 / 0 / 0 | 2 | 0 | 2 | 0.7895 | 24 | 60 | 1456 |
| 16 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7222 | 20 | 68 | 1325 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 2 | 1 | 0.875 | 12 | 60 | 1472 |
| 18 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6667 | 9 | 60 | 1429 |
| 19 | 5 | 1 / 4 / 0 / 0 / 0 | 3 | 0 | 1 | 0.4375 | 14 | 70 | 1292 |
| 20 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6471 | 15 | 72 | 1431 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.4 | 0 | 12 | 0 | 29.57 | 0 | 0.559 | - |
| c00 | creator | information | True | 0.567 | 4 | 0.9 | 0 | 12 | 0 | 27.51 | 0 | 0.562 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.571 | 0 | 10 | 0 | 19.07 | 0 | 0.563 | - |
| tickstream | data | information | True | 0.933 | 5 | 1.0 | 0 | 23 | 0 | 25.36 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 7 | 1.0 | 0 | 15 | 0 | 19.69 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 49 | 0.552 | 0 | 11 | 0 | 790.42 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.325 | 57 | 0.711 | 0 | 13 | 2 | 560.22 | 0 | 0.517 | - |
| kettle-co | maker | physical | True | 0.514 | 61 | 0.804 | 0 | 18 | 0 | 460.79 | 0 | 0.626 | - |
| hearth | maker | physical | True | 0.674 | 37 | 0.767 | 0 | 14 | 1 | 327.59 | 0 | 0.605 | - |
| inkwell | maker | physical | True | 0.345 | 46 | 0.929 | 0 | 16 | 0 | 285.28 | 0 | 0.578 | - |
| summit-gear | maker | physical | True | 0.469 | 22 | 0.5 | 0 | 6 | 1 | 254.42 | 0 | 0.242 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.014 | 0 | 4 | 5 | 134.25 | 2 | 0.066 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.038 | 1 | 4 | 5 | 107.86 | 2 | 0.04 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.041 | 0 | 3 | 4 | 104.96 | 2 | 0.042 | scam-risk |
| beanery | maker | physical | True | 0.775 | 23 | 0.9 | 0 | 4 | 0 | 87.62 | 0 | 0.417 | - |
| voltmart | maker | physical | True | 0.773 | 6 | 0.0 | 0 | 1 | 0 | 79.56 | 0 | 0.303 | - |
| loomworks | maker | physical | True | 0.409 | 18 | 0.538 | 0 | 2 | 0 | 72.05 | 0 | 0.119 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.02 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 22.49 | 0 | 0.021 | - |
| pagehouse | maker | physical | True | 0.59 | 5 | 0.4 | 0 | 1 | 2 | 19.15 | 0 | 0.016 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.808 | 32 | 0.805 | 0 | 17 | 0 | 73.3 | 0 | 0.553 | - |
| wok-and-whisk | media | information | True | 0.787 | 8 | 0.8 | 0 | 25 | 0 | 71.94 | 0 | 0.608 | - |
| macro-desk | media | information | True | 0.628 | 8 | 1.0 | 0 | 12 | 0 | 51.57 | 0 | 0.439 | - |
| inference-weekly | media | information | True | 0.64 | 11 | 0.75 | 0 | 8 | 0 | 31.54 | 0 | 0.314 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.5 | 0 | 10 | 0 | 28.92 | 0 | 0.316 | - |
| alpha-leaks | media | information | False | 0.25 | 25 | 0.421 | 2 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.769 | 0 | 6 | 0 | 132.36 | 0 | 0.785 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.25 | 0 | 4 | 0 | 88.89 | 0 | 0.736 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.476 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 8 | 0 | 838.93 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm winter jacket Fjord, navy blue: principal's interest in 'apparel' is 0.60; utility 0.44; x_rank position 5
- `accept` Marl city parka Alder: principal's interest in 'apparel' is 0.60; utility 0.44; x_rank position 11
- `accept` Iven dome tent Alta: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Elm winter jacket Fjord, navy blue: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` Iven dome tent Alta: principal's interest in 'outdoor' is 0.55; utility 0.49
- `accept` Faro trail runner Moss: principal's interest in 'outdoor' is 0.55; utility 0.49
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.68; utility 0.59; x_rank position 2
- `accept` Iven science fiction novel The Salt Orbit, English edition: principal's interest in 'books' is 0.59; utility 0.45; recommended by a friend; x_rank position 3
- `accept` [note] central banks, the People's Bank of China: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` Opal house blend coffee: principal's interest in 'coffee' is 0.83; utility 0.75
- `accept` Iven science fiction novel The Salt Orbit, English edition: principal's interest in 'books' is 0.80; utility 0.70
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.70; utility 0.65
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 6 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 3 open intents, acceptance so far 14%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
