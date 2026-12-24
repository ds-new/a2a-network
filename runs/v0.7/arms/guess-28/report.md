# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 19 | 371.73 |
| buyer-pull | 180 | 5218.91 |
| friend | 37 | 485.52 |
| reviewer | 7 | 167.41 |
| platform | 0 | 0 |

Sellers approached buyers 1919 times; 0.2776 of the answered proposals were let through; 101.0 proposals per deal that began with one.
Buyers went looking 1513 times (local search 1081, asked producers 252, asked friends 93, asked reviewers 40, broadcast 47 intents); 8.4 lookups per deal that began with one.
Persons' needs: 69 of 84 met (0.821), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 79 | 79 | 2743.77 |
| physical | supplier -> maker | 13 | 195 | 2135.25 |
| physical | maker -> reviewer | 22 | 22 | 829.64 |
| physical | reviewer -> person | 11 | 11 | 226.44 |
| information | media -> person | 39 | 39 | 162.01 |
| information | creator -> person | 49 | 49 | 110.01 |
| information | data -> media | 30 | 30 | 36.45 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 64, 'reviewer': 8, 'creator': 10}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 117.15 | 1 | 100.95 | 40 | 1 | 28.09 |
| pagehouse | maker | 6 | 104.16 | 1 | 83.55 | 65 | 1 | 33.62 |
| voltmart | maker | 7 | 454.29 | 1 | 324.45 | 40 | 1 | 129.27 |
| ridgeline | maker | 10 | 397.94 | 2 | 382.8 | 40 | 2 | 126.0 |
| loomworks | maker | 8 | 268.99 | 1 | 163.8 | 37 | 1 | 81.31 |
| hearth | maker | 16 | 406.26 | 2 | 226.5 | 120 | 2 | 129.41 |
| kettle-co | maker | 8 | 210.67 | 2 | 226.95 | 61 | 2 | 62.62 |
| inkwell | maker | 13 | 226.12 | 1 | 82.8 | 77 | 1 | 74.22 |
| circuitry | maker | 11 | 710.79 | 1 | 324.45 | 47 | 1 | 193.14 |
| summit-gear | maker | 8 | 370.67 | 1 | 219 | 16 | 1 | 116.87 |
| inference-weekly | media | 6 | 19.37 | 8 | 9.6 | 1 | 14 | - |
| macro-desk | media | 5 | 16.5 | 4 | 5.32 | 5 | 4 | - |
| lab-notes | media | 12 | 56.62 | 8 | 9.64 | 10 | 23 | - |
| pitchside | media | 10 | 37.71 | 5 | 5.89 | 5 | 10 | - |
| wok-and-whisk | media | 6 | 25.48 | 5 | 6.0 | 12 | 26 | - |
| bench-lab | reviewer | 5 | 110.93 | 7 | 274.97 | 0 | 63 | - |
| trail-tested | reviewer | 6 | 114.24 | 11 | 418.65 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 38 | - |
| c00 | creator | 7 | 21.01 | 12 | 261.29 | 0 | 69 | - |
| c08 | creator | 32 | 52.93 | 4 | 140.18 | 1 | 81 | - |
| c16 | creator | 10 | 31.89 | 7 | 82.45 | 1 | 74 | - |

## Supply chain (derived demand)

