# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 548.83 |
| buyer-pull | 200 | 5276.36 |
| friend | 37 | 366.39 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1851 times; 0.2384 of the answered proposals were let through; 44.1 proposals per deal that began with one.
Buyers went looking 1257 times (local search 1035, asked producers 113, asked friends 25, asked reviewers 46, broadcast 38 intents); 6.3 lookups per deal that began with one.
Persons' needs: 75 of 97 met (0.773), 0.64 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2329.65 |
| physical | maker -> person | 67 | 67 | 2129.31 |
| physical | maker -> reviewer | 28 | 28 | 1018.77 |
| physical | reviewer -> person | 11 | 11 | 249.46 |
| information | media -> person | 61 | 61 | 259.22 |
| information | creator -> person | 64 | 64 | 164.21 |
| information | data -> media | 34 | 34 | 40.96 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 99, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 85.42 | 1 | 105.9 | 25 | 1 | 23.82 |
| pagehouse | maker | 6 | 96.54 | 1 | 87.15 | 17 | 1 | 24.73 |
| voltmart | maker | 4 | 267.25 | 1 | 345.6 | 31 | 1 | 69.25 |
| ridgeline | maker | 12 | 521.57 | 2 | 395.7 | 78 | 2 | 171.94 |
| loomworks | maker | 6 | 196.93 | 1 | 172.2 | 19 | 1 | 52.47 |
| hearth | maker | 16 | 394.6 | 2 | 239.85 | 63 | 2 | 120.08 |
| kettle-co | maker | 15 | 363.21 | 2 | 239.85 | 68 | 2 | 107.0 |
| inkwell | maker | 7 | 115.74 | 2 | 174.3 | 13 | 2 | 33.41 |
| circuitry | maker | 5 | 361.28 | 1 | 345.6 | 42 | 1 | 113.78 |
| summit-gear | maker | 5 | 234.22 | 1 | 223.5 | 18 | 1 | 69.22 |
| inference-weekly | media | 14 | 61.7 | 8 | 9.84 | 12 | 14 | - |
| macro-desk | media | 7 | 29.62 | 6 | 6.66 | 38 | 13 | - |
| lab-notes | media | 17 | 68.75 | 7 | 8.6 | 39 | 9 | - |
| pitchside | media | 11 | 48.41 | 7 | 8.63 | 33 | 14 | - |
| wok-and-whisk | media | 12 | 44.58 | 6 | 7.23 | 12 | 23 | - |
| bench-lab | reviewer | 4 | 96.9 | 10 | 376.35 | 5 | 68 | - |
| trail-tested | reviewer | 7 | 151.23 | 9 | 347.71 | 5 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 8 | 14.28 | 6 | 70.79 | 0 | 46 | - |
| c08 | creator | 25 | 45.91 | 6 | 237.18 | 0 | 43 | - |
| c16 | creator | 31 | 98.95 | 10 | 140.43 | 0 | 30 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 14
- goods_units: 210
- goods_spend: 2329.65
- datasets_bought: 34
- data_spend: 40.96
- mean_discount_off_list: 0.184
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 80
- makers_units_unsold: 119
- makers_unsold_at_cost: 2851.01
- makers_inputs_left: 167
- makers_markdowns: 175

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.35 | 10 | 0.024 | 46 | 1.35 | 1 | 21 | 0.661 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 42 | 0 | 0 | 13 | 0.562 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 4 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.575
- share_bought_with_test_results: 0.652
- refunded_need_purchases: 85
- bought_via_reviewer_endorsement: 1
- evidence_requests: 46

## Totals

