# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 756.94 |
| buyer-pull | 221 | 5500.5 |
| friend | 28 | 278.33 |
| reviewer | 1 | 32.85 |
| platform | 0 | 0 |

Sellers approached buyers 1980 times; 0.325 of the answered proposals were let through; 56.6 proposals per deal that began with one.
Buyers went looking 1686 times (local search 1134, asked producers 312, asked friends 136, asked reviewers 39, broadcast 65 intents); 7.6 lookups per deal that began with one.
Persons' needs: 82 of 91 met (0.901), 0.5 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 78 | 78 | 2814.13 |
| physical | supplier -> maker | 14 | 210 | 2252.4 |
| physical | maker -> reviewer | 24 | 24 | 892.35 |
| physical | reviewer -> person | 8 | 8 | 149.86 |
| information | media -> person | 70 | 70 | 258.47 |
| information | creator -> person | 53 | 53 | 155.33 |
| information | data -> media | 38 | 38 | 46.08 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 115, 'reviewer': 9, 'creator': 45}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 111.06 | 1 | 99.45 | 41 | 1 | 35.83 |
| pagehouse | maker | 8 | 136.07 | 1 | 81.3 | 23 | 1 | 43.99 |
| voltmart | maker | 10 | 683.92 | 1 | 324.9 | 31 | 1 | 204.94 |
| ridgeline | maker | 16 | 639.54 | 2 | 382.05 | 107 | 2 | 188.41 |
| loomworks | maker | 9 | 325.73 | 1 | 165 | 29 | 1 | 107.98 |
| hearth | maker | 9 | 193.87 | 2 | 225.3 | 50 | 2 | 47.63 |
| kettle-co | maker | 19 | 479.08 | 3 | 351.15 | 92 | 3 | 148.38 |
| inkwell | maker | 5 | 81.88 | 1 | 81.3 | 17 | 1 | 23.74 |
| circuitry | maker | 8 | 525.13 | 1 | 324.9 | 45 | 1 | 145.15 |
| summit-gear | maker | 8 | 344.16 | 1 | 217.05 | 39 | 1 | 87.22 |
| inference-weekly | media | 7 | 34.42 | 8 | 10.56 | 15 | 11 | - |
| macro-desk | media | 2 | 7.97 | 4 | 4.52 | 13 | 9 | - |
| lab-notes | media | 27 | 91.67 | 11 | 13.05 | 27 | 19 | - |
| pitchside | media | 5 | 28.15 | 6 | 7.17 | 15 | 16 | - |
| wok-and-whisk | media | 29 | 91.57 | 9 | 10.78 | 24 | 46 | - |
| bench-lab | reviewer | 4 | 75.82 | 9 | 338.33 | 0 | 65 | - |
| trail-tested | reviewer | 4 | 73.24 | 11 | 418.0 | 1 | 70 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 10 | 32.47 | 11 | 119.94 | 36 | 46 | - |
| c08 | creator | 27 | 66.49 | 6 | 90.62 | 1 | 59 | - |
| c16 | creator | 16 | 53.37 | 7 | 104.46 | 6 | 69 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2252.4
- datasets_bought: 38
- data_spend: 46.08
- mean_discount_off_list: 0.1483
- quotes_compared_per_order: 2.0
- production_blocked: 26
- production_blocked_makers: 1
- shortages_reported: 26
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 97
- makers_units_unsold: 131
- makers_unsold_at_cost: 3056.81
- makers_inputs_left: 138
- makers_markdowns: 295

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.33 | 9 | 0.036 | 39 | 0 | 0 | 20 | 0.584 |
| trail-tested | True | 11 | 418.0 | 11 | 0.029 | 37 | 0.66 | 1 | 16 | 0.602 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.6514
- share_bought_with_test_results: 0.69
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 1
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6568.62 |
| deals_completed | 285 |
| deals_refunded | 25 |
| escrow_fees | 35.12 |
| deals_by_escrow | {'escrow-a': 254, 'escrow-b': 31} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.18 |
| platform_income | 0 |
| paid_out_to_bad_actors | 21.65 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1384 |
| needs_created | 103 |
| a2a_messages | 32531 |
| intents | 65 |
| forwards | 1323 |
| blocks | 13 |
| subscriptions | 223 |
| honest_proposals | 619 |
| honest_acceptance | 0.7294 |
| reputation_vs_quality_spearman | 0.751 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5219 | 0.6542 | 0.0632 | 4.77 | 0.851 | 0.0 | 8.5 | 48.89 |
| base skills only | 12 | 0.5306 | 0.653 | 0.0559 | 5.33 | 0.955 | 8.0 | 8.92 | 52.6 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 222, 'off-topic': 49, 'too-expensive': 26, 'attention-budget': 163, 'duplicate': 21, 'blocked': 2, 'disliked-category': 2}; base skills only: {'off-topic': 30, 'unsafe': 177, 'duplicate': 22, 'not-shippable': 29, 'too-expensive': 24, 'attention-budget': 49}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.868 | 58.9 |
| subscribers | 8 | 0.964 | 35.4 |
| private | 3 | 0.9 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 3 / 17 / 1 / 0 / 0 | 3 | 4 | 0 | 0.9697 | 32 | 60 | 1572 |
| 2 | 26 | 2 / 22 / 2 / 0 / 0 | 10 | 5 | 0 | 0.8667 | 36 | 61 | 1773 |
| 3 | 30 | 4 / 25 / 1 / 0 / 0 | 8 | 6 | 0 | 0.9091 | 31 | 62 | 1797 |
| 4 | 24 | 1 / 19 / 4 / 0 / 0 | 3 | 4 | 2 | 0.6111 | 45 | 64 | 1713 |
| 5 | 19 | 3 / 15 / 1 / 0 / 0 | 3 | 1 | 1 | 0.3889 | 21 | 60 | 1565 |
| 6 | 6 | 0 / 4 / 2 / 0 / 0 | 0 | 0 | 0 | 0.68 | 24 | 63 | 1317 |
| 7 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5556 | 35 | 69 | 1377 |
| 8 | 17 | 1 / 14 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8077 | 28 | 66 | 1560 |
| 9 | 8 | 2 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7083 | 35 | 60 | 1420 |
| 10 | 14 | 2 / 11 / 1 / 0 / 0 | 2 | 0 | 1 | 0.96 | 31 | 63 | 1500 |
| 11 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7778 | 19 | 64 | 1416 |
| 12 | 13 | 4 / 7 / 1 / 1 / 0 | 0 | 0 | 0 | 0.7407 | 42 | 64 | 1634 |
| 13 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.641 | 46 | 64 | 1462 |
| 14 | 8 | 2 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.725 | 36 | 63 | 1434 |
| 15 | 8 | 2 / 3 / 3 / 0 / 0 | 2 | 0 | 1 | 0.697 | 24 | 72 | 1413 |
| 16 | 10 | 2 / 7 / 1 / 0 / 0 | 3 | 0 | 3 | 0.6667 | 29 | 64 | 1470 |
| 17 | 15 | 1 / 13 / 1 / 0 / 0 | 3 | 2 | 2 | 0.6875 | 28 | 60 | 1623 |
| 18 | 11 | 0 / 11 / 0 / 0 / 0 | 4 | 0 | 2 | 0.913 | 26 | 60 | 1494 |
| 19 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7308 | 27 | 70 | 1358 |
| 20 | 16 | 3 / 10 / 3 / 0 / 0 | 1 | 0 | 3 | 0.7 | 21 | 72 | 1607 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 1 | 0.231 | 0 | 27 | 0 | 66.49 | 0 | 0.66 | - |
| c16 | creator | information | True | 0.608 | 6 | 0.692 | 0 | 16 | 0 | 53.37 | 0 | 0.57 | - |
| c00 | creator | information | True | 0.694 | 36 | 0.846 | 0 | 10 | 0 | 32.47 | 0 | 0.477 | - |
| tickstream | data | information | True | 0.878 | 3 | 1.0 | 0 | 21 | 0 | 25.3 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.894 | 4 | 1.0 | 0 | 17 | 0 | 20.4 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.771 | 31 | 0.923 | 0 | 10 | 0 | 683.92 | 0 | 0.745 | - |
| ridgeline | maker | physical | True | 0.92 | 107 | 0.753 | 0 | 16 | 0 | 639.54 | 1 | 0.925 | - |
| circuitry | maker | physical | True | 0.925 | 45 | 0.829 | 0 | 8 | 0 | 525.13 | 2 | 0.663 | - |
| kettle-co | maker | physical | True | 0.515 | 92 | 0.657 | 0 | 19 | 1 | 479.08 | 0 | 0.723 | - |
| summit-gear | maker | physical | True | 0.883 | 39 | 0.733 | 0 | 8 | 0 | 344.16 | 0 | 0.499 | - |
| loomworks | maker | physical | True | 0.817 | 29 | 0.789 | 0 | 9 | 1 | 325.73 | 0 | 0.468 | - |
| hearth | maker | physical | True | 0.723 | 50 | 0.595 | 0 | 9 | 0 | 193.87 | 3 | 0.687 | - |
| pagehouse | maker | physical | True | 0.434 | 23 | 0.905 | 0 | 8 | 0 | 136.07 | 0 | 0.448 | - |
| beanery | maker | physical | True | 0.313 | 41 | 0.355 | 0 | 5 | 0 | 111.06 | 0 | 0.314 | - |
| inkwell | maker | physical | True | 0.517 | 17 | 1.0 | 0 | 5 | 0 | 81.88 | 0 | 0.436 | - |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.0 | 3 | 2 | 6 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.028 | 0 | 2 | 4 | 67.67 | 2 | 0.039 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.007 | 0 | 1 | 3 | 21.54 | 2 | 0.015 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.0 | 1 | 0 | 4 | 0 | 2 | 0.003 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.054 | 1 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.001 | - |
| lab-notes | media | information | True | 0.59 | 27 | 0.818 | 0 | 27 | 0 | 91.67 | 0 | 0.535 | - |
| wok-and-whisk | media | information | True | 0.74 | 24 | 0.839 | 0 | 29 | 0 | 91.57 | 0 | 0.625 | - |
| inference-weekly | media | information | True | 0.732 | 15 | 0.625 | 0 | 7 | 0 | 34.42 | 0 | 0.322 | - |
| pitchside | media | information | True | 0.934 | 15 | 1.0 | 0 | 5 | 0 | 28.15 | 0 | 0.477 | - |
| macro-desk | media | information | True | 0.711 | 13 | 0.476 | 0 | 2 | 0 | 7.97 | 0 | 0.286 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.27 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 1 | 75.82 | 0 | 0.478 | - |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.6 | 0 | 4 | 0 | 73.24 | 0 | 0.814 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.67; utility 0.64
- `accept` Calla 城市派克大衣 Alder: principal's interest in 'apparel' is 0.71; utility 0.52
- `accept` Nord winter jacket Fjord: principal's interest in 'apparel' is 0.71; utility 0.52
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.50; utility 0.46
- `accept` [note] central banks: principal's interest in 'markets' is 0.50; utility 0.45; recommended by a friend
- `accept` [简报] 央行动向: principal's interest in 'markets' is 0.50; utility 0.43; recommended by a friend
- `accept` Calla 帐篷 Ridge，三季帐: principal's interest in 'outdoor' is 0.62; utility 0.56; x_rank position 0
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.74; utility 0.65; x_rank position 2
- `accept` Marl Yirgacheffe coffee, ground for filter: principal's interest in 'coffee' is 0.58; utility 0.47; x_rank position 3
- `reject` [test] Borea 冬季外套 Fjord，XL 码: the same text in another offer
- `accept` [plan] road running: exploring 'sports', which the principal never rated
- `reject` [recipe] festive cake, takes two days, with resting: relevant, but attention for this tick is used up
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
