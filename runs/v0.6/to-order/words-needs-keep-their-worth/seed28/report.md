# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 36 | 648.98 |
| buyer-pull | 222 | 5660.19 |
| friend | 34 | 412.09 |
| reviewer | 2 | 51.62 |
| platform | 0 | 0 |

Sellers approached buyers 1883 times; 0.3071 of the answered proposals were let through; 52.3 proposals per deal that began with one.
Buyers went looking 1740 times (local search 1158, asked producers 327, asked friends 156, asked reviewers 41, broadcast 58 intents); 7.8 lookups per deal that began with one.
Persons' needs: 58 of 83 met (0.699), 0.724 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2727.6 |
| physical | maker -> person | 75 | 75 | 2488.08 |
| physical | maker -> reviewer | 24 | 24 | 896.64 |
| physical | reviewer -> person | 10 | 10 | 219.6 |
| information | media -> person | 61 | 61 | 245.39 |
| information | creator -> person | 62 | 62 | 140.3 |
| information | data -> media | 45 | 45 | 55.27 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 90, 'reviewer': 8, 'creator': 17}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 120.21 | 1 | 100.95 | 38 | 1 | 31.15 |
| pagehouse | maker | 6 | 99.68 | 1 | 83.55 | 59 | 1 | 28.11 |
| voltmart | maker | 8 | 497.1 | 1 | 324.45 | 27 | 1 | 122.58 |
| ridgeline | maker | 9 | 315.66 | 3 | 601.8 | 45 | 3 | 84.15 |
| loomworks | maker | 8 | 278.84 | 2 | 327.6 | 34 | 2 | 91.16 |
| hearth | maker | 10 | 256.24 | 2 | 226.5 | 66 | 2 | 85.09 |
| kettle-co | maker | 10 | 248.97 | 3 | 352.95 | 68 | 3 | 68.72 |
| inkwell | maker | 15 | 261.77 | 2 | 166.35 | 74 | 2 | 86.75 |
| circuitry | maker | 9 | 594.8 | 1 | 324.45 | 46 | 1 | 170.78 |
| summit-gear | maker | 6 | 302.98 | 1 | 219 | 13 | 1 | 108.38 |
| inference-weekly | media | 7 | 22.0 | 6 | 7.2 | 1 | 14 | - |
| macro-desk | media | 20 | 76.4 | 9 | 11.97 | 18 | 14 | - |
| lab-notes | media | 10 | 43.64 | 13 | 15.98 | 16 | 27 | - |
| pitchside | media | 6 | 23.8 | 7 | 8.27 | 6 | 14 | - |
| wok-and-whisk | media | 18 | 73.12 | 10 | 11.85 | 23 | 32 | - |
| bench-lab | reviewer | 4 | 98.43 | 7 | 274.97 | 0 | 64 | - |
| trail-tested | reviewer | 6 | 119.96 | 11 | 417.64 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 18 | 54.38 | 10 | 242.46 | 2 | 93 | - |
| c08 | creator | 38 | 62.78 | 5 | 142.18 | 1 | 74 | - |
| c16 | creator | 6 | 19.63 | 10 | 84.22 | 1 | 106 | - |

## Supply chain (derived demand)

