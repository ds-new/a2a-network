# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 535.09 |
| buyer-pull | 225 | 5994.93 |
| friend | 23 | 175.9 |
| reviewer | 1 | 53.97 |
| platform | 0 | 0 |

Sellers approached buyers 1847 times; 0.3007 of the answered proposals were let through; 52.8 proposals per deal that began with one.
Buyers went looking 1855 times (local search 1204, asked producers 366, asked friends 176, asked reviewers 39, broadcast 70 intents); 8.2 lookups per deal that began with one.
Persons' needs: 81 of 103 met (0.786), 0.568 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2618.85 |
| physical | maker -> person | 71 | 71 | 2516.9 |
| physical | maker -> reviewer | 24 | 24 | 926.3 |
| physical | reviewer -> person | 9 | 9 | 223.77 |
| information | media -> person | 62 | 62 | 264.54 |
| information | creator -> person | 60 | 60 | 155.3 |
| information | data -> media | 44 | 44 | 54.23 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 140, 'reviewer': 9, 'creator': 14}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.76 | 1 | 102.75 | 4 | 1 | 11.96 |
| pagehouse | maker | 6 | 101.1 | 1 | 84.15 | 25 | 1 | 29.49 |
| voltmart | maker | 4 | 264.46 | 1 | 352.05 | 14 | 1 | 69.99 |
| ridgeline | maker | 21 | 787.57 | 2 | 411.75 | 117 | 2 | 199.8 |
| loomworks | maker | 5 | 169.08 | 1 | 167.55 | 31 | 1 | 47.66 |
| hearth | maker | 2 | 58.65 | 2 | 242.4 | 10 | 2 | 24.0 |
| kettle-co | maker | 16 | 374.24 | 2 | 242.4 | 35 | 2 | 97.3 |
| inkwell | maker | 8 | 131.72 | 1 | 84.15 | 31 | 1 | 38.88 |
| circuitry | maker | 12 | 804.0 | 2 | 704.1 | 80 | 2 | 224.12 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 4 | 1 | 20.25 |
| inference-weekly | media | 11 | 51.06 | 6 | 8.22 | 16 | 12 | - |
| macro-desk | media | 13 | 57.26 | 9 | 10.05 | 45 | 16 | - |
| lab-notes | media | 7 | 29.89 | 13 | 16.07 | 35 | 21 | - |
| pitchside | media | 6 | 17.04 | 5 | 6.11 | 9 | 12 | - |
| wok-and-whisk | media | 25 | 105.22 | 11 | 13.78 | 22 | 66 | - |
| bench-lab | reviewer | 3 | 73.83 | 11 | 459.02 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 148.68 | 7 | 263.25 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 17 | 28.39 | 7 | 105.64 | 0 | 58 | - |
| c08 | creator | 17 | 57.45 | 5 | 69.63 | 10 | 54 | - |
| c16 | creator | 26 | 66.82 | 6 | 145.77 | 3 | 48 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 14
- goods_units: 210
- goods_spend: 2618.85
- datasets_bought: 44
- data_spend: 54.23
- mean_discount_off_list: 0.1806
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 1
- shortages_reported: 22
- input_needs_opened: 61
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 77
- makers_units_unsold: 121
- makers_unsold_at_cost: 2953.48
- makers_inputs_left: 168
- makers_markdowns: 217

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 38 | 2.7 | 1 | 20 | 0.594 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 38 | 0 | 0 | 17 | 0.535 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.4442
- share_bought_with_test_results: 0.571
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 1
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6759.89 |
| deals_completed | 284 |
| deals_refunded | 31 |
| escrow_fees | 36.56 |
| deals_by_escrow | {'escrow-a': 244, 'escrow-b': 40} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.48 |
| platform_income | 0 |
| paid_out_to_bad_actors | 430.73 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1147 |
| needs_created | 108 |
| a2a_messages | 33060 |
| intents | 70 |
| forwards | 1259 |
| blocks | 23 |
| subscriptions | 239 |
| honest_proposals | 504 |
| honest_acceptance | 0.7359 |
| reputation_vs_quality_spearman | 0.712 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4702 | 0.6394 | 0.0767 | 4.56 | 0.767 | 8.0 | 8.67 | 21.25 |
| base skills only | 12 | 0.4886 | 0.6682 | 0.0916 | 5.29 | 0.8 | 0.0 | 8.17 | 14.6 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 270, 'off-topic': 50, 'duplicate': 42, 'too-expensive': 10, 'attention-budget': 65, 'disliked-category': 1, 'blocked': 3}; base skills only: {'off-topic': 27, 'unsafe': 166, 'not-shippable': 23, 'too-expensive': 8, 'duplicate': 27, 'blocked': 6, 'attention-budget': 76, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.92 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.755 | 54.1 |
| subscribers | 8 | 0.892 | 35.8 |
| private | 3 | 0.647 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 2 | 60 | 2049 |
| 1 | 22 | 3 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.7429 | 30 | 60 | 1631 |
| 2 | 23 | 6 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.9375 | 34 | 60 | 1629 |
| 3 | 15 | 0 / 15 / 0 / 0 / 0 | 5 | 5 | 1 | 0.8182 | 20 | 63 | 1560 |
| 4 | 26 | 1 / 23 / 2 / 0 / 0 | 6 | 2 | 1 | 0.8438 | 27 | 66 | 1764 |
| 5 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 3 | 0 | 0.6087 | 19 | 60 | 1578 |
| 6 | 19 | 2 / 14 / 3 / 0 / 0 | 5 | 0 | 0 | 0.8095 | 29 | 62 | 1560 |
| 7 | 15 | 3 / 11 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8214 | 30 | 66 | 1463 |
| 8 | 13 | 1 / 9 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8182 | 41 | 64 | 1556 |
| 9 | 21 | 3 / 16 / 2 / 0 / 0 | 3 | 2 | 0 | 0.6757 | 40 | 60 | 1715 |
| 10 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7917 | 34 | 63 | 1525 |
| 11 | 9 | 1 / 6 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7083 | 34 | 60 | 1542 |
| 12 | 18 | 4 / 13 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7273 | 19 | 67 | 1726 |
| 13 | 9 | 0 / 7 / 1 / 1 / 0 | 1 | 0 | 2 | 0.8276 | 27 | 60 | 1454 |
| 14 | 11 | 2 / 9 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4839 | 9 | 61 | 1430 |
| 15 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 1 | 0.7667 | 24 | 71 | 1460 |
| 16 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 2 | 0.7059 | 16 | 63 | 1495 |
| 17 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 2 | 3 | 0.3704 | 18 | 60 | 1491 |
| 18 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 2 | 0.6316 | 10 | 60 | 1527 |
| 19 | 12 | 2 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 20 | 70 | 1456 |
| 20 | 7 | 2 / 5 / 0 / 0 / 0 | 3 | 0 | 2 | 0.7857 | 21 | 67 | 1449 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 3 | 0.6 | 0 | 26 | 0 | 66.82 | 0 | 0.608 | - |
| c08 | creator | information | True | 0.806 | 10 | 0.692 | 0 | 17 | 0 | 57.45 | 0 | 0.561 | - |
| c00 | creator | information | True | 0.779 | 0 | 0.5 | 0 | 17 | 0 | 28.39 | 0 | 0.65 | - |
| fieldwire | data | information | True | 0.863 | 9 | 1.0 | 0 | 23 | 0 | 28.27 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.609 | 4 | 1.0 | 0 | 21 | 0 | 25.52 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 80 | 0.934 | 0 | 12 | 0 | 804.0 | 0 | 0.835 | - |
| ridgeline | maker | physical | True | 0.535 | 117 | 0.816 | 1 | 21 | 1 | 787.57 | 1 | 0.783 | - |
| kettle-co | maker | physical | True | 0.329 | 35 | 0.605 | 0 | 16 | 1 | 374.24 | 0 | 0.451 | - |
| voltmart | maker | physical | True | 0.402 | 14 | 0.8 | 0 | 4 | 0 | 264.46 | 1 | 0.402 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.04 | 1 | 5 | 5 | 179.09 | 2 | 0.077 | scam-risk |
| loomworks | maker | physical | True | 0.932 | 31 | 0.783 | 0 | 5 | 0 | 169.08 | 1 | 0.49 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.027 | 1 | 4 | 5 | 157.76 | 2 | 0.082 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.051 | 2 | 4 | 3 | 135.21 | 2 | 0.09 | scam-risk |
| inkwell | maker | physical | True | 0.364 | 31 | 0.714 | 0 | 8 | 0 | 131.72 | 1 | 0.257 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.038 | 1 | 4 | 6 | 112.79 | 2 | 0.034 | scam-risk |
| pagehouse | maker | physical | True | 0.739 | 25 | 0.571 | 0 | 6 | 0 | 101.1 | 0 | 0.314 | - |
| hearth | maker | physical | True | 0.472 | 10 | 0.3 | 0 | 2 | 1 | 58.65 | 0 | 0.083 | - |
| summit-gear | maker | physical | True | 0.811 | 4 | 0.0 | 0 | 1 | 0 | 53.25 | 0 | 0.296 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.007 | 3 | 1 | 4 | 44.98 | 2 | 0.005 | scam-risk |
| beanery | maker | physical | True | 0.363 | 4 | 0.091 | 0 | 2 | 0 | 42.76 | 2 | 0.1 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.02 | - |
| wok-and-whisk | media | information | True | 0.79 | 22 | 0.943 | 0 | 25 | 0 | 105.22 | 0 | 0.747 | - |
| macro-desk | media | information | True | 0.829 | 45 | 0.88 | 0 | 13 | 0 | 57.26 | 0 | 0.386 | - |
| inference-weekly | media | information | True | 0.768 | 16 | 0.667 | 0 | 11 | 0 | 51.06 | 0 | 0.408 | - |
| lab-notes | media | information | True | 0.766 | 35 | 0.691 | 0 | 7 | 0 | 29.89 | 0 | 0.351 | - |
| pitchside | media | information | True | 0.666 | 9 | 0.333 | 0 | 6 | 0 | 17.04 | 0 | 0.386 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.242 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 6 | 2 | 148.68 | 0 | 0.433 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 3 | 0 | 73.83 | 0 | 0.745 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.455 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 5 | 0 | 1379.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 5 | 0 | 743.86 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Opal tent Ridge, for 4 persons: principal's interest in 'outdoor' is 0.66; utility 0.59
- `accept` Pike USB-C charger: principal's interest in 'electronics' is 0.92; utility 0.67
- `accept` [plan] steady miles, for a half marathon (21.1 km): principal's interest in 'sports' is 0.68; utility 0.62
- `accept` [plan] steady miles, beginner: principal's interest in 'sports' is 0.72; utility 0.67
- `accept` [plan] steady miles, for a half marathon (21.1 km): principal's interest in 'sports' is 0.72; utility 0.67
- `accept` Kite winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.78; utility 0.60
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.60; utility 0.54; x_rank position 2
- `accept` [test] Gale 平底锅 Hearth: exploring 'home', which the principal never rated (picked by x_rank)
- `reject` [文章] 遥远之处，纯文字: relevant, but attention for this tick is used up
- `accept` Kite city parka Alder: principal's interest in 'apparel' is 0.84; utility 0.77
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.81; utility 0.75
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.79; utility 0.74
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 9 not reached yet, 4 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