| metric | value |
|---|---|
| gmv | 6191.58 |
| deals_completed | 279 |
| deals_refunded | 110 |
| escrow_fees | 33.71 |
| deals_by_escrow | {'escrow-a': 224, 'escrow-b': 55} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.32 |
| platform_income | 0 |
| paid_out_to_bad_actors | 195.94 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1120 |
| needs_created | 102 |
| a2a_messages | 32842 |
| intents | 38 |
| forwards | 1502 |
| blocks | 13 |
| subscriptions | 216 |
| honest_proposals | 526 |
| honest_acceptance | 0.7361 |
| reputation_vs_quality_spearman | 0.859 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.593 | 0.727 | 0.0446 | 4.62 | 0.8 | 0.0 | 8.5 | 34.81 |
| base skills only | 12 | 0.5277 | 0.672 | 0.0519 | 4.97 | 0.75 | 0.0 | 8.42 | 18.72 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 31, 'unsafe': 205, 'attention-budget': 150, 'duplicate': 39, 'too-expensive': 8, 'blocked': 3}; base skills only: {'off-topic': 8, 'not-shippable': 12, 'unsafe': 132, 'blocked': 1, 'attention-budget': 18, 'duplicate': 23, 'too-expensive': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.783 | 49.2 |
| subscribers | 8 | 0.829 | 33.2 |
| private | 3 | 0.625 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2011 |
| 1 | 17 | 0 / 16 / 1 / 0 / 0 | 4 | 6 | 0 | 1.0 | 25 | 60 | 1580 |
| 2 | 22 | 3 / 18 / 1 / 0 / 0 | 5 | 6 | 0 | 1.0 | 28 | 61 | 1656 |
| 3 | 26 | 4 / 19 / 3 / 0 / 0 | 5 | 6 | 0 | 0.9286 | 25 | 61 | 1746 |
| 4 | 21 | 4 / 17 / 0 / 0 / 0 | 6 | 3 | 0 | 0.7619 | 28 | 63 | 1710 |
| 5 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 2 | 0 | 0.5 | 19 | 60 | 1648 |
| 6 | 13 | 3 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.619 | 32 | 60 | 1567 |
| 7 | 17 | 2 / 12 / 3 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 35 | 68 | 1611 |
| 8 | 13 | 5 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 0.8261 | 41 | 64 | 1463 |
| 9 | 18 | 5 / 10 / 3 / 0 / 0 | 3 | 2 | 1 | 0.7188 | 47 | 60 | 1654 |
| 10 | 7 | 1 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8182 | 22 | 60 | 1375 |
| 11 | 13 | 2 / 11 / 0 / 0 / 0 | 3 | 0 | 0 | 0.7143 | 43 | 60 | 1419 |
| 12 | 14 | 2 / 6 / 6 / 0 / 0 | 1 | 0 | 1 | 0.5789 | 22 | 66 | 1513 |
| 13 | 13 | 1 / 10 / 2 / 0 / 0 | 1 | 2 | 0 | 0.8125 | 26 | 60 | 1511 |
| 14 | 10 | 1 / 5 / 4 / 0 / 0 | 1 | 0 | 1 | 0.6 | 15 | 60 | 1393 |
| 15 | 7 | 2 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6875 | 21 | 60 | 1399 |
| 16 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5833 | 28 | 68 | 1527 |
| 17 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 1 | 1 | 0.9333 | 23 | 60 | 1647 |
| 18 | 16 | 2 / 9 / 5 / 0 / 0 | 3 | 0 | 1 | 0.8 | 12 | 60 | 1520 |
| 19 | 13 | 0 / 12 / 1 / 0 / 0 | 1 | 0 | 0 | 0.375 | 10 | 70 | 1403 |
| 20 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.625 | 22 | 72 | 1489 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | - | 0 | 31 | 0 | 98.95 | 0 | 0.803 | - |
| c08 | creator | information | True | 0.744 | 0 | - | 0 | 25 | 0 | 45.91 | 0 | 0.769 | - |
| c00 | creator | information | True | 0.883 | 0 | - | 0 | 8 | 0 | 14.28 | 0 | 0.468 | - |
| fieldwire | data | information | True | 0.928 | 5 | 1.0 | 0 | 18 | 0 | 21.06 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.603 | 3 | 1.0 | 0 | 16 | 0 | 19.56 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 78 | 0.622 | 0 | 12 | 12 | 521.57 | 0 | 0.917 | - |
| hearth | maker | physical | True | 0.304 | 63 | 0.788 | 0 | 16 | 7 | 394.6 | 0 | 0.501 | - |
| kettle-co | maker | physical | True | 0.747 | 68 | 0.829 | 0 | 15 | 9 | 363.21 | 0 | 0.788 | - |
| circuitry | maker | physical | True | 0.566 | 42 | 0.433 | 0 | 5 | 1 | 361.28 | 0 | 0.443 | - |
| voltmart | maker | physical | True | 0.743 | 31 | 0.542 | 0 | 4 | 1 | 267.25 | 0 | 0.469 | - |
| summit-gear | maker | physical | True | 0.598 | 18 | 1.0 | 0 | 5 | 7 | 234.22 | 0 | 0.456 | - |
| loomworks | maker | physical | True | 0.725 | 19 | 0.333 | 0 | 6 | 4 | 196.93 | 0 | 0.422 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.014 | 0 | 4 | 6 | 127.29 | 2 | 0.038 | scam-risk |
| inkwell | maker | physical | True | 0.341 | 13 | 0.556 | 0 | 7 | 3 | 115.74 | 3 | 0.257 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 255 | 0.014 | 0 | 3 | 10 | 112.78 | 2 | 0.029 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.007 | 0 | 3 | 6 | 110.51 | 2 | 0.037 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 17 | 0.818 | 0 | 6 | 3 | 96.54 | 0 | 0.505 | - |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.042 | 1 | 3 | 7 | 90.16 | 2 | 0.05 | scam-risk |
| beanery | maker | physical | True | 0.501 | 25 | 0.765 | 0 | 4 | 1 | 85.42 | 0 | 0.266 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.015 | 1 | 1 | 7 | 22.56 | 2 | 0.004 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 22.56 | 0 | 0.013 | - |
| lab-notes | media | information | True | 0.904 | 39 | 0.943 | 0 | 17 | 0 | 68.75 | 0 | 0.674 | - |
| inference-weekly | media | information | True | 0.899 | 12 | 0.25 | 0 | 14 | 0 | 61.7 | 0 | 0.532 | - |
| pitchside | media | information | True | 0.735 | 33 | 1.0 | 0 | 11 | 0 | 48.41 | 0 | 0.216 | - |
| wok-and-whisk | media | information | True | 0.739 | 12 | 0.889 | 0 | 12 | 0 | 44.58 | 1 | 0.397 | - |
| macro-desk | media | information | True | 0.914 | 38 | 0.758 | 0 | 7 | 0 | 29.62 | 0 | 0.553 | - |
| alpha-leaks | media | information | False | 0.25 | 12 | 0.167 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 5 | - | 0 | 7 | 14 | 151.23 | 0 | 0.823 | - |
| bench-lab | reviewer | information | True | 0.8 | 5 | - | 0 | 4 | 9 | 96.9 | 0 | 0.816 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.502 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 8 | 0 | 842.8 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.60; utility 0.55
- `accept` Elm 早餐咖啡: principal's interest in 'coffee' is 0.60; utility 0.53
- `accept` Elm 早餐咖啡: principal's interest in 'coffee' is 0.60; utility 0.53
- `accept` [plan] road running, 8 weeks: principal's interest in 'sports' is 0.81; utility 0.75
- `accept` Elm 早餐咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.78; utility 0.72
- `accept` Pike 平底锅 Hearth，不粘涂层（特氟龙）: exploring 'home', which the principal never rated
- `accept` Aster house blend coffee, ground for filter: principal's interest in 'coffee' is 0.70; utility 0.67; x_rank position 2
- `accept` [攻略] 小长假，酒吧与夜生活: principal's interest in 'travel' is 0.75; utility 0.68; x_rank position 3
- `reject` [article] looking up: relevant, but attention for this tick is used up
- `accept` [plan] road running, 8 weeks: principal's interest in 'sports' is 0.80; utility 0.74
- `accept` [report] LLM market brief, text only, no data files: principal's interest in 'ai' is 0.76; utility 0.71
- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.67; utility 0.60
- `produce` coffee: 4 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 20%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
