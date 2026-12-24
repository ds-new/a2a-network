# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 45 | 994.99 |
| buyer-pull | 203 | 5962.88 |
| friend | 16 | 144.64 |
| reviewer | 1 | 12.82 |
| platform | 0 | 0 |

Sellers approached buyers 2183 times; 0.3752 of the answered proposals were let through; 48.5 proposals per deal that began with one.
Buyers went looking 1638 times (local search 1111, asked producers 296, asked friends 125, asked reviewers 45, broadcast 61 intents); 8.1 lookups per deal that began with one.
Persons' needs: 88 of 97 met (0.907), 0.534 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2814.3 |
| physical | maker -> person | 81 | 81 | 2622.33 |
| physical | maker -> reviewer | 28 | 28 | 1092.52 |
| physical | reviewer -> person | 10 | 10 | 222.06 |
| information | media -> person | 54 | 54 | 216.58 |
| information | creator -> person | 37 | 37 | 100.04 |
| information | data -> media | 39 | 39 | 47.5 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 147, 'reviewer': 15, 'creator': 22}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 159.33 | 1 | 105.15 | 55 | 1 | 40.3 |
| pagehouse | maker | 7 | 112.23 | 1 | 78.6 | 23 | 1 | 30.25 |
| voltmart | maker | 3 | 199.49 | 1 | 326.55 | 41 | 1 | 56.22 |
| ridgeline | maker | 21 | 694.72 | 3 | 552.75 | 161 | 3 | 171.01 |
| loomworks | maker | 14 | 477.13 | 2 | 332.4 | 121 | 2 | 149.99 |
| hearth | maker | 9 | 222.55 | 2 | 233.4 | 89 | 2 | 69.99 |
| kettle-co | maker | 12 | 278.55 | 2 | 233.4 | 49 | 2 | 79.23 |
| inkwell | maker | 5 | 91.16 | 1 | 78.6 | 28 | 1 | 32.02 |
| circuitry | maker | 11 | 757.72 | 2 | 653.1 | 90 | 2 | 228.91 |
| summit-gear | maker | 6 | 269.24 | 1 | 220.35 | 36 | 1 | 77.86 |
| inference-weekly | media | 8 | 36.87 | 8 | 9.84 | 13 | 12 | - |
| macro-desk | media | 11 | 42.12 | 6 | 7.44 | 12 | 6 | - |
| lab-notes | media | 4 | 17.09 | 6 | 7.32 | 19 | 11 | - |
| pitchside | media | 10 | 35.21 | 9 | 10.0 | 36 | 14 | - |
| wok-and-whisk | media | 21 | 82.36 | 10 | 12.9 | 24 | 39 | - |
| bench-lab | reviewer | 4 | 78.53 | 9 | 345.33 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 142.14 | 11 | 475.15 | 2 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 19 | 57.47 | 7 | 165.59 | 6 | 29 | - |
| c08 | creator | 13 | 27.27 | 6 | 217.33 | 0 | 65 | - |
| c16 | creator | 5 | 14.22 | 11 | 157.26 | 3 | 112 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 16
- goods_units: 240
- goods_spend: 2814.3
- datasets_bought: 39
- data_spend: 47.5
- mean_discount_off_list: 0.1594
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 0
- shortages_reported: 22
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 97
- makers_units_unsold: 131
- makers_unsold_at_cost: 3240.31
- makers_inputs_left: 168
- makers_markdowns: 335

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 345.33 | 9 | 0.03 | 45 | 0.64 | 1 | 19 | 0.594 |
| trail-tested | True | 11 | 475.15 | 11 | 0.035 | 45 | 0 | 0 | 14 | 0.541 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 38
- mean_true_quality_bought: 0.546
- share_bought_with_test_results: 0.658
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 7115.33 |
| deals_completed | 265 |
| deals_refunded | 27 |
| escrow_fees | 39.77 |
| deals_by_escrow | {'escrow-a': 185, 'escrow-b': 80} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 4.5 |
| platform_income | 0 |
| paid_out_to_bad_actors | 158.69 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1635 |
| needs_created | 106 |
| a2a_messages | 32755 |
| intents | 61 |
| forwards | 1362 |
| blocks | 11 |
| subscriptions | 239 |
| honest_proposals | 815 |
| honest_acceptance | 0.7715 |
| reputation_vs_quality_spearman | 0.528 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4774 | 0.6481 | 0.0574 | 4.9 | 0.878 | 8.0 | 7.67 | 23.72 |
| base skills only | 12 | 0.4781 | 0.6621 | 0.0541 | 5.5 | 0.929 | 0.0 | 7.5 | 26.47 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 54, 'unsafe': 213, 'blocked': 15, 'attention-budget': 151, 'duplicate': 37, 'too-expensive': 19}; base skills only: {'off-topic': 37, 'unsafe': 191, 'not-shippable': 12, 'duplicate': 27, 'too-expensive': 26, 'attention-budget': 72, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.904 | 73.8 |
| subscribers | 8 | 0.931 | 42.2 |
| private | 3 | 0.875 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.9091 | 6 | 60 | 2053 |
| 1 | 26 | 8 / 17 / 1 / 0 / 0 | 4 | 4 | 0 | 0.898 | 47 | 60 | 1673 |
| 2 | 27 | 7 / 19 / 1 / 0 / 0 | 8 | 6 | 1 | 0.8974 | 38 | 60 | 1767 |
| 3 | 28 | 6 / 21 / 1 / 0 / 0 | 6 | 5 | 4 | 0.8611 | 32 | 62 | 1660 |
| 4 | 19 | 2 / 16 / 1 / 0 / 0 | 2 | 3 | 0 | 0.7647 | 24 | 68 | 1647 |
| 5 | 20 | 0 / 18 / 2 / 0 / 0 | 6 | 4 | 1 | 0.7377 | 63 | 62 | 1830 |
| 6 | 4 | 1 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7381 | 36 | 65 | 1437 |
| 7 | 13 | 4 / 9 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5556 | 23 | 69 | 1526 |
| 8 | 17 | 1 / 15 / 1 / 0 / 0 | 6 | 0 | 2 | 0.617 | 52 | 73 | 1670 |
| 9 | 15 | 1 / 14 / 0 / 0 / 0 | 4 | 2 | 1 | 0.7674 | 54 | 60 | 1615 |
| 10 | 8 | 2 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.9 | 46 | 60 | 1380 |
| 11 | 14 | 3 / 9 / 2 / 0 / 0 | 3 | 0 | 1 | 0.6 | 63 | 62 | 1538 |
| 12 | 16 | 0 / 15 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8485 | 47 | 74 | 1626 |
| 13 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 2 | 3 | 0.9714 | 53 | 64 | 1514 |
| 14 | 1 | 0 / 1 / 0 / 0 / 0 | 0 | 0 | 1 | 0.8261 | 36 | 60 | 1265 |
| 15 | 3 | 0 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9259 | 40 | 60 | 1292 |
| 16 | 4 | 2 / 2 / 0 / 0 / 0 | 2 | 0 | 0 | 0.9048 | 43 | 68 | 1351 |
| 17 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 2 | 0 | 0.6538 | 41 | 60 | 1523 |
| 18 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5909 | 30 | 61 | 1442 |
| 19 | 12 | 2 / 7 / 2 / 1 / 0 | 2 | 0 | 1 | 0.7308 | 24 | 74 | 1496 |
| 20 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6154 | 17 | 73 | 1450 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 6 | 0.824 | 0 | 19 | 0 | 57.47 | 0 | 0.632 | - |
| c08 | creator | information | True | 0.501 | 0 | 0.333 | 0 | 13 | 0 | 27.27 | 0 | 0.54 | - |
| c16 | creator | information | True | 0.731 | 3 | 0.625 | 0 | 5 | 0 | 14.22 | 0 | 0.53 | - |
| fieldwire | data | information | True | 0.927 | 4 | 1.0 | 0 | 23 | 0 | 27.45 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 16 | 0 | 19.66 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 90 | 0.676 | 0 | 11 | 1 | 757.72 | 0 | 0.529 | - |
| ridgeline | maker | physical | True | 0.665 | 161 | 0.875 | 0 | 21 | 0 | 694.72 | 0 | 0.868 | - |
| loomworks | maker | physical | True | 0.501 | 121 | 0.821 | 2 | 14 | 2 | 477.13 | 0 | 0.546 | - |
| kettle-co | maker | physical | True | 0.416 | 49 | 0.774 | 0 | 12 | 0 | 278.55 | 0 | 0.522 | - |
| summit-gear | maker | physical | True | 0.616 | 36 | 1.0 | 0 | 6 | 0 | 269.24 | 0 | 0.397 | - |
| hearth | maker | physical | True | 0.458 | 89 | 0.667 | 0 | 9 | 1 | 222.55 | 0 | 0.386 | - |
| voltmart | maker | physical | True | 0.796 | 41 | 0.607 | 0 | 3 | 0 | 199.49 | 0 | 0.496 | - |
| beanery | maker | physical | True | 0.896 | 55 | 0.789 | 0 | 8 | 0 | 159.33 | 0 | 0.428 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 269 | 0.019 | 0 | 3 | 7 | 112.78 | 2 | 0.029 | scam-risk |
| pagehouse | maker | physical | True | 0.873 | 23 | 0.765 | 0 | 7 | 0 | 112.23 | 0 | 0.362 | - |
| inkwell | maker | physical | True | 0.861 | 28 | 0.75 | 0 | 5 | 0 | 91.16 | 0 | 0.389 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.052 | 0 | 3 | 4 | 90.16 | 2 | 0.034 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 266 | 0.025 | 3 | 3 | 2 | 90.03 | 2 | 0.112 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 259 | 0.04 | 1 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.026 | 0 | 2 | 4 | 67.67 | 2 | 0.026 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.598 | 24 | 0.878 | 0 | 21 | 0 | 82.36 | 0 | 0.691 | - |
| macro-desk | media | information | True | 0.671 | 12 | 0.833 | 0 | 11 | 0 | 42.12 | 0 | 0.437 | - |
| inference-weekly | media | information | True | 0.754 | 13 | 0.625 | 0 | 8 | 0 | 36.87 | 0 | 0.296 | - |
| pitchside | media | information | True | 0.933 | 36 | 1.0 | 0 | 10 | 0 | 35.21 | 0 | 0.54 | - |
| lab-notes | media | information | True | 0.699 | 19 | 0.641 | 0 | 4 | 0 | 17.09 | 0 | 0.26 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.514 | 0 | 0 | 1 | 0 | 0 | 0.003 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.643 | 0 | 6 | 0 | 142.14 | 0 | 0.764 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 78.53 | 0 | 0.707 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.453 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 6 | 0 | 1099.98 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Iven 城市派克大衣 Alder: principal's interest in 'apparel' is 0.83; utility 0.73; x_rank position 4
- `accept` [报告] 大模型市场简报，2024 年数据: principal's interest in 'ai' is 0.68; utility 0.59; x_rank position 2
- `accept` Elm winter jacket Fjord: principal's interest in 'apparel' is 0.83; utility 0.76; recommended by a friend; x_rank position 9
- `accept` Dovre trail shoe Kestrel, men's: principal's interest in 'outdoor' is 0.65; utility 0.59
- `accept` Marl trail runner Moss: principal's interest in 'outdoor' is 0.65; utility 0.59
- `accept` Lumen 帐篷 Ridge，四人: principal's interest in 'outdoor' is 0.65; utility 0.59
- `accept` Marl winter jacket Fjord: principal's interest in 'apparel' is 0.80; utility 0.74; recommended by a friend; x_rank position 2
- `accept` [report] state of large models, serving cost per million tokens: principal's interest in 'ai' is 0.86; utility 0.77; recommended by a friend; x_rank position 3
- `reject` Opal 机械键盘: relevant, but attention for this tick is used up
- `accept` [article] looking up: principal's interest in 'science' is 0.72; utility 0.66
- `accept` Calla winter jacket Fjord, black: principal's interest in 'apparel' is 0.62; utility 0.55
- `accept` Calla 冬季外套 Fjord: principal's interest in 'apparel' is 0.62; utility 0.55
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 80%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 57%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.61, list 6.11 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 6 not reached yet, 4 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
