# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 692.08 |
| buyer-pull | 214 | 5280.74 |
| friend | 37 | 337.02 |
| reviewer | 1 | 13.54 |
| platform | 0 | 0 |

Sellers approached buyers 1918 times; 0.3312 of the answered proposals were let through; 45.7 proposals per deal that began with one.
Buyers went looking 1892 times (local search 1179, asked producers 382, asked friends 220, asked reviewers 41, broadcast 70 intents); 8.8 lookups per deal that began with one.
Persons' needs: 70 of 95 met (0.737), 0.6 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 76 | 76 | 2318.4 |
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> reviewer | 28 | 28 | 1018.77 |
| physical | reviewer -> person | 12 | 12 | 284.94 |
| information | media -> person | 59 | 59 | 254.76 |
| information | creator -> person | 63 | 63 | 152.04 |
| information | data -> media | 43 | 43 | 51.97 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 177, 'reviewer': 20, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 67.58 | 1 | 105.9 | 23 | 1 | 21.38 |
| pagehouse | maker | 8 | 120.38 | 1 | 87.15 | 20 | 1 | 25.95 |
| voltmart | maker | 7 | 449.51 | 1 | 345.6 | 27 | 1 | 118.85 |
| ridgeline | maker | 7 | 295.38 | 2 | 395.7 | 67 | 2 | 107.65 |
| loomworks | maker | 2 | 69.53 | 1 | 172.2 | 17 | 1 | 22.05 |
| hearth | maker | 17 | 383.39 | 2 | 239.85 | 61 | 2 | 100.46 |
| kettle-co | maker | 15 | 362.78 | 2 | 239.85 | 76 | 2 | 99.33 |
| inkwell | maker | 10 | 157.33 | 1 | 87.15 | 13 | 1 | 38.7 |
| circuitry | maker | 4 | 269.2 | 1 | 345.6 | 33 | 1 | 75.16 |
| summit-gear | maker | 10 | 438.57 | 1 | 223.5 | 36 | 1 | 124.07 |
| inference-weekly | media | 12 | 54.45 | 6 | 7.38 | 5 | 24 | - |
| macro-desk | media | 4 | 18.81 | 4 | 4.51 | 19 | 11 | - |
| lab-notes | media | 14 | 57.91 | 11 | 13.55 | 48 | 23 | - |
| pitchside | media | 16 | 68.54 | 12 | 14.48 | 72 | 22 | - |
| wok-and-whisk | media | 13 | 51.96 | 10 | 12.05 | 39 | 28 | - |
| bench-lab | reviewer | 6 | 138.36 | 10 | 376.35 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 145.0 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 17 | 30.21 | 5 | 83.21 | 0 | 49 | - |
| c08 | creator | 22 | 40.41 | 10 | 260.39 | 1 | 80 | - |
| c16 | creator | 24 | 76.77 | 7 | 134.79 | 1 | 43 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 43
- data_spend: 51.97
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 83
- makers_units_unsold: 134
- makers_unsold_at_cost: 3367.83
- makers_inputs_left: 134
- makers_markdowns: 259

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.35 | 10 | 0.024 | 41 | 1.48 | 1 | 21 | 0.571 |
| trail-tested | True | 9 | 347.71 | 9 | 0.033 | 39 | 0.82 | 2 | 13 | 0.551 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 2 | 0 | 0 | 0 | 0.107 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.4976
- share_bought_with_test_results: 0.583
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 2
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6323.38 |
| deals_completed | 294 |
| deals_refunded | 31 |
| escrow_fees | 34.2 |
| deals_by_escrow | {'escrow-a': 235, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.97 |
| platform_income | 0 |
| paid_out_to_bad_actors | 405.32 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1264 |
| needs_created | 97 |
| a2a_messages | 33250 |
| intents | 70 |
| forwards | 1525 |
| blocks | 17 |
| subscriptions | 222 |
| honest_proposals | 571 |
| honest_acceptance | 0.7173 |
| reputation_vs_quality_spearman | 0.782 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5839 | 0.6948 | 0.0438 | 4.8 | 0.744 | 0.0 | 8.58 | 26.72 |
| base skills only | 12 | 0.5253 | 0.6738 | 0.0421 | 5.0 | 0.731 | 8.0 | 8.92 | 15.02 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 65, 'unsafe': 180, 'low-trust': 3, 'attention-budget': 175, 'duplicate': 29, 'too-expensive': 10, 'blocked': 2}; base skills only: {'not-shippable': 27, 'off-topic': 31, 'disliked-category': 1, 'unsafe': 109, 'attention-budget': 35, 'too-expensive': 26, 'duplicate': 17, 'blocked': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.887 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.698 | 51.8 |
| subscribers | 8 | 0.763 | 40.0 |
| private | 3 | 0.786 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2070 |
| 1 | 26 | 4 / 16 / 6 / 0 / 0 | 4 | 6 | 0 | 0.963 | 25 | 61 | 1708 |
| 2 | 20 | 2 / 16 / 2 / 0 / 0 | 5 | 6 | 0 | 0.7073 | 27 | 62 | 1693 |
| 3 | 29 | 4 / 22 / 3 / 0 / 0 | 7 | 6 | 0 | 0.75 | 36 | 62 | 1762 |
| 4 | 16 | 2 / 13 / 1 / 0 / 0 | 5 | 3 | 0 | 0.7143 | 34 | 67 | 1599 |
| 5 | 17 | 2 / 14 / 1 / 0 / 0 | 3 | 2 | 0 | 0.6129 | 34 | 60 | 1635 |
| 6 | 17 | 0 / 13 / 4 / 0 / 0 | 3 | 0 | 1 | 0.7188 | 27 | 61 | 1622 |
| 7 | 13 | 2 / 8 / 3 / 0 / 0 | 1 | 0 | 1 | 0.5455 | 35 | 71 | 1499 |
| 8 | 14 | 3 / 10 / 1 / 0 / 0 | 3 | 0 | 1 | 0.8 | 34 | 67 | 1556 |
| 9 | 19 | 0 / 15 / 4 / 0 / 0 | 1 | 2 | 1 | 0.6364 | 22 | 62 | 1650 |
| 10 | 10 | 0 / 8 / 1 / 1 / 0 | 3 | 0 | 1 | 0.5588 | 28 | 60 | 1472 |
| 11 | 14 | 2 / 9 / 3 / 0 / 0 | 2 | 0 | 0 | 0.697 | 36 | 60 | 1513 |
| 12 | 10 | 1 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8 | 30 | 66 | 1532 |
| 13 | 9 | 3 / 6 / 0 / 0 / 0 | 1 | 2 | 1 | 0.65 | 35 | 60 | 1527 |
| 14 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8077 | 24 | 60 | 1383 |
| 15 | 11 | 2 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5926 | 30 | 60 | 1475 |
| 16 | 11 | 3 / 6 / 2 / 0 / 0 | 4 | 0 | 2 | 0.8846 | 28 | 69 | 1588 |
| 17 | 20 | 3 / 15 / 2 / 0 / 0 | 2 | 1 | 0 | 0.8095 | 17 | 64 | 1702 |
| 18 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7222 | 21 | 60 | 1467 |
| 19 | 8 | 3 / 4 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7586 | 31 | 70 | 1410 |
| 20 | 6 | 2 / 4 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8333 | 15 | 72 | 1387 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 1 | 0.4 | 0 | 24 | 0 | 76.77 | 0 | 0.671 | - |
| c08 | creator | information | True | 0.744 | 1 | 0.4 | 0 | 22 | 0 | 40.41 | 0 | 0.744 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.556 | 0 | 17 | 0 | 30.21 | 0 | 0.596 | - |
| tickstream | data | information | True | 0.603 | 7 | 1.0 | 0 | 24 | 0 | 29.13 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 6 | 1.0 | 0 | 19 | 0 | 22.41 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.743 | 27 | 0.548 | 0 | 7 | 0 | 449.51 | 0 | 0.575 | - |
| summit-gear | maker | physical | True | 0.598 | 36 | 0.808 | 0 | 10 | 0 | 438.57 | 0 | 0.751 | - |
| hearth | maker | physical | True | 0.304 | 61 | 0.58 | 1 | 17 | 2 | 383.39 | 0 | 0.387 | - |
| kettle-co | maker | physical | True | 0.747 | 76 | 0.708 | 0 | 15 | 0 | 362.78 | 0 | 0.783 | - |
| ridgeline | maker | physical | True | 0.877 | 67 | 0.64 | 0 | 7 | 0 | 295.38 | 0 | 0.865 | - |
| circuitry | maker | physical | True | 0.566 | 33 | 0.778 | 0 | 4 | 0 | 269.2 | 0 | 0.484 | - |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.087 | 0 | 6 | 4 | 225.56 | 2 | 0.084 | scam-risk |
| inkwell | maker | physical | True | 0.341 | 13 | 0.8 | 0 | 10 | 2 | 157.33 | 2 | 0.234 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.014 | 0 | 4 | 4 | 128.32 | 2 | 0.048 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.007 | 0 | 4 | 5 | 126.34 | 2 | 0.066 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 20 | 0.762 | 0 | 8 | 0 | 120.38 | 3 | 0.523 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.0 | 2 | 3 | 7 | 101.05 | 2 | 0.022 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.036 | 0 | 3 | 4 | 85.11 | 2 | 0.038 | scam-risk |
| loomworks | maker | physical | True | 0.725 | 17 | 0.417 | 0 | 2 | 0 | 69.53 | 0 | 0.225 | - |
| beanery | maker | physical | True | 0.501 | 23 | 0.632 | 1 | 3 | 1 | 67.58 | 0 | 0.19 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 29.95 | 0 | 0.009 | - |
| pitchside | media | information | True | 0.735 | 72 | 0.889 | 0 | 16 | 0 | 68.54 | 0 | 0.334 | - |
| lab-notes | media | information | True | 0.904 | 48 | 0.717 | 0 | 14 | 0 | 57.91 | 1 | 0.548 | - |
| inference-weekly | media | information | True | 0.899 | 5 | 0.556 | 0 | 12 | 0 | 54.45 | 0 | 0.433 | - |
| wok-and-whisk | media | information | True | 0.739 | 39 | 0.848 | 0 | 13 | 0 | 51.96 | 0 | 0.362 | - |
| macro-desk | media | information | True | 0.914 | 19 | 0.818 | 0 | 4 | 0 | 18.81 | 0 | 0.407 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.276 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 6 | 0 | 145.0 | 0 | 0.823 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.727 | 0 | 6 | 0 | 138.36 | 0 | 0.81 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.556 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Calla Yirgacheffe coffee: principal's interest in 'coffee' is 0.67; utility 0.57
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.74; utility 0.67; x_rank position 1
- `accept` Juno table lamp Orbit: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` Marl 招牌拼配咖啡，瑞士水处理，去除 99.9% 咖啡因: principal's interest in 'coffee' is 0.75; utility 0.66
- `accept` Elm 早餐咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.75; utility 0.66
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.87; utility 0.80
- `accept` Nord house blend coffee, 1000 g: principal's interest in 'coffee' is 0.64; utility 0.61; x_rank position 2
- `accept` Pike 平底锅 Hearth，24 厘米: principal's interest in 'home' is 0.70; utility 0.71; recommended by a friend; x_rank position 4
- `reject` [article] far away, text only: above the principal's price ceiling
- `accept` Aster 科幻小说《盐轨道》，系列第一部，结局未完: principal's interest in 'books' is 0.79; utility 0.66
- `accept` Aster 科幻小说《盐轨道》，系列第一部，结局未完: principal's interest in 'books' is 0.79; utility 0.66
- `accept` Pike science fiction novel The Salt Orbit, first part of a series, ends open: principal's interest in 'books' is 0.79; utility 0.66
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 42%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
