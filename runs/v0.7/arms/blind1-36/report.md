# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 32 | 436.3 |
| buyer-pull | 177 | 5318.69 |
| friend | 30 | 439.21 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1754 times; 0.2355 of the answered proposals were let through; 54.8 proposals per deal that began with one.
Buyers went looking 1210 times (local search 1009, asked producers 102, asked friends 23, asked reviewers 38, broadcast 38 intents); 6.8 lookups per deal that began with one.
Persons' needs: 74 of 89 met (0.831), 0.595 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2244.15 |
| physical | maker -> person | 62 | 62 | 2213.84 |
| physical | maker -> reviewer | 26 | 26 | 1054.69 |
| physical | reviewer -> person | 12 | 12 | 317.38 |
| information | media -> person | 63 | 63 | 240.79 |
| information | creator -> person | 29 | 29 | 84.13 |
| information | data -> media | 34 | 34 | 39.22 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 74, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 194.65 | 1 | 102.75 | 66 | 1 | 56.05 |
| pagehouse | maker | 11 | 187.33 | 1 | 79.5 | 38 | 1 | 60.73 |
| voltmart | maker | 7 | 483.65 | 1 | 328.2 | 29 | 1 | 147.39 |
| ridgeline | maker | 4 | 180.17 | 2 | 417.45 | 32 | 2 | 64.67 |
| loomworks | maker | 5 | 179.17 | 1 | 177.3 | 30 | 1 | 55.42 |
| hearth | maker | 9 | 203.19 | 2 | 245.55 | 73 | 2 | 58.44 |
| kettle-co | maker | 8 | 193.72 | 2 | 245.55 | 14 | 2 | 60.52 |
| inkwell | maker | 2 | 38.04 | 1 | 79.5 | 11 | 1 | 13.84 |
| circuitry | maker | 10 | 671.7 | 1 | 328.2 | 28 | 1 | 202.3 |
| summit-gear | maker | 11 | 483.9 | 1 | 240.15 | 10 | 1 | 130.85 |
| inference-weekly | media | 7 | 30.76 | 5 | 5.75 | 15 | 9 | - |
| macro-desk | media | 4 | 21.14 | 7 | 7.53 | 17 | 22 | - |
| lab-notes | media | 11 | 43.68 | 8 | 9.47 | 23 | 15 | - |
| pitchside | media | 13 | 47.94 | 7 | 8.06 | 28 | 14 | - |
| wok-and-whisk | media | 28 | 91.28 | 7 | 8.41 | 10 | 18 | - |
| bench-lab | reviewer | 7 | 178.31 | 10 | 425.66 | 3 | 67 | - |
| trail-tested | reviewer | 5 | 137.4 | 8 | 356.99 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 2 | 4.84 | 8 | 197.75 | 0 | 40 | - |
| c08 | creator | 19 | 53.41 | 8 | 101.8 | 0 | 41 | - |
| c16 | creator | 8 | 22.9 | 5 | 96.0 | 0 | 37 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 13
- goods_units: 195
- goods_spend: 2244.15
- datasets_bought: 34
- data_spend: 39.22
- mean_discount_off_list: 0.1713
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 79
- makers_units_unsold: 106
- makers_unsold_at_cost: 2447.8
- makers_inputs_left: 166
- makers_markdowns: 144

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 425.66 | 10 | 0.035 | 38 | 0.75 | 1 | 21 | 0.626 |
| trail-tested | True | 8 | 356.99 | 8 | 0.021 | 38 | 0 | 0 | 16 | 0.584 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.6482
- share_bought_with_test_results: 0.65
- refunded_need_purchases: 62
- bought_via_reviewer_endorsement: 1
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6194.2 |
| deals_completed | 239 |
| deals_refunded | 90 |
| escrow_fees | 32.38 |
| deals_by_escrow | {'escrow-a': 210, 'escrow-b': 29} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.85 |
| platform_income | 0 |
| paid_out_to_bad_actors | 154.06 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 990 |
| needs_created | 99 |
| a2a_messages | 30761 |
| intents | 38 |
| forwards | 1160 |
| blocks | 17 |
| subscriptions | 212 |
| honest_proposals | 438 |
| honest_acceptance | 0.8 |
| reputation_vs_quality_spearman | 0.747 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5146 | 0.653 | 0.0419 | 4.07 | 0.833 | 0.0 | 6.92 | 34.45 |
| base skills only | 12 | 0.498 | 0.6749 | 0.0861 | 4.98 | 0.829 | 0.0 | 6.92 | 13.33 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 141, 'off-topic': 14, 'too-expensive': 17, 'attention-budget': 44, 'duplicate': 20, 'blocked': 8}; base skills only: {'unsafe': 122, 'disliked-category': 2, 'not-shippable': 16, 'too-expensive': 16, 'attention-budget': 21, 'duplicate': 25, 'off-topic': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.881 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 43.6 |
| subscribers | 8 | 0.9 | 31.2 |
| private | 3 | 0.786 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8 | 2 | 60 | 1989 |
| 1 | 20 | 3 / 14 / 3 / 0 / 0 | 5 | 6 | 0 | 0.9524 | 26 | 60 | 1556 |
| 2 | 24 | 3 / 19 / 2 / 0 / 0 | 5 | 6 | 0 | 1.0 | 25 | 60 | 1589 |
| 3 | 22 | 2 / 16 / 4 / 0 / 0 | 7 | 4 | 0 | 1.0 | 24 | 61 | 1563 |
| 4 | 18 | 1 / 15 / 2 / 0 / 0 | 4 | 4 | 0 | 0.7273 | 21 | 62 | 1479 |
| 5 | 16 | 2 / 12 / 2 / 0 / 0 | 2 | 2 | 0 | 0.7778 | 17 | 60 | 1480 |
| 6 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5556 | 22 | 64 | 1358 |
| 7 | 12 | 0 / 11 / 1 / 0 / 0 | 2 | 0 | 0 | 0.4667 | 20 | 64 | 1338 |
| 8 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7778 | 31 | 64 | 1398 |
| 9 | 11 | 3 / 8 / 0 / 0 / 0 | 2 | 2 | 0 | 0.8 | 30 | 60 | 1483 |
| 10 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 0 | 0.9333 | 26 | 60 | 1236 |
| 11 | 10 | 3 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7143 | 26 | 60 | 1380 |
| 12 | 11 | 3 / 4 / 4 / 0 / 0 | 1 | 0 | 0 | 0.8125 | 26 | 66 | 1491 |
| 13 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 2 | 0 | 0.7778 | 18 | 60 | 1486 |
| 14 | 11 | 2 / 8 / 1 / 0 / 0 | 0 | 0 | 0 | 0.75 | 11 | 60 | 1384 |
| 15 | 10 | 2 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8889 | 18 | 60 | 1389 |
| 16 | 10 | 2 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8261 | 31 | 68 | 1524 |
| 17 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.8571 | 14 | 60 | 1446 |
| 18 | 9 | 0 / 6 / 3 / 0 / 0 | 3 | 0 | 0 | 1.0 | 9 | 60 | 1425 |
| 19 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7 | 23 | 75 | 1340 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 2 | 0 | 0 | 0.75 | 18 | 68 | 1427 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 0 | - | 0 | 19 | 0 | 53.41 | 0 | 0.782 | - |
| c16 | creator | information | True | 0.869 | 0 | - | 0 | 8 | 0 | 22.9 | 0 | 0.69 | - |
| c00 | creator | information | True | 0.624 | 0 | - | 0 | 2 | 0 | 4.84 | 0 | 0.602 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 17 | 0 | 19.45 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 17 | 0 | 19.43 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.341 | 28 | 0.6 | 1 | 10 | 3 | 671.7 | 0 | 0.516 | - |
| summit-gear | maker | physical | True | 0.764 | 10 | 0.857 | 0 | 11 | 7 | 483.9 | 0 | 0.495 | - |
| voltmart | maker | physical | True | 0.42 | 29 | 0.389 | 0 | 7 | 4 | 483.65 | 0 | 0.606 | - |
| hearth | maker | physical | True | 0.907 | 73 | 0.972 | 0 | 9 | 6 | 203.19 | 1 | 0.884 | - |
| beanery | maker | physical | True | 0.824 | 66 | 0.944 | 1 | 9 | 1 | 194.65 | 1 | 0.647 | - |
| kettle-co | maker | physical | True | 0.707 | 14 | 0.889 | 0 | 8 | 0 | 193.72 | 1 | 0.732 | - |
| pagehouse | maker | physical | True | 0.634 | 38 | 0.958 | 0 | 11 | 3 | 187.33 | 0 | 0.578 | - |
| ridgeline | maker | physical | True | 0.302 | 32 | 0.682 | 0 | 4 | 5 | 180.17 | 0 | 0.392 | - |
| loomworks | maker | physical | True | 0.872 | 30 | 0.476 | 0 | 5 | 2 | 179.17 | 0 | 0.68 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 254 | 0.02 | 0 | 4 | 5 | 153.29 | 2 | 0.057 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 253 | 0.021 | 2 | 4 | 4 | 135.34 | 2 | 0.118 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.007 | 1 | 2 | 10 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.015 | 1 | 2 | 12 | 67.67 | 2 | 0.012 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 11 | 0.7 | 0 | 2 | 7 | 38.04 | 0 | 0.344 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 1 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.008 | - |
| wok-and-whisk | media | information | True | 0.658 | 10 | 1.0 | 0 | 28 | 0 | 91.28 | 0 | 0.82 | - |
| pitchside | media | information | True | 0.7 | 28 | 0.893 | 0 | 13 | 0 | 47.94 | 0 | 0.657 | - |
| lab-notes | media | information | True | 0.67 | 23 | 0.864 | 0 | 11 | 0 | 43.68 | 0 | 0.401 | - |
| inference-weekly | media | information | True | 0.74 | 15 | 0.867 | 0 | 7 | 0 | 30.76 | 0 | 0.361 | - |
| macro-desk | media | information | True | 0.668 | 17 | 0.857 | 0 | 4 | 0 | 21.14 | 0 | 0.211 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.5 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 3 | 0.0 | 0 | 7 | 6 | 178.31 | 0 | 0.863 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 5 | 4 | 137.4 | 0 | 0.915 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.59 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 988.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Nord SSD Falcon, new, 5 year warranty: principal's interest in 'electronics' is 0.60; utility 0.44
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.43; utility 0.39; recommended by a friend
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.43; utility 0.39
- `accept` [文章] 仰望星空，图文并茂: principal's interest in 'science' is 0.43; utility 0.39
- `accept` Nord SSD Falcon, new, 5 year warranty: principal's interest in 'electronics' is 0.49; utility 0.38
- `accept` [计划] 路跑训练，全程马拉松（42.2 公里）: exploring 'sports', which the principal never rated
- `buy` [open box] Borea table lamp Orbit: best match for need '床头灯，床边没有插座，可调光的': fit 0.73, trust 0.88, list 24.39 vs limit 28.52
- `buy` Kite 早餐咖啡，20 颗胶囊: best match for need 'coffee: a small pack, 300 g at most, not decaf': fit 0.67, trust 0.85, list 19.32 vs limit 24.35, tested quality 0.68 from 1 report(s)
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.76; utility 0.71
- `accept` [plan] road running: principal's interest in 'sports' is 0.74; utility 0.68
- `accept` Aster Yirgacheffe coffee: principal's interest in 'coffee' is 0.69; utility 0.64
- `reject` [plan] road running: above the principal's price ceiling
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 93%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 85%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
