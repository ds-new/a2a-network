# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 745.0 |
| buyer-pull | 214 | 5358.16 |
| friend | 21 | 309.1 |
| reviewer | 1 | 39.55 |
| platform | 0 | 0 |

Sellers approached buyers 1876 times; 0.285 of the answered proposals were let through; 55.2 proposals per deal that began with one.
Buyers went looking 1621 times (local search 1120, asked producers 288, asked friends 126, asked reviewers 35, broadcast 52 intents); 7.6 lookups per deal that began with one.
Persons' needs: 71 of 87 met (0.816), 0.606 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 71 | 71 | 2561.19 |
| physical | supplier -> maker | 13 | 195 | 2126.55 |
| physical | maker -> reviewer | 29 | 29 | 1051.37 |
| physical | reviewer -> person | 13 | 13 | 295.47 |
| information | media -> person | 64 | 64 | 251.4 |
| information | creator -> person | 41 | 41 | 119.26 |
| information | data -> media | 39 | 39 | 46.57 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 90, 'reviewer': 11, 'creator': 40}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 111.36 | 1 | 99.45 | 44 | 1 | 34.36 |
| pagehouse | maker | 6 | 100.8 | 1 | 81.3 | 25 | 1 | 29.38 |
| voltmart | maker | 7 | 487.79 | 1 | 324.9 | 18 | 1 | 151.97 |
| ridgeline | maker | 18 | 708.44 | 2 | 382.05 | 91 | 2 | 196.19 |
| loomworks | maker | 5 | 174.19 | 1 | 165 | 21 | 1 | 55.44 |
| hearth | maker | 7 | 173.01 | 2 | 225.3 | 46 | 2 | 50.18 |
| kettle-co | maker | 17 | 419.47 | 2 | 225.3 | 80 | 2 | 132.18 |
| inkwell | maker | 6 | 103.83 | 1 | 81.3 | 24 | 1 | 33.59 |
| circuitry | maker | 6 | 425.25 | 1 | 324.9 | 42 | 1 | 138.93 |
| summit-gear | maker | 9 | 389.0 | 1 | 217.05 | 40 | 1 | 102.59 |
| inference-weekly | media | 3 | 14.36 | 6 | 7.92 | 11 | 14 | - |
| macro-desk | media | 7 | 35.92 | 8 | 9.04 | 14 | 18 | - |
| lab-notes | media | 22 | 75.37 | 10 | 11.66 | 18 | 15 | - |
| pitchside | media | 8 | 42.94 | 6 | 7.17 | 16 | 16 | - |
| wok-and-whisk | media | 24 | 78.09 | 9 | 10.78 | 11 | 39 | - |
| bench-lab | reviewer | 6 | 142.05 | 9 | 338.9 | 0 | 66 | - |
| trail-tested | reviewer | 7 | 151.79 | 11 | 417.76 | 1 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 12 | 38.02 | 13 | 190.7 | 27 | 46 | - |
| c08 | creator | 20 | 49.86 | 4 | 33.08 | 1 | 68 | - |
| c16 | creator | 9 | 29.55 | 9 | 162.87 | 2 | 75 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 13
- goods_units: 195
- goods_spend: 2126.55
- datasets_bought: 39
- data_spend: 46.57
- mean_discount_off_list: 0.148
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 0
- shortages_reported: 8
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 86
- makers_units_unsold: 120
- makers_unsold_at_cost: 2840.96
- makers_inputs_left: 145
- makers_markdowns: 222

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.9 | 9 | 0.036 | 35 | 0.79 | 1 | 20 | 0.648 |
| trail-tested | True | 11 | 417.76 | 11 | 0.029 | 34 | 0 | 0 | 16 | 0.534 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.6305
- share_bought_with_test_results: 0.5
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6451.81 |
| deals_completed | 270 |
| deals_refunded | 36 |
| escrow_fees | 33.97 |
| deals_by_escrow | {'escrow-a': 243, 'escrow-b': 27} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.36 |
| platform_income | 0 |
| paid_out_to_bad_actors | 202.64 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1213 |
| needs_created | 96 |
| a2a_messages | 32025 |
| intents | 52 |
| forwards | 1161 |
| blocks | 16 |
| subscriptions | 213 |
| honest_proposals | 542 |
| honest_acceptance | 0.7174 |
| reputation_vs_quality_spearman | 0.793 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5162 | 0.6469 | 0.0628 | 4.55 | 0.771 | 0.0 | 7.92 | 41.82 |
| base skills only | 12 | 0.5231 | 0.6412 | 0.0594 | 5.14 | 0.872 | 0.0 | 7.83 | 44.97 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 236, 'off-topic': 35, 'too-expensive': 27, 'attention-budget': 156, 'duplicate': 38, 'blocked': 1}; base skills only: {'off-topic': 35, 'unsafe': 186, 'duplicate': 45, 'not-shippable': 23, 'too-expensive': 22, 'attention-budget': 31, 'blocked': 3, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.91 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.784 | 54.3 |
| subscribers | 8 | 0.893 | 31.5 |
| private | 3 | 0.75 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 4 / 16 / 1 / 0 / 0 | 3 | 4 | 0 | 1.0 | 32 | 60 | 1571 |
| 2 | 22 | 1 / 20 / 1 / 0 / 0 | 8 | 5 | 0 | 0.8966 | 34 | 61 | 1680 |
| 3 | 32 | 5 / 26 / 1 / 0 / 0 | 7 | 6 | 0 | 1.0 | 24 | 62 | 1777 |
| 4 | 26 | 3 / 21 / 2 / 0 / 0 | 5 | 4 | 0 | 0.7 | 34 | 64 | 1771 |
| 5 | 21 | 2 / 16 / 3 / 0 / 0 | 3 | 3 | 0 | 0.4865 | 16 | 61 | 1680 |
| 6 | 12 | 2 / 9 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8421 | 19 | 63 | 1366 |
| 7 | 11 | 3 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5556 | 26 | 69 | 1377 |
| 8 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.625 | 26 | 68 | 1405 |
| 9 | 10 | 3 / 7 / 0 / 0 / 0 | 1 | 2 | 0 | 0.72 | 38 | 60 | 1481 |
| 10 | 15 | 2 / 11 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7308 | 48 | 60 | 1563 |
| 11 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.4444 | 29 | 60 | 1272 |
| 12 | 10 | 1 / 9 / 0 / 0 / 0 | 0 | 0 | 0 | 0.6667 | 35 | 66 | 1524 |
| 13 | 18 | 1 / 16 / 1 / 0 / 0 | 4 | 2 | 2 | 0.7429 | 35 | 60 | 1631 |
| 14 | 5 | 0 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.4828 | 30 | 60 | 1330 |
| 15 | 11 | 1 / 9 / 0 / 1 / 0 | 1 | 0 | 0 | 0.7059 | 21 | 60 | 1419 |
| 16 | 10 | 1 / 6 / 3 / 0 / 0 | 3 | 0 | 1 | 0.75 | 22 | 68 | 1447 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 1 | 2 | 0.5238 | 22 | 60 | 1509 |
| 18 | 6 | 1 / 3 / 2 / 0 / 0 | 1 | 0 | 0 | 0.9231 | 12 | 60 | 1396 |
| 19 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9474 | 23 | 70 | 1340 |
| 20 | 7 | 0 / 5 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5714 | 13 | 72 | 1460 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 1 | 0.364 | 0 | 20 | 0 | 49.86 | 0 | 0.548 | - |
| c00 | creator | information | True | 0.694 | 27 | 0.818 | 0 | 12 | 0 | 38.02 | 0 | 0.553 | - |
| c16 | creator | information | True | 0.608 | 2 | 0.643 | 0 | 9 | 0 | 29.55 | 0 | 0.497 | - |
| fieldwire | data | information | True | 0.894 | 6 | 1.0 | 0 | 21 | 0 | 24.86 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 4 | 1.0 | 0 | 18 | 0 | 21.32 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 91 | 0.738 | 0 | 18 | 0 | 708.44 | 0 | 0.982 | - |
| voltmart | maker | physical | True | 0.771 | 18 | 0.731 | 0 | 7 | 0 | 487.79 | 0 | 0.738 | - |
| circuitry | maker | physical | True | 0.925 | 42 | 1.0 | 0 | 6 | 0 | 425.25 | 0 | 0.596 | - |
| kettle-co | maker | physical | True | 0.515 | 80 | 0.655 | 0 | 17 | 1 | 419.47 | 0 | 0.672 | - |
| summit-gear | maker | physical | True | 0.883 | 40 | 0.885 | 0 | 9 | 0 | 389.0 | 0 | 0.533 | - |
| loomworks | maker | physical | True | 0.817 | 21 | 0.688 | 0 | 5 | 0 | 174.19 | 0 | 0.514 | - |
| hearth | maker | physical | True | 0.723 | 46 | 0.774 | 0 | 7 | 2 | 173.01 | 0 | 0.333 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.02 | 0 | 4 | 5 | 157.89 | 2 | 0.028 | scam-risk |
| beanery | maker | physical | True | 0.313 | 44 | 0.457 | 0 | 5 | 1 | 111.36 | 0 | 0.209 | - |
| inkwell | maker | physical | True | 0.517 | 24 | 0.55 | 0 | 6 | 0 | 103.83 | 0 | 0.356 | - |
| pagehouse | maker | physical | True | 0.434 | 25 | 0.5 | 0 | 6 | 0 | 100.8 | 0 | 0.306 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.019 | 2 | 3 | 7 | 88.78 | 2 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.022 | 1 | 2 | 6 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.043 | 0 | 2 | 5 | 66.31 | 2 | 0.018 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 44.98 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.74 | 11 | 0.783 | 0 | 24 | 0 | 78.09 | 0 | 0.568 | - |
| lab-notes | media | information | True | 0.59 | 18 | 0.875 | 0 | 22 | 0 | 75.37 | 0 | 0.391 | - |
| pitchside | media | information | True | 0.934 | 16 | 1.0 | 0 | 8 | 0 | 42.94 | 0 | 0.468 | - |
| macro-desk | media | information | True | 0.711 | 14 | 0.611 | 0 | 7 | 0 | 35.92 | 0 | 0.263 | - |
| inference-weekly | media | information | True | 0.732 | 11 | 0.706 | 0 | 3 | 0 | 14.36 | 0 | 0.212 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.065 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.727 | 0 | 7 | 0 | 151.79 | 0 | 0.864 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 6 | 0 | 142.05 | 0 | 0.775 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.539 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 5 | 0 | 547.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.65; utility 0.48; x_rank position 3
- `accept` [note] rates outlook, two pages: principal's interest in 'markets' is 0.69; utility 0.60; x_rank position 5
- `accept` [文章] 遥远之处，纯文字: principal's interest in 'science' is 0.80; utility 0.74; x_rank position 7
- `accept` [简报] 利率展望，美联储: principal's interest in 'markets' is 0.44; utility 0.40; recommended by a friend
- `reject` [note] rates outlook, the People's Bank of China: relevant, but attention for this tick is used up
- `reject` [note] rates outlook, for the next twelve months: relevant, but attention for this tick is used up
- `accept` [计划] 稳步积累，16 周: principal's interest in 'sports' is 0.82; utility 0.75; recommended by a friend; x_rank position 2
- `accept` Opal trail runner Moss, EU 42: principal's interest in 'outdoor' is 0.62; utility 0.56; x_rank position 3
- `reject` [test] Pike USB-C charger, EU plug: the same text in another offer
- `accept` Juno winter jacket Fjord, recycled polyester filling, no down: principal's interest in 'apparel' is 0.47; utility 0.43
- `accept` Faro 冬季外套 Fjord: principal's interest in 'apparel' is 0.47; utility 0.43
- `reject` [test] Aster 冬季外套 Fjord: the same text in another offer
- `produce` coffee: 6 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 38%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
