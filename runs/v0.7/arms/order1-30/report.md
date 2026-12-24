# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 47 | 789.45 |
| buyer-pull | 201 | 6172.39 |
| friend | 17 | 189.8 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 2176 times; 0.3444 of the answered proposals were let through; 46.3 proposals per deal that began with one.
Buyers went looking 1709 times (local search 1145, asked producers 321, asked friends 143, asked reviewers 40, broadcast 60 intents); 8.5 lookups per deal that began with one.
Persons' needs: 81 of 95 met (0.853), 0.605 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2814.3 |
| physical | maker -> person | 80 | 80 | 2691.65 |
| physical | maker -> reviewer | 24 | 24 | 959.76 |
| physical | reviewer -> person | 11 | 11 | 305.34 |
| information | media -> person | 55 | 55 | 229.62 |
| information | creator -> person | 42 | 42 | 105.97 |
| information | data -> media | 37 | 37 | 45.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 162, 'reviewer': 18, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 133.85 | 1 | 105.15 | 75 | 1 | 44.23 |
| pagehouse | maker | 12 | 191.16 | 1 | 78.6 | 35 | 1 | 55.48 |
| voltmart | maker | 2 | 139.65 | 1 | 326.55 | 30 | 1 | 45.88 |
| ridgeline | maker | 15 | 556.52 | 3 | 552.75 | 145 | 3 | 164.27 |
| loomworks | maker | 18 | 619.85 | 2 | 332.4 | 111 | 2 | 198.55 |
| hearth | maker | 13 | 316.26 | 2 | 233.4 | 81 | 2 | 98.25 |
| kettle-co | maker | 8 | 198.4 | 2 | 233.4 | 43 | 2 | 67.55 |
| inkwell | maker | 4 | 69.59 | 1 | 78.6 | 25 | 1 | 21.19 |
| circuitry | maker | 12 | 856.79 | 2 | 653.1 | 88 | 2 | 262.79 |
| summit-gear | maker | 5 | 228.04 | 1 | 220.35 | 42 | 1 | 66.35 |
| inference-weekly | media | 8 | 39.14 | 7 | 8.61 | 36 | 13 | - |
| macro-desk | media | 8 | 31.31 | 3 | 3.57 | 12 | 5 | - |
| lab-notes | media | 7 | 36.26 | 8 | 9.78 | 14 | 16 | - |
| pitchside | media | 14 | 47.66 | 8 | 8.88 | 38 | 16 | - |
| wok-and-whisk | media | 18 | 72.76 | 11 | 14.16 | 40 | 60 | - |
| bench-lab | reviewer | 5 | 155.66 | 9 | 343.43 | 0 | 65 | - |
| trail-tested | reviewer | 6 | 147.75 | 11 | 480.31 | 2 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 8 | 22.12 | 7 | 173.95 | 1 | 32 | - |
| c08 | creator | 20 | 41.27 | 7 | 238.56 | 1 | 47 | - |
| c16 | creator | 14 | 39.68 | 10 | 139.35 | 8 | 117 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 16
- goods_units: 240
- goods_spend: 2814.3
- datasets_bought: 37
- data_spend: 45.0
- mean_discount_off_list: 0.1594
- quotes_compared_per_order: 2.0
- production_blocked: 27
- production_blocked_makers: 0
- shortages_reported: 27
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 95
- makers_units_unsold: 120
- makers_unsold_at_cost: 2997.82
- makers_inputs_left: 180
- makers_markdowns: 301

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.43 | 9 | 0.03 | 40 | 0 | 0 | 19 | 0.582 |
| trail-tested | True | 11 | 480.31 | 11 | 0.035 | 40 | 0 | 0 | 14 | 0.567 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.5297
- share_bought_with_test_results: 0.688
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 0
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 7151.64 |
| deals_completed | 265 |
| deals_refunded | 24 |
| escrow_fees | 40.36 |
| deals_by_escrow | {'escrow-a': 180, 'escrow-b': 85} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 9.24 |
| platform_income | 0 |
| paid_out_to_bad_actors | 179.41 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1591 |
| needs_created | 101 |
| a2a_messages | 32499 |
| intents | 60 |
| forwards | 1270 |
| blocks | 15 |
| subscriptions | 224 |
| honest_proposals | 836 |
| honest_acceptance | 0.7528 |
| reputation_vs_quality_spearman | 0.571 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4889 | 0.6382 | 0.0488 | 4.88 | 0.881 | 0.0 | 7.75 | 14.94 |
| base skills only | 12 | 0.4728 | 0.6387 | 0.0598 | 5.58 | 0.83 | 0.0 | 7.92 | 21.34 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 159, 'off-topic': 56, 'blocked': 3, 'too-expensive': 16, 'attention-budget': 143, 'duplicate': 18}; base skills only: {'off-topic': 31, 'unsafe': 180, 'not-shippable': 12, 'duplicate': 15, 'too-expensive': 26, 'attention-budget': 94, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.919 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.885 | 63.1 |
| subscribers | 8 | 0.778 | 37.4 |
| private | 3 | 0.875 | 20.0 |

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
| 8 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6571 | 54 | 66 | 1571 |
| 9 | 11 | 5 / 6 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7442 | 65 | 63 | 1543 |
| 10 | 12 | 4 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7241 | 65 | 60 | 1449 |
| 11 | 14 | 4 / 10 / 0 / 0 / 0 | 2 | 0 | 2 | 0.7805 | 68 | 66 | 1624 |
| 12 | 16 | 2 / 13 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8519 | 51 | 62 | 1574 |
| 13 | 12 | 1 / 9 / 2 / 0 / 0 | 1 | 2 | 2 | 0.7333 | 33 | 60 | 1515 |
| 14 | 10 | 2 / 5 / 3 / 0 / 0 | 1 | 0 | 1 | 0.6 | 38 | 60 | 1452 |
| 15 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.75 | 38 | 60 | 1339 |
| 16 | 5 | 1 / 3 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8261 | 37 | 68 | 1356 |
| 17 | 12 | 3 / 8 / 1 / 0 / 0 | 1 | 2 | 1 | 0.84 | 28 | 60 | 1540 |
| 18 | 8 | 1 / 7 / 0 / 0 / 0 | 0 | 0 | 1 | 0.9375 | 16 | 60 | 1418 |
| 19 | 8 | 0 / 8 / 0 / 0 / 0 | 3 | 0 | 1 | 0.5882 | 21 | 75 | 1425 |
| 20 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8421 | 12 | 73 | 1406 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.501 | 1 | 0.308 | 0 | 20 | 0 | 41.27 | 0 | 0.671 | - |
| c16 | creator | information | True | 0.731 | 8 | 0.8 | 0 | 14 | 0 | 39.68 | 0 | 0.622 | - |
| c00 | creator | information | True | 0.781 | 1 | 0.6 | 0 | 8 | 0 | 22.12 | 0 | 0.555 | - |
| fieldwire | data | information | True | 0.927 | 6 | 1.0 | 0 | 22 | 0 | 26.41 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 15 | 0 | 18.22 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 88 | 0.768 | 0 | 12 | 0 | 856.79 | 0 | 0.567 | - |
| loomworks | maker | physical | True | 0.501 | 111 | 0.915 | 0 | 18 | 0 | 619.85 | 0 | 0.747 | - |
| ridgeline | maker | physical | True | 0.665 | 145 | 0.794 | 0 | 15 | 1 | 556.52 | 0 | 0.73 | - |
| hearth | maker | physical | True | 0.458 | 81 | 0.635 | 0 | 13 | 1 | 316.26 | 0 | 0.507 | - |
| summit-gear | maker | physical | True | 0.616 | 42 | 0.944 | 0 | 5 | 0 | 228.04 | 0 | 0.291 | - |
| kettle-co | maker | physical | True | 0.416 | 43 | 0.567 | 0 | 8 | 1 | 198.4 | 0 | 0.335 | - |
| pagehouse | maker | physical | True | 0.873 | 35 | 0.786 | 0 | 12 | 0 | 191.16 | 0 | 0.509 | - |
| voltmart | maker | physical | True | 0.796 | 30 | 0.714 | 0 | 2 | 0 | 139.65 | 0 | 0.441 | - |
| beanery | maker | physical | True | 0.896 | 75 | 0.75 | 0 | 6 | 0 | 133.85 | 0 | 0.571 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.007 | 2 | 2 | 2 | 90.09 | 2 | 0.04 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 25 | 0.7 | 0 | 4 | 0 | 69.59 | 0 | 0.255 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.071 | 0 | 2 | 4 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.022 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.037 | 2 | 2 | 2 | 67.47 | 2 | 0.083 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 1 | 2 | 20.55 | 0 | 0.003 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.014 | 4 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.598 | 40 | 0.814 | 0 | 18 | 0 | 72.76 | 0 | 0.708 | - |
| pitchside | media | information | True | 0.933 | 38 | 1.0 | 0 | 14 | 0 | 47.66 | 0 | 0.649 | - |
| inference-weekly | media | information | True | 0.754 | 36 | 0.696 | 0 | 8 | 0 | 39.14 | 0 | 0.378 | - |
| lab-notes | media | information | True | 0.699 | 14 | 0.517 | 0 | 7 | 0 | 36.26 | 0 | 0.451 | - |
| macro-desk | media | information | True | 0.671 | 12 | 0.833 | 0 | 8 | 0 | 31.31 | 0 | 0.419 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.344 | 0 | 0 | 2 | 0 | 0 | 0.009 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 5 | 0 | 155.66 | 0 | 0.727 | - |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.7 | 0 | 6 | 0 | 147.75 | 0 | 0.816 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.33 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 6 | 0 | 1099.98 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Aster office keyboard, wireless, USB receiver included: principal's interest in 'electronics' is 0.73; utility 0.53; x_rank position 9
- `accept` [计划] 路跑训练，16 周: exploring 'sports', which the principal never rated (picked by x_rank)
- `reject` [recipe] layer cake, nut-free kitchen tested: relevant, but attention for this tick is used up
- `reject` [报告] 大模型现状: relevant, but attention for this tick is used up
- `reject` [report] LLM market brief, text only, no data files: relevant, but attention for this tick is used up
- `reject` [guide] five days on foot: relevant, but attention for this tick is used up
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.87; utility 0.78; x_rank position 1
- `accept` Aster winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.80; utility 0.73; x_rank position 2
- `accept` [report] LLM market brief, raw data as CSV included: principal's interest in 'ai' is 0.87; utility 0.79; x_rank position 3
- `reject` [test] Nord 城市派克大衣 Alder，鹅绒填充: the same text in another offer
- `accept` [test] Borea winter jacket Fjord: principal's interest in 'apparel' is 0.57; utility 0.47
- `accept` Kite 冬季外套 Fjord，带帽子: principal's interest in 'apparel' is 0.57; utility 0.47
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 67%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
