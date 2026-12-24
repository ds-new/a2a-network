# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 43 | 841.09 |
| buyer-pull | 210 | 5242.66 |
| friend | 20 | 257.56 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1921 times; 0.3179 of the answered proposals were let through; 44.7 proposals per deal that began with one.
Buyers went looking 1831 times (local search 1185, asked producers 363, asked friends 185, asked reviewers 32, broadcast 66 intents); 8.7 lookups per deal that began with one.
Persons' needs: 62 of 85 met (0.729), 0.613 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 75 | 75 | 2653.16 |
| physical | supplier -> maker | 14 | 210 | 2252.4 |
| physical | maker -> reviewer | 24 | 24 | 891.54 |
| physical | reviewer -> person | 6 | 6 | 110.47 |
| information | media -> person | 70 | 70 | 265.06 |
| information | creator -> person | 42 | 42 | 117.6 |
| information | data -> media | 42 | 42 | 51.08 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 111, 'reviewer': 12, 'creator': 59}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 113.9 | 1 | 99.45 | 63 | 1 | 36.9 |
| pagehouse | maker | 5 | 87.38 | 1 | 81.3 | 19 | 1 | 29.24 |
| voltmart | maker | 9 | 609.6 | 1 | 324.9 | 20 | 1 | 174.78 |
| ridgeline | maker | 19 | 700.18 | 2 | 382.05 | 76 | 2 | 175.08 |
| loomworks | maker | 7 | 257.6 | 1 | 165 | 29 | 1 | 89.35 |
| hearth | maker | 12 | 276.73 | 3 | 351.15 | 57 | 3 | 73.08 |
| kettle-co | maker | 14 | 342.84 | 2 | 225.3 | 77 | 2 | 94.7 |
| inkwell | maker | 5 | 79.76 | 1 | 81.3 | 21 | 1 | 21.62 |
| circuitry | maker | 8 | 488.56 | 1 | 324.9 | 32 | 1 | 113.92 |
| summit-gear | maker | 7 | 316.11 | 1 | 217.05 | 37 | 1 | 95.7 |
| inference-weekly | media | 7 | 30.44 | 7 | 9.24 | 13 | 14 | - |
| macro-desk | media | 5 | 21.6 | 9 | 10.17 | 25 | 16 | - |
| lab-notes | media | 18 | 59.26 | 11 | 13.39 | 18 | 21 | - |
| pitchside | media | 10 | 52.59 | 6 | 7.5 | 17 | 15 | - |
| wok-and-whisk | media | 30 | 97.4 | 9 | 10.78 | 15 | 47 | - |
| bench-lab | reviewer | 3 | 45.1 | 9 | 338.33 | 0 | 65 | - |
| trail-tested | reviewer | 3 | 64.82 | 11 | 417.19 | 1 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 10 | 31.32 | 11 | 140.22 | 25 | 45 | - |
| c08 | creator | 24 | 60.16 | 9 | 94.04 | 0 | 72 | - |
| c16 | creator | 8 | 23.86 | 8 | 162.0 | 29 | 46 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 14
- goods_units: 210
- goods_spend: 2252.4
- datasets_bought: 42
- data_spend: 51.08
- mean_discount_off_list: 0.1483
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 0
- shortages_reported: 14
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 91
- makers_units_unsold: 146
- makers_unsold_at_cost: 3379.43
- makers_inputs_left: 129
- makers_markdowns: 278

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.33 | 9 | 0.036 | 32 | 0 | 0 | 20 | 0.615 |
| trail-tested | True | 11 | 417.19 | 11 | 0.029 | 31 | 0 | 0 | 16 | 0.606 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.6557
- share_bought_with_test_results: 0.7
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 0
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 6341.31 |
| deals_completed | 273 |
| deals_refunded | 26 |
| escrow_fees | 33.39 |
| deals_by_escrow | {'escrow-a': 243, 'escrow-b': 30} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.18 |
| platform_income | 0 |
| paid_out_to_bad_actors | 111.08 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1293 |
| needs_created | 93 |
| a2a_messages | 32366 |
| intents | 66 |
| forwards | 1201 |
| blocks | 18 |
| subscriptions | 223 |
| honest_proposals | 585 |
| honest_acceptance | 0.7518 |
| reputation_vs_quality_spearman | 0.827 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.522 | 0.6633 | 0.0486 | 4.65 | 0.659 | 0.0 | 7.75 | 61.58 |
| base skills only | 12 | 0.5217 | 0.6429 | 0.0505 | 5.11 | 0.805 | 0.0 | 8.33 | 41.87 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 190, 'off-topic': 42, 'duplicate': 17, 'too-expensive': 19, 'attention-budget': 125}; base skills only: {'off-topic': 20, 'unsafe': 151, 'not-shippable': 35, 'too-expensive': 13, 'attention-budget': 30, 'duplicate': 26, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.928 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.667 | 54.9 |
| subscribers | 8 | 0.778 | 34.9 |
| private | 3 | 0.9 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.9 | 3 | 60 | 2061 |
| 1 | 18 | 6 / 12 / 0 / 0 / 0 | 3 | 4 | 0 | 0.9677 | 32 | 60 | 1567 |
| 2 | 24 | 1 / 22 / 1 / 0 / 0 | 9 | 5 | 0 | 0.8333 | 36 | 61 | 1718 |
| 3 | 19 | 2 / 15 / 2 / 0 / 0 | 6 | 6 | 0 | 1.0 | 24 | 62 | 1595 |
| 4 | 19 | 4 / 15 / 0 / 0 / 0 | 2 | 4 | 0 | 0.5938 | 21 | 64 | 1653 |
| 5 | 17 | 3 / 13 / 1 / 0 / 0 | 4 | 1 | 1 | 0.5909 | 17 | 60 | 1561 |
| 6 | 15 | 4 / 11 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6522 | 33 | 64 | 1508 |
| 7 | 18 | 2 / 15 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8261 | 24 | 68 | 1486 |
| 8 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8148 | 28 | 66 | 1448 |
| 9 | 22 | 2 / 17 / 3 / 0 / 0 | 3 | 0 | 0 | 0.6757 | 45 | 63 | 1624 |
| 10 | 17 | 2 / 15 / 0 / 0 / 0 | 4 | 0 | 0 | 0.8387 | 48 | 60 | 1542 |
| 11 | 13 | 2 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7778 | 44 | 61 | 1475 |
| 12 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 29 | 62 | 1362 |
| 13 | 9 | 1 / 4 / 4 / 0 / 0 | 0 | 0 | 2 | 0.8148 | 22 | 60 | 1376 |
| 14 | 7 | 1 / 6 / 0 / 0 / 0 | 3 | 0 | 1 | 0.5926 | 30 | 60 | 1395 |
| 15 | 10 | 3 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6774 | 34 | 72 | 1478 |
| 16 | 11 | 3 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 0.8529 | 42 | 63 | 1482 |
| 17 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 2 | 3 | 0.6364 | 15 | 60 | 1537 |
| 18 | 14 | 2 / 8 / 4 / 0 / 0 | 4 | 0 | 3 | 0.7368 | 15 | 60 | 1526 |
| 19 | 8 | 2 / 6 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7778 | 20 | 70 | 1460 |
| 20 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.625 | 23 | 72 | 1512 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 0 | 0.385 | 0 | 24 | 0 | 60.16 | 0 | 0.699 | - |
| c00 | creator | information | True | 0.694 | 25 | 0.867 | 0 | 10 | 0 | 31.32 | 0 | 0.557 | - |
| c16 | creator | information | True | 0.608 | 29 | 0.757 | 0 | 8 | 0 | 23.86 | 0 | 0.614 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 22 | 0 | 26.71 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.894 | 6 | 1.0 | 0 | 20 | 0 | 23.95 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 76 | 0.8 | 0 | 19 | 0 | 700.18 | 1 | 0.916 | - |
| voltmart | maker | physical | True | 0.771 | 20 | 1.0 | 0 | 9 | 0 | 609.6 | 0 | 0.793 | - |
| circuitry | maker | physical | True | 0.925 | 32 | 0.87 | 0 | 8 | 0 | 488.56 | 3 | 0.799 | - |
| kettle-co | maker | physical | True | 0.515 | 77 | 0.763 | 0 | 14 | 2 | 342.84 | 0 | 0.517 | - |
| summit-gear | maker | physical | True | 0.883 | 37 | 0.857 | 0 | 7 | 0 | 316.11 | 0 | 0.444 | - |
| hearth | maker | physical | True | 0.723 | 57 | 0.523 | 0 | 12 | 0 | 276.73 | 6 | 0.69 | - |
| loomworks | maker | physical | True | 0.817 | 29 | 0.625 | 0 | 7 | 0 | 257.6 | 0 | 0.505 | - |
| beanery | maker | physical | True | 0.313 | 63 | 0.647 | 0 | 5 | 0 | 113.9 | 0 | 0.27 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 0 | 3 | 5 | 90.23 | 2 | 0.051 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.013 | 0 | 3 | 2 | 87.84 | 2 | 0.086 | scam-risk |
| pagehouse | maker | physical | True | 0.434 | 19 | 0.562 | 0 | 5 | 0 | 87.38 | 0 | 0.399 | - |
| inkwell | maker | physical | True | 0.517 | 21 | 0.75 | 0 | 5 | 0 | 79.76 | 0 | 0.443 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 5 | 2 | 8 | 67.67 | 2 | 0.015 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.0 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.036 | 2 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.74 | 15 | 0.812 | 0 | 30 | 0 | 97.4 | 0 | 0.648 | - |
| lab-notes | media | information | True | 0.59 | 18 | 0.8 | 0 | 18 | 0 | 59.26 | 0 | 0.461 | - |
| pitchside | media | information | True | 0.934 | 17 | 1.0 | 0 | 10 | 0 | 52.59 | 0 | 0.533 | - |
| inference-weekly | media | information | True | 0.732 | 13 | 0.765 | 0 | 7 | 0 | 30.44 | 0 | 0.329 | - |
| macro-desk | media | information | True | 0.711 | 25 | 0.735 | 0 | 5 | 0 | 21.6 | 0 | 0.371 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.321 | 0 | 0 | 1 | 0 | 0 | 0.011 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 3 | 1 | 64.82 | 0 | 0.552 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 3 | 0 | 45.1 | 0 | 0.779 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.455 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] central banks: principal's interest in 'markets' is 0.72; utility 0.68; x_rank position 5
- `accept` Hollis SF novel Nine Quiet Suns, paperback: principal's interest in 'books' is 0.54; utility 0.46; x_rank position 4
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.72; utility 0.65; x_rank position 8
- `accept` Marl Yirgacheffe coffee, ground for filter: principal's interest in 'coffee' is 0.64; utility 0.56
- `accept` Opal house blend coffee, the regular version, there is a decaf one too in our shop: principal's interest in 'coffee' is 0.64; utility 0.56
- `accept` Calla city parka Alder, 90% down: principal's interest in 'apparel' is 0.51; utility 0.48; recommended by a friend
- `accept` Pike 圆顶帐篷 Alta，四人: principal's interest in 'outdoor' is 0.60; utility 0.54; x_rank position 1
- `accept` [open box] Marl Yirgacheffe coffee, ground for filter: principal's interest in 'coffee' is 0.66; utility 0.55; x_rank position 3
- `accept` [test] Nord city parka Alder: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` [简报] 央行动向，展望未来十二个月: principal's interest in 'markets' is 0.68; utility 0.63
- `accept` Iven winter jacket Fjord, size XL: principal's interest in 'apparel' is 0.61; utility 0.56
- `reject` [note] rates outlook, 60 pages with an appendix: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 63%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 90%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
