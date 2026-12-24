# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 37 | 552.81 |
| buyer-pull | 198 | 6101.94 |
| friend | 17 | 227.14 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1905 times; 0.2993 of the answered proposals were let through; 51.5 proposals per deal that began with one.
Buyers went looking 1633 times (local search 1094, asked producers 303, asked friends 133, asked reviewers 39, broadcast 64 intents); 8.2 lookups per deal that began with one.
Persons' needs: 86 of 97 met (0.887), 0.593 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2690.85 |
| physical | maker -> person | 77 | 77 | 2550.41 |
| physical | maker -> reviewer | 25 | 25 | 995.66 |
| physical | reviewer -> person | 10 | 10 | 260.83 |
| information | media -> person | 71 | 71 | 265.16 |
| information | creator -> person | 24 | 24 | 81.48 |
| information | data -> media | 30 | 30 | 37.5 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 121, 'reviewer': 12, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 330.11 | 2 | 201.3 | 40 | 2 | 90.47 |
| pagehouse | maker | 1 | 19.86 | 1 | 89.25 | 3 | 1 | 7.76 |
| voltmart | maker | 2 | 132.49 | 1 | 353.85 | 12 | 1 | 36.9 |
| ridgeline | maker | 20 | 772.27 | 2 | 396.45 | 114 | 2 | 235.27 |
| loomworks | maker | 10 | 347.91 | 1 | 167.85 | 84 | 1 | 111.96 |
| hearth | maker | 8 | 191.12 | 2 | 233.4 | 31 | 2 | 48.16 |
| kettle-co | maker | 7 | 174.87 | 2 | 229.05 | 38 | 2 | 47.82 |
| inkwell | maker | 9 | 154.35 | 1 | 89.25 | 30 | 1 | 47.4 |
| circuitry | maker | 8 | 522.32 | 2 | 707.7 | 28 | 2 | 146.78 |
| summit-gear | maker | 12 | 535.56 | 1 | 222.75 | 41 | 1 | 158.46 |
| inference-weekly | media | 6 | 22.83 | 6 | 7.26 | 29 | 14 | - |
| macro-desk | media | 8 | 32.81 | 5 | 5.91 | 20 | 12 | - |
| lab-notes | media | 21 | 63.57 | 7 | 8.5 | 13 | 16 | - |
| pitchside | media | 7 | 23.93 | 5 | 6.59 | 5 | 10 | - |
| wok-and-whisk | media | 29 | 118.04 | 7 | 9.24 | 48 | 44 | - |
| bench-lab | reviewer | 4 | 75.56 | 10 | 361.32 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 183.74 | 8 | 384.97 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 3 | 10.4 | 6 | 39.25 | 0 | 65 | - |
| c08 | creator | 12 | 39.35 | 7 | 217.42 | 10 | 46 | - |
| c16 | creator | 9 | 29.78 | 6 | 102.93 | 0 | 44 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 15
- goods_units: 225
- goods_spend: 2690.85
- datasets_bought: 30
- data_spend: 37.5
- mean_discount_off_list: 0.1702
- quotes_compared_per_order: 2.0
- production_blocked: 23
- production_blocked_makers: 0
- shortages_reported: 23
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 45}
- makers_units_sold: 93
- makers_units_unsold: 139
- makers_unsold_at_cost: 3618.42
- makers_inputs_left: 149
- makers_markdowns: 266

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 361.32 | 10 | 0.032 | 39 | 0 | 0 | 18 | 0.591 |
| trail-tested | True | 8 | 384.97 | 8 | 0.025 | 33 | 0 | 0 | 11 | 0.55 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.6024
- share_bought_with_test_results: 0.636
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6881.89 |
| deals_completed | 252 |
| deals_refunded | 29 |
| escrow_fees | 38.9 |
| deals_by_escrow | {'escrow-a': 173, 'escrow-b': 79} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.72 |
| platform_income | 0 |
| paid_out_to_bad_actors | 89.12 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1280 |
| needs_created | 102 |
| a2a_messages | 31623 |
| intents | 64 |
| forwards | 1089 |
| blocks | 14 |
| subscriptions | 199 |
| honest_proposals | 556 |
| honest_acceptance | 0.7085 |
| reputation_vs_quality_spearman | 0.53 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4561 | 0.6767 | 0.0449 | 4.5 | 0.857 | 0.0 | 6.58 | 15.48 |
| base skills only | 12 | 0.448 | 0.6237 | 0.0365 | 5.12 | 0.917 | 0.0 | 8.58 | 28.38 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 171, 'too-expensive': 23, 'duplicate': 28, 'attention-budget': 111, 'blocked': 5, 'off-topic': 66}; base skills only: {'off-topic': 75, 'not-shippable': 28, 'unsafe': 112, 'attention-budget': 31, 'too-expensive': 9, 'duplicate': 15}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.919 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.9 | 52.6 |
| subscribers | 8 | 0.833 | 36.0 |
| private | 3 | 1.0 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 1 | 0 | 0.5714 | 2 | 60 | 2008 |
| 1 | 16 | 1 / 12 / 3 / 0 / 0 | 2 | 4 | 0 | 1.0 | 20 | 60 | 1478 |
| 2 | 23 | 1 / 21 / 1 / 0 / 0 | 7 | 6 | 0 | 1.0 | 23 | 61 | 1612 |
| 3 | 16 | 1 / 13 / 2 / 0 / 0 | 2 | 5 | 0 | 0.68 | 18 | 62 | 1502 |
| 4 | 20 | 2 / 15 / 3 / 0 / 0 | 8 | 3 | 1 | 0.5769 | 31 | 67 | 1532 |
| 5 | 20 | 3 / 16 / 1 / 0 / 0 | 4 | 2 | 0 | 0.4286 | 19 | 60 | 1578 |
| 6 | 24 | 8 / 15 / 1 / 0 / 0 | 4 | 0 | 0 | 0.5588 | 35 | 62 | 1614 |
| 7 | 10 | 1 / 9 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7059 | 33 | 64 | 1438 |
| 8 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6538 | 30 | 63 | 1443 |
| 9 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 2 | 2 | 0.7059 | 24 | 60 | 1450 |
| 10 | 15 | 1 / 12 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7647 | 43 | 60 | 1517 |
| 11 | 10 | 1 / 9 / 0 / 0 / 0 | 0 | 0 | 0 | 0.6981 | 30 | 63 | 1453 |
| 12 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 2 | 0.7619 | 27 | 73 | 1492 |
| 13 | 14 | 1 / 12 / 1 / 0 / 0 | 3 | 0 | 2 | 0.5152 | 24 | 60 | 1481 |
| 14 | 7 | 2 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8125 | 38 | 60 | 1394 |
| 15 | 8 | 3 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8235 | 25 | 71 | 1369 |
| 16 | 11 | 1 / 10 / 0 / 0 / 0 | 0 | 0 | 1 | 0.76 | 23 | 63 | 1508 |
| 17 | 10 | 4 / 6 / 0 / 0 / 0 | 0 | 2 | 1 | 0.8889 | 22 | 60 | 1571 |
| 18 | 3 | 0 / 2 / 1 / 0 / 0 | 1 | 0 | 3 | 0.6667 | 32 | 60 | 1342 |
| 19 | 14 | 3 / 10 / 1 / 0 / 0 | 3 | 0 | 4 | 0.9231 | 39 | 70 | 1457 |
| 20 | 3 | 1 / 2 / 0 / 0 / 0 | 1 | 0 | 2 | 1.0 | 18 | 72 | 1384 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 10 | 0.261 | 0 | 12 | 0 | 39.35 | 0 | 0.682 | - |
| c16 | creator | information | True | 0.636 | 0 | 0.167 | 0 | 9 | 0 | 29.78 | 0 | 0.49 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.143 | 0 | 3 | 0 | 10.4 | 0 | 0.356 | - |
| tickstream | data | information | True | 0.743 | 4 | 1.0 | 0 | 16 | 0 | 19.46 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 6 | 1.0 | 0 | 14 | 0 | 17.74 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 114 | 0.851 | 0 | 20 | 0 | 772.27 | 0 | 0.938 | - |
| summit-gear | maker | physical | True | 0.402 | 41 | 0.92 | 0 | 12 | 0 | 535.56 | 0 | 0.528 | - |
| circuitry | maker | physical | True | 0.6 | 28 | 0.75 | 0 | 8 | 0 | 522.32 | 0 | 0.596 | - |
| loomworks | maker | physical | True | 0.461 | 84 | 0.811 | 0 | 10 | 0 | 347.91 | 0 | 0.644 | - |
| beanery | maker | physical | True | 0.34 | 40 | 0.767 | 0 | 16 | 0 | 330.11 | 0 | 0.702 | - |
| hearth | maker | physical | True | 0.828 | 31 | 0.567 | 0 | 8 | 0 | 191.12 | 0 | 0.612 | - |
| kettle-co | maker | physical | True | 0.815 | 38 | 0.667 | 0 | 7 | 1 | 174.87 | 0 | 0.485 | - |
| inkwell | maker | physical | True | 0.89 | 30 | 0.677 | 0 | 9 | 0 | 154.35 | 0 | 0.531 | - |
| voltmart | maker | physical | True | 0.49 | 12 | 0.462 | 0 | 2 | 0 | 132.49 | 0 | 0.244 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.007 | 0 | 3 | 5 | 112.78 | 2 | 0.035 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.035 | 1 | 3 | 5 | 111.23 | 2 | 0.043 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.041 | 1 | 2 | 6 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.014 | 3 | 1 | 6 | 45.11 | 2 | 0.005 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 3 | 0.2 | 0 | 1 | 0 | 19.86 | 0 | 0.141 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.022 | 0 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.004 | - |
| wok-and-whisk | media | information | True | 0.614 | 48 | 0.825 | 0 | 29 | 0 | 118.04 | 0 | 0.772 | - |
| lab-notes | media | information | True | 0.687 | 13 | 0.737 | 0 | 21 | 0 | 63.57 | 0 | 0.505 | - |
| macro-desk | media | information | True | 0.714 | 20 | 0.474 | 0 | 8 | 0 | 32.81 | 0 | 0.479 | - |
| pitchside | media | information | True | 0.551 | 5 | 1.0 | 0 | 7 | 0 | 23.93 | 0 | 0.309 | - |
| inference-weekly | media | information | True | 0.576 | 29 | 0.861 | 0 | 6 | 0 | 22.83 | 0 | 0.28 | - |
| alpha-leaks | media | information | False | 0.25 | 18 | 0.075 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 6 | 0 | 183.74 | 0 | 0.838 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 4 | 0 | 75.56 | 0 | 0.793 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.467 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 10 | 0 | 2018.32 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 3 | 0 | 399.24 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 1 | 0 | 132.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 1 | 0 | 127.76 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [简报] 央行动向，60 页，含附录: principal's interest in 'markets' is 0.50; utility 0.46; x_rank position 4
- `accept` Lumen Yirgacheffe coffee, unground: principal's interest in 'coffee' is 0.79; utility 0.73; x_rank position -
- `accept` [计划] 稳步积累: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` Nord 帐篷 Ridge: principal's interest in 'outdoor' is 0.64; utility 0.59
- `accept` Lumen 帐篷 Ridge，三季帐: principal's interest in 'outdoor' is 0.64; utility 0.59
- `accept` Iven 越野跑鞋 Moss: principal's interest in 'outdoor' is 0.64; utility 0.59
- `accept` Lumen 早餐咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.67; utility 0.62; x_rank position 0
- `accept` [report] state of large models: principal's interest in 'ai' is 0.76; utility 0.70; x_rank position 2
- `accept` [简报] 央行动向: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.70; utility 0.65
- `accept` [报告] 大模型市场简报: principal's interest in 'ai' is 0.68; utility 0.63
- `accept` [report] state of large models: principal's interest in 'ai' is 0.68; utility 0.63
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 18.95; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.32 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
