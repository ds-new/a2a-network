# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 511.65 |
| buyer-pull | 173 | 5321.31 |
| friend | 15 | 163.21 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1832 times; 0.2355 of the answered proposals were let through; 43.6 proposals per deal that began with one.
Buyers went looking 1479 times (local search 1152, asked producers 179, asked friends 51, asked reviewers 53, broadcast 44 intents); 8.5 lookups per deal that began with one.
Persons' needs: 70 of 109 met (0.642), 0.757 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 19 | 285 | 2960.85 |
| physical | maker -> person | 51 | 51 | 1694.51 |
| physical | maker -> reviewer | 17 | 17 | 693.18 |
| physical | reviewer -> person | 8 | 8 | 228.9 |
| information | media -> person | 72 | 72 | 280.84 |
| information | creator -> person | 28 | 28 | 94.43 |
| information | data -> media | 35 | 35 | 43.46 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 108, 'reviewer': 0, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 44.36 | 1 | 100.65 | 34 | 1 | 13.56 |
| pagehouse | maker | 3 | 50.59 | 1 | 87.6 | 8 | 1 | 14.29 |
| voltmart | maker | 1 | 77.95 | 1 | 353.85 | 9 | 1 | 28.45 |
| ridgeline | maker | 16 | 633.92 | 2 | 396.45 | 82 | 2 | 179.3 |
| loomworks | maker | 8 | 306.37 | 1 | 167.85 | 44 | 1 | 112.99 |
| hearth | maker | 3 | 76.57 | 6 | 708.9 | 53 | 6 | 26.52 |
| kettle-co | maker | 10 | 251.39 | 4 | 475.5 | 62 | 4 | 73.49 |
| inkwell | maker | 8 | 134.82 | 1 | 87.6 | 34 | 1 | 39.54 |
| circuitry | maker | 3 | 195.32 | 1 | 353.85 | 15 | 1 | 46.82 |
| summit-gear | maker | 9 | 417.96 | 1 | 228.6 | 32 | 1 | 126.48 |
| inference-weekly | media | 6 | 23.02 | 6 | 7.26 | 28 | 14 | - |
| macro-desk | media | 10 | 45.89 | 6 | 7.06 | 28 | 11 | - |
| lab-notes | media | 21 | 61.84 | 9 | 10.65 | 13 | 35 | - |
| pitchside | media | 14 | 49.29 | 8 | 10.53 | 12 | 17 | - |
| wok-and-whisk | media | 21 | 95.78 | 6 | 7.96 | 25 | 26 | - |
| bench-lab | reviewer | 3 | 81.5 | 9 | 286.88 | 4 | 74 | - |
| trail-tested | reviewer | 5 | 146.14 | 7 | 360.96 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 1 | 45.34 | 0 | 49 | - |
| c00 | creator | 6 | 20.45 | 5 | 15.9 | 0 | 60 | - |
| c08 | creator | 9 | 29.13 | 6 | 98.4 | 10 | 43 | - |
| c16 | creator | 13 | 42.81 | 11 | 165.33 | 0 | 29 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 19
- goods_units: 285
- goods_spend: 2960.85
- datasets_bought: 35
- data_spend: 43.46
- mean_discount_off_list: 0.1807
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 10
- shortages_reported: 17
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 64
- makers_units_unsold: 223
- makers_unsold_at_cost: 4508.94
- makers_inputs_left: 154
- makers_markdowns: 304

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 286.88 | 9 | 0.036 | 51 | 0 | 0 | 18 | 0.477 |
| trail-tested | True | 7 | 360.96 | 7 | 0.025 | 35 | 0 | 0 | 11 | 0.367 |
| deal-radar | False | 1 | 45.34 | 1 | 0.97 | 5 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 13
- mean_true_quality_bought: 0.6237
- share_bought_with_test_results: 0.462
- refunded_need_purchases: 53
- bought_via_reviewer_endorsement: 0
- evidence_requests: 53

## Totals

