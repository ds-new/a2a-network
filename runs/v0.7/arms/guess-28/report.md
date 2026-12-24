# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 23 | 537.43 |
| buyer-pull | 187 | 5253.47 |
| friend | 36 | 356.32 |
| reviewer | 6 | 144.85 |
| platform | 0 | 0 |

Sellers approached buyers 1898 times; 0.2689 of the answered proposals were let through; 82.5 proposals per deal that began with one.
Buyers went looking 1514 times (local search 1078, asked producers 255, asked friends 94, asked reviewers 37, broadcast 50 intents); 8.1 lookups per deal that began with one.
Persons' needs: 67 of 82 met (0.817), 0.642 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 80 | 80 | 2732.74 |
| physical | supplier -> maker | 13 | 195 | 2135.25 |
| physical | maker -> reviewer | 24 | 24 | 897.65 |
| physical | reviewer -> person | 10 | 10 | 211.83 |
| information | media -> person | 42 | 42 | 165.23 |
| information | creator -> person | 54 | 54 | 114.12 |
| information | data -> media | 29 | 29 | 35.25 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 58, 'reviewer': 8, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 118.16 | 1 | 100.95 | 37 | 1 | 27.43 |
| pagehouse | maker | 9 | 144.53 | 1 | 83.55 | 80 | 1 | 37.69 |
| voltmart | maker | 9 | 580.21 | 1 | 324.45 | 35 | 1 | 161.56 |
| ridgeline | maker | 9 | 388.63 | 2 | 382.8 | 37 | 2 | 134.01 |
| loomworks | maker | 9 | 293.94 | 1 | 163.8 | 35 | 1 | 84.09 |
| hearth | maker | 16 | 405.23 | 2 | 226.5 | 99 | 2 | 126.28 |
| kettle-co | maker | 8 | 211.32 | 2 | 226.95 | 58 | 2 | 65.37 |
| inkwell | maker | 12 | 214.8 | 1 | 82.8 | 79 | 1 | 76.08 |
| circuitry | maker | 7 | 493.7 | 1 | 324.45 | 43 | 1 | 163.31 |
| summit-gear | maker | 9 | 411.47 | 1 | 219 | 12 | 1 | 124.67 |
| inference-weekly | media | 9 | 28.61 | 8 | 9.6 | 1 | 17 | - |
| macro-desk | media | 6 | 20.64 | 4 | 5.32 | 6 | 9 | - |
| lab-notes | media | 9 | 42.04 | 7 | 8.44 | 8 | 29 | - |
| pitchside | media | 8 | 30.56 | 5 | 5.89 | 5 | 13 | - |
| wok-and-whisk | media | 10 | 37.98 | 5 | 6.0 | 14 | 24 | - |
| bench-lab | reviewer | 5 | 110.93 | 7 | 274.97 | 0 | 65 | - |
| trail-tested | reviewer | 5 | 99.7 | 11 | 418.65 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 8 | 24.1 | 7 | 223.44 | 1 | 65 | - |
| c08 | creator | 39 | 64.45 | 4 | 140.18 | 1 | 80 | - |
| c16 | creator | 7 | 21.9 | 9 | 74.92 | 1 | 68 | - |

## Supply chain (derived demand)

