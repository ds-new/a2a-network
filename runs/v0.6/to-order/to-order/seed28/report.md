# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 616.81 |
| buyer-pull | 218 | 5435.71 |
| friend | 32 | 333.75 |
| reviewer | 5 | 91.82 |
| platform | 0 | 0 |

Sellers approached buyers 1947 times; 0.302 of the answered proposals were let through; 67.1 proposals per deal that began with one.
Buyers went looking 1500 times (local search 1065, asked producers 252, asked friends 93, asked reviewers 36, broadcast 54 intents); 6.9 lookups per deal that began with one.
Persons' needs: 69 of 80 met (0.863), 0.623 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 84 | 84 | 2667.71 |
| physical | supplier -> maker | 15 | 225 | 2344.35 |
| physical | maker -> reviewer | 22 | 22 | 829.64 |
| physical | reviewer -> person | 10 | 10 | 248.1 |
| information | media -> person | 50 | 50 | 197.7 |
| information | creator -> person | 67 | 67 | 146.44 |
| information | data -> media | 36 | 36 | 44.15 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 73, 'reviewer': 12, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 116.41 | 1 | 100.95 | 28 | 1 | 25.68 |
| pagehouse | maker | 6 | 102.23 | 1 | 83.55 | 55 | 1 | 30.66 |
| voltmart | maker | 9 | 564.4 | 1 | 324.45 | 43 | 1 | 140.38 |
| ridgeline | maker | 6 | 226.24 | 2 | 382.8 | 39 | 2 | 58.97 |
| loomworks | maker | 9 | 300.94 | 1 | 163.8 | 38 | 1 | 93.67 |
| hearth | maker | 19 | 468.55 | 3 | 352.5 | 111 | 3 | 138.15 |
| kettle-co | maker | 10 | 252.59 | 2 | 226.5 | 53 | 2 | 73.74 |
| inkwell | maker | 19 | 303.68 | 2 | 166.35 | 91 | 2 | 85.64 |
| circuitry | maker | 8 | 555.68 | 1 | 324.45 | 61 | 1 | 170.42 |
| summit-gear | maker | 7 | 338.39 | 1 | 219 | 17 | 1 | 114.19 |
| inference-weekly | media | 10 | 32.2 | 9 | 10.8 | 1 | 12 | - |
| macro-desk | media | 12 | 43.75 | 8 | 10.64 | 10 | 15 | - |
| lab-notes | media | 10 | 45.14 | 10 | 12.14 | 26 | 20 | - |
| pitchside | media | 10 | 38.84 | 4 | 4.72 | 4 | 19 | - |
| wok-and-whisk | media | 8 | 31.86 | 5 | 5.85 | 9 | 24 | - |
| bench-lab | reviewer | 3 | 74.55 | 7 | 274.97 | 0 | 64 | - |
| trail-tested | reviewer | 7 | 172.19 | 11 | 418.65 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 13 | 38.62 | 12 | 278.82 | 2 | 62 | - |
| c08 | creator | 45 | 76.05 | 5 | 136.85 | 1 | 63 | - |
| c16 | creator | 9 | 28.28 | 9 | 94.82 | 1 | 60 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 15
- goods_units: 225
- goods_spend: 2344.35
- datasets_bought: 36
- data_spend: 44.15
- mean_discount_off_list: 0.1564
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 0
- shortages_reported: 17
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 99
- makers_units_unsold: 126
- makers_unsold_at_cost: 2919.91
- makers_inputs_left: 156
- makers_markdowns: 260

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 32 | 2.37 | 3 | 21 | 0.612 |
| trail-tested | True | 11 | 418.65 | 11 | 0.031 | 36 | 2.39 | 3 | 18 | 0.584 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.7389
- share_bought_with_test_results: 0.704
- refunded_need_purchases: 11
- bought_via_reviewer_endorsement: 5
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 6478.09 |
| deals_completed | 284 |
| deals_refunded | 28 |
| escrow_fees | 36.21 |
| deals_by_escrow | {'escrow-a': 193, 'escrow-b': 91} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.53 |
| platform_income | 0 |
| paid_out_to_bad_actors | 103.37 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1311 |
| needs_created | 88 |
| a2a_messages | 32236 |
| intents | 54 |
| forwards | 1267 |
| blocks | 13 |
| subscriptions | 204 |
| honest_proposals | 601 |
| honest_acceptance | 0.6941 |
| reputation_vs_quality_spearman | 0.769 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5121 | 0.6557 | 0.0416 | 4.96 | 0.913 | 0.0 | 9.58 | 48.63 |
| base skills only | 12 | 0.5061 | 0.6482 | 0.0475 | 5.1 | 0.794 | 0.0 | 8.0 | 42.53 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 212, 'off-topic': 65, 'too-expensive': 27, 'attention-budget': 127, 'duplicate': 16, 'blocked': 3}; base skills only: {'unsafe': 186, 'not-shippable': 50, 'attention-budget': 53, 'too-expensive': 21, 'duplicate': 10, 'off-topic': 25, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.905 | 55.2 |
| subscribers | 8 | 0.839 | 36.1 |
| private | 3 | 0.714 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9688 | 34 | 60 | 1477 |
| 2 | 25 | 2 / 22 / 1 / 0 / 0 | 6 | 5 | 0 | 0.8333 | 26 | 60 | 1700 |
| 3 | 23 | 1 / 20 / 2 / 0 / 0 | 5 | 6 | 2 | 0.6757 | 33 | 63 | 1604 |
| 4 | 29 | 2 / 22 / 5 / 0 / 0 | 6 | 2 | 1 | 0.5366 | 35 | 66 | 1878 |
| 5 | 23 | 5 / 15 / 3 / 0 / 0 | 5 | 1 | 0 | 0.6486 | 16 | 64 | 1618 |
| 6 | 15 | 1 / 13 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6579 | 23 | 66 | 1464 |
| 7 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6897 | 22 | 64 | 1369 |
| 8 | 14 | 1 / 10 / 3 / 0 / 0 | 1 | 0 | 1 | 0.64 | 30 | 65 | 1427 |
| 9 | 6 | 0 / 6 / 0 / 0 / 0 | 0 | 2 | 0 | 0.6 | 39 | 63 | 1472 |
| 10 | 14 | 2 / 11 / 0 / 1 / 0 | 2 | 0 | 0 | 0.6818 | 37 | 60 | 1498 |
| 11 | 11 | 3 / 7 / 0 / 1 / 0 | 1 | 0 | 1 | 0.6957 | 47 | 60 | 1380 |
| 12 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 2 | 0.5833 | 40 | 66 | 1461 |
| 13 | 17 | 0 / 14 / 3 / 0 / 0 | 4 | 0 | 0 | 0.65 | 45 | 60 | 1511 |
| 14 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 38 | 64 | 1431 |
| 15 | 14 | 1 / 8 / 5 / 0 / 0 | 2 | 0 | 3 | 0.625 | 24 | 72 | 1467 |
| 16 | 13 | 1 / 8 / 4 / 0 / 0 | 3 | 0 | 0 | 0.5455 | 17 | 68 | 1521 |
| 17 | 9 | 1 / 7 / 0 / 1 / 0 | 0 | 2 | 0 | 0.76 | 30 | 60 | 1575 |
| 18 | 6 | 0 / 5 / 0 / 1 / 0 | 2 | 0 | 2 | 0.8065 | 29 | 60 | 1508 |
| 19 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8214 | 23 | 70 | 1431 |
| 20 | 9 | 0 / 7 / 1 / 1 / 0 | 3 | 0 | 1 | 0.6 | 7 | 72 | 1428 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.615 | 0 | 45 | 0 | 76.05 | 0 | 0.827 | - |
| c00 | creator | information | True | 0.855 | 2 | 0.25 | 0 | 13 | 0 | 38.62 | 0 | 0.674 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.375 | 0 | 9 | 0 | 28.28 | 0 | 0.467 | - |
| fieldwire | data | information | True | 0.703 | 6 | 1.0 | 0 | 19 | 0 | 23.05 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.791 | 5 | 1.0 | 0 | 17 | 0 | 20.74 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.742 | 43 | 0.533 | 0 | 9 | 1 | 564.4 | 0 | 0.624 | - |
| circuitry | maker | physical | True | 0.32 | 61 | 0.472 | 0 | 8 | 1 | 555.68 | 0 | 0.412 | - |
| hearth | maker | physical | True | 0.796 | 111 | 0.808 | 1 | 19 | 1 | 468.55 | 0 | 0.788 | - |
| summit-gear | maker | physical | True | 0.75 | 17 | 0.643 | 0 | 7 | 0 | 338.39 | 0 | 0.331 | - |
| inkwell | maker | physical | True | 0.682 | 91 | 0.87 | 1 | 19 | 3 | 303.68 | 0 | 0.566 | - |
| loomworks | maker | physical | True | 0.876 | 38 | 0.852 | 0 | 9 | 0 | 300.94 | 0 | 0.609 | - |
| kettle-co | maker | physical | True | 0.871 | 53 | 0.683 | 0 | 10 | 0 | 252.59 | 0 | 0.787 | - |
| ridgeline | maker | physical | True | 0.711 | 39 | 0.531 | 0 | 6 | 2 | 226.24 | 0 | 0.259 | - |
| beanery | maker | physical | True | 0.943 | 28 | 0.615 | 0 | 6 | 0 | 116.41 | 0 | 0.42 | - |
| pagehouse | maker | physical | True | 0.77 | 55 | 0.947 | 0 | 6 | 0 | 102.23 | 0 | 0.518 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.027 | 0 | 3 | 5 | 100.98 | 2 | 0.048 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.042 | 1 | 3 | 5 | 90.23 | 2 | 0.067 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.011 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.022 | 1 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.0 | 0 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.001 | - |
| lab-notes | media | information | True | 0.809 | 26 | 0.912 | 0 | 10 | 0 | 45.14 | 0 | 0.462 | - |
| macro-desk | media | information | True | 0.726 | 10 | 0.562 | 0 | 12 | 0 | 43.75 | 0 | 0.435 | - |
| pitchside | media | information | True | 0.584 | 4 | 0.667 | 0 | 10 | 0 | 38.84 | 0 | 0.282 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.444 | 0 | 10 | 0 | 32.2 | 0 | 0.28 | - |
| wok-and-whisk | media | information | True | 0.597 | 9 | 0.64 | 0 | 8 | 0 | 31.86 | 0 | 0.41 | - |
| alpha-leaks | media | information | False | 0.25 | 3 | 0.312 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.615 | 0 | 7 | 0 | 172.19 | 0 | 0.869 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.444 | 0 | 3 | 0 | 74.55 | 0 | 0.722 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.453 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 7 | 0 | 1507.89 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 7 | 0 | 742.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen tent Ridge, 3 season: principal's interest in 'outdoor' is 0.41; utility 0.35; x_rank position 3
- `accept` Opal mechanical keyboard: principal's interest in 'electronics' is 0.57; utility 0.48; x_rank position 5
- `accept` Kite USB-C travel charger: principal's interest in 'electronics' is 0.57; utility 0.50; x_rank position 6
- `accept` [plan] road running: principal's interest in 'sports' is 0.63; utility 0.58
- `accept` Borea 城市派克大衣 Alder: principal's interest in 'apparel' is 0.71; utility 0.54
- `accept` Juno city parka Alder: principal's interest in 'apparel' is 0.71; utility 0.54
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.54; utility 0.55; recommended by a friend; x_rank position 1
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.60; utility 0.54; recommended by a friend; x_rank position 2
- `accept` [open box] Dovre winter jacket Fjord: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.68; utility 0.63
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.68; utility 0.63
- `accept` [article] far away, on Mars and its rovers: principal's interest in 'science' is 0.68; utility 0.61
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 83%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.55, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 57%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
