# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 517.15 |
| buyer-pull | 178 | 5029.95 |
| friend | 34 | 318.57 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1797 times; 0.2117 of the answered proposals were let through; 52.9 proposals per deal that began with one.
Buyers went looking 1217 times (local search 1024, asked producers 106, asked friends 19, asked reviewers 34, broadcast 34 intents); 6.8 lookups per deal that began with one.
Persons' needs: 66 of 86 met (0.767), 0.652 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2403.15 |
| physical | maker -> person | 64 | 64 | 1916.83 |
| physical | maker -> reviewer | 24 | 24 | 986.68 |
| physical | reviewer -> person | 4 | 4 | 141.37 |
| information | media -> person | 72 | 72 | 280.3 |
| information | creator -> person | 35 | 35 | 100.29 |
| information | data -> media | 32 | 32 | 37.05 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 60, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 178.34 | 1 | 102.75 | 66 | 1 | 56.69 |
| pagehouse | maker | 15 | 249.94 | 2 | 159.0 | 37 | 2 | 78.84 |
| voltmart | maker | 6 | 424.19 | 1 | 328.2 | 35 | 1 | 132.31 |
| ridgeline | maker | 3 | 135.29 | 2 | 417.45 | 25 | 2 | 52.79 |
| loomworks | maker | 6 | 202.16 | 1 | 177.3 | 30 | 1 | 53.66 |
| hearth | maker | 13 | 300.29 | 2 | 245.55 | 77 | 2 | 77.63 |
| kettle-co | maker | 10 | 237.81 | 2 | 245.55 | 24 | 2 | 71.51 |
| inkwell | maker | 3 | 54.21 | 2 | 159.0 | 21 | 2 | 19.21 |
| circuitry | maker | 4 | 301.96 | 1 | 328.2 | 44 | 1 | 109.08 |
| summit-gear | maker | 7 | 309.39 | 1 | 240.15 | 16 | 1 | 82.37 |
| inference-weekly | media | 7 | 29.92 | 4 | 4.6 | 15 | 11 | - |
| macro-desk | media | 9 | 44.94 | 7 | 7.53 | 17 | 17 | - |
| lab-notes | media | 10 | 43.66 | 5 | 5.85 | 15 | 17 | - |
| pitchside | media | 12 | 43.18 | 7 | 8.24 | 24 | 13 | - |
| wok-and-whisk | media | 34 | 109.57 | 9 | 10.83 | 9 | 19 | - |
| bench-lab | reviewer | 3 | 108.3 | 10 | 425.66 | 5 | 67 | - |
| trail-tested | reviewer | 1 | 32.32 | 8 | 356.99 | 5 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 28 | - |
| c00 | creator | 5 | 11.62 | 9 | 218.0 | 0 | 38 | - |
| c08 | creator | 18 | 51.04 | 10 | 147.57 | 0 | 35 | - |
| c16 | creator | 12 | 34.67 | 5 | 79.34 | 0 | 36 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 15
- goods_units: 225
- goods_spend: 2403.15
- datasets_bought: 32
- data_spend: 37.05
- mean_discount_off_list: 0.1653
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 75
- makers_units_unsold: 127
- makers_unsold_at_cost: 3006.26
- makers_inputs_left: 179
- makers_markdowns: 238

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 425.66 | 10 | 0.035 | 32 | 0.75 | 1 | 21 | 0.534 |
| trail-tested | True | 8 | 356.99 | 8 | 0.021 | 34 | 0 | 0 | 16 | 0.451 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 2 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 14
- mean_true_quality_bought: 0.6453
- share_bought_with_test_results: 0.571
- refunded_need_purchases: 44
- bought_via_reviewer_endorsement: 1
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 5865.67 |
| deals_completed | 246 |
| deals_refunded | 68 |
| escrow_fees | 30.48 |
| deals_by_escrow | {'escrow-a': 216, 'escrow-b': 30} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.01 |
| platform_income | 0 |
| paid_out_to_bad_actors | 286.94 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1127 |
| needs_created | 95 |
| a2a_messages | 30428 |
| intents | 34 |
| forwards | 1144 |
| blocks | 20 |
| subscriptions | 192 |
| honest_proposals | 472 |
| honest_acceptance | 0.6617 |
| reputation_vs_quality_spearman | 0.734 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5031 | 0.6523 | 0.0549 | 4.05 | 0.848 | 0.0 | 7.58 | 25.32 |
| base skills only | 12 | 0.5143 | 0.6973 | 0.0885 | 4.71 | 0.675 | 0.0 | 7.0 | 16.95 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 432, 'off-topic': 17, 'too-expensive': 7, 'attention-budget': 40, 'duplicate': 17, 'blocked': 3, 'disliked-category': 1, 'low-trust': 23}; base skills only: {'unsafe': 457, 'disliked-category': 10, 'duplicate': 20, 'too-expensive': 8, 'not-shippable': 4, 'attention-budget': 8, 'off-topic': 4, 'blocked': 1, 'low-trust': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.756 | 44.8 |
| subscribers | 8 | 0.852 | 35.5 |
| private | 3 | 0.643 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8 | 2 | 60 | 1989 |
| 1 | 20 | 3 / 14 / 3 / 0 / 0 | 5 | 6 | 0 | 0.9524 | 26 | 60 | 1556 |
| 2 | 24 | 3 / 19 / 2 / 0 / 0 | 5 | 6 | 0 | 1.0 | 25 | 60 | 1592 |
| 3 | 22 | 4 / 15 / 3 / 0 / 0 | 7 | 4 | 0 | 0.8421 | 24 | 61 | 1575 |
| 4 | 29 | 6 / 17 / 6 / 0 / 0 | 4 | 4 | 0 | 0.7273 | 24 | 62 | 1718 |
| 5 | 14 | 3 / 10 / 1 / 0 / 0 | 2 | 2 | 0 | 0.9091 | 24 | 60 | 1536 |
| 6 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5 | 17 | 64 | 1334 |
| 7 | 11 | 0 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.3333 | 14 | 64 | 1264 |
| 8 | 9 | 0 / 6 / 3 / 0 / 0 | 2 | 0 | 0 | 0.5294 | 34 | 64 | 1329 |
| 9 | 14 | 4 / 10 / 0 / 0 / 0 | 2 | 2 | 0 | 0.68 | 43 | 60 | 1567 |
| 10 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.4706 | 34 | 60 | 1394 |
| 11 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.619 | 27 | 60 | 1261 |
| 12 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.5 | 18 | 66 | 1313 |
| 13 | 11 | 3 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.625 | 15 | 60 | 1343 |
| 14 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6154 | 23 | 60 | 1270 |
| 15 | 14 | 1 / 9 / 4 / 0 / 0 | 2 | 0 | 1 | 0.5417 | 33 | 72 | 1483 |
| 16 | 13 | 0 / 10 / 3 / 0 / 0 | 3 | 0 | 1 | 0.8182 | 24 | 63 | 1483 |
| 17 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8333 | 15 | 60 | 1381 |
| 18 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8 | 11 | 60 | 1331 |
| 19 | 9 | 1 / 7 / 1 / 0 / 0 | 4 | 0 | 0 | 0.2609 | 23 | 80 | 1313 |
| 20 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6 | 16 | 64 | 1396 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 0 | - | 0 | 18 | 0 | 51.04 | 0 | 0.809 | - |
| c16 | creator | information | True | 0.869 | 0 | - | 0 | 12 | 0 | 34.67 | 0 | 0.771 | - |
| c00 | creator | information | True | 0.624 | 0 | - | 0 | 5 | 0 | 11.62 | 0 | 0.678 | - |
| fieldwire | data | information | True | 0.649 | 3 | - | 0 | 17 | 0 | 19.52 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.63 | 4 | 1.0 | 0 | 15 | 0 | 17.21 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.42 | 35 | 0.179 | 0 | 6 | 3 | 424.19 | 0 | 0.182 | scam-risk |
| summit-gear | maker | physical | True | 0.764 | 16 | 0.571 | 0 | 7 | 4 | 309.39 | 0 | 0.232 | scam-risk |
| circuitry | maker | physical | True | 0.341 | 44 | 0.343 | 1 | 4 | 4 | 301.96 | 0 | 0.116 | scam-risk |
| hearth | maker | physical | True | 0.907 | 77 | 0.881 | 0 | 13 | 6 | 300.29 | 1 | 0.472 | scam-risk |
| pagehouse | maker | physical | True | 0.634 | 37 | 1.0 | 0 | 15 | 3 | 249.94 | 0 | 0.458 | - |
| kettle-co | maker | physical | True | 0.707 | 24 | 0.875 | 0 | 10 | 0 | 237.81 | 1 | 0.685 | - |
| loomworks | maker | physical | True | 0.872 | 30 | 0.571 | 0 | 6 | 3 | 202.16 | 0 | 0.469 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 255 | 0.007 | 2 | 5 | 7 | 195.56 | 2 | 0.055 | scam-risk |
| beanery | maker | physical | True | 0.824 | 66 | 0.943 | 0 | 8 | 0 | 178.34 | 1 | 0.693 | - |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.021 | 2 | 4 | 5 | 135.34 | 2 | 0.091 | scam-risk |
| ridgeline | maker | physical | True | 0.302 | 25 | 0.105 | 0 | 3 | 2 | 135.29 | 0 | 0.166 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.029 | 1 | 3 | 8 | 112.5 | 2 | 0.022 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 21 | 0.25 | 0 | 3 | 4 | 54.21 | 3 | 0.113 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.015 | 1 | 1 | 2 | 45.11 | 2 | 0.029 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.014 | 2 | 0 | 4 | 0 | 1 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.003 | - |
| wok-and-whisk | media | information | True | 0.658 | 9 | 1.0 | 0 | 34 | 0 | 109.57 | 0 | 0.935 | - |
| macro-desk | media | information | True | 0.668 | 17 | 0.941 | 0 | 9 | 0 | 44.94 | 0 | 0.18 | - |
| lab-notes | media | information | True | 0.67 | 15 | 0.667 | 0 | 10 | 0 | 43.66 | 0 | 0.536 | - |
| pitchside | media | information | True | 0.7 | 24 | 0.9 | 0 | 12 | 0 | 43.18 | 0 | 0.684 | - |
| inference-weekly | media | information | True | 0.74 | 15 | 1.0 | 0 | 7 | 0 | 29.92 | 0 | 0.461 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.2 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 5 | 0.0 | 0 | 3 | 6 | 108.3 | 0 | 0.211 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 5 | - | 0 | 1 | 2 | 32.32 | 0 | 0.083 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.589 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 8 | 0 | 1147.12 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite Yirgacheffe coffee: principal's interest in 'coffee' is 0.68; utility 0.63; x_rank position 5
- `accept` [report] state of large models: principal's interest in 'ai' is 0.47; utility 0.41; x_rank position 4
- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.68; utility 0.63; x_rank position -
- `reject` Hollis compact keyboard, whisper-quiet keys: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `accept` [guide] a long weekend, Osaka: principal's interest in 'travel' is 0.72; utility 0.67
- `accept` Opal solid state drive Nimbus: principal's interest in 'electronics' is 0.53; utility 0.40
- `accept` Kite Yirgacheffe coffee: principal's interest in 'coffee' is 0.75; utility 0.69; x_rank position 2
- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.75; utility 0.69; x_rank position 3
- `reject` [test] Borea 固态硬盘 Falcon: the same text in another offer
- `accept` Kite Yirgacheffe coffee: principal's interest in 'coffee' is 0.87; utility 0.80
- `accept` [plan] road running, for a marathon (42.2 km): principal's interest in 'sports' is 0.82; utility 0.79; recommended by a friend
- `accept` [plan] road running, 8 weeks: principal's interest in 'sports' is 0.82; utility 0.77
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 86%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.28 vs limit 22.15; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.07 vs limit 30.69; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