- input_orders: 42
- goods_lots: 13
- goods_units: 195
- goods_spend: 2135.25
- datasets_bought: 29
- data_spend: 35.25
- mean_discount_off_list: 0.1548
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 1
- shortages_reported: 14
- input_needs_opened: 45
- orders_by_first_touch: {'buyer-pull': 42}
- makers_units_sold: 94
- makers_units_unsold: 127
- makers_unsold_at_cost: 3146.71
- makers_inputs_left: 130
- makers_markdowns: 272

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 32 | 2.12 | 3 | 21 | 0.589 |
| trail-tested | True | 11 | 418.65 | 11 | 0.031 | 37 | 2.72 | 4 | 18 | 0.581 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.7018
- share_bought_with_test_results: 0.692
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 7
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6292.07 |
| deals_completed | 252 |
| deals_refunded | 28 |
| escrow_fees | 35.6 |
| deals_by_escrow | {'escrow-a': 171, 'escrow-b': 81} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.73 |
| platform_income | 0 |
| paid_out_to_bad_actors | 136.02 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1275 |
| needs_created | 89 |
| a2a_messages | 31389 |
| intents | 50 |
| forwards | 1203 |
| blocks | 11 |
| subscriptions | 204 |
| honest_proposals | 565 |
| honest_acceptance | 0.687 |
| reputation_vs_quality_spearman | 0.759 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.506 | 0.6547 | 0.0439 | 4.98 | 0.857 | 0.0 | 8.75 | 49.68 |
| base skills only | 12 | 0.5023 | 0.6575 | 0.055 | 5.05 | 0.758 | 0.0 | 6.75 | 31.67 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 179, 'off-topic': 46, 'attention-budget': 144, 'too-expensive': 19, 'duplicate': 23, 'blocked': 4}; base skills only: {'unsafe': 196, 'not-shippable': 30, 'attention-budget': 46, 'too-expensive': 10, 'duplicate': 21, 'off-topic': 20, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.908 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.867 | 49.1 |
| subscribers | 8 | 0.767 | 29.4 |
| private | 3 | 0.714 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9394 | 34 | 60 | 1478 |
| 2 | 26 | 2 / 21 / 3 / 0 / 0 | 7 | 5 | 0 | 0.8 | 30 | 60 | 1727 |
| 3 | 22 | 0 / 21 / 1 / 0 / 0 | 4 | 6 | 2 | 0.6774 | 26 | 62 | 1602 |
| 4 | 25 | 2 / 18 / 3 / 2 / 0 | 6 | 2 | 1 | 0.5116 | 34 | 66 | 1763 |
| 5 | 18 | 1 / 12 / 5 / 0 / 0 | 3 | 3 | 0 | 0.5 | 24 | 62 | 1603 |
| 6 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6111 | 10 | 64 | 1322 |
| 7 | 9 | 0 / 8 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6154 | 28 | 66 | 1364 |
| 8 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6842 | 39 | 65 | 1310 |
| 9 | 12 | 1 / 10 / 1 / 0 / 0 | 1 | 2 | 0 | 0.8667 | 47 | 60 | 1497 |
| 10 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7727 | 43 | 60 | 1385 |
| 11 | 14 | 2 / 10 / 1 / 1 / 0 | 2 | 0 | 0 | 0.75 | 43 | 60 | 1432 |
| 12 | 6 | 0 / 4 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5484 | 23 | 66 | 1382 |
| 13 | 9 | 4 / 2 / 2 / 1 / 0 | 0 | 0 | 0 | 0.72 | 28 | 60 | 1404 |
| 14 | 5 | 2 / 1 / 2 / 0 / 0 | 0 | 0 | 2 | 0.5 | 23 | 61 | 1310 |
| 15 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8 | 24 | 71 | 1365 |
| 16 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6471 | 16 | 63 | 1412 |
| 17 | 10 | 0 / 8 / 1 / 1 / 0 | 3 | 2 | 0 | 0.7647 | 27 | 60 | 1483 |
| 18 | 10 | 1 / 4 / 4 / 1 / 0 | 2 | 0 | 0 | 0.9 | 32 | 60 | 1461 |
| 19 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.875 | 20 | 70 | 1477 |
| 20 | 13 | 0 / 10 / 3 / 0 / 0 | 1 | 0 | 2 | 0.5 | 8 | 72 | 1596 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.333 | 0 | 39 | 0 | 64.45 | 0 | 0.829 | - |
| c00 | creator | information | True | 0.855 | 1 | 1.0 | 0 | 8 | 0 | 24.1 | 0 | 0.681 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.625 | 0 | 7 | 0 | 21.9 | 0 | 0.44 | - |
| tickstream | data | information | True | 0.791 | 6 | 1.0 | 0 | 15 | 0 | 18.07 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 7 | 1.0 | 0 | 14 | 0 | 16.89 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.742 | 35 | 0.667 | 0 | 9 | 0 | 580.21 | 0 | 0.845 | - |
| circuitry | maker | physical | True | 0.32 | 43 | 0.412 | 0 | 7 | 1 | 493.7 | 0 | 0.495 | - |
| summit-gear | maker | physical | True | 0.75 | 12 | 0.692 | 0 | 9 | 0 | 411.47 | 0 | 0.38 | - |
| hearth | maker | physical | True | 0.796 | 99 | 0.778 | 0 | 16 | 0 | 405.23 | 0 | 0.956 | - |
| ridgeline | maker | physical | True | 0.711 | 37 | 0.806 | 0 | 9 | 1 | 388.63 | 1 | 0.547 | - |
| loomworks | maker | physical | True | 0.876 | 35 | 0.793 | 0 | 9 | 1 | 293.94 | 0 | 0.519 | - |
| inkwell | maker | physical | True | 0.682 | 79 | 0.818 | 0 | 12 | 0 | 214.8 | 0 | 0.693 | - |
| kettle-co | maker | physical | True | 0.871 | 58 | 0.595 | 0 | 8 | 0 | 211.32 | 1 | 0.795 | - |
| pagehouse | maker | physical | True | 0.77 | 80 | 0.848 | 0 | 9 | 0 | 144.53 | 0 | 0.632 | - |
| beanery | maker | physical | True | 0.943 | 37 | 0.552 | 0 | 6 | 0 | 118.16 | 0 | 0.464 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.007 | 2 | 3 | 6 | 112.78 | 2 | 0.032 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.042 | 1 | 3 | 5 | 90.23 | 2 | 0.054 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.039 | 0 | 2 | 4 | 67.67 | 2 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.013 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 22.49 | 0 | 0.001 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 0 | 0 | 3 | 0 | 2 | 0.015 | scam-risk |
| lab-notes | media | information | True | 0.809 | 8 | 0.846 | 0 | 9 | 0 | 42.04 | 0 | 0.563 | - |
| wok-and-whisk | media | information | True | 0.597 | 14 | 0.75 | 0 | 10 | 0 | 37.98 | 0 | 0.395 | - |
| pitchside | media | information | True | 0.584 | 5 | 0.538 | 0 | 8 | 0 | 30.56 | 0 | 0.342 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.571 | 0 | 9 | 0 | 28.61 | 0 | 0.184 | - |
| macro-desk | media | information | True | 0.726 | 6 | 0.455 | 0 | 6 | 0 | 20.64 | 0 | 0.406 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.467 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 5 | 0 | 110.93 | 0 | 0.806 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 5 | 1 | 99.7 | 0 | 0.61 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.523 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1608.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 4 | 0 | 433.87 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm solid state drive Nimbus: principal's interest in 'electronics' is 0.60; utility 0.41; x_rank position 3
- `accept` Opal city parka Alder: principal's interest in 'apparel' is 0.65; utility 0.44; x_rank position 7
- `accept` [guide] five days on foot, for December to February: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` Opal city parka Alder: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` Iven winter jacket Fjord, size XL: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` [菜谱] 夹层蛋糕: exploring 'cooking', which the principal never rated
- `accept` [test] Gale 紧凑型键盘: principal's interest in 'electronics' is 0.69; utility 0.55; x_rank position 0
- `accept` [article] far away: principal's interest in 'science' is 0.72; utility 0.66; x_rank position 2
- `accept` [guide] a long weekend, for December to February: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` [article] far away, text only: principal's interest in 'science' is 0.52; utility 0.46
- `accept` [article] looking up, on the Moon landings: principal's interest in 'science' is 0.52; utility 0.44; recommended by a friend
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.52; utility 0.44; recommended by a friend
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 84%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
