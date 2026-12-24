# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 41 | 771.88 |
| buyer-pull | 209 | 5882.4 |
| friend | 22 | 374.84 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 2152 times; 0.3557 of the answered proposals were let through; 52.5 proposals per deal that began with one.
Buyers went looking 1688 times (local search 1131, asked producers 315, asked friends 143, asked reviewers 42, broadcast 57 intents); 8.1 lookups per deal that began with one.
Persons' needs: 78 of 97 met (0.804), 0.654 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2677.02 |
| physical | supplier -> maker | 15 | 225 | 2648.1 |
| physical | maker -> reviewer | 26 | 26 | 1026.0 |
| physical | reviewer -> person | 11 | 11 | 276.01 |
| information | media -> person | 58 | 58 | 244.46 |
| information | creator -> person | 40 | 40 | 102.22 |
| information | data -> media | 45 | 45 | 55.31 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 164, 'reviewer': 15, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 50.5 | 1 | 105.15 | 61 | 1 | 19.7 |
| pagehouse | maker | 11 | 185.29 | 1 | 78.6 | 41 | 1 | 60.35 |
| voltmart | maker | 2 | 143.19 | 1 | 326.55 | 33 | 1 | 44.19 |
| ridgeline | maker | 10 | 408.87 | 2 | 386.55 | 113 | 2 | 128.27 |
| loomworks | maker | 21 | 681.56 | 2 | 332.4 | 103 | 2 | 193.27 |
| hearth | maker | 14 | 333.18 | 2 | 233.4 | 84 | 2 | 100.6 |
| kettle-co | maker | 9 | 208.19 | 2 | 233.4 | 60 | 2 | 60.82 |
| inkwell | maker | 3 | 51.32 | 1 | 78.6 | 26 | 1 | 15.02 |
| circuitry | maker | 15 | 1027.67 | 2 | 653.1 | 76 | 2 | 300.86 |
| summit-gear | maker | 4 | 205.0 | 1 | 220.35 | 49 | 1 | 76.31 |
| inference-weekly | media | 7 | 33.79 | 10 | 12.3 | 42 | 16 | - |
| macro-desk | media | 7 | 27.56 | 4 | 4.91 | 14 | 9 | - |
| lab-notes | media | 10 | 51.39 | 14 | 17.1 | 20 | 22 | - |
| pitchside | media | 10 | 35.07 | 6 | 6.64 | 34 | 20 | - |
| wok-and-whisk | media | 24 | 92.32 | 11 | 14.36 | 31 | 37 | - |
| bench-lab | reviewer | 4 | 79.8 | 9 | 343.43 | 0 | 66 | - |
| trail-tested | reviewer | 7 | 194.59 | 11 | 478.54 | 1 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 18 | 50.96 | 9 | 173.63 | 1 | 33 | - |
| c08 | creator | 14 | 29.22 | 8 | 245.38 | 1 | 58 | - |
| c16 | creator | 8 | 20.46 | 10 | 121.59 | 5 | 102 | - |

## Supply chain (derived demand)

