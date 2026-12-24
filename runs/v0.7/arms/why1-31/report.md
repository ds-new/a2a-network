# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 756.31 |
| buyer-pull | 222 | 5299.4 |
| friend | 30 | 369.85 |
| reviewer | 4 | 153.31 |
| platform | 0 | 0 |

Sellers approached buyers 1896 times; 0.3207 of the answered proposals were let through; 49.9 proposals per deal that began with one.
Buyers went looking 1786 times (local search 1157, asked producers 343, asked friends 190, asked reviewers 34, broadcast 62 intents); 8.0 lookups per deal that began with one.
Persons' needs: 61 of 85 met (0.718), 0.623 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 75 | 75 | 2412.17 |
| physical | supplier -> maker | 14 | 210 | 2252.4 |
| physical | maker -> reviewer | 28 | 28 | 1026.56 |
| physical | reviewer -> person | 16 | 16 | 416.73 |
| information | media -> person | 71 | 71 | 267.44 |
| information | creator -> person | 52 | 52 | 157.12 |
| information | data -> media | 38 | 38 | 46.45 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 109, 'reviewer': 10, 'creator': 69}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 93.89 | 1 | 99.45 | 46 | 1 | 32.29 |
| pagehouse | maker | 9 | 137.56 | 1 | 81.3 | 19 | 1 | 34.56 |
| voltmart | maker | 6 | 423.52 | 1 | 324.9 | 25 | 1 | 131.86 |
| ridgeline | maker | 16 | 634.49 | 2 | 382.05 | 76 | 2 | 170.39 |
| loomworks | maker | 9 | 324.33 | 1 | 165 | 19 | 1 | 109.08 |
| hearth | maker | 10 | 207.64 | 3 | 351.15 | 51 | 3 | 45.66 |
| kettle-co | maker | 21 | 506.99 | 2 | 225.3 | 78 | 2 | 149.74 |
| inkwell | maker | 4 | 69.55 | 1 | 81.3 | 20 | 1 | 21.15 |
| circuitry | maker | 6 | 378.05 | 1 | 324.9 | 42 | 1 | 102.41 |
| summit-gear | maker | 3 | 147.87 | 1 | 217.05 | 33 | 1 | 48.87 |
| inference-weekly | media | 7 | 32.57 | 7 | 9.24 | 13 | 7 | - |
| macro-desk | media | 2 | 10.86 | 6 | 6.78 | 15 | 13 | - |
| lab-notes | media | 15 | 48.21 | 9 | 10.99 | 21 | 20 | - |
| pitchside | media | 7 | 36.05 | 5 | 6.14 | 16 | 15 | - |
| wok-and-whisk | media | 40 | 133.35 | 11 | 13.3 | 25 | 30 | - |
| bench-lab | reviewer | 7 | 176.09 | 9 | 337.83 | 0 | 66 | - |
| trail-tested | reviewer | 9 | 238.22 | 11 | 416.69 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 17 | 53.16 | 11 | 104.73 | 28 | 36 | - |
| c08 | creator | 21 | 52.67 | 3 | 49.38 | 1 | 78 | - |
| c16 | creator | 14 | 48.59 | 11 | 156.02 | 26 | 60 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2252.4
- datasets_bought: 38
- data_spend: 46.45
- mean_discount_off_list: 0.1483
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 1
- shortages_reported: 12
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 88
- makers_units_unsold: 142
- makers_unsold_at_cost: 3377.04
- makers_inputs_left: 136
- makers_markdowns: 300

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 337.83 | 9 | 0.036 | 34 | 1.58 | 2 | 20 | 0.631 |
| trail-tested | True | 11 | 416.69 | 11 | 0.029 | 33 | 1.04 | 1 | 16 | 0.594 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 1 | 0.68 | 1 | 0 | 0.11 |

