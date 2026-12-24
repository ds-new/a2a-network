# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 669.24 |
| buyer-pull | 195 | 6082.4 |
| friend | 18 | 236.64 |
| reviewer | 1 | 26.48 |
| platform | 0 | 0 |

Sellers approached buyers 2185 times; 0.3437 of the answered proposals were let through; 57.5 proposals per deal that began with one.
Buyers went looking 1703 times (local search 1143, asked producers 319, asked friends 142, asked reviewers 38, broadcast 61 intents); 8.7 lookups per deal that began with one.
Persons' needs: 78 of 91 met (0.857), 0.577 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2814.3 |
| physical | maker -> person | 80 | 80 | 2679.21 |
| physical | maker -> reviewer | 22 | 22 | 891.75 |
| physical | reviewer -> person | 10 | 10 | 280.09 |
| information | media -> person | 49 | 49 | 203.09 |
| information | creator -> person | 39 | 39 | 102.44 |
| information | data -> media | 36 | 36 | 43.88 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 144, 'reviewer': 16, 'creator': 21}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 112.84 | 1 | 105.15 | 74 | 1 | 37.23 |
| pagehouse | maker | 12 | 190.23 | 1 | 78.6 | 39 | 1 | 55.91 |
| voltmart | maker | 1 | 81.21 | 1 | 326.55 | 30 | 1 | 31.71 |
| ridgeline | maker | 18 | 646.22 | 3 | 552.75 | 148 | 3 | 184.56 |
| loomworks | maker | 17 | 587.9 | 2 | 332.4 | 107 | 2 | 188.93 |
| hearth | maker | 13 | 318.06 | 2 | 233.4 | 83 | 2 | 101.44 |
| kettle-co | maker | 9 | 223.18 | 2 | 233.4 | 52 | 2 | 73.08 |
| inkwell | maker | 4 | 67.69 | 1 | 78.6 | 30 | 1 | 19.29 |
| circuitry | maker | 13 | 912.39 | 2 | 653.1 | 84 | 2 | 284.58 |
| summit-gear | maker | 3 | 153.24 | 1 | 220.35 | 42 | 1 | 54.24 |
| inference-weekly | media | 7 | 34.06 | 7 | 8.61 | 36 | 13 | - |
| macro-desk | media | 6 | 22.71 | 3 | 3.57 | 10 | 5 | - |
| lab-notes | media | 6 | 30.96 | 8 | 9.78 | 17 | 14 | - |
| pitchside | media | 12 | 39.41 | 7 | 7.76 | 31 | 15 | - |
| wok-and-whisk | media | 18 | 71.92 | 11 | 14.16 | 42 | 60 | - |
| bench-lab | reviewer | 5 | 155.66 | 9 | 343.43 | 0 | 65 | - |
| trail-tested | reviewer | 5 | 122.63 | 11 | 480.31 | 2 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 46 | - |
| c00 | creator | 9 | 25.38 | 6 | 154.77 | 1 | 30 | - |
| c08 | creator | 17 | 35.13 | 7 | 233.65 | 1 | 56 | - |
| c16 | creator | 13 | 39.84 | 10 | 147.09 | 10 | 105 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 16
- goods_units: 240
- goods_spend: 2814.3
- datasets_bought: 36
- data_spend: 43.88
- mean_discount_off_list: 0.1594
- quotes_compared_per_order: 2.0
- production_blocked: 27
- production_blocked_makers: 0
- shortages_reported: 27
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 95
- makers_units_unsold: 128
- makers_unsold_at_cost: 3183.4
- makers_inputs_left: 173
- makers_markdowns: 337

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.43 | 9 | 0.03 | 38 | 0.79 | 1 | 19 | 0.591 |
| trail-tested | True | 11 | 480.31 | 11 | 0.035 | 38 | 0 | 0 | 14 | 0.548 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.5398
- share_bought_with_test_results: 0.7
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 7014.76 |
| deals_completed | 252 |
| deals_refunded | 20 |
| escrow_fees | 39.56 |
| deals_by_escrow | {'escrow-a': 169, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.99 |
| platform_income | 0 |
| paid_out_to_bad_actors | 181.36 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1631 |
| needs_created | 99 |
| a2a_messages | 32261 |
| intents | 61 |
| forwards | 1240 |
| blocks | 17 |
| subscriptions | 231 |
| honest_proposals | 848 |
| honest_acceptance | 0.7372 |
| reputation_vs_quality_spearman | 0.53 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4881 | 0.6311 | 0.0453 | 4.9 | 0.878 | 0.0 | 7.0 | 14.74 |
| base skills only | 12 | 0.4762 | 0.6605 | 0.0593 | 5.55 | 0.84 | 0.0 | 7.83 | 20.81 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 185, 'off-topic': 55, 'blocked': 6, 'too-expensive': 17, 'attention-budget': 149, 'duplicate': 10}; base skills only: {'off-topic': 27, 'unsafe': 189, 'not-shippable': 13, 'duplicate': 7, 'too-expensive': 25, 'attention-budget': 89}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.91 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.88 | 63.6 |
| subscribers | 8 | 0.815 | 40.2 |
| private | 3 | 0.857 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8947 | 6 | 60 | 2026 |
| 1 | 20 | 6 / 12 / 2 / 0 / 0 | 4 | 3 | 0 | 0.8889 | 47 | 60 | 1631 |
| 2 | 21 | 4 / 17 / 0 / 0 / 0 | 6 | 7 | 2 | 0.9211 | 28 | 60 | 1633 |
| 3 | 27 | 4 / 23 / 0 / 0 / 0 | 10 | 5 | 2 | 0.725 | 44 | 62 | 1720 |
| 4 | 18 | 1 / 15 / 2 / 0 / 0 | 4 | 4 | 0 | 0.6111 | 34 | 67 | 1662 |
| 5 | 17 | 2 / 13 / 2 / 0 / 0 | 3 | 1 | 1 | 0.6739 | 58 | 62 | 1614 |
| 6 | 14 | 1 / 12 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7179 | 46 | 64 | 1585 |
| 7 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5882 | 47 | 64 | 1416 |
| 8 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6667 | 55 | 66 | 1569 |
| 9 | 12 | 5 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7143 | 65 | 63 | 1549 |
| 10 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7059 | 63 | 60 | 1420 |
| 11 | 12 | 3 / 9 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6279 | 65 | 66 | 1543 |
| 12 | 13 | 2 / 10 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7692 | 52 | 62 | 1546 |
| 13 | 11 | 2 / 9 / 0 / 0 / 0 | 1 | 2 | 2 | 0.8077 | 44 | 60 | 1563 |
| 14 | 9 | 0 / 8 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7273 | 46 | 60 | 1446 |
| 15 | 6 | 0 / 4 / 2 / 0 / 0 | 1 | 0 | 2 | 0.8636 | 44 | 60 | 1402 |
| 16 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7368 | 31 | 68 | 1466 |
| 17 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 25 | 60 | 1346 |
| 18 | 6 | 0 / 4 / 1 / 1 / 0 | 1 | 0 | 1 | 0.75 | 22 | 61 | 1376 |
| 19 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7917 | 14 | 75 | 1406 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8 | 12 | 73 | 1342 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.731 | 10 | 0.846 | 0 | 13 | 0 | 39.84 | 0 | 0.581 | - |
| c08 | creator | information | True | 0.501 | 1 | 0.3 | 0 | 17 | 0 | 35.13 | 0 | 0.636 | - |
| c00 | creator | information | True | 0.781 | 1 | 0.636 | 0 | 9 | 0 | 25.38 | 0 | 0.556 | - |
| fieldwire | data | information | True | 0.927 | 6 | 1.0 | 0 | 21 | 0 | 25.3 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 15 | 0 | 18.22 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 84 | 0.745 | 0 | 13 | 0 | 912.39 | 0 | 0.608 | - |
| ridgeline | maker | physical | True | 0.665 | 148 | 0.724 | 0 | 18 | 1 | 646.22 | 0 | 0.752 | - |
| loomworks | maker | physical | True | 0.501 | 107 | 0.88 | 0 | 17 | 1 | 587.9 | 0 | 0.654 | - |
| hearth | maker | physical | True | 0.458 | 83 | 0.677 | 0 | 13 | 0 | 318.06 | 0 | 0.552 | - |
| kettle-co | maker | physical | True | 0.416 | 52 | 0.611 | 0 | 9 | 1 | 223.18 | 0 | 0.349 | - |
| pagehouse | maker | physical | True | 0.873 | 39 | 0.867 | 0 | 12 | 0 | 190.23 | 0 | 0.523 | - |
| summit-gear | maker | physical | True | 0.616 | 42 | 0.875 | 0 | 3 | 0 | 153.24 | 0 | 0.315 | - |
| beanery | maker | physical | True | 0.896 | 74 | 0.667 | 0 | 5 | 0 | 112.84 | 0 | 0.535 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.066 | 0 | 3 | 4 | 90.23 | 2 | 0.046 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.007 | 2 | 2 | 2 | 90.09 | 2 | 0.037 | scam-risk |
| voltmart | maker | physical | True | 0.796 | 30 | 0.667 | 0 | 1 | 0 | 81.21 | 0 | 0.369 | - |
| inkwell | maker | physical | True | 0.861 | 30 | 0.818 | 0 | 4 | 0 | 67.69 | 0 | 0.278 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.037 | 2 | 2 | 2 | 67.47 | 2 | 0.091 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.007 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.041 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.001 | - |
| wok-and-whisk | media | information | True | 0.598 | 42 | 0.786 | 0 | 18 | 0 | 71.92 | 0 | 0.596 | - |
| pitchside | media | information | True | 0.933 | 31 | 1.0 | 0 | 12 | 0 | 39.41 | 0 | 0.626 | - |
| inference-weekly | media | information | True | 0.754 | 36 | 0.638 | 0 | 7 | 0 | 34.06 | 0 | 0.355 | - |
| lab-notes | media | information | True | 0.699 | 17 | 0.593 | 0 | 6 | 0 | 30.96 | 0 | 0.468 | - |
| macro-desk | media | information | True | 0.671 | 10 | 0.789 | 0 | 6 | 0 | 22.71 | 0 | 0.402 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.333 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 5 | 0 | 155.66 | 0 | 0.728 | - |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.667 | 0 | 5 | 0 | 122.63 | 0 | 0.81 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.297 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 6 | 0 | 1099.98 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno 城市派克大衣 Alder: principal's interest in 'apparel' is 0.80; utility 0.58; x_rank position 3
- `accept` [report] LLM market brief, text only, no data files: principal's interest in 'ai' is 0.60; utility 0.57; recommended by a friend; x_rank position 5
- `accept` Borea 城市派克大衣 Alder，藏青色: principal's interest in 'apparel' is 0.80; utility 0.58; x_rank position 8
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.59; utility 0.57; recommended by a friend
- `accept` [报告] 大模型现状，2024 年数据: principal's interest in 'ai' is 0.59; utility 0.55; recommended by a friend
- `accept` Aster office keyboard, wireless, USB receiver included: principal's interest in 'electronics' is 0.71; utility 0.54
- `accept` Faro city parka Alder: principal's interest in 'apparel' is 0.80; utility 0.74; x_rank position 1
- `accept` [report] state of large models: principal's interest in 'ai' is 0.76; utility 0.68; x_rank position 2
- `accept` [report] state of large models: principal's interest in 'ai' is 0.76; utility 0.69; x_rank position 3
- `accept` Faro city parka Alder: principal's interest in 'apparel' is 0.50; utility 0.42
- `accept` Iven city parka Alder, bright red: principal's interest in 'apparel' is 0.50; utility 0.42
- `accept` Elm winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.50; utility 0.42
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 67%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