| metric | value |
|---|---|
| gmv | 5996.17 |
| deals_completed | 230 |
| deals_refunded | 66 |
| escrow_fees | 33.68 |
| deals_by_escrow | {'escrow-a': 154, 'escrow-b': 76} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.87 |
| platform_income | 0 |
| paid_out_to_bad_actors | 134.99 |
| passed_between_bad_actors | 45.11 |
| money_conserved | True |
| offers_published | 1240 |
| needs_created | 116 |
| a2a_messages | 30819 |
| intents | 44 |
| forwards | 1020 |
| blocks | 20 |
| subscriptions | 186 |
| honest_proposals | 501 |
| honest_acceptance | 0.6074 |
| reputation_vs_quality_spearman | 0.688 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4406 | 0.6641 | 0.0514 | 4.17 | 0.643 | 0.0 | 6.0 | 15.8 |
| base skills only | 12 | 0.4231 | 0.6216 | 0.0631 | 4.85 | 0.642 | 0.0 | 7.25 | 15.52 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 592, 'attention-budget': 31, 'too-expensive': 15, 'off-topic': 27, 'blocked': 4, 'duplicate': 2, 'low-trust': 1}; base skills only: {'not-shippable': 32, 'unsafe': 430, 'off-topic': 12, 'duplicate': 2, 'attention-budget': 17, 'too-expensive': 6, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.621 | 49.2 |
| subscribers | 8 | 0.703 | 30.4 |
| private | 3 | 0.571 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 0 / 7 / 0 / 0 / 0 | 0 | 1 | 0 | 0.8 | 2 | 60 | 2046 |
| 1 | 19 | 3 / 14 / 2 / 0 / 0 | 5 | 4 | 0 | 1.0 | 21 | 60 | 1564 |
| 2 | 24 | 3 / 19 / 2 / 0 / 0 | 7 | 6 | 0 | 0.6667 | 28 | 60 | 1677 |
| 3 | 18 | 0 / 16 / 2 / 0 / 0 | 3 | 4 | 1 | 0.6 | 13 | 60 | 1503 |
| 4 | 15 | 1 / 14 / 0 / 0 / 0 | 6 | 2 | 0 | 0.6842 | 21 | 63 | 1484 |
| 5 | 11 | 5 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5 | 27 | 60 | 1380 |
| 6 | 14 | 4 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5862 | 21 | 62 | 1350 |
| 7 | 7 | 2 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.4483 | 38 | 68 | 1346 |
| 8 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.5714 | 21 | 65 | 1404 |
| 9 | 11 | 2 / 9 / 0 / 0 / 0 | 4 | 0 | 0 | 0.6562 | 50 | 60 | 1446 |
| 10 | 21 | 6 / 12 / 3 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 41 | 60 | 1632 |
| 11 | 16 | 3 / 12 / 1 / 0 / 0 | 1 | 0 | 2 | 0.6111 | 28 | 60 | 1526 |
| 12 | 9 | 2 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.6 | 25 | 60 | 1515 |
| 13 | 6 | 3 / 3 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6111 | 28 | 60 | 1432 |
| 14 | 4 | 0 / 4 / 0 / 0 / 0 | 3 | 0 | 0 | 0.6667 | 13 | 60 | 1389 |
| 15 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5 | 22 | 72 | 1318 |
| 16 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6364 | 15 | 63 | 1401 |
| 17 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5 | 22 | 60 | 1374 |
| 18 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 19 | 60 | 1315 |
| 19 | 6 | 3 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.6333 | 29 | 72 | 1277 |
| 20 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5714 | 17 | 63 | 1440 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.636 | 0 | - | 0 | 13 | 0 | 42.81 | 0 | 0.602 | - |
| c08 | creator | information | True | 0.622 | 10 | 1.0 | 0 | 9 | 0 | 29.13 | 0 | 0.636 | - |
| c00 | creator | information | True | 0.562 | 0 | - | 0 | 6 | 0 | 20.45 | 0 | 0.223 | - |
| tickstream | data | information | True | 0.743 | 4 | 1.0 | 0 | 20 | 0 | 24.25 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 4 | 1.0 | 0 | 15 | 0 | 18.86 | 2 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 82 | 0.644 | 1 | 16 | 7 | 633.92 | 0 | 0.416 | scam-risk |
| summit-gear | maker | physical | True | 0.402 | 32 | 0.88 | 1 | 9 | 4 | 417.96 | 0 | 0.281 | scam-risk |
| loomworks | maker | physical | True | 0.461 | 44 | 0.56 | 0 | 8 | 2 | 306.37 | 0 | 0.448 | - |
| kettle-co | maker | physical | True | 0.815 | 62 | 0.558 | 0 | 10 | 5 | 251.39 | 10 | 0.331 | scam-risk |
| circuitry | maker | physical | True | 0.6 | 15 | 0.5 | 0 | 3 | 4 | 195.32 | 0 | 0.084 | scam-risk |
| inkwell | maker | physical | True | 0.89 | 34 | 0.958 | 0 | 8 | 1 | 134.82 | 1 | 0.519 | - |
| brandz-outlet | maker | physical | False | 0.05 | 251 | 0.015 | 3 | 3 | 6 | 112.78 | 2 | 0.031 | scam-risk |
| voltmart | maker | physical | True | 0.49 | 9 | 0.5 | 0 | 1 | 2 | 77.95 | 1 | 0.114 | scam-risk |
| hearth | maker | physical | True | 0.828 | 53 | 0.109 | 3 | 3 | 2 | 76.57 | 16 | 0.208 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.021 | 1 | 2 | 6 | 66.58 | 1 | 0.022 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 8 | 0.75 | 0 | 3 | 2 | 50.59 | 1 | 0.115 | scam-risk |
| beanery | maker | physical | True | 0.34 | 34 | 0.192 | 1 | 2 | 2 | 44.36 | 1 | 0.066 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 254 | 0.029 | 0 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.014 | 0 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 1 | 0 | 5 | 0 | 1 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 4 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.614 | 25 | 0.947 | 0 | 21 | 0 | 95.78 | 0 | 0.729 | - |
| lab-notes | media | information | True | 0.687 | 13 | 0.846 | 0 | 21 | 0 | 61.84 | 0 | 0.558 | - |
| pitchside | media | information | True | 0.551 | 12 | 1.0 | 0 | 14 | 0 | 49.29 | 0 | 0.427 | - |
| macro-desk | media | information | True | 0.714 | 28 | 0.815 | 0 | 10 | 0 | 45.89 | 0 | 0.492 | - |
| inference-weekly | media | information | True | 0.576 | 28 | 0.893 | 0 | 6 | 0 | 23.02 | 0 | 0.336 | - |
| alpha-leaks | media | information | False | 0.25 | 23 | 0.909 | 0 | 0 | 1 | 0 | 0 | 0.12 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 5 | 2 | 146.14 | 0 | 0.622 | - |
| bench-lab | reviewer | information | True | 0.8 | 4 | 0.0 | 0 | 3 | 2 | 81.5 | 0 | 0.286 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.264 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 8 | 0 | 1693.4 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 11 | 0 | 1252.65 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook: principal's interest in 'markets' is 0.51; utility 0.45
- `accept` Lumen city parka Alder: principal's interest in 'apparel' is 0.32; utility 0.26
- `accept` Aster city parka Alder: principal's interest in 'apparel' is 0.32; utility 0.26
- `accept` Aster 台灯 Orbit: principal's interest in 'home' is 0.61; utility 0.49
- `accept` Hollis winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.32; utility 0.28; recommended by a friend
- `accept` Kite winter jacket Fjord: principal's interest in 'apparel' is 0.32; utility 0.25
- `accept` [plan] steady miles, for a marathon (42.2 km): exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.79; utility 0.73
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.81; utility 0.72
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.53; utility 0.49
- `accept` Aster city parka Alder: principal's interest in 'apparel' is 0.57; utility 0.47
- `accept` Gale 冬季外套 Fjord: principal's interest in 'apparel' is 0.57; utility 0.44
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 3 not reached yet, 3 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