- persons_goods_bought_for_needs: 18
- mean_true_quality_bought: 0.5759
- share_bought_with_test_results: 0.556
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 4
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 6578.87 |
| deals_completed | 294 |
| deals_refunded | 28 |
| escrow_fees | 34.95 |
| deals_by_escrow | {'escrow-a': 265, 'escrow-b': 29} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.3 |
| platform_income | 0 |
| paid_out_to_bad_actors | 218.32 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1303 |
| needs_created | 95 |
| a2a_messages | 32678 |
| intents | 62 |
| forwards | 1288 |
| blocks | 19 |
| subscriptions | 211 |
| honest_proposals | 561 |
| honest_acceptance | 0.741 |
| reputation_vs_quality_spearman | 0.746 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5262 | 0.6633 | 0.0632 | 4.64 | 0.644 | 0.0 | 8.67 | 55.88 |
| base skills only | 12 | 0.5188 | 0.6697 | 0.0707 | 5.17 | 0.8 | 0.0 | 9.17 | 46.12 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 262, 'off-topic': 45, 'too-expensive': 32, 'duplicate': 39, 'attention-budget': 124, 'disliked-category': 2, 'blocked': 1}; base skills only: {'off-topic': 18, 'unsafe': 166, 'duplicate': 41, 'not-shippable': 21, 'too-expensive': 29, 'attention-budget': 40, 'blocked': 4, 'disliked-category': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.908 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.66 | 54.8 |
| subscribers | 8 | 0.778 | 36.9 |
| private | 3 | 0.875 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 3 / 17 / 1 / 0 / 0 | 3 | 4 | 0 | 0.9697 | 32 | 60 | 1571 |
| 2 | 19 | 0 / 17 / 2 / 0 / 0 | 9 | 5 | 0 | 0.84 | 34 | 61 | 1685 |
| 3 | 27 | 3 / 22 / 2 / 0 / 0 | 8 | 6 | 0 | 0.8636 | 20 | 62 | 1735 |
| 4 | 25 | 2 / 21 / 2 / 0 / 0 | 1 | 4 | 0 | 0.6098 | 26 | 64 | 1815 |
| 5 | 20 | 1 / 16 / 3 / 0 / 0 | 4 | 1 | 1 | 0.439 | 22 | 61 | 1631 |
| 6 | 13 | 5 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7727 | 33 | 63 | 1527 |
| 7 | 14 | 2 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 0.75 | 35 | 68 | 1469 |
| 8 | 17 | 3 / 12 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7222 | 40 | 66 | 1533 |
| 9 | 21 | 3 / 17 / 1 / 0 / 0 | 5 | 2 | 0 | 0.8571 | 50 | 60 | 1644 |
| 10 | 13 | 1 / 7 / 4 / 1 / 0 | 1 | 0 | 0 | 0.8519 | 40 | 60 | 1448 |
| 11 | 18 | 6 / 8 / 3 / 1 / 0 | 2 | 0 | 2 | 0.7027 | 32 | 60 | 1549 |
| 12 | 12 | 1 / 11 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7308 | 24 | 66 | 1543 |
| 13 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 2 | 1 | 0.7 | 28 | 60 | 1410 |
| 14 | 4 | 1 / 3 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5294 | 17 | 60 | 1282 |
| 15 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5294 | 19 | 60 | 1359 |
| 16 | 10 | 1 / 7 / 2 / 0 / 0 | 0 | 0 | 0 | 0.6818 | 24 | 68 | 1478 |
| 17 | 12 | 0 / 12 / 0 / 0 / 0 | 2 | 2 | 1 | 0.9 | 23 | 60 | 1535 |
| 18 | 3 | 0 / 2 / 1 / 0 / 0 | 1 | 0 | 2 | 0.9333 | 18 | 60 | 1331 |
| 19 | 17 | 1 / 13 / 1 / 2 / 0 | 2 | 0 | 1 | 0.85 | 29 | 70 | 1556 |
| 20 | 9 | 2 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.9375 | 12 | 72 | 1551 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.694 | 28 | 0.892 | 0 | 17 | 0 | 53.16 | 0 | 0.502 | - |
| c08 | creator | information | True | 0.784 | 1 | 0.667 | 0 | 21 | 0 | 52.67 | 0 | 0.616 | - |
| c16 | creator | information | True | 0.608 | 26 | 0.824 | 0 | 14 | 0 | 48.59 | 0 | 0.603 | - |
| fieldwire | data | information | True | 0.894 | 4 | 1.0 | 0 | 20 | 0 | 23.98 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 3 | 1.0 | 0 | 18 | 0 | 22.09 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 76 | 0.789 | 0 | 16 | 0 | 634.49 | 1 | 0.895 | - |
| kettle-co | maker | physical | True | 0.515 | 78 | 0.732 | 0 | 21 | 1 | 506.99 | 0 | 0.665 | - |
| voltmart | maker | physical | True | 0.771 | 25 | 0.905 | 0 | 6 | 1 | 423.52 | 0 | 0.567 | - |
| circuitry | maker | physical | True | 0.925 | 42 | 0.821 | 0 | 6 | 0 | 378.05 | 2 | 0.607 | - |
| loomworks | maker | physical | True | 0.817 | 19 | 0.786 | 0 | 9 | 0 | 324.33 | 0 | 0.525 | - |
| hearth | maker | physical | True | 0.723 | 51 | 0.643 | 0 | 10 | 0 | 207.64 | 3 | 0.622 | - |
| summit-gear | maker | physical | True | 0.883 | 33 | 0.667 | 0 | 3 | 0 | 147.87 | 0 | 0.433 | - |
| pagehouse | maker | physical | True | 0.434 | 19 | 0.571 | 0 | 9 | 0 | 137.56 | 0 | 0.47 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.034 | 0 | 4 | 5 | 115.22 | 2 | 0.065 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.041 | 1 | 3 | 5 | 111.42 | 2 | 0.028 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.052 | 2 | 3 | 2 | 101.9 | 2 | 0.037 | scam-risk |
| beanery | maker | physical | True | 0.313 | 46 | 0.469 | 0 | 4 | 0 | 93.89 | 0 | 0.29 | - |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.0 | 3 | 3 | 5 | 89.55 | 2 | 0.037 | scam-risk |
| inkwell | maker | physical | True | 0.517 | 20 | 0.739 | 0 | 4 | 0 | 69.55 | 0 | 0.403 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.002 | - |
| wok-and-whisk | media | information | True | 0.74 | 25 | 0.791 | 0 | 40 | 0 | 133.35 | 0 | 0.71 | - |
| lab-notes | media | information | True | 0.59 | 21 | 0.806 | 0 | 15 | 0 | 48.21 | 0 | 0.372 | - |
| pitchside | media | information | True | 0.934 | 16 | 1.0 | 0 | 7 | 0 | 36.05 | 0 | 0.495 | - |
| inference-weekly | media | information | True | 0.732 | 13 | 0.529 | 0 | 7 | 0 | 32.57 | 0 | 0.345 | - |
| macro-desk | media | information | True | 0.711 | 15 | 0.571 | 0 | 2 | 0 | 10.86 | 0 | 0.169 | - |
| alpha-leaks | media | information | False | 0.25 | 14 | 0.259 | 2 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 9 | 0 | 238.22 | 0 | 0.876 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.833 | 0 | 7 | 0 | 176.09 | 0 | 0.838 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.516 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Borea table lamp Orbit: principal's interest in 'home' is 0.88; utility 0.82; x_rank position 7
- `accept` Lumen science fiction novel The Salt Orbit, first part of a series, ends open: principal's interest in 'books' is 0.53; utility 0.48; x_rank position 4
- `reject` [test] Elm winter jacket Fjord, recycled polyester filling, no down: the same text in another offer
- `accept` [报告] 大模型市场简报: exploring 'ai', which the principal never rated
- `reject` Juno winter jacket Fjord: relevant, but attention for this tick is used up
- `reject` [note] rates outlook, two pages: relevant, but attention for this tick is used up
- `accept` [report] state of large models: principal's interest in 'ai' is 0.78; utility 0.67; x_rank position 1
- `accept` Borea 招牌拼配咖啡，250 克装: principal's interest in 'coffee' is 0.60; utility 0.51; recommended by a friend; x_rank position 2
- `accept` [open box] Iven 帐篷 Ridge，5.8 公斤: principal's interest in 'outdoor' is 0.51; utility 0.47; x_rank position 3
- `accept` [note] central banks, the US Federal Reserve: principal's interest in 'markets' is 0.58; utility 0.49
- `accept` [note] rates outlook, for the next twelve months: principal's interest in 'markets' is 0.58; utility 0.49
- `reject` [test] Hollis winter jacket Fjord, size XL: the same text in another offer
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 45%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
