# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 39 | 557.02 |
| buyer-pull | 197 | 5241.66 |
| friend | 32 | 538.65 |
| reviewer | 1 | 14.14 |
| platform | 0 | 0 |

Sellers approached buyers 1843 times; 0.3159 of the answered proposals were let through; 47.3 proposals per deal that began with one.
Buyers went looking 1727 times (local search 1144, asked producers 329, asked friends 162, asked reviewers 33, broadcast 59 intents); 8.8 lookups per deal that began with one.
Persons' needs: 65 of 83 met (0.783), 0.662 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2323.65 |
| physical | maker -> person | 64 | 64 | 2256.2 |
| physical | maker -> reviewer | 22 | 22 | 913.29 |
| physical | reviewer -> person | 14 | 14 | 397.46 |
| information | media -> person | 77 | 77 | 306.21 |
| information | creator -> person | 38 | 38 | 107.95 |
| information | data -> media | 40 | 40 | 46.71 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 160, 'reviewer': 11, 'creator': 19}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 49.86 | 1 | 102.75 | 40 | 1 | 19.06 |
| pagehouse | maker | 14 | 225.34 | 2 | 159.0 | 61 | 2 | 61.14 |
| voltmart | maker | 11 | 757.66 | 1 | 328.2 | 34 | 1 | 228.52 |
| ridgeline | maker | 8 | 336.99 | 2 | 417.45 | 34 | 2 | 97.74 |
| loomworks | maker | 6 | 206.14 | 1 | 177.3 | 16 | 1 | 59.32 |
| hearth | maker | 16 | 369.06 | 2 | 245.55 | 73 | 2 | 92.84 |
| kettle-co | maker | 4 | 97.95 | 2 | 245.55 | 16 | 2 | 32.5 |
| inkwell | maker | 5 | 79.46 | 1 | 79.5 | 13 | 1 | 21.56 |
| circuitry | maker | 7 | 491.66 | 1 | 328.2 | 34 | 1 | 150.28 |
| summit-gear | maker | 6 | 262.44 | 1 | 240.15 | 20 | 1 | 64.44 |
| inference-weekly | media | 4 | 16.84 | 8 | 9.2 | 38 | 22 | - |
| macro-desk | media | 6 | 29.79 | 4 | 4.29 | 9 | 11 | - |
| lab-notes | media | 11 | 42.32 | 10 | 11.74 | 36 | 17 | - |
| pitchside | media | 14 | 59.87 | 6 | 6.96 | 33 | 15 | - |
| wok-and-whisk | media | 42 | 151.41 | 12 | 14.52 | 32 | 42 | - |
| bench-lab | reviewer | 8 | 236.2 | 10 | 422.97 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 158.75 | 8 | 354.3 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 9 | 21.54 | 8 | 232.38 | 2 | 93 | - |
| c08 | creator | 15 | 43.49 | 12 | 194.75 | 11 | 84 | - |
| c16 | creator | 14 | 39.95 | 8 | 232.42 | 0 | 50 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 14
- goods_units: 210
- goods_spend: 2323.65
- datasets_bought: 40
- data_spend: 46.71
- mean_discount_off_list: 0.1681
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 79
- makers_units_unsold: 127
- makers_unsold_at_cost: 3015.22
- makers_inputs_left: 160
- makers_markdowns: 212

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 422.97 | 10 | 0.031 | 33 | 0.71 | 1 | 21 | 0.619 |
| trail-tested | True | 8 | 354.3 | 8 | 0.018 | 32 | 0.6 | 1 | 16 | 0.606 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.6264
- share_bought_with_test_results: 0.5
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 2
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 6351.47 |
| deals_completed | 269 |
| deals_refunded | 22 |
| escrow_fees | 33.52 |
| deals_by_escrow | {'escrow-a': 230, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.37 |
| platform_income | 0 |
| paid_out_to_bad_actors | 127.95 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1140 |
| needs_created | 92 |
| a2a_messages | 31613 |
| intents | 59 |
| forwards | 1214 |
| blocks | 15 |
| subscriptions | 214 |
| honest_proposals | 512 |
| honest_acceptance | 0.7929 |
| reputation_vs_quality_spearman | 0.729 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5027 | 0.6427 | 0.0496 | 4.24 | 0.795 | 0.0 | 8.25 | 29.72 |
| base skills only | 12 | 0.4912 | 0.6576 | 0.068 | 5.13 | 0.769 | 0.0 | 7.83 | 28.02 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 209, 'off-topic': 3, 'attention-budget': 90, 'duplicate': 14, 'blocked': 7, 'too-expensive': 11}; base skills only: {'off-topic': 22, 'unsafe': 139, 'not-shippable': 19, 'attention-budget': 48, 'duplicate': 11, 'too-expensive': 6, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.762 | 48.2 |
| subscribers | 8 | 0.828 | 35.9 |
| private | 3 | 0.75 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 2 | 60 | 2026 |
| 1 | 20 | 3 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.8889 | 26 | 60 | 1570 |
| 2 | 14 | 2 / 12 / 0 / 0 / 0 | 4 | 6 | 0 | 1.0 | 20 | 60 | 1434 |
| 3 | 17 | 2 / 13 / 2 / 0 / 0 | 4 | 4 | 0 | 0.875 | 18 | 62 | 1533 |
| 4 | 20 | 1 / 17 / 2 / 0 / 0 | 6 | 4 | 0 | 0.75 | 28 | 63 | 1594 |
| 5 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6538 | 19 | 62 | 1415 |
| 6 | 12 | 1 / 11 / 0 / 0 / 0 | 4 | 0 | 0 | 0.5882 | 24 | 64 | 1325 |
| 7 | 16 | 1 / 12 / 3 / 0 / 0 | 0 | 0 | 0 | 0.5926 | 22 | 64 | 1470 |
| 8 | 14 | 2 / 10 / 2 / 0 / 0 | 5 | 0 | 0 | 0.8261 | 37 | 64 | 1468 |
| 9 | 9 | 3 / 4 / 2 / 0 / 0 | 2 | 0 | 0 | 0.875 | 41 | 60 | 1391 |
| 10 | 16 | 2 / 12 / 2 / 0 / 0 | 2 | 0 | 0 | 0.8571 | 36 | 60 | 1510 |
| 11 | 18 | 4 / 11 / 2 / 1 / 0 | 2 | 0 | 2 | 0.9 | 44 | 63 | 1548 |
| 12 | 9 | 3 / 5 / 1 / 0 / 0 | 1 | 0 | 2 | 0.76 | 23 | 61 | 1527 |
| 13 | 16 | 1 / 13 / 2 / 0 / 0 | 2 | 0 | 3 | 0.5833 | 18 | 64 | 1530 |
| 14 | 14 | 4 / 10 / 0 / 0 / 0 | 3 | 0 | 0 | 0.75 | 27 | 60 | 1485 |
| 15 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 0 | 0 | 0.75 | 12 | 72 | 1376 |
| 16 | 15 | 0 / 12 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8529 | 40 | 63 | 1569 |
| 17 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 2 | 3 | 0.75 | 19 | 60 | 1461 |
| 18 | 10 | 3 / 4 / 3 / 0 / 0 | 2 | 0 | 2 | 1.0 | 26 | 60 | 1495 |
| 19 | 9 | 3 / 6 / 0 / 0 / 0 | 3 | 0 | 3 | 0.7059 | 13 | 70 | 1380 |
| 20 | 8 | 2 / 2 / 4 / 0 / 0 | 1 | 0 | 0 | 0.8125 | 17 | 72 | 1506 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 11 | 0.938 | 0 | 15 | 0 | 43.49 | 0 | 0.718 | - |
| c16 | creator | information | True | 0.869 | 0 | 1.0 | 0 | 14 | 0 | 39.95 | 0 | 0.738 | - |
| c00 | creator | information | True | 0.624 | 2 | 0.5 | 0 | 9 | 0 | 21.54 | 0 | 0.657 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 20 | 0 | 23.18 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 4 | 1.0 | 0 | 20 | 0 | 23.13 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.42 | 34 | 0.778 | 0 | 11 | 0 | 757.66 | 0 | 0.499 | - |
| circuitry | maker | physical | True | 0.341 | 34 | 0.71 | 1 | 7 | 1 | 491.66 | 0 | 0.387 | - |
| hearth | maker | physical | True | 0.907 | 73 | 0.833 | 0 | 16 | 0 | 369.06 | 1 | 0.869 | - |
| ridgeline | maker | physical | True | 0.302 | 34 | 0.846 | 0 | 8 | 0 | 336.99 | 1 | 0.453 | - |
| summit-gear | maker | physical | True | 0.764 | 20 | 0.722 | 0 | 6 | 0 | 262.44 | 0 | 0.565 | - |
| pagehouse | maker | physical | True | 0.634 | 61 | 0.783 | 0 | 14 | 0 | 225.34 | 0 | 0.498 | - |
| loomworks | maker | physical | True | 0.872 | 16 | 1.0 | 0 | 6 | 0 | 206.14 | 0 | 0.638 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.02 | 2 | 3 | 4 | 112.78 | 2 | 0.093 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.055 | 1 | 3 | 5 | 104.75 | 2 | 0.057 | scam-risk |
| kettle-co | maker | physical | True | 0.707 | 16 | 0.5 | 0 | 4 | 0 | 97.95 | 2 | 0.57 | - |
| inkwell | maker | physical | True | 0.85 | 13 | 0.474 | 0 | 5 | 0 | 79.46 | 1 | 0.382 | - |
| beanery | maker | physical | True | 0.824 | 40 | 0.696 | 1 | 2 | 1 | 49.86 | 1 | 0.257 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 44.98 | 0 | 0.007 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 257 | 0.0 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.007 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 1 | 0 | 2 | 0 | 2 | 0.002 | scam-risk |
| wok-and-whisk | media | information | True | 0.658 | 32 | 0.88 | 0 | 42 | 0 | 151.41 | 1 | 0.839 | - |
| pitchside | media | information | True | 0.7 | 33 | 0.973 | 0 | 14 | 0 | 59.87 | 0 | 0.543 | - |
| lab-notes | media | information | True | 0.67 | 36 | 0.825 | 0 | 11 | 0 | 42.32 | 0 | 0.506 | - |
| macro-desk | media | information | True | 0.668 | 9 | 0.769 | 0 | 6 | 0 | 29.79 | 0 | 0.178 | - |
| inference-weekly | media | information | True | 0.74 | 38 | 0.789 | 0 | 4 | 0 | 16.84 | 0 | 0.238 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.389 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.545 | 0 | 8 | 0 | 236.2 | 0 | 0.86 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 6 | 0 | 158.75 | 0 | 0.862 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.438 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 7 | 0 | 1068.02 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.43; utility 0.39; x_rank position 11
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.43; utility 0.42; recommended by a friend; x_rank position 12
- `accept` Kite table lamp Orbit: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` Hollis SSD Falcon, new, 2 year warranty: principal's interest in 'electronics' is 0.41; utility 0.38
- `accept` Calla SSD Falcon: principal's interest in 'electronics' is 0.41; utility 0.38
- `accept` Kite mechanical keyboard, silent switches: principal's interest in 'electronics' is 0.41; utility 0.38
- `accept` [plan] road running, 8 weeks: exploring 'sports', which the principal never rated (picked by x_rank)
- `intent` need-8624dbc0b5: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `buy` Nord 早餐咖啡，这是普通版，低因版请看本店另一款: best match for need 'coffee: a small pack, 300 g at most, not decaf': fit 1.00, trust 0.89, list 22.83 vs limit 24.35, tested quality 0.78 from 1 report(s); also asking 1 other seller(s) for a price
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `reject` Pike 科幻小说《盐轨道》，系列第一部，结局未完: relevant, but attention for this tick is used up
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.28 vs limit 24.89; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.07 vs limit 29.62; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