- input_orders: 62
- goods_lots: 17
- goods_units: 255
- goods_spend: 2727.6
- datasets_bought: 45
- data_spend: 55.27
- mean_discount_off_list: 0.1555
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 3
- shortages_reported: 17
- input_needs_opened: 63
- orders_by_first_touch: {'buyer-pull': 62}
- makers_units_sold: 89
- makers_units_unsold: 160
- makers_unsold_at_cost: 3908.77
- makers_inputs_left: 162
- makers_markdowns: 312

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 37 | 0 | 0 | 21 | 0.546 |
| trail-tested | True | 11 | 417.64 | 11 | 0.031 | 41 | 1.48 | 2 | 18 | 0.57 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6023
- share_bought_with_test_results: 0.56
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 2
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6772.88 |
| deals_completed | 294 |
| deals_refunded | 34 |
| escrow_fees | 37.83 |
| deals_by_escrow | {'escrow-a': 197, 'escrow-b': 97} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.58 |
| platform_income | 0 |
| paid_out_to_bad_actors | 181.36 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1295 |
| needs_created | 91 |
| a2a_messages | 33048 |
| intents | 58 |
| forwards | 1228 |
| blocks | 18 |
| subscriptions | 202 |
| honest_proposals | 548 |
| honest_acceptance | 0.7193 |
| reputation_vs_quality_spearman | 0.701 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5247 | 0.6656 | 0.0363 | 4.81 | 0.776 | 0.0 | 9.5 | 50.86 |
| base skills only | 12 | 0.5081 | 0.6486 | 0.0486 | 4.9 | 0.588 | 0.0 | 7.83 | 34.1 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 216, 'off-topic': 42, 'attention-budget': 134, 'too-expensive': 18, 'blocked': 1, 'duplicate': 28}; base skills only: {'unsafe': 183, 'not-shippable': 39, 'attention-budget': 61, 'duplicate': 18, 'too-expensive': 21, 'off-topic': 13}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.773 | 54.2 |
| subscribers | 8 | 0.656 | 33.8 |
| private | 3 | 0.429 | 16.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9394 | 34 | 60 | 1478 |
| 2 | 26 | 2 / 21 / 3 / 0 / 0 | 7 | 5 | 0 | 0.8 | 30 | 60 | 1727 |
| 3 | 18 | 1 / 16 / 1 / 0 / 0 | 3 | 6 | 0 | 0.6667 | 22 | 62 | 1541 |
| 4 | 23 | 2 / 19 / 1 / 1 / 0 | 8 | 2 | 0 | 0.439 | 28 | 67 | 1834 |
| 5 | 20 | 2 / 16 / 2 / 0 / 0 | 7 | 1 | 0 | 0.6053 | 16 | 62 | 1572 |
| 6 | 25 | 3 / 18 / 4 / 0 / 0 | 3 | 0 | 0 | 0.6923 | 26 | 62 | 1601 |
| 7 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6111 | 25 | 66 | 1504 |
| 8 | 16 | 2 / 12 / 2 / 0 / 0 | 3 | 0 | 0 | 0.8148 | 46 | 64 | 1623 |
| 9 | 10 | 2 / 6 / 2 / 0 / 0 | 1 | 2 | 1 | 0.75 | 47 | 60 | 1554 |
| 10 | 12 | 1 / 11 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8148 | 33 | 63 | 1521 |
| 11 | 13 | 0 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.5652 | 41 | 60 | 1489 |
| 12 | 13 | 2 / 7 / 4 / 0 / 0 | 2 | 0 | 0 | 0.6216 | 37 | 67 | 1549 |
| 13 | 20 | 4 / 14 / 2 / 0 / 0 | 3 | 2 | 1 | 0.8788 | 46 | 60 | 1685 |
| 14 | 8 | 2 / 4 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 19 | 60 | 1449 |
| 15 | 12 | 1 / 9 / 2 / 0 / 0 | 4 | 0 | 2 | 0.7368 | 23 | 60 | 1536 |
| 16 | 5 | 0 / 4 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8333 | 14 | 69 | 1436 |
| 17 | 5 | 0 / 3 / 1 / 1 / 0 | 0 | 2 | 0 | 0.7647 | 12 | 64 | 1448 |
| 18 | 11 | 2 / 7 / 2 / 0 / 0 | 3 | 0 | 3 | 0.8696 | 20 | 60 | 1493 |
| 19 | 9 | 4 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6897 | 13 | 70 | 1433 |
| 20 | 10 | 2 / 8 / 0 / 0 / 0 | 4 | 0 | 2 | 0.7222 | 10 | 72 | 1559 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.636 | 0 | 38 | 0 | 62.78 | 0 | 0.863 | - |
| c00 | creator | information | True | 0.855 | 2 | 0.571 | 0 | 18 | 0 | 54.38 | 0 | 0.728 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.6 | 0 | 6 | 0 | 19.63 | 0 | 0.446 | - |
| tickstream | data | information | True | 0.791 | 5 | 1.0 | 0 | 24 | 0 | 29.5 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 21 | 0 | 25.32 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 46 | 0.447 | 0 | 9 | 1 | 594.8 | 0 | 0.476 | - |
| voltmart | maker | physical | True | 0.742 | 27 | 0.6 | 0 | 8 | 0 | 497.1 | 0 | 0.817 | - |
| ridgeline | maker | physical | True | 0.711 | 45 | 0.588 | 0 | 9 | 2 | 315.66 | 4 | 0.333 | - |
| summit-gear | maker | physical | True | 0.75 | 13 | 0.81 | 0 | 6 | 0 | 302.98 | 0 | 0.375 | - |
| loomworks | maker | physical | True | 0.876 | 34 | 0.618 | 0 | 8 | 0 | 278.84 | 2 | 0.599 | - |
| inkwell | maker | physical | True | 0.682 | 74 | 0.898 | 0 | 15 | 1 | 261.77 | 0 | 0.704 | - |
| hearth | maker | physical | True | 0.796 | 66 | 0.727 | 1 | 10 | 2 | 256.24 | 0 | 0.5 | - |
| kettle-co | maker | physical | True | 0.871 | 68 | 0.746 | 0 | 10 | 0 | 248.97 | 4 | 0.767 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.033 | 1 | 4 | 6 | 135.21 | 2 | 0.062 | scam-risk |
| beanery | maker | physical | True | 0.943 | 38 | 0.645 | 0 | 6 | 0 | 120.21 | 0 | 0.426 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.014 | 0 | 4 | 5 | 112.79 | 2 | 0.053 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 59 | 0.944 | 0 | 6 | 2 | 99.68 | 0 | 0.423 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.028 | 0 | 2 | 4 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.018 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.035 | 2 | 1 | 2 | 22.49 | 2 | 0.015 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.002 | - |
| macro-desk | media | information | True | 0.726 | 18 | 0.88 | 0 | 20 | 0 | 76.4 | 0 | 0.477 | - |
| wok-and-whisk | media | information | True | 0.597 | 23 | 0.795 | 0 | 18 | 0 | 73.12 | 0 | 0.696 | - |
| lab-notes | media | information | True | 0.809 | 16 | 0.857 | 0 | 10 | 0 | 43.64 | 0 | 0.472 | - |
| pitchside | media | information | True | 0.584 | 6 | 0.5 | 0 | 6 | 0 | 23.8 | 0 | 0.326 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.667 | 0 | 7 | 0 | 22.0 | 0 | 0.181 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.235 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 6 | 1 | 119.96 | 0 | 0.674 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 98.43 | 0 | 0.745 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.495 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 10 | 0 | 1989.23 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 642.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro USB-C 充电器，30 瓦: principal's interest in 'electronics' is 0.60; utility 0.41; x_rank position 4
- `accept` Calla solid state drive Nimbus: principal's interest in 'electronics' is 0.60; utility 0.57; x_rank position 7
- `accept` [guide] five days on foot, with children under ten: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` Borea winter jacket Fjord: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` Hollis city parka Alder: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` Lumen tent Ridge, 3 season: exploring 'outdoor', which the principal never rated
- `reject` [test] Elm USB-C travel charger: the same text in another offer
- `accept` Opal USB-C charger, plug type C/F: principal's interest in 'electronics' is 0.70; utility 0.61; x_rank position 4
- `reject` [article] looking up: relevant, but attention for this tick is used up
- `accept` [article] looking up, on black holes: principal's interest in 'science' is 0.50; utility 0.43; recommended by a friend
- `accept` [报告] 大模型现状，2026 年第一季度: exploring 'ai', which the principal never rated
- `reject` Iven solid state drive Nimbus: relevant, but attention for this tick is used up
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 8 not reached yet, 3 open intents, acceptance so far 90%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 41%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