- input_orders: 60
- goods_lots: 15
- goods_units: 225
- goods_spend: 2648.1
- datasets_bought: 45
- data_spend: 55.31
- mean_discount_off_list: 0.1602
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 0
- shortages_reported: 16
- input_needs_opened: 62
- orders_by_first_touch: {'buyer-pull': 60}
- makers_units_sold: 92
- makers_units_unsold: 132
- makers_unsold_at_cost: 3336.96
- makers_inputs_left: 157
- makers_markdowns: 306

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.43 | 9 | 0.03 | 42 | 0.3 | 1 | 19 | 0.58 |
| trail-tested | True | 11 | 478.54 | 11 | 0.033 | 42 | 0 | 0 | 14 | 0.608 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.4611
- share_bought_with_test_results: 0.48
- refunded_need_purchases: 10
- bought_via_reviewer_endorsement: 0
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 7029.12 |
| deals_completed | 272 |
| deals_refunded | 33 |
| escrow_fees | 39.5 |
| deals_by_escrow | {'escrow-a': 195, 'escrow-b': 77} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.01 |
| platform_income | 0 |
| paid_out_to_bad_actors | 173.65 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1561 |
| needs_created | 102 |
| a2a_messages | 32732 |
| intents | 57 |
| forwards | 1235 |
| blocks | 18 |
| subscriptions | 227 |
| honest_proposals | 809 |
| honest_acceptance | 0.7641 |
| reputation_vs_quality_spearman | 0.476 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4731 | 0.6386 | 0.0606 | 4.91 | 0.756 | 0.0 | 7.58 | 12.15 |
| base skills only | 12 | 0.4801 | 0.6345 | 0.0585 | 5.43 | 0.839 | 0.0 | 7.92 | 27.46 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 284, 'off-topic': 60, 'blocked': 1, 'attention-budget': 82, 'too-expensive': 17, 'duplicate': 37}; base skills only: {'off-topic': 32, 'unsafe': 206, 'not-shippable': 12, 'duplicate': 30, 'attention-budget': 75, 'too-expensive': 22, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.902 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.808 | 63.9 |
| subscribers | 8 | 0.828 | 36.1 |
| private | 3 | 0.75 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8947 | 6 | 60 | 2026 |
| 1 | 20 | 6 / 12 / 2 / 0 / 0 | 4 | 3 | 0 | 0.8889 | 47 | 60 | 1631 |
| 2 | 23 | 5 / 18 / 0 / 0 / 0 | 6 | 7 | 1 | 0.9459 | 26 | 60 | 1649 |
| 3 | 27 | 1 / 25 / 1 / 0 / 0 | 9 | 5 | 0 | 0.8293 | 45 | 62 | 1716 |
| 4 | 15 | 2 / 13 / 0 / 0 / 0 | 4 | 4 | 1 | 0.7647 | 46 | 66 | 1659 |
| 5 | 18 | 2 / 16 / 0 / 0 / 0 | 7 | 3 | 0 | 0.6579 | 50 | 62 | 1672 |
| 6 | 17 | 1 / 14 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6744 | 29 | 65 | 1618 |
| 7 | 12 | 2 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5833 | 29 | 67 | 1511 |
| 8 | 12 | 1 / 11 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7083 | 40 | 68 | 1534 |
| 9 | 19 | 4 / 14 / 1 / 0 / 0 | 4 | 0 | 1 | 0.7429 | 68 | 60 | 1609 |
| 10 | 14 | 3 / 9 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6923 | 59 | 61 | 1495 |
| 11 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 2 | 0.5758 | 49 | 63 | 1442 |
| 12 | 12 | 1 / 9 / 2 / 0 / 0 | 2 | 0 | 1 | 0.6071 | 53 | 64 | 1498 |
| 13 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 2 | 1 | 0.7826 | 43 | 60 | 1514 |
| 14 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6429 | 41 | 60 | 1463 |
| 15 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 0 | 2 | 0.8333 | 35 | 60 | 1455 |
| 16 | 11 | 5 / 3 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8966 | 47 | 68 | 1500 |
| 17 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 2 | 2 | 0.9167 | 37 | 60 | 1539 |
| 18 | 8 | 0 / 8 / 0 / 0 / 0 | 4 | 0 | 1 | 0.8696 | 21 | 60 | 1430 |
| 19 | 7 | 1 / 6 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8261 | 25 | 70 | 1325 |
| 20 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9 | 13 | 67 | 1446 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 1 | 0.625 | 0 | 18 | 0 | 50.96 | 0 | 0.69 | - |
| c08 | creator | information | True | 0.501 | 1 | 0.273 | 0 | 14 | 0 | 29.22 | 0 | 0.632 | - |
| c16 | creator | information | True | 0.731 | 5 | 1.0 | 0 | 8 | 0 | 20.46 | 0 | 0.578 | - |
| tickstream | data | information | True | 0.665 | 6 | 1.0 | 0 | 23 | 0 | 28.31 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.927 | 8 | 1.0 | 0 | 22 | 0 | 26.55 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 76 | 0.755 | 0 | 15 | 0 | 1027.67 | 0 | 0.599 | - |
| loomworks | maker | physical | True | 0.501 | 103 | 0.82 | 1 | 21 | 1 | 681.56 | 0 | 0.733 | - |
| ridgeline | maker | physical | True | 0.665 | 113 | 0.895 | 0 | 10 | 2 | 408.87 | 0 | 0.77 | - |
| hearth | maker | physical | True | 0.458 | 84 | 0.676 | 0 | 14 | 0 | 333.18 | 0 | 0.562 | - |
| kettle-co | maker | physical | True | 0.416 | 60 | 0.791 | 1 | 9 | 2 | 208.19 | 0 | 0.299 | - |
| summit-gear | maker | physical | True | 0.616 | 49 | 0.964 | 0 | 4 | 0 | 205.0 | 0 | 0.393 | - |
| pagehouse | maker | physical | True | 0.873 | 41 | 0.889 | 0 | 11 | 0 | 185.29 | 0 | 0.396 | - |
| voltmart | maker | physical | True | 0.796 | 33 | 0.923 | 0 | 2 | 0 | 143.19 | 0 | 0.46 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 245 | 0.035 | 2 | 3 | 6 | 90.23 | 2 | 0.04 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.06 | 0 | 3 | 4 | 88.6 | 2 | 0.05 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.02 | 1 | 2 | 5 | 67.67 | 2 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.038 | 2 | 2 | 3 | 67.47 | 2 | 0.071 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.013 | 3 | 2 | 4 | 60.98 | 2 | 0.019 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 26 | 0.812 | 0 | 3 | 0 | 51.32 | 0 | 0.18 | - |
| beanery | maker | physical | True | 0.896 | 61 | 0.294 | 0 | 2 | 1 | 50.5 | 0 | 0.213 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.007 | - |
| wok-and-whisk | media | information | True | 0.598 | 31 | 0.863 | 0 | 24 | 0 | 92.32 | 0 | 0.74 | - |
| lab-notes | media | information | True | 0.699 | 20 | 0.667 | 0 | 10 | 0 | 51.39 | 0 | 0.359 | - |
| pitchside | media | information | True | 0.933 | 34 | 1.0 | 0 | 10 | 0 | 35.07 | 0 | 0.567 | - |
| inference-weekly | media | information | True | 0.754 | 42 | 0.681 | 0 | 7 | 0 | 33.79 | 0 | 0.358 | - |
| macro-desk | media | information | True | 0.671 | 14 | 0.85 | 0 | 7 | 0 | 27.56 | 0 | 0.515 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.425 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.706 | 0 | 7 | 2 | 194.59 | 0 | 0.559 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.3 | 0 | 4 | 0 | 79.8 | 0 | 0.727 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.436 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 5 | 0 | 934.61 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl city parka Alder, size L: principal's interest in 'apparel' is 0.77; utility 0.56; x_rank position 4
- `accept` [report] state of large models: principal's interest in 'ai' is 0.67; utility 0.64; recommended by a friend; x_rank position 5
- `accept` Faro 办公键盘: principal's interest in 'electronics' is 0.75; utility 0.71; recommended by a friend; x_rank position 6
- `accept` Aster USB-C 充电器，65 瓦: principal's interest in 'electronics' is 0.57; utility 0.43
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.38; utility 0.35
- `reject` [报告] 大模型市场简报: relevant, but attention for this tick is used up
- `accept` Elm winter jacket Fjord, black: principal's interest in 'apparel' is 0.75; utility 0.55; x_rank position 0
- `accept` [攻略] 小长假: principal's interest in 'travel' is 0.85; utility 0.76; x_rank position 2
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.83; utility 0.77; x_rank position 3
- `accept` [文章] 仰望星空，写给孩子: principal's interest in 'science' is 0.72; utility 0.67
- `accept` [article] far away, text only: principal's interest in 'science' is 0.72; utility 0.66
- `accept` Calla 冬季外套 Fjord: principal's interest in 'apparel' is 0.48; utility 0.43
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 1 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.63 vs limit 22.69; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 3 open intents, acceptance so far 62%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