- input_orders: 43
- goods_lots: 13
- goods_units: 195
- goods_spend: 2135.25
- datasets_bought: 30
- data_spend: 36.45
- mean_discount_off_list: 0.1548
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 1
- shortages_reported: 16
- input_needs_opened: 44
- orders_by_first_touch: {'buyer-pull': 43}
- makers_units_sold: 93
- makers_units_unsold: 128
- makers_unsold_at_cost: 3138.38
- makers_inputs_left: 129
- makers_markdowns: 298

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 35 | 0.87 | 1 | 21 | 0.579 |
| trail-tested | True | 11 | 418.65 | 11 | 0.031 | 40 | 5.13 | 8 | 18 | 0.571 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6984
- share_bought_with_test_results: 0.714
- refunded_need_purchases: 9
- bought_via_reviewer_endorsement: 8
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6243.57 |
| deals_completed | 243 |
| deals_refunded | 27 |
| escrow_fees | 34.95 |
| deals_by_escrow | {'escrow-a': 169, 'escrow-b': 74} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 23.47 |
| platform_income | 0 |
| paid_out_to_bad_actors | 136.02 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1329 |
| needs_created | 92 |
| a2a_messages | 31272 |
| intents | 47 |
| forwards | 1217 |
| blocks | 14 |
| subscriptions | 200 |
| honest_proposals | 587 |
| honest_acceptance | 0.7283 |
| reputation_vs_quality_spearman | 0.697 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5045 | 0.6619 | 0.0436 | 5.01 | 0.863 | 0.0 | 8.33 | 45.26 |
| base skills only | 12 | 0.5065 | 0.6516 | 0.0451 | 5.1 | 0.758 | 0.0 | 6.5 | 29.96 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 183, 'off-topic': 41, 'attention-budget': 119, 'too-expensive': 18, 'duplicate': 16, 'blocked': 4}; base skills only: {'unsafe': 193, 'not-shippable': 39, 'attention-budget': 56, 'too-expensive': 10, 'duplicate': 13, 'off-topic': 19, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.87 | 49.4 |
| subscribers | 8 | 0.806 | 30.1 |
| private | 3 | 0.571 | 16.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9394 | 34 | 60 | 1478 |
| 2 | 26 | 2 / 21 / 3 / 0 / 0 | 7 | 5 | 0 | 0.8 | 30 | 60 | 1727 |
| 3 | 22 | 0 / 21 / 1 / 0 / 0 | 4 | 6 | 2 | 0.6774 | 26 | 62 | 1602 |
| 4 | 25 | 2 / 18 / 3 / 2 / 0 | 6 | 2 | 1 | 0.5116 | 34 | 66 | 1763 |
| 5 | 18 | 1 / 12 / 5 / 0 / 0 | 3 | 3 | 0 | 0.5 | 24 | 62 | 1603 |
| 6 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6111 | 10 | 64 | 1322 |
| 7 | 9 | 0 / 8 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6154 | 28 | 66 | 1364 |
| 8 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6842 | 39 | 65 | 1310 |
| 9 | 13 | 1 / 11 / 1 / 0 / 0 | 1 | 2 | 0 | 0.8462 | 42 | 60 | 1487 |
| 10 | 12 | 0 / 9 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8261 | 42 | 60 | 1419 |
| 11 | 11 | 1 / 7 / 2 / 1 / 0 | 2 | 0 | 0 | 0.7083 | 37 | 60 | 1394 |
| 12 | 6 | 1 / 3 / 1 / 1 / 0 | 1 | 0 | 0 | 0.5862 | 23 | 66 | 1408 |
| 13 | 8 | 2 / 3 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7778 | 31 | 60 | 1412 |
| 14 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 3 | 0.7368 | 30 | 61 | 1329 |
| 15 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 3 | 0.8571 | 23 | 71 | 1358 |
| 16 | 12 | 1 / 9 / 2 / 0 / 0 | 4 | 0 | 2 | 0.7647 | 27 | 63 | 1482 |
| 17 | 11 | 0 / 8 / 2 / 1 / 0 | 2 | 0 | 0 | 0.9333 | 31 | 64 | 1458 |
| 18 | 7 | 0 / 5 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8235 | 33 | 61 | 1443 |
| 19 | 8 | 1 / 5 / 1 / 1 / 0 | 2 | 0 | 1 | 0.9333 | 26 | 74 | 1412 |
| 20 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 2 | 0.9 | 11 | 63 | 1485 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.444 | 0 | 32 | 0 | 52.93 | 0 | 0.806 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.625 | 0 | 10 | 0 | 31.89 | 0 | 0.523 | - |
| c00 | creator | information | True | 0.855 | 0 | 1.0 | 0 | 7 | 0 | 21.01 | 0 | 0.672 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 16 | 0 | 19.26 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 14 | 0 | 16.89 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 47 | 0.444 | 0 | 11 | 1 | 710.79 | 0 | 0.602 | - |
| voltmart | maker | physical | True | 0.742 | 40 | 0.697 | 0 | 7 | 0 | 454.29 | 0 | 0.834 | - |
| hearth | maker | physical | True | 0.796 | 120 | 0.836 | 0 | 16 | 0 | 406.26 | 0 | 0.928 | - |
| ridgeline | maker | physical | True | 0.711 | 40 | 0.767 | 0 | 10 | 1 | 397.94 | 1 | 0.6 | - |
| summit-gear | maker | physical | True | 0.75 | 16 | 0.636 | 0 | 8 | 0 | 370.67 | 0 | 0.385 | - |
| loomworks | maker | physical | True | 0.876 | 37 | 0.905 | 0 | 8 | 1 | 268.99 | 0 | 0.488 | - |
| inkwell | maker | physical | True | 0.682 | 77 | 0.87 | 0 | 13 | 0 | 226.12 | 0 | 0.711 | - |
| kettle-co | maker | physical | True | 0.871 | 61 | 0.595 | 0 | 8 | 0 | 210.67 | 1 | 0.731 | - |
| beanery | maker | physical | True | 0.943 | 40 | 0.667 | 0 | 6 | 0 | 117.15 | 0 | 0.498 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.007 | 2 | 3 | 6 | 112.78 | 2 | 0.04 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 65 | 0.923 | 0 | 6 | 0 | 104.16 | 0 | 0.535 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.041 | 1 | 3 | 5 | 90.23 | 2 | 0.065 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.012 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.0 | 0 | 1 | 2 | 22.56 | 1 | 0.035 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.007 | 0 | 0 | 3 | 0 | 2 | 0.011 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.005 | - |
| lab-notes | media | information | True | 0.809 | 10 | 0.824 | 0 | 12 | 0 | 56.62 | 0 | 0.658 | - |
| pitchside | media | information | True | 0.584 | 5 | 0.833 | 0 | 10 | 0 | 37.71 | 0 | 0.401 | - |
| wok-and-whisk | media | information | True | 0.597 | 12 | 0.774 | 0 | 6 | 0 | 25.48 | 0 | 0.479 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.571 | 0 | 6 | 0 | 19.37 | 0 | 0.199 | - |
| macro-desk | media | information | True | 0.726 | 5 | 0.556 | 0 | 5 | 0 | 16.5 | 0 | 0.32 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.467 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 6 | 1 | 114.24 | 0 | 0.652 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 5 | 0 | 110.93 | 0 | 0.826 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.507 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1608.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 4 | 0 | 433.87 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen 冬季外套 Fjord: principal's interest in 'apparel' is 0.64; utility 0.43; x_rank position 3
- `accept` [article] far away: principal's interest in 'science' is 0.92; utility 0.89; recommended by a friend; x_rank position 7
- `accept` Dovre 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.58; utility 0.39; x_rank position 4
- `accept` Lumen 冬季外套 Fjord: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.31; utility 0.30; recommended by a friend
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.31; utility 0.28
- `accept` [article] looking up: principal's interest in 'science' is 0.85; utility 0.83; recommended by a friend; x_rank position 1
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.79; utility 0.72; x_rank position 2
- `accept` [guide] a long weekend, for June to August: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` Iven compact keyboard, Bluetooth: principal's interest in 'electronics' is 0.63; utility 0.51; recommended by a friend
- `reject` [article] looking up: relevant, but attention for this tick is used up
- `reject` [article] looking up: relevant, but attention for this tick is used up
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 82%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
