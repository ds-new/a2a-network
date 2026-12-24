# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 749.49 |
| buyer-pull | 188 | 5006.42 |
| friend | 19 | 253.79 |
| reviewer | 3 | 103.75 |
| platform | 0 | 0 |

Sellers approached buyers 1874 times; 0.2726 of the answered proposals were let through; 46.9 proposals per deal that began with one.
Buyers went looking 1370 times (local search 1083, asked producers 150, asked friends 53, asked reviewers 44, broadcast 40 intents); 7.3 lookups per deal that began with one.
Persons' needs: 72 of 97 met (0.742), 0.639 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2456.25 |
| physical | maker -> person | 71 | 71 | 2185.61 |
| physical | maker -> reviewer | 22 | 22 | 893.96 |
| physical | reviewer -> person | 8 | 8 | 190.77 |
| information | media -> person | 71 | 71 | 272.34 |
| information | creator -> person | 31 | 31 | 78.76 |
| information | data -> media | 31 | 31 | 35.76 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 68, 'reviewer': 1, 'creator': 13}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 163.5 | 1 | 102.6 | 34 | 1 | 41.86 |
| pagehouse | maker | 3 | 52.14 | 3 | 248.4 | 31 | 3 | 16.92 |
| voltmart | maker | 9 | 635.85 | 1 | 323.4 | 52 | 1 | 206.67 |
| ridgeline | maker | 9 | 353.87 | 2 | 405.3 | 64 | 2 | 108.79 |
| loomworks | maker | 8 | 274.59 | 1 | 184.35 | 48 | 1 | 79.01 |
| hearth | maker | 10 | 222.81 | 2 | 231.45 | 64 | 2 | 49.56 |
| kettle-co | maker | 17 | 376.17 | 2 | 231.45 | 96 | 2 | 111.8 |
| inkwell | maker | 10 | 166.51 | 2 | 165.6 | 33 | 2 | 53.07 |
| circuitry | maker | 3 | 195.52 | 1 | 342.75 | 12 | 1 | 47.02 |
| summit-gear | maker | 5 | 231.22 | 1 | 220.95 | 16 | 1 | 69.49 |
| inference-weekly | media | 17 | 72.5 | 7 | 7.49 | 12 | 17 | - |
| macro-desk | media | 12 | 49.21 | 7 | 9.4 | 35 | 14 | - |
| lab-notes | media | 23 | 75.15 | 7 | 7.49 | 5 | 7 | - |
| pitchside | media | 9 | 28.44 | 5 | 6.05 | 0 | 12 | - |
| wok-and-whisk | media | 10 | 41.51 | 5 | 5.33 | 18 | 27 | - |
| bench-lab | reviewer | 4 | 93.31 | 9 | 389.23 | 4 | 65 | - |
| trail-tested | reviewer | 4 | 96.28 | 9 | 368.71 | 7 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 2 | 3.44 | 6 | 92.61 | 0 | 53 | - |
| c08 | creator | 15 | 48.63 | 6 | 166.89 | 13 | 31 | - |
| c16 | creator | 14 | 25.56 | 6 | 112.73 | 0 | 41 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 16
- goods_units: 240
- goods_spend: 2456.25
- datasets_bought: 31
- data_spend: 35.76
- mean_discount_off_list: 0.1728
- quotes_compared_per_order: 2.0
- production_blocked: 9
- production_blocked_makers: 3
- shortages_reported: 9
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 83
- makers_units_unsold: 170
- makers_unsold_at_cost: 3275.89
- makers_inputs_left: 143
- makers_markdowns: 270

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 389.23 | 9 | 0.034 | 43 | 0 | 0 | 18 | 0.539 |
| trail-tested | True | 9 | 368.71 | 9 | 0.039 | 44 | 3.36 | 3 | 17 | 0.565 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.6185
- share_bought_with_test_results: 0.7
- refunded_need_purchases: 83
- bought_via_reviewer_endorsement: 2
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 6113.45 |
| deals_completed | 250 |
| deals_refunded | 114 |
| escrow_fees | 32.18 |
| deals_by_escrow | {'escrow-a': 207, 'escrow-b': 43} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.06 |
| platform_income | 0 |
| paid_out_to_bad_actors | 248.78 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1241 |
| needs_created | 103 |
| a2a_messages | 32259 |
| intents | 40 |
| forwards | 1290 |
| blocks | 25 |
| subscriptions | 227 |
| honest_proposals | 551 |
| honest_acceptance | 0.7921 |
| reputation_vs_quality_spearman | 0.746 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4811 | 0.6604 | 0.0739 | 4.4 | 0.717 | 0.0 | 6.83 | 25.67 |
| base skills only | 12 | 0.4873 | 0.6687 | 0.0528 | 5.26 | 0.765 | 0.0 | 8.25 | 19.47 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 254, 'off-topic': 26, 'attention-budget': 38, 'blocked': 9, 'too-expensive': 2, 'duplicate': 12}; base skills only: {'unsafe': 148, 'not-shippable': 20, 'too-expensive': 10, 'disliked-category': 4, 'attention-budget': 53, 'off-topic': 4, 'duplicate': 8, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.888 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.717 | 52.3 |
| subscribers | 8 | 0.75 | 35.2 |
| private | 3 | 0.818 | 21.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2026 |
| 1 | 13 | 2 / 10 / 1 / 0 / 0 | 3 | 3 | 0 | 1.0 | 28 | 60 | 1437 |
| 2 | 22 | 2 / 20 / 0 / 0 / 0 | 7 | 6 | 0 | 0.9412 | 26 | 60 | 1545 |
| 3 | 16 | 1 / 13 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7222 | 26 | 62 | 1513 |
| 4 | 14 | 2 / 11 / 1 / 0 / 0 | 5 | 3 | 0 | 0.35 | 21 | 65 | 1544 |
| 5 | 14 | 5 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.9 | 17 | 60 | 1456 |
| 6 | 21 | 3 / 14 / 4 / 0 / 0 | 3 | 1 | 0 | 0.7391 | 26 | 62 | 1614 |
| 7 | 11 | 4 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.72 | 41 | 62 | 1537 |
| 8 | 17 | 5 / 10 / 2 / 0 / 0 | 4 | 0 | 0 | 0.8636 | 19 | 62 | 1757 |
| 9 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7778 | 21 | 60 | 1431 |
| 10 | 21 | 2 / 17 / 2 / 0 / 0 | 3 | 0 | 0 | 0.8519 | 36 | 60 | 1608 |
| 11 | 14 | 1 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6296 | 43 | 66 | 1528 |
| 12 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 1 | 0.9474 | 41 | 62 | 1546 |
| 13 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 2 | 2 | 0.9545 | 37 | 60 | 1566 |
| 14 | 8 | 2 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8333 | 26 | 60 | 1459 |
| 15 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9286 | 23 | 60 | 1367 |
| 16 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6364 | 20 | 66 | 1469 |
| 17 | 7 | 3 / 4 / 0 / 0 / 0 | 0 | 2 | 0 | 0.9286 | 25 | 60 | 1477 |
| 18 | 4 | 1 / 2 / 0 / 1 / 0 | 0 | 0 | 1 | 0.8333 | 36 | 60 | 1411 |
| 19 | 12 | 1 / 11 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6842 | 21 | 70 | 1437 |
| 20 | 16 | 0 / 11 / 3 / 2 / 0 | 3 | 0 | 0 | 0.625 | 14 | 70 | 1531 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 13 | 1.0 | 0 | 15 | 0 | 48.63 | 0 | 0.761 | - |
| c16 | creator | information | True | 0.829 | 0 | - | 0 | 14 | 0 | 25.56 | 0 | 0.605 | - |
| c00 | creator | information | True | 0.782 | 0 | - | 0 | 2 | 0 | 3.44 | 0 | 0.385 | - |
| tickstream | data | information | True | 0.854 | 3 | 1.0 | 0 | 18 | 0 | 20.16 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 4 | 1.0 | 0 | 13 | 0 | 15.29 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 52 | 0.821 | 0 | 9 | 7 | 635.85 | 0 | 0.416 | - |
| kettle-co | maker | physical | True | 0.406 | 96 | 0.926 | 2 | 17 | 9 | 376.17 | 0 | 0.593 | - |
| ridgeline | maker | physical | True | 0.789 | 64 | 0.6 | 0 | 9 | 8 | 353.87 | 0 | 0.698 | - |
| loomworks | maker | physical | True | 0.834 | 48 | 0.531 | 0 | 8 | 2 | 274.59 | 0 | 0.608 | - |
| summit-gear | maker | physical | True | 0.569 | 16 | 1.0 | 0 | 5 | 6 | 231.22 | 0 | 0.396 | - |
| hearth | maker | physical | True | 0.857 | 64 | 0.892 | 0 | 10 | 2 | 222.81 | 1 | 0.839 | - |
| circuitry | maker | physical | True | 0.737 | 12 | 0.636 | 0 | 3 | 0 | 195.52 | 0 | 0.486 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.051 | 1 | 5 | 11 | 179.86 | 2 | 0.101 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 33 | 0.636 | 0 | 10 | 8 | 166.51 | 5 | 0.449 | - |
| beanery | maker | physical | True | 0.935 | 34 | 0.957 | 0 | 8 | 0 | 163.5 | 1 | 0.729 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.014 | 1 | 4 | 12 | 112.72 | 2 | 0.071 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 252 | 0.013 | 2 | 2 | 3 | 87.95 | 2 | 0.034 | scam-risk |
| pagehouse | maker | physical | True | 0.653 | 31 | 0.552 | 1 | 3 | 7 | 52.14 | 7 | 0.263 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 251 | 0.007 | 3 | 0 | 6 | 0 | 1 | 0.003 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.0 | 2 | 0 | 10 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.559 | 5 | 1.0 | 0 | 23 | 0 | 75.15 | 0 | 0.462 | - |
| inference-weekly | media | information | True | 0.611 | 12 | 1.0 | 0 | 17 | 0 | 72.5 | 0 | 0.518 | - |
| macro-desk | media | information | True | 0.642 | 35 | 0.969 | 0 | 12 | 0 | 49.21 | 0 | 0.602 | - |
| wok-and-whisk | media | information | True | 0.631 | 18 | 1.0 | 0 | 10 | 0 | 41.51 | 0 | 0.441 | - |
| pitchside | media | information | True | 0.888 | 0 | - | 0 | 9 | 0 | 28.44 | 0 | 0.25 | - |
| alpha-leaks | media | information | False | 0.25 | 16 | 0.438 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 7 | 0.25 | 0 | 4 | 14 | 96.28 | 0 | 0.598 | - |
| bench-lab | reviewer | information | True | 0.8 | 4 | 0.0 | 0 | 4 | 6 | 93.31 | 0 | 0.473 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.465 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 8 | 0 | 1453.87 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 5 | 0 | 411.95 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 1 | 0 | 321.78 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] central banks: principal's interest in 'markets' is 0.76; utility 0.71; recommended by a friend
- `accept` [note] central banks: principal's interest in 'markets' is 0.76; utility 0.70
- `accept` [计划] 稳步积累，16 周: principal's interest in 'sports' is 0.65; utility 0.58
- `accept` Elm 科幻小说《九个安静的太阳》: principal's interest in 'books' is 0.61; utility 0.54
- `accept` [计划] 稳步积累，16 周: principal's interest in 'sports' is 0.58; utility 0.52
- `reject` [recipe] festive cake: relevant, but attention for this tick is used up
- `accept` [note] central banks: principal's interest in 'markets' is 0.62; utility 0.58
- `accept` [简报] 利率展望: principal's interest in 'markets' is 0.62; utility 0.45
- `accept` Kite Yirgacheffe coffee, 250 g bag: principal's interest in 'coffee' is 0.56; utility 0.52
- `accept` Elm 城市派克大衣 Alder: principal's interest in 'apparel' is 0.78; utility 0.60
- `accept` Iven science fiction novel The Salt Orbit, German edition: principal's interest in 'books' is 0.61; utility 0.54
- `accept` Elm solid state drive Nimbus, 1000 GB: exploring 'electronics', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 5 not reached yet, 3 open intents, acceptance so far 83%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.67, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.72, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 78%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
