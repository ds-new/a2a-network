# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 31 | 612.52 |
| buyer-pull | 216 | 5229.3 |
| friend | 30 | 437.18 |
| reviewer | 1 | 20.18 |
| platform | 0 | 0 |

Sellers approached buyers 1945 times; 0.3258 of the answered proposals were let through; 62.7 proposals per deal that began with one.
Buyers went looking 1638 times (local search 1094, asked producers 308, asked friends 134, asked reviewers 37, broadcast 65 intents); 7.6 lookups per deal that began with one.
Persons' needs: 80 of 88 met (0.909), 0.438 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 71 | 71 | 2540.01 |
| physical | supplier -> maker | 13 | 195 | 2126.55 |
| physical | maker -> reviewer | 26 | 26 | 960.69 |
| physical | reviewer -> person | 10 | 10 | 231.99 |
| information | media -> person | 62 | 62 | 232.42 |
| information | creator -> person | 56 | 56 | 159.23 |
| information | data -> media | 40 | 40 | 48.29 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 114, 'reviewer': 9, 'creator': 50}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 74.34 | 1 | 99.45 | 37 | 1 | 28.14 |
| pagehouse | maker | 6 | 105.19 | 1 | 81.3 | 19 | 1 | 33.77 |
| voltmart | maker | 9 | 625.62 | 1 | 324.9 | 29 | 1 | 196.14 |
| ridgeline | maker | 14 | 572.31 | 2 | 382.05 | 98 | 2 | 178.93 |
| loomworks | maker | 8 | 268.2 | 1 | 165 | 19 | 1 | 72.7 |
| hearth | maker | 8 | 185.45 | 2 | 225.3 | 55 | 2 | 46.85 |
| kettle-co | maker | 20 | 480.49 | 2 | 225.3 | 87 | 2 | 145.97 |
| inkwell | maker | 5 | 82.71 | 1 | 81.3 | 19 | 1 | 23.39 |
| circuitry | maker | 6 | 377.4 | 1 | 324.9 | 46 | 1 | 101.76 |
| summit-gear | maker | 9 | 381.55 | 1 | 217.05 | 40 | 1 | 102.2 |
| inference-weekly | media | 6 | 26.88 | 6 | 7.92 | 12 | 12 | - |
| macro-desk | media | 4 | 18.82 | 11 | 12.43 | 21 | 16 | - |
| lab-notes | media | 17 | 60.29 | 9 | 10.92 | 21 | 18 | - |
| pitchside | media | 5 | 26.34 | 6 | 7.5 | 17 | 23 | - |
| wok-and-whisk | media | 30 | 96.17 | 8 | 9.52 | 27 | 46 | - |
| bench-lab | reviewer | 5 | 138.28 | 9 | 338.9 | 0 | 65 | - |
| trail-tested | reviewer | 5 | 92.55 | 11 | 417.76 | 1 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 29 | - |
| c00 | creator | 13 | 40.76 | 12 | 125.97 | 25 | 39 | - |
| c08 | creator | 31 | 77.07 | 5 | 74.77 | 2 | 54 | - |
| c16 | creator | 12 | 37.5 | 7 | 102.1 | 13 | 56 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 13
- goods_units: 195
- goods_spend: 2126.55
- datasets_bought: 40
- data_spend: 48.29
- mean_discount_off_list: 0.148
- quotes_compared_per_order: 2.0
- production_blocked: 23
- production_blocked_makers: 0
- shortages_reported: 23
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 88
- makers_units_unsold: 122
- makers_unsold_at_cost: 2960.75
- makers_inputs_left: 141
- makers_markdowns: 221

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.9 | 9 | 0.036 | 37 | 0 | 0 | 20 | 0.615 |
| trail-tested | True | 11 | 417.76 | 11 | 0.029 | 36 | 1.01 | 1 | 16 | 0.569 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.6149
- share_bought_with_test_results: 0.704
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6299.18 |
| deals_completed | 278 |
| deals_refunded | 29 |
| escrow_fees | 33.32 |
| deals_by_escrow | {'escrow-a': 253, 'escrow-b': 25} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.84 |
| platform_income | 0 |
| paid_out_to_bad_actors | 113.35 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1278 |
| needs_created | 101 |
| a2a_messages | 32156 |
| intents | 65 |
| forwards | 1212 |
| blocks | 17 |
| subscriptions | 207 |
| honest_proposals | 599 |
| honest_acceptance | 0.7526 |
| reputation_vs_quality_spearman | 0.788 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5286 | 0.6534 | 0.052 | 4.58 | 0.851 | 8.0 | 8.17 | 44.46 |
| base skills only | 12 | 0.5194 | 0.6355 | 0.0738 | 5.21 | 0.976 | 8.0 | 8.42 | 57.52 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 250, 'off-topic': 52, 'too-expensive': 19, 'attention-budget': 134, 'duplicate': 33, 'blocked': 1}; base skills only: {'off-topic': 27, 'unsafe': 139, 'duplicate': 36, 'not-shippable': 29, 'too-expensive': 16, 'attention-budget': 38, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.912 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.868 | 56.5 |
| subscribers | 8 | 0.963 | 35.2 |
| private | 3 | 1.0 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 4 / 16 / 1 / 0 / 0 | 3 | 4 | 0 | 1.0 | 32 | 60 | 1572 |
| 2 | 22 | 1 / 19 / 2 / 0 / 0 | 8 | 5 | 0 | 0.8966 | 34 | 61 | 1685 |
| 3 | 29 | 3 / 24 / 2 / 0 / 0 | 6 | 6 | 0 | 0.963 | 30 | 62 | 1742 |
| 4 | 27 | 2 / 23 / 2 / 0 / 0 | 7 | 4 | 2 | 0.6667 | 36 | 64 | 1730 |
| 5 | 21 | 2 / 16 / 3 / 0 / 0 | 1 | 3 | 2 | 0.5238 | 25 | 61 | 1647 |
| 6 | 5 | 0 / 3 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5484 | 22 | 63 | 1327 |
| 7 | 12 | 0 / 8 / 4 / 0 / 0 | 1 | 0 | 1 | 0.7692 | 26 | 66 | 1363 |
| 8 | 16 | 4 / 10 / 2 / 0 / 0 | 3 | 0 | 2 | 0.7097 | 44 | 67 | 1564 |
| 9 | 15 | 3 / 10 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 41 | 60 | 1449 |
| 10 | 14 | 1 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7407 | 38 | 60 | 1440 |
| 11 | 13 | 3 / 7 / 3 / 0 / 0 | 3 | 0 | 1 | 0.75 | 32 | 63 | 1475 |
| 12 | 7 | 1 / 5 / 0 / 1 / 0 | 0 | 0 | 1 | 0.7931 | 33 | 61 | 1489 |
| 13 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8387 | 31 | 64 | 1415 |
| 14 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6875 | 28 | 60 | 1320 |
| 15 | 8 | 0 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5652 | 23 | 72 | 1355 |
| 16 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8462 | 27 | 63 | 1416 |
| 17 | 13 | 2 / 9 / 2 / 0 / 0 | 2 | 2 | 2 | 0.75 | 27 | 60 | 1629 |
| 18 | 4 | 0 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9444 | 26 | 60 | 1399 |
| 19 | 14 | 3 / 11 / 0 / 0 / 0 | 3 | 0 | 3 | 0.6765 | 26 | 70 | 1569 |
| 20 | 11 | 0 / 11 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7273 | 15 | 72 | 1544 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 2 | 0.4 | 0 | 31 | 0 | 77.07 | 0 | 0.715 | - |
| c00 | creator | information | True | 0.694 | 25 | 0.882 | 0 | 13 | 0 | 40.76 | 0 | 0.531 | - |
| c16 | creator | information | True | 0.608 | 13 | 0.7 | 0 | 12 | 0 | 37.5 | 0 | 0.545 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 21 | 0 | 25.21 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.894 | 6 | 1.0 | 0 | 19 | 0 | 22.68 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.771 | 29 | 0.923 | 0 | 9 | 0 | 625.62 | 0 | 0.807 | - |
| ridgeline | maker | physical | True | 0.92 | 98 | 0.841 | 0 | 14 | 0 | 572.31 | 0 | 0.91 | - |
| kettle-co | maker | physical | True | 0.515 | 87 | 0.714 | 0 | 20 | 0 | 480.49 | 0 | 0.634 | - |
| summit-gear | maker | physical | True | 0.883 | 40 | 0.793 | 0 | 9 | 0 | 381.55 | 0 | 0.518 | - |
| circuitry | maker | physical | True | 0.925 | 46 | 0.941 | 0 | 6 | 0 | 377.4 | 0 | 0.663 | - |
| loomworks | maker | physical | True | 0.817 | 19 | 0.765 | 0 | 8 | 1 | 268.2 | 0 | 0.448 | - |
| hearth | maker | physical | True | 0.723 | 55 | 0.639 | 0 | 8 | 0 | 185.45 | 0 | 0.647 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.027 | 1 | 3 | 5 | 112.78 | 2 | 0.034 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.034 | 2 | 3 | 6 | 111.29 | 2 | 0.033 | scam-risk |
| pagehouse | maker | physical | True | 0.434 | 19 | 0.65 | 0 | 6 | 0 | 105.19 | 0 | 0.404 | - |
| inkwell | maker | physical | True | 0.517 | 19 | 0.765 | 0 | 5 | 1 | 82.71 | 0 | 0.365 | - |
| beanery | maker | physical | True | 0.313 | 37 | 0.393 | 0 | 3 | 0 | 74.34 | 0 | 0.318 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 2 | 5 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 2 | 1 | 2 | 22.56 | 2 | 0.015 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.007 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.74 | 27 | 0.886 | 0 | 30 | 0 | 96.17 | 0 | 0.617 | - |
| lab-notes | media | information | True | 0.59 | 21 | 0.676 | 0 | 17 | 0 | 60.29 | 0 | 0.409 | - |
| inference-weekly | media | information | True | 0.732 | 12 | 0.714 | 0 | 6 | 0 | 26.88 | 0 | 0.29 | - |
| pitchside | media | information | True | 0.934 | 17 | 1.0 | 0 | 5 | 0 | 26.34 | 0 | 0.502 | - |
| macro-desk | media | information | True | 0.711 | 21 | 0.706 | 0 | 4 | 0 | 18.82 | 0 | 0.301 | - |
| alpha-leaks | media | information | False | 0.25 | 17 | 0.138 | 2 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 5 | 0 | 138.28 | 0 | 0.819 | - |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.545 | 0 | 5 | 0 | 92.55 | 0 | 0.827 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.521 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 5 | 0 | 547.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite 冬季外套 Fjord: principal's interest in 'apparel' is 0.67; utility 0.49
- `accept` Dovre science fiction novel The Salt Orbit: principal's interest in 'books' is 0.53; utility 0.46
- `accept` Hollis SF novel Nine Quiet Suns: principal's interest in 'books' is 0.53; utility 0.42
- `accept` Pike winter jacket Fjord: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` Elm skillet Ember: exploring 'home', which the principal never rated
- `reject` [简报] 央行动向，60 页，含附录: relevant, but attention for this tick is used up
- `accept` Opal trail runner Moss, EU 42: principal's interest in 'outdoor' is 0.56; utility 0.51; x_rank position 3
- `reject` Juno Yirgacheffe coffee: relevant, but attention for this tick is used up
- `reject` [report] state of large models: above the principal's price ceiling
- `accept` Elm 城市派克大衣 Alder: principal's interest in 'apparel' is 0.58; utility 0.48
- `accept` Pike winter jacket Fjord: principal's interest in 'apparel' is 0.58; utility 0.48
- `reject` [note] central banks, 60 pages with an appendix: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
