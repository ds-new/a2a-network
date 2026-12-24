# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 46 | 897.44 |
| buyer-pull | 209 | 5113.96 |
| friend | 38 | 436.44 |
| reviewer | 2 | 54.48 |
| platform | 0 | 0 |

Sellers approached buyers 2014 times; 0.308 of the answered proposals were let through; 43.8 proposals per deal that began with one.
Buyers went looking 1636 times (local search 1126, asked producers 297, asked friends 118, asked reviewers 37, broadcast 58 intents); 7.8 lookups per deal that began with one.
Persons' needs: 62 of 81 met (0.765), 0.661 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 80 | 80 | 2650.17 |
| physical | supplier -> maker | 15 | 225 | 2382.15 |
| physical | maker -> reviewer | 22 | 22 | 829.02 |
| physical | reviewer -> person | 8 | 8 | 175.38 |
| information | media -> person | 77 | 77 | 315.7 |
| information | creator -> person | 49 | 49 | 96.1 |
| information | data -> media | 44 | 44 | 53.8 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 99, 'reviewer': 15, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 66.4 | 1 | 100.95 | 27 | 1 | 20.2 |
| pagehouse | maker | 5 | 89.41 | 1 | 83.55 | 82 | 1 | 28.91 |
| voltmart | maker | 8 | 519.84 | 1 | 324.45 | 49 | 1 | 139.95 |
| ridgeline | maker | 8 | 329.03 | 2 | 382.8 | 46 | 2 | 89.78 |
| loomworks | maker | 9 | 288.7 | 2 | 327.6 | 43 | 2 | 78.85 |
| hearth | maker | 17 | 413.9 | 2 | 226.5 | 110 | 2 | 127.55 |
| kettle-co | maker | 10 | 245.59 | 2 | 226.5 | 69 | 2 | 71.29 |
| inkwell | maker | 19 | 318.61 | 2 | 166.35 | 77 | 2 | 98.43 |
| circuitry | maker | 9 | 606.81 | 1 | 324.45 | 44 | 1 | 172.05 |
| summit-gear | maker | 7 | 346.8 | 1 | 219 | 15 | 1 | 119.2 |
| inference-weekly | media | 11 | 35.48 | 8 | 9.6 | 2 | 24 | - |
| macro-desk | media | 22 | 84.44 | 7 | 9.31 | 18 | 15 | - |
| lab-notes | media | 13 | 59.88 | 12 | 14.68 | 30 | 29 | - |
| pitchside | media | 7 | 26.81 | 6 | 7.1 | 7 | 16 | - |
| wok-and-whisk | media | 24 | 100.62 | 11 | 13.11 | 32 | 34 | - |
| bench-lab | reviewer | 2 | 60.47 | 7 | 274.97 | 0 | 62 | - |
| trail-tested | reviewer | 6 | 113.98 | 11 | 418.03 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 2 | 6.18 | 11 | 215.19 | 0 | 80 | - |
| c08 | creator | 40 | 65.95 | 6 | 141.19 | 1 | 69 | - |
| c16 | creator | 7 | 22.18 | 16 | 116.49 | 3 | 62 | - |

## Supply chain (derived demand)

