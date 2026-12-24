# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 50 | 1059.57 |
| buyer-pull | 185 | 6004.5 |
| friend | 25 | 225.71 |
| reviewer | 1 | 14.39 |
| platform | 0 | 0 |

Sellers approached buyers 2114 times; 0.3679 of the answered proposals were let through; 42.3 proposals per deal that began with one.
Buyers went looking 1658 times (local search 1114, asked producers 306, asked friends 138, asked reviewers 38, broadcast 62 intents); 9.0 lookups per deal that began with one.
Persons' needs: 77 of 90 met (0.856), 0.506 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2814.3 |
| physical | maker -> person | 81 | 81 | 2715.11 |
| physical | maker -> reviewer | 28 | 28 | 1094.01 |
| physical | reviewer -> person | 11 | 11 | 334.39 |
| information | media -> person | 47 | 47 | 191.16 |
| information | creator -> person | 43 | 43 | 112.69 |
| information | data -> media | 35 | 35 | 42.51 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 155, 'reviewer': 15, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 140.98 | 1 | 105.15 | 56 | 1 | 34.57 |
| pagehouse | maker | 11 | 181.96 | 1 | 78.6 | 29 | 1 | 58.38 |
| voltmart | maker | 3 | 220.86 | 1 | 326.55 | 26 | 1 | 72.36 |
| ridgeline | maker | 17 | 583.5 | 3 | 552.75 | 139 | 3 | 153.95 |
| loomworks | maker | 20 | 674.19 | 2 | 332.4 | 98 | 2 | 208.23 |
| hearth | maker | 10 | 257.44 | 2 | 233.4 | 76 | 2 | 89.48 |
| kettle-co | maker | 9 | 202.81 | 2 | 233.4 | 47 | 2 | 56.0 |
| inkwell | maker | 3 | 48.31 | 1 | 78.6 | 14 | 1 | 12.01 |
| circuitry | maker | 12 | 850.94 | 2 | 653.1 | 80 | 2 | 267.4 |
| summit-gear | maker | 5 | 245.16 | 1 | 220.35 | 45 | 1 | 83.47 |
| inference-weekly | media | 6 | 30.96 | 8 | 9.84 | 44 | 16 | - |
| macro-desk | media | 5 | 19.57 | 3 | 3.57 | 5 | 3 | - |
| lab-notes | media | 7 | 31.56 | 7 | 8.44 | 21 | 14 | - |
| pitchside | media | 9 | 29.39 | 7 | 7.76 | 36 | 12 | - |
| wok-and-whisk | media | 20 | 75.97 | 10 | 12.9 | 35 | 47 | - |
| bench-lab | reviewer | 3 | 116.57 | 9 | 343.43 | 0 | 68 | - |
| trail-tested | reviewer | 8 | 215.64 | 11 | 478.54 | 1 | 70 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 15 | 41.27 | 7 | 166.4 | 1 | 30 | - |
| c08 | creator | 17 | 34.91 | 7 | 240.92 | 2 | 58 | - |
| c16 | creator | 11 | 33.05 | 10 | 138.16 | 8 | 115 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 16
- goods_units: 240
- goods_spend: 2814.3
- datasets_bought: 35
- data_spend: 42.51
- mean_discount_off_list: 0.1594
- quotes_compared_per_order: 2.0
- production_blocked: 24
- production_blocked_makers: 0
- shortages_reported: 24
- input_needs_opened: 54
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 97
- makers_units_unsold: 127
- makers_unsold_at_cost: 3119.87
- makers_inputs_left: 172
- makers_markdowns: 292

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.43 | 9 | 0.03 | 38 | 0.96 | 2 | 19 | 0.549 |
| trail-tested | True | 11 | 478.54 | 11 | 0.035 | 38 | 0 | 0 | 14 | 0.552 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.5191
- share_bought_with_test_results: 0.71
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 1
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 7304.17 |
| deals_completed | 261 |
| deals_refunded | 32 |
| escrow_fees | 41.12 |
| deals_by_escrow | {'escrow-a': 177, 'escrow-b': 84} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.41 |
| platform_income | 0 |
| paid_out_to_bad_actors | 103.3 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1514 |
| needs_created | 99 |
| a2a_messages | 32657 |
| intents | 62 |
| forwards | 1339 |
| blocks | 12 |
| subscriptions | 235 |
| honest_proposals | 772 |
| honest_acceptance | 0.7486 |
| reputation_vs_quality_spearman | 0.586 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4934 | 0.6294 | 0.0534 | 4.83 | 0.85 | 4.0 | 7.75 | 26.71 |
| base skills only | 12 | 0.4749 | 0.6587 | 0.0592 | 5.5 | 0.86 | 0.0 | 7.42 | 27.19 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 186, 'off-topic': 73, 'blocked': 2, 'duplicate': 33, 'too-expensive': 24, 'attention-budget': 129, 'disliked-category': 2}; base skills only: {'off-topic': 42, 'unsafe': 211, 'not-shippable': 10, 'duplicate': 30, 'too-expensive': 26, 'attention-budget': 69, 'disliked-category': 1, 'blocked': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.911 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.843 | 69.5 |
| subscribers | 8 | 0.846 | 40.6 |
| private | 3 | 0.923 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8947 | 6 | 60 | 2026 |
| 1 | 20 | 6 / 12 / 2 / 0 / 0 | 4 | 3 | 0 | 0.8889 | 47 | 60 | 1631 |
| 2 | 21 | 4 / 17 / 0 / 0 / 0 | 6 | 7 | 2 | 0.9211 | 28 | 60 | 1637 |
| 3 | 28 | 4 / 24 / 0 / 0 / 0 | 10 | 5 | 2 | 0.7179 | 44 | 62 | 1735 |
| 4 | 16 | 2 / 12 / 2 / 0 / 0 | 3 | 4 | 0 | 0.5882 | 34 | 67 | 1615 |
| 5 | 23 | 4 / 19 / 0 / 0 / 0 | 5 | 3 | 1 | 0.7455 | 58 | 60 | 1875 |
| 6 | 12 | 3 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7255 | 41 | 64 | 1568 |
| 7 | 11 | 1 / 8 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6038 | 37 | 68 | 1478 |
| 8 | 17 | 4 / 9 / 4 / 0 / 0 | 4 | 0 | 3 | 0.7105 | 29 | 66 | 1536 |
| 9 | 12 | 3 / 9 / 0 / 0 / 0 | 1 | 2 | 0 | 0.6316 | 42 | 60 | 1523 |
| 10 | 6 | 0 / 6 / 0 / 0 / 0 | 0 | 0 | 1 | 0.65 | 41 | 63 | 1418 |
| 11 | 9 | 2 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 48 | 61 | 1374 |
| 12 | 13 | 1 / 8 / 4 / 0 / 0 | 2 | 0 | 1 | 0.72 | 52 | 69 | 1449 |
| 13 | 16 | 0 / 12 / 4 / 0 / 0 | 2 | 2 | 1 | 0.8333 | 47 | 60 | 1650 |
| 14 | 5 | 4 / 1 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9259 | 37 | 60 | 1455 |
| 15 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7742 | 50 | 60 | 1394 |
| 16 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7931 | 41 | 68 | 1457 |
| 17 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 2 | 0 | 0.8182 | 22 | 60 | 1421 |
| 18 | 12 | 5 / 6 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8519 | 25 | 61 | 1509 |
| 19 | 11 | 1 / 9 / 0 / 1 / 0 | 1 | 0 | 1 | 0.7333 | 34 | 74 | 1514 |
| 20 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 2 | 0.619 | 9 | 73 | 1392 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 1 | 0.636 | 0 | 15 | 0 | 41.27 | 0 | 0.615 | - |
| c08 | creator | information | True | 0.501 | 2 | 0.0 | 0 | 17 | 0 | 34.91 | 0 | 0.68 | - |
| c16 | creator | information | True | 0.731 | 8 | 0.917 | 0 | 11 | 0 | 33.05 | 0 | 0.548 | - |
| fieldwire | data | information | True | 0.927 | 6 | 1.0 | 0 | 20 | 0 | 24.05 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 15 | 0 | 18.11 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 80 | 0.639 | 0 | 12 | 0 | 850.94 | 0 | 0.546 | - |
| loomworks | maker | physical | True | 0.501 | 98 | 0.92 | 0 | 20 | 1 | 674.19 | 0 | 0.682 | - |
| ridgeline | maker | physical | True | 0.665 | 139 | 0.786 | 1 | 17 | 3 | 583.5 | 0 | 0.605 | - |
| hearth | maker | physical | True | 0.458 | 76 | 0.652 | 0 | 10 | 1 | 257.44 | 0 | 0.401 | - |
| summit-gear | maker | physical | True | 0.616 | 45 | 1.0 | 0 | 5 | 0 | 245.16 | 0 | 0.384 | - |
| voltmart | maker | physical | True | 0.796 | 26 | 0.45 | 0 | 3 | 0 | 220.86 | 0 | 0.491 | - |
| kettle-co | maker | physical | True | 0.416 | 47 | 0.643 | 0 | 9 | 1 | 202.81 | 0 | 0.315 | - |
| pagehouse | maker | physical | True | 0.873 | 29 | 0.808 | 0 | 11 | 0 | 181.96 | 0 | 0.487 | - |
| beanery | maker | physical | True | 0.896 | 56 | 0.769 | 0 | 7 | 0 | 140.98 | 0 | 0.556 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 0 | 3 | 4 | 89.19 | 2 | 0.041 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 264 | 0.007 | 2 | 2 | 7 | 67.67 | 2 | 0.019 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.064 | 2 | 2 | 6 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.044 | 0 | 2 | 4 | 67.67 | 2 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.038 | 2 | 2 | 2 | 67.47 | 2 | 0.096 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 14 | 0.889 | 0 | 3 | 0 | 48.31 | 0 | 0.25 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 1 | 0 | 13.53 | 0 | 0.016 | - |
| wok-and-whisk | media | information | True | 0.598 | 35 | 0.78 | 0 | 20 | 0 | 75.97 | 0 | 0.682 | - |
| lab-notes | media | information | True | 0.699 | 21 | 0.707 | 0 | 7 | 0 | 31.56 | 0 | 0.345 | - |
| inference-weekly | media | information | True | 0.754 | 44 | 0.755 | 0 | 6 | 0 | 30.96 | 0 | 0.332 | - |
| pitchside | media | information | True | 0.933 | 36 | 1.0 | 0 | 9 | 0 | 29.39 | 0 | 0.559 | - |
| macro-desk | media | information | True | 0.671 | 5 | 0.692 | 0 | 5 | 0 | 19.57 | 0 | 0.391 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.481 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 8 | 0 | 215.64 | 0 | 0.868 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.333 | 0 | 3 | 1 | 116.57 | 0 | 0.362 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.506 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 6 | 0 | 1099.98 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] state of large models: principal's interest in 'ai' is 0.65; utility 0.62; recommended by a friend; x_rank position 6
- `accept` [plan] road running: exploring 'sports', which the principal never rated (picked by x_rank)
- `reject` Kite 冬季外套 Fjord，带帽子: relevant, but attention for this tick is used up
- `accept` Kite dome tent Alta: principal's interest in 'outdoor' is 0.52; utility 0.48
- `accept` [报告] 大模型现状，附原始数据 CSV: principal's interest in 'ai' is 0.44; utility 0.40; recommended by a friend
- `accept` Hollis house blend coffee: exploring 'coffee', which the principal never rated
- `accept` [report] state of large models: principal's interest in 'ai' is 0.80; utility 0.72; x_rank position 3
- `reject` [report] LLM market brief, raw data as CSV included: relevant, but attention for this tick is used up
- `reject` Gale USB-C travel charger, 100 W: relevant, but attention for this tick is used up
- `accept` Borea city parka Alder: principal's interest in 'apparel' is 0.53; utility 0.46
- `accept` Nord winter jacket Fjord: principal's interest in 'apparel' is 0.53; utility 0.40
- `accept` Pike 台灯 Orbit，带 1.5 米电源线: exploring 'home', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 72%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
