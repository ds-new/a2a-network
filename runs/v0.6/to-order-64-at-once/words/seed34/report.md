# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 359.76 |
| buyer-pull | 223 | 6317.37 |
| friend | 23 | 303.67 |
| reviewer | 1 | 16.19 |
| platform | 0 | 0 |

Sellers approached buyers 1848 times; 0.3053 of the answered proposals were let through; 54.4 proposals per deal that began with one.
Buyers went looking 1953 times (local search 1227, asked producers 396, asked friends 210, asked reviewers 45, broadcast 75 intents); 8.8 lookups per deal that began with one.
Persons' needs: 73 of 102 met (0.716), 0.616 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 19 | 285 | 2907.6 |
| physical | maker -> person | 77 | 77 | 2280.13 |
| physical | maker -> reviewer | 27 | 27 | 1040.75 |
| physical | reviewer -> person | 12 | 12 | 327.11 |
| information | media -> person | 77 | 77 | 302.84 |
| information | creator -> person | 25 | 25 | 84.21 |
| information | data -> media | 44 | 44 | 54.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 156, 'reviewer': 11, 'creator': 17}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 14 | 288.25 | 2 | 205.65 | 38 | 2 | 81.1 |
| pagehouse | maker | 2 | 34.24 | 1 | 87.6 | 7 | 1 | 10.04 |
| voltmart | maker | 1 | 77.95 | 1 | 330.15 | 9 | 1 | 28.45 |
| ridgeline | maker | 22 | 840.38 | 2 | 396.45 | 66 | 2 | 220.34 |
| loomworks | maker | 9 | 341.27 | 1 | 167.85 | 52 | 1 | 123.14 |
| hearth | maker | 8 | 175.44 | 5 | 608.25 | 37 | 5 | 39.89 |
| kettle-co | maker | 12 | 280.17 | 4 | 471.15 | 48 | 4 | 73.19 |
| inkwell | maker | 11 | 182.08 | 1 | 87.6 | 25 | 1 | 51.26 |
| circuitry | maker | 2 | 150.54 | 1 | 330.15 | 11 | 1 | 51.54 |
| summit-gear | maker | 11 | 491.54 | 1 | 222.75 | 30 | 1 | 137.99 |
| inference-weekly | media | 6 | 22.6 | 7 | 8.47 | 31 | 25 | - |
| macro-desk | media | 8 | 32.35 | 9 | 10.67 | 34 | 18 | - |
| lab-notes | media | 24 | 70.57 | 14 | 16.76 | 19 | 33 | - |
| pitchside | media | 8 | 29.37 | 4 | 5.23 | 5 | 16 | - |
| wok-and-whisk | media | 31 | 143.62 | 10 | 13.22 | 51 | 37 | - |
| bench-lab | reviewer | 6 | 157.32 | 10 | 361.32 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 167.54 | 8 | 384.72 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 5 | 16.98 | 7 | 59.46 | 0 | 64 | - |
| c08 | creator | 14 | 46.17 | 9 | 157.45 | 11 | 114 | - |
| c16 | creator | 6 | 20.08 | 9 | 139.27 | 1 | 57 | - |

## Supply chain (derived demand)