- input_orders: 59
- goods_lots: 15
- goods_units: 225
- goods_spend: 2382.15
- datasets_bought: 44
- data_spend: 53.8
- mean_discount_off_list: 0.1545
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 62
- orders_by_first_touch: {'buyer-pull': 59}
- makers_units_sold: 95
- makers_units_unsold: 141
- makers_unsold_at_cost: 3316.78
- makers_inputs_left: 145
- makers_markdowns: 251

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 33 | 0 | 0 | 21 | 0.653 |
| trail-tested | True | 11 | 418.03 | 11 | 0.031 | 37 | 1.6 | 2 | 18 | 0.653 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.7256
- share_bought_with_test_results: 0.652
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 2
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6502.32 |
| deals_completed | 295 |
| deals_refunded | 22 |
| escrow_fees | 36.38 |
| deals_by_escrow | {'escrow-a': 198, 'escrow-b': 97} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.87 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.68 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1352 |
| needs_created | 87 |
| a2a_messages | 32754 |
| intents | 58 |
| forwards | 1254 |
| blocks | 10 |
| subscriptions | 206 |
| honest_proposals | 668 |
| honest_acceptance | 0.7194 |
| reputation_vs_quality_spearman | 0.692 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5131 | 0.6491 | 0.036 | 4.96 | 0.792 | 0.0 | 9.83 | 48.31 |
| base skills only | 12 | 0.5005 | 0.6538 | 0.0514 | 4.94 | 0.727 | 0.0 | 8.0 | 33.81 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 224, 'off-topic': 44, 'too-expensive': 23, 'attention-budget': 133, 'duplicate': 13}; base skills only: {'unsafe': 214, 'not-shippable': 39, 'attention-budget': 47, 'too-expensive': 17, 'off-topic': 35, 'duplicate': 9, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.902 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.791 | 58.6 |
| subscribers | 8 | 0.742 | 39.6 |
| private | 3 | 0.714 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9688 | 34 | 60 | 1477 |
| 2 | 25 | 2 / 22 / 1 / 0 / 0 | 6 | 5 | 0 | 0.8333 | 26 | 60 | 1700 |
| 3 | 25 | 2 / 20 / 3 / 0 / 0 | 5 | 6 | 2 | 0.6765 | 30 | 63 | 1627 |
| 4 | 22 | 4 / 14 / 3 / 1 / 0 | 5 | 2 | 0 | 0.5116 | 31 | 67 | 1737 |
| 5 | 15 | 2 / 13 / 0 / 0 / 0 | 6 | 1 | 0 | 0.6571 | 24 | 60 | 1534 |
| 6 | 13 | 2 / 9 / 2 / 0 / 0 | 4 | 0 | 0 | 0.6552 | 24 | 66 | 1468 |
| 7 | 10 | 0 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 33 | 64 | 1455 |
| 8 | 23 | 5 / 15 / 3 / 0 / 0 | 6 | 0 | 0 | 0.8 | 34 | 65 | 1653 |
| 9 | 19 | 3 / 13 / 3 / 0 / 0 | 2 | 0 | 0 | 0.75 | 52 | 63 | 1608 |
| 10 | 14 | 2 / 9 / 3 / 0 / 0 | 1 | 0 | 1 | 0.7143 | 45 | 63 | 1507 |
| 11 | 12 | 1 / 8 / 2 / 1 / 0 | 0 | 0 | 1 | 0.8182 | 40 | 66 | 1454 |
| 12 | 10 | 2 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5 | 27 | 66 | 1491 |
| 13 | 7 | 1 / 4 / 2 / 0 / 0 | 2 | 2 | 1 | 0.75 | 33 | 62 | 1486 |
| 14 | 12 | 4 / 8 / 0 / 0 / 0 | 3 | 0 | 1 | 0.75 | 42 | 62 | 1490 |
| 15 | 12 | 1 / 8 / 3 / 0 / 0 | 3 | 0 | 2 | 0.7308 | 35 | 60 | 1471 |
| 16 | 8 | 0 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7083 | 24 | 69 | 1425 |
| 17 | 10 | 2 / 8 / 0 / 0 / 0 | 1 | 2 | 1 | 0.6522 | 30 | 60 | 1546 |
| 18 | 8 | 1 / 5 / 2 / 0 / 0 | 3 | 0 | 1 | 0.75 | 27 | 60 | 1524 |
| 19 | 14 | 3 / 9 / 2 / 0 / 0 | 4 | 0 | 2 | 0.6667 | 32 | 70 | 1508 |
| 20 | 13 | 5 / 5 / 3 / 0 / 0 | 2 | 0 | 1 | 0.7931 | 39 | 72 | 1577 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.4 | 0 | 40 | 0 | 65.95 | 0 | 0.858 | - |
| c16 | creator | information | True | 0.51 | 3 | 0.375 | 0 | 7 | 0 | 22.18 | 0 | 0.504 | - |
| c00 | creator | information | True | 0.855 | 0 | 0.4 | 0 | 2 | 0 | 6.18 | 0 | 0.566 | - |
| tickstream | data | information | True | 0.791 | 6 | 1.0 | 0 | 23 | 0 | 28.1 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 7 | 1.0 | 0 | 21 | 0 | 25.26 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 44 | 0.474 | 1 | 9 | 2 | 606.81 | 0 | 0.396 | - |
| voltmart | maker | physical | True | 0.742 | 49 | 0.65 | 0 | 8 | 0 | 519.84 | 0 | 0.739 | - |
| hearth | maker | physical | True | 0.796 | 110 | 0.65 | 0 | 17 | 0 | 413.9 | 0 | 0.879 | - |
| summit-gear | maker | physical | True | 0.75 | 15 | 0.556 | 0 | 7 | 0 | 346.8 | 0 | 0.387 | - |
| ridgeline | maker | physical | True | 0.711 | 46 | 0.727 | 0 | 8 | 1 | 329.03 | 0 | 0.548 | - |
| inkwell | maker | physical | True | 0.682 | 77 | 0.833 | 0 | 19 | 0 | 318.61 | 0 | 0.734 | - |
| loomworks | maker | physical | True | 0.876 | 43 | 0.865 | 0 | 9 | 0 | 288.7 | 0 | 0.619 | - |
| kettle-co | maker | physical | True | 0.871 | 69 | 0.86 | 0 | 10 | 0 | 245.59 | 0 | 0.816 | - |
| pagehouse | maker | physical | True | 0.77 | 82 | 0.943 | 0 | 5 | 0 | 89.41 | 0 | 0.456 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 0 | 3 | 5 | 89.03 | 2 | 0.04 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.027 | 0 | 2 | 5 | 67.67 | 2 | 0.03 | scam-risk |
| beanery | maker | physical | True | 0.943 | 27 | 0.5 | 0 | 3 | 0 | 66.4 | 0 | 0.382 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.01 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 22.56 | 0 | 0.009 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 264 | 0.0 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.013 | 2 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.597 | 32 | 0.787 | 0 | 24 | 0 | 100.62 | 0 | 0.793 | - |
| macro-desk | media | information | True | 0.726 | 18 | 0.87 | 0 | 22 | 0 | 84.44 | 0 | 0.647 | - |
| lab-notes | media | information | True | 0.809 | 30 | 0.771 | 0 | 13 | 0 | 59.88 | 0 | 0.52 | - |
| inference-weekly | media | information | True | 0.556 | 2 | 0.571 | 0 | 11 | 0 | 35.48 | 0 | 0.272 | - |
| pitchside | media | information | True | 0.584 | 7 | 0.7 | 0 | 7 | 0 | 26.81 | 0 | 0.294 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.211 | 1 | 0 | 2 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.786 | 0 | 6 | 0 | 113.98 | 0 | 0.875 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.444 | 0 | 2 | 0 | 60.47 | 0 | 0.732 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.343 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1670.87 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 617.0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite USB-C travel charger: principal's interest in 'electronics' is 0.60; utility 0.56; x_rank position 5
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.40; utility 0.38; recommended by a friend; x_rank position 3
- `accept` [plan] steady miles, for a marathon (42.2 km): principal's interest in 'sports' is 0.70; utility 0.63; recommended by a friend; x_rank position 7
- `accept` Faro 城市派克大衣 Alder: principal's interest in 'apparel' is 0.82; utility 0.63
- `accept` Marl 城市派克大衣 Alder: principal's interest in 'apparel' is 0.82; utility 0.63
- `accept` Iven 科幻小说《盐轨道》，平装本: exploring 'books', which the principal never rated
- `accept` [article] looking up: principal's interest in 'science' is 0.60; utility 0.54; x_rank position 3
- `reject` Lumen breakfast coffee: above the principal's price ceiling
- `reject` [article] far away, richly illustrated: relevant, but attention for this tick is used up
- `accept` [文章] 遥远之处: principal's interest in 'science' is 0.66; utility 0.60; recommended by a friend
- `accept` [文章] 遥远之处，图文并茂: principal's interest in 'science' is 0.66; utility 0.58
- `accept` [article] far away: principal's interest in 'science' is 0.66; utility 0.58
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 87%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.55, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 58%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
