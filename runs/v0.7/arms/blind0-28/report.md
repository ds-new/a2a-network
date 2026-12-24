# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 30 | 598.4 |
| buyer-pull | 202 | 4428.32 |
| friend | 28 | 190.75 |
| reviewer | 4 | 97.48 |
| platform | 0 | 0 |

Sellers approached buyers 1833 times; 0.2205 of the answered proposals were let through; 61.1 proposals per deal that began with one.
Buyers went looking 1298 times (local search 1076, asked producers 124, asked friends 14, asked reviewers 44, broadcast 40 intents); 6.4 lookups per deal that began with one.
Persons' needs: 61 of 88 met (0.693), 0.721 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2342.85 |
| physical | maker -> person | 58 | 58 | 1771.44 |
| physical | maker -> reviewer | 16 | 16 | 625.54 |
| physical | reviewer -> person | 5 | 5 | 137.03 |
| information | media -> person | 55 | 55 | 216.52 |
| information | creator -> person | 78 | 78 | 175.89 |
| information | data -> media | 37 | 37 | 45.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 53, 'reviewer': 1, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 124.03 | 1 | 100.95 | 21 | 1 | 31.63 |
| pagehouse | maker | 7 | 126.23 | 1 | 82.8 | 53 | 1 | 41.53 |
| voltmart | maker | 2 | 137.57 | 1 | 324.45 | 40 | 1 | 38.57 |
| ridgeline | maker | 6 | 222.36 | 2 | 382.8 | 35 | 2 | 68.19 |
| loomworks | maker | 6 | 206.95 | 1 | 163.8 | 29 | 1 | 61.03 |
| hearth | maker | 4 | 95.65 | 2 | 226.5 | 69 | 2 | 34.05 |
| kettle-co | maker | 11 | 266.1 | 3 | 352.5 | 69 | 3 | 66.25 |
| inkwell | maker | 14 | 242.35 | 2 | 165.6 | 52 | 2 | 79.43 |
| circuitry | maker | 8 | 540.21 | 1 | 324.45 | 49 | 1 | 154.95 |
| summit-gear | maker | 5 | 257.45 | 1 | 219 | 12 | 1 | 92.45 |
| inference-weekly | media | 9 | 28.93 | 5 | 6.0 | 0 | 24 | - |
| macro-desk | media | 9 | 32.15 | 6 | 7.98 | 6 | 6 | - |
| lab-notes | media | 11 | 49.92 | 11 | 13.62 | 32 | 18 | - |
| pitchside | media | 16 | 61.45 | 8 | 9.56 | 9 | 13 | - |
| wok-and-whisk | media | 10 | 39.78 | 7 | 8.52 | 7 | 35 | - |
| bench-lab | reviewer | 0 | 0 | 6 | 241.66 | 4 | 66 | - |
| trail-tested | reviewer | 5 | 136.22 | 10 | 383.88 | 5 | 70 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 15 | 45.42 | 10 | 75.84 | 0 | 43 | - |
| c08 | creator | 48 | 79.48 | 5 | 125.11 | 0 | 39 | - |
| c16 | creator | 15 | 46.63 | 7 | 59.09 | 0 | 42 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 15
- goods_units: 225
- goods_spend: 2342.85
- datasets_bought: 37
- data_spend: 45.68
- mean_discount_off_list: 0.1535
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 0
- shortages_reported: 8
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 74
- makers_units_unsold: 126
- makers_unsold_at_cost: 3146.59
- makers_inputs_left: 181
- makers_markdowns: 216

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 6 | 241.66 | 6 | 0.031 | 35 | 0.98 | 1 | 21 | 0.536 |
| trail-tested | True | 10 | 383.88 | 10 | 0.033 | 44 | 1.18 | 2 | 18 | 0.465 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 17
- mean_true_quality_bought: 0.6564
- share_bought_with_test_results: 0.647
- refunded_need_purchases: 48
- bought_via_reviewer_endorsement: 3
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 5314.95 |
| deals_completed | 264 |
| deals_refunded | 64 |
| escrow_fees | 29.44 |
| deals_by_escrow | {'escrow-a': 184, 'escrow-b': 80} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.82 |
| platform_income | 0 |
| paid_out_to_bad_actors | 159.39 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1126 |
| needs_created | 96 |
| a2a_messages | 31138 |
| intents | 40 |
| forwards | 1083 |
| blocks | 24 |
| subscriptions | 188 |
| honest_proposals | 501 |
| honest_acceptance | 0.6667 |
| reputation_vs_quality_spearman | 0.636 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5045 | 0.6581 | 0.0416 | 4.48 | 0.804 | 0.0 | 9.42 | 30.18 |
| base skills only | 12 | 0.4795 | 0.6363 | 0.0699 | 4.48 | 0.541 | 0.0 | 6.92 | 27.4 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 580, 'off-topic': 45, 'too-expensive': 6, 'attention-budget': 21, 'duplicate': 2, 'low-trust': 17}; base skills only: {'unsafe': 425, 'not-shippable': 21, 'off-topic': 7, 'attention-budget': 5, 'blocked': 1, 'duplicate': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.841 | 50.9 |
| subscribers | 8 | 0.583 | 28.4 |
| private | 3 | 0.375 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2020 |
| 1 | 17 | 4 / 13 / 0 / 0 / 0 | 2 | 4 | 0 | 0.9565 | 34 | 60 | 1504 |
| 2 | 20 | 2 / 18 / 0 / 0 / 0 | 9 | 3 | 0 | 0.6667 | 29 | 60 | 1589 |
| 3 | 15 | 2 / 12 / 1 / 0 / 0 | 2 | 6 | 0 | 0.6842 | 15 | 62 | 1419 |
| 4 | 15 | 1 / 10 / 3 / 1 / 0 | 4 | 2 | 0 | 0.4815 | 35 | 64 | 1584 |
| 5 | 15 | 3 / 12 / 0 / 0 / 0 | 2 | 1 | 0 | 0.6667 | 31 | 60 | 1444 |
| 6 | 15 | 2 / 12 / 1 / 0 / 0 | 3 | 0 | 0 | 0.4348 | 29 | 62 | 1441 |
| 7 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5238 | 28 | 64 | 1415 |
| 8 | 13 | 4 / 9 / 0 / 0 / 0 | 3 | 0 | 0 | 0.6071 | 46 | 63 | 1556 |
| 9 | 17 | 0 / 17 / 0 / 0 / 0 | 3 | 0 | 0 | 0.5 | 40 | 60 | 1489 |
| 10 | 16 | 1 / 14 / 1 / 0 / 0 | 2 | 0 | 2 | 0.6667 | 33 | 63 | 1423 |
| 11 | 10 | 2 / 3 / 4 / 1 / 0 | 0 | 0 | 1 | 0.5714 | 26 | 69 | 1399 |
| 12 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7143 | 28 | 64 | 1450 |
| 13 | 12 | 1 / 9 / 1 / 1 / 0 | 3 | 0 | 1 | 0.7778 | 19 | 60 | 1404 |
| 14 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8333 | 21 | 60 | 1315 |
| 15 | 17 | 2 / 12 / 2 / 1 / 0 | 2 | 0 | 0 | 0.5625 | 17 | 72 | 1459 |
| 16 | 7 | 1 / 6 / 0 / 0 / 0 | 4 | 0 | 2 | 1.0 | 21 | 63 | 1462 |
| 17 | 15 | 1 / 11 / 3 / 0 / 0 | 3 | 0 | 0 | 1.0 | 6 | 60 | 1366 |
| 18 | 7 | 0 / 4 / 3 / 0 / 0 | 0 | 0 | 0 | 1.0 | 3 | 60 | 1294 |
| 19 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7273 | 18 | 75 | 1500 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 1.0 | 16 | 68 | 1605 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 0 | - | 0 | 48 | 0 | 79.48 | 0 | 0.828 | - |
| c16 | creator | information | True | 0.51 | 0 | - | 0 | 15 | 0 | 46.63 | 0 | 0.495 | - |
| c00 | creator | information | True | 0.855 | 0 | - | 0 | 15 | 0 | 45.42 | 0 | 0.644 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 19 | 0 | 23.27 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 18 | 0 | 22.04 | 2 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 49 | 0.528 | 0 | 8 | 5 | 540.21 | 0 | 0.217 | scam-risk |
| kettle-co | maker | physical | True | 0.871 | 69 | 0.857 | 0 | 11 | 3 | 266.1 | 2 | 0.571 | - |
| summit-gear | maker | physical | True | 0.75 | 12 | 0.727 | 0 | 5 | 3 | 257.45 | 0 | 0.216 | - |
| inkwell | maker | physical | True | 0.682 | 52 | 0.906 | 0 | 14 | 3 | 242.35 | 0 | 0.506 | - |
| ridgeline | maker | physical | True | 0.711 | 35 | 0.679 | 0 | 6 | 3 | 222.36 | 0 | 0.24 | scam-risk |
| loomworks | maker | physical | True | 0.876 | 29 | 0.842 | 0 | 6 | 2 | 206.95 | 0 | 0.35 | - |
| voltmart | maker | physical | True | 0.742 | 40 | 0.214 | 0 | 2 | 3 | 137.57 | 0 | 0.077 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 53 | 0.897 | 0 | 7 | 5 | 126.23 | 0 | 0.338 | scam-risk |
| beanery | maker | physical | True | 0.943 | 21 | 0.929 | 0 | 6 | 2 | 124.03 | 0 | 0.356 | - |
| hearth | maker | physical | True | 0.796 | 69 | 0.074 | 1 | 4 | 2 | 95.65 | 0 | 0.221 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.007 | 2 | 1 | 3 | 45.11 | 2 | 0.011 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.007 | 0 | 1 | 4 | 42.36 | 2 | 0.047 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.022 | 2 | 1 | 5 | 26.01 | 2 | 0.011 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.022 | 2 | 1 | 5 | 22.49 | 1 | 0.006 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.0 | 2 | 1 | 2 | 21.36 | 2 | 0.024 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 6 | 0 | 0 | 0.006 | - |
| pitchside | media | information | True | 0.584 | 9 | 1.0 | 0 | 16 | 0 | 61.45 | 0 | 0.502 | - |
| lab-notes | media | information | True | 0.809 | 32 | 1.0 | 0 | 11 | 0 | 49.92 | 0 | 0.595 | - |
| wok-and-whisk | media | information | True | 0.597 | 7 | 1.0 | 0 | 10 | 0 | 39.78 | 0 | 0.599 | - |
| macro-desk | media | information | True | 0.726 | 6 | 1.0 | 0 | 9 | 0 | 32.15 | 0 | 0.359 | - |
| inference-weekly | media | information | True | 0.556 | 0 | - | 0 | 9 | 0 | 28.93 | 0 | 0.278 | - |
| alpha-leaks | media | information | False | 0.25 | 3 | 0.667 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 5 | 1.0 | 0 | 5 | 3 | 136.22 | 0 | 0.33 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 4 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 7 | 0 | 1507.89 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 5 | 0 | 576.11 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 3 | 0 | 247.17 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.45; utility 0.41; x_rank position 6
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.45; utility 0.43; x_rank position 7
- `accept` [攻略] 五日步行，带十岁以下孩子: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` Kite 冬季外套 Fjord，藏青色: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` Pike city parka Alder, filled with goose down: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` Aster dome tent Alta, 4 season: exploring 'outdoor', which the principal never rated
- `accept` [article] far away: principal's interest in 'science' is 0.64; utility 0.59; x_rank position 1
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.68; utility 0.66; x_rank position 3
- `accept` Marl 固态硬盘 Nimbus，2TB: principal's interest in 'electronics' is 0.70; utility 0.51; x_rank position 2
- `accept` [article] looking up: principal's interest in 'science' is 0.53; utility 0.52; recommended by a friend
- `accept` [article] looking up: principal's interest in 'science' is 0.53; utility 0.49
- `accept` [report] LLM market brief, raw data as CSV included: exploring 'ai', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 80%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 83%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 2 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