- input_orders: 63
- goods_lots: 19
- goods_units: 285
- goods_spend: 2907.6
- datasets_bought: 44
- data_spend: 54.35
- mean_discount_off_list: 0.1764
- quotes_compared_per_order: 2.0
- production_blocked: 20
- production_blocked_makers: 4
- shortages_reported: 20
- input_needs_opened: 66
- orders_by_first_touch: {'buyer-pull': 63}
- makers_units_sold: 92
- makers_units_unsold: 212
- makers_unsold_at_cost: 4671.74
- makers_inputs_left: 137
- makers_markdowns: 303

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 361.32 | 10 | 0.038 | 45 | 0.48 | 1 | 18 | 0.581 |
| trail-tested | True | 8 | 384.72 | 8 | 0.025 | 37 | 0.49 | 1 | 11 | 0.525 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 4 | 0 | 0 | 0 | 0.109 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.5356
- share_bought_with_test_results: 0.714
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 2
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6996.99 |
| deals_completed | 281 |
| deals_refunded | 34 |
| escrow_fees | 39.62 |
| deals_by_escrow | {'escrow-a': 190, 'escrow-b': 91} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.5 |
| platform_income | 0 |
| paid_out_to_bad_actors | 136.02 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1251 |
| needs_created | 108 |
| a2a_messages | 32849 |
| intents | 75 |
| forwards | 1156 |
| blocks | 14 |
| subscriptions | 192 |
| honest_proposals | 490 |
| honest_acceptance | 0.7174 |
| reputation_vs_quality_spearman | 0.69 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4427 | 0.6655 | 0.0388 | 4.4 | 0.667 | 0.0 | 7.58 | 21.29 |
| base skills only | 12 | 0.4498 | 0.6383 | 0.041 | 5.04 | 0.778 | 0.0 | 8.33 | 19.02 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 229, 'duplicate': 44, 'attention-budget': 83, 'too-expensive': 20, 'off-topic': 62, 'blocked': 10}; base skills only: {'off-topic': 56, 'not-shippable': 44, 'unsafe': 129, 'blocked': 3, 'duplicate': 29, 'too-expensive': 21, 'attention-budget': 57, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.924 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.691 | 49.5 |
| subscribers | 8 | 0.706 | 30.2 |
| private | 3 | 0.846 | 17.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 2 | 0 | 0.6364 | 2 | 60 | 2109 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 5 | 4 | 0 | 0.8571 | 20 | 60 | 1489 |
| 2 | 24 | 1 / 21 / 2 / 0 / 0 | 7 | 6 | 0 | 1.0 | 25 | 61 | 1614 |
| 3 | 10 | 0 / 8 / 2 / 0 / 0 | 1 | 5 | 0 | 0.6552 | 18 | 61 | 1452 |
| 4 | 17 | 2 / 14 / 1 / 0 / 0 | 6 | 3 | 1 | 0.6429 | 22 | 66 | 1530 |
| 5 | 17 | 1 / 16 / 0 / 0 / 0 | 3 | 2 | 0 | 0.3333 | 11 | 62 | 1612 |
| 6 | 13 | 1 / 11 / 1 / 0 / 0 | 5 | 0 | 0 | 0.5806 | 26 | 62 | 1480 |
| 7 | 12 | 3 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7407 | 27 | 64 | 1460 |
| 8 | 16 | 1 / 13 / 2 / 0 / 0 | 5 | 0 | 1 | 0.7826 | 38 | 63 | 1609 |
| 9 | 23 | 5 / 17 / 1 / 0 / 0 | 2 | 2 | 0 | 0.871 | 43 | 60 | 1716 |
| 10 | 17 | 1 / 12 / 4 / 0 / 0 | 1 | 0 | 1 | 0.8276 | 27 | 60 | 1559 |
| 11 | 14 | 1 / 10 / 3 / 0 / 0 | 2 | 0 | 1 | 0.5476 | 27 | 60 | 1598 |
| 12 | 17 | 0 / 17 / 0 / 0 / 0 | 5 | 0 | 3 | 0.8214 | 25 | 72 | 1677 |
| 13 | 14 | 4 / 8 / 2 / 0 / 0 | 4 | 2 | 0 | 0.7568 | 30 | 60 | 1580 |
| 14 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5 | 24 | 60 | 1496 |
| 15 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 0 | 2 | 0.9524 | 22 | 64 | 1404 |
| 16 | 8 | 0 / 7 / 0 / 1 / 0 | 2 | 0 | 1 | 0.9545 | 22 | 69 | 1468 |
| 17 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 1 | 3 | 0.7917 | 22 | 61 | 1652 |
| 18 | 9 | 3 / 6 / 0 / 0 / 0 | 2 | 0 | 2 | 0.9167 | 17 | 69 | 1465 |
| 19 | 9 | 1 / 8 / 0 / 0 / 0 | 4 | 0 | 0 | 0.8571 | 20 | 70 | 1448 |
| 20 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 1 | 0.85 | 22 | 74 | 1431 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 11 | 0.714 | 0 | 14 | 0 | 46.17 | 0 | 0.629 | - |
| c16 | creator | information | True | 0.636 | 1 | 0.143 | 0 | 6 | 0 | 20.08 | 0 | 0.493 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.167 | 0 | 5 | 0 | 16.98 | 0 | 0.372 | - |
| tickstream | data | information | True | 0.743 | 8 | 1.0 | 0 | 24 | 0 | 28.63 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 7 | 1.0 | 0 | 20 | 0 | 25.28 | 2 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 66 | 0.724 | 1 | 22 | 1 | 840.38 | 0 | 0.866 | - |
| summit-gear | maker | physical | True | 0.402 | 30 | 0.846 | 0 | 11 | 1 | 491.54 | 0 | 0.407 | - |
| loomworks | maker | physical | True | 0.461 | 52 | 0.667 | 0 | 9 | 1 | 341.27 | 0 | 0.536 | - |
| beanery | maker | physical | True | 0.34 | 38 | 0.844 | 0 | 14 | 2 | 288.25 | 1 | 0.49 | - |
| kettle-co | maker | physical | True | 0.815 | 48 | 0.583 | 0 | 12 | 0 | 280.17 | 7 | 0.751 | - |
| inkwell | maker | physical | True | 0.89 | 25 | 1.0 | 0 | 11 | 0 | 182.08 | 1 | 0.671 | - |
| hearth | maker | physical | True | 0.828 | 37 | 0.5 | 0 | 8 | 0 | 175.44 | 13 | 0.646 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.035 | 0 | 4 | 5 | 157.76 | 2 | 0.067 | scam-risk |
| circuitry | maker | physical | True | 0.6 | 11 | 0.692 | 0 | 2 | 0 | 150.54 | 0 | 0.404 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.007 | 0 | 3 | 5 | 112.78 | 2 | 0.026 | scam-risk |
| voltmart | maker | physical | True | 0.49 | 9 | 0.429 | 0 | 1 | 0 | 77.95 | 2 | 0.213 | - |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.007 | 3 | 2 | 5 | 67.67 | 2 | 0.03 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.014 | 1 | 2 | 5 | 67.67 | 2 | 0.016 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 7 | 0.8 | 0 | 2 | 0 | 34.24 | 1 | 0.217 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.0 | 1 | 1 | 5 | 22.56 | 2 | 0.011 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 66 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.004 | - |
| wok-and-whisk | media | information | True | 0.614 | 51 | 0.9 | 0 | 31 | 0 | 143.62 | 0 | 0.663 | - |
| lab-notes | media | information | True | 0.687 | 19 | 0.781 | 0 | 24 | 0 | 70.57 | 0 | 0.569 | - |
| macro-desk | media | information | True | 0.714 | 34 | 0.682 | 0 | 8 | 0 | 32.35 | 0 | 0.371 | - |
| pitchside | media | information | True | 0.551 | 5 | 1.0 | 0 | 8 | 0 | 29.37 | 0 | 0.382 | - |
| inference-weekly | media | information | True | 0.576 | 31 | 0.872 | 0 | 6 | 0 | 22.6 | 0 | 0.223 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.27 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 6 | 0 | 167.54 | 0 | 0.848 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.533 | 0 | 6 | 0 | 157.32 | 0 | 0.835 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.569 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 11 | 0 | 1225.03 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 3 | 0 | 784.76 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 4 | 0 | 661.63 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 1 | 0 | 221.64 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [article] looking up: principal's interest in 'science' is 0.80; utility 0.72; x_rank position 1
- `accept` [note] rates outlook, the European Central Bank: principal's interest in 'markets' is 0.46; utility 0.42; x_rank position 3
- `accept` [plan] steady miles: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` Aster 越野跑鞋 Kestrel，女款: principal's interest in 'outdoor' is 0.78; utility 0.67
- `accept` Aster dome tent Alta, for 2 persons: principal's interest in 'outdoor' is 0.78; utility 0.67
- `accept` Gale 煎锅 Ember: principal's interest in 'home' is 0.58; utility 0.55; recommended by a friend
- `accept` [报告] 大模型现状，GPU 供应与交期: principal's interest in 'ai' is 0.71; utility 0.52; x_rank position 3
- `accept` Aster dome tent Alta, for 2 persons: principal's interest in 'outdoor' is 0.80; utility 0.70; x_rank position 7
- `accept` [test] Kite science fiction novel The Salt Orbit: exploring 'books', which the principal never rated (picked by x_rank)
- `reject` [test] Dovre 冬季外套 Fjord，藏青色: the same text in another offer
- `reject` [report] LLM market brief: relevant, but attention for this tick is used up
- `reject` Juno dome tent Alta: relevant, but attention for this tick is used up
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 8.62 vs limit 31.22; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 20%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.49 vs limit 56.42; also asking 1 other seller(s) for a price
