# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 360.02 |
| buyer-pull | 226 | 6128.77 |
| friend | 21 | 283.21 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1884 times; 0.3193 of the answered proposals were let through; 72.5 proposals per deal that began with one.
Buyers went looking 2020 times (local search 1253, asked producers 427, asked friends 218, asked reviewers 45, broadcast 77 intents); 8.9 lookups per deal that began with one.
Persons' needs: 76 of 108 met (0.704), 0.645 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2786.4 |
| physical | maker -> person | 72 | 72 | 2415.1 |
| physical | maker -> reviewer | 22 | 22 | 858.29 |
| physical | reviewer -> person | 11 | 11 | 286.34 |
| information | media -> person | 57 | 57 | 238.42 |
| information | creator -> person | 47 | 47 | 127.67 |
| information | data -> media | 49 | 49 | 59.78 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 135, 'reviewer': 15, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 24.87 | 1 | 102.75 | 4 | 1 | 9.47 |
| pagehouse | maker | 11 | 172.09 | 1 | 84.15 | 37 | 1 | 43.94 |
| voltmart | maker | 3 | 206.17 | 1 | 352.05 | 14 | 1 | 61.2 |
| ridgeline | maker | 22 | 863.07 | 3 | 579.3 | 115 | 3 | 251.16 |
| loomworks | maker | 5 | 161.49 | 1 | 167.55 | 41 | 1 | 44.73 |
| hearth | maker | 5 | 127.06 | 2 | 242.4 | 13 | 2 | 36.03 |
| kettle-co | maker | 17 | 391.43 | 2 | 242.4 | 45 | 2 | 103.2 |
| inkwell | maker | 6 | 100.72 | 1 | 84.15 | 19 | 1 | 28.12 |
| circuitry | maker | 12 | 772.04 | 2 | 704.1 | 75 | 2 | 199.22 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 5 | 1 | 20.25 |
| inference-weekly | media | 5 | 26.9 | 7 | 9.59 | 4 | 27 | - |
| macro-desk | media | 12 | 52.47 | 9 | 10.05 | 32 | 16 | - |
| lab-notes | media | 6 | 24.74 | 12 | 14.28 | 29 | 26 | - |
| pitchside | media | 15 | 46.07 | 10 | 12.14 | 15 | 19 | - |
| wok-and-whisk | media | 19 | 85.49 | 11 | 13.72 | 38 | 59 | - |
| bench-lab | reviewer | 5 | 147.62 | 11 | 459.02 | 0 | 67 | - |
| trail-tested | reviewer | 6 | 137.24 | 7 | 263.25 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 38 | - |
| c00 | creator | 14 | 22.8 | 8 | 111.68 | 2 | 81 | - |
| c08 | creator | 11 | 38.96 | 3 | 35.1 | 7 | 55 | - |
| c16 | creator | 22 | 64.55 | 5 | 129.64 | 3 | 93 | - |

## Supply chain (derived demand)

- input_orders: 64
- goods_lots: 15
- goods_units: 225
- goods_spend: 2786.4
- datasets_bought: 49
- data_spend: 59.78
- mean_discount_off_list: 0.1787
- quotes_compared_per_order: 2.0
- production_blocked: 27
- production_blocked_makers: 2
- shortages_reported: 27
- input_needs_opened: 68
- orders_by_first_touch: {'buyer-pull': 64}
- makers_units_sold: 83
- makers_units_unsold: 148
- makers_unsold_at_cost: 3688.1
- makers_inputs_left: 150
- makers_markdowns: 260

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 45 | 0 | 0 | 20 | 0.633 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 42 | 0 | 0 | 17 | 0.621 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.458
- share_bought_with_test_results: 0.607
- refunded_need_purchases: 10
- bought_via_reviewer_endorsement: 0
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6772.0 |
| deals_completed | 273 |
| deals_refunded | 32 |
| escrow_fees | 36.45 |
| deals_by_escrow | {'escrow-a': 236, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 3.55 |
| platform_income | 0 |
| paid_out_to_bad_actors | 247.11 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1215 |
| needs_created | 114 |
| a2a_messages | 33074 |
| intents | 77 |
| forwards | 1198 |
| blocks | 22 |
| subscriptions | 210 |
| honest_proposals | 512 |
| honest_acceptance | 0.7386 |
| reputation_vs_quality_spearman | 0.68 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4603 | 0.6173 | 0.0758 | 4.45 | 0.7 | 0.0 | 7.25 | 23.46 |
| base skills only | 12 | 0.4917 | 0.6471 | 0.077 | 5.15 | 0.707 | 0.0 | 8.33 | 30.56 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 252, 'off-topic': 61, 'duplicate': 24, 'attention-budget': 95, 'too-expensive': 20, 'blocked': 6}; base skills only: {'off-topic': 36, 'unsafe': 127, 'not-shippable': 20, 'too-expensive': 8, 'attention-budget': 72, 'duplicate': 14}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.908 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.667 | 53.2 |
| subscribers | 8 | 0.795 | 35.0 |
| private | 3 | 0.6 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 0 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 2 | 60 | 2073 |
| 1 | 22 | 3 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.8611 | 31 | 60 | 1620 |
| 2 | 23 | 4 / 17 / 2 / 0 / 0 | 5 | 6 | 0 | 1.0 | 29 | 61 | 1671 |
| 3 | 18 | 1 / 17 / 0 / 0 / 0 | 4 | 5 | 0 | 0.7308 | 25 | 64 | 1605 |
| 4 | 18 | 1 / 16 / 1 / 0 / 0 | 5 | 2 | 1 | 0.8286 | 30 | 68 | 1672 |
| 5 | 24 | 5 / 18 / 1 / 0 / 0 | 6 | 3 | 1 | 0.5714 | 33 | 60 | 1740 |
| 6 | 15 | 1 / 14 / 0 / 0 / 0 | 5 | 0 | 1 | 0.7419 | 37 | 64 | 1514 |
| 7 | 13 | 1 / 11 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7059 | 26 | 66 | 1543 |
| 8 | 15 | 1 / 13 / 1 / 0 / 0 | 4 | 0 | 1 | 0.7667 | 37 | 65 | 1583 |
| 9 | 20 | 3 / 16 / 1 / 0 / 0 | 1 | 2 | 0 | 0.7234 | 41 | 60 | 1822 |
| 10 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6296 | 30 | 66 | 1552 |
| 11 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8333 | 27 | 63 | 1356 |
| 12 | 9 | 0 / 7 / 2 / 0 / 0 | 2 | 0 | 2 | 0.7692 | 24 | 69 | 1508 |
| 13 | 11 | 0 / 9 / 2 / 0 / 0 | 3 | 0 | 2 | 0.76 | 21 | 60 | 1483 |
| 14 | 12 | 0 / 9 / 3 / 0 / 0 | 1 | 0 | 1 | 0.5455 | 20 | 61 | 1481 |
| 15 | 9 | 1 / 8 / 0 / 0 / 0 | 4 | 0 | 2 | 0.6667 | 11 | 75 | 1423 |
| 16 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.85 | 22 | 64 | 1512 |
| 17 | 5 | 0 / 5 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6667 | 19 | 60 | 1370 |
| 18 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6786 | 22 | 61 | 1490 |
| 19 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 2 | 0.75 | 7 | 79 | 1515 |
| 20 | 11 | 0 / 9 / 2 / 0 / 0 | 4 | 0 | 3 | 0.8333 | 18 | 64 | 1541 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 3 | 1.0 | 0 | 22 | 0 | 64.55 | 0 | 0.582 | - |
| c08 | creator | information | True | 0.806 | 7 | 0.769 | 0 | 11 | 0 | 38.96 | 0 | 0.561 | - |
| c00 | creator | information | True | 0.779 | 2 | 0.4 | 0 | 14 | 0 | 22.8 | 0 | 0.632 | - |
| fieldwire | data | information | True | 0.863 | 8 | 1.0 | 0 | 25 | 0 | 30.41 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.609 | 6 | 1.0 | 0 | 24 | 0 | 28.88 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.535 | 115 | 0.814 | 2 | 22 | 2 | 863.07 | 1 | 0.688 | - |
| circuitry | maker | physical | True | 0.743 | 75 | 0.809 | 0 | 12 | 0 | 772.04 | 0 | 0.863 | - |
| kettle-co | maker | physical | True | 0.329 | 45 | 0.691 | 0 | 17 | 1 | 391.43 | 0 | 0.469 | - |
| voltmart | maker | physical | True | 0.402 | 14 | 0.818 | 0 | 3 | 0 | 206.17 | 1 | 0.337 | - |
| pagehouse | maker | physical | True | 0.739 | 37 | 0.789 | 0 | 11 | 0 | 172.09 | 0 | 0.357 | - |
| loomworks | maker | physical | True | 0.932 | 41 | 0.88 | 0 | 5 | 0 | 161.49 | 1 | 0.453 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.028 | 1 | 5 | 7 | 157.9 | 2 | 0.066 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 266 | 0.043 | 1 | 4 | 5 | 157.89 | 2 | 0.051 | scam-risk |
| hearth | maker | physical | True | 0.472 | 13 | 0.556 | 0 | 5 | 0 | 127.06 | 0 | 0.322 | - |
| inkwell | maker | physical | True | 0.364 | 19 | 0.6 | 0 | 6 | 0 | 100.72 | 1 | 0.176 | - |
| summit-gear | maker | physical | True | 0.811 | 5 | 0.0 | 0 | 1 | 0 | 53.25 | 0 | 0.297 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 42.86 | 0 | 0.002 | - |
| beanery | maker | physical | True | 0.363 | 4 | 0.0 | 0 | 1 | 0 | 24.87 | 3 | 0.071 | - |
| brandz-outlet | maker | physical | False | 0.05 | 263 | 0.013 | 5 | 1 | 6 | 22.56 | 2 | 0.005 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 253 | 0.028 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.0 | 3 | 0 | 4 | 0 | 1 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.79 | 38 | 0.959 | 0 | 19 | 0 | 85.49 | 0 | 0.633 | - |
| macro-desk | media | information | True | 0.829 | 32 | 0.676 | 0 | 12 | 0 | 52.47 | 0 | 0.345 | - |
| pitchside | media | information | True | 0.666 | 15 | 0.682 | 0 | 15 | 0 | 46.07 | 0 | 0.643 | - |
| inference-weekly | media | information | True | 0.768 | 4 | 0.417 | 0 | 5 | 0 | 26.9 | 0 | 0.245 | - |
| lab-notes | media | information | True | 0.766 | 29 | 0.694 | 0 | 6 | 0 | 24.74 | 0 | 0.274 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.306 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.833 | 0 | 5 | 1 | 147.62 | 0 | 0.689 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 6 | 1 | 137.24 | 0 | 0.519 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.397 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 5 | 0 | 1379.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 6 | 0 | 910.57 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen 圆顶帐篷 Alta，5.8 公斤: principal's interest in 'outdoor' is 0.65; utility 0.57; x_rank position 4
- `accept` Opal tent Ridge, for 4 persons: principal's interest in 'outdoor' is 0.65; utility 0.57; x_rank position 12
- `accept` Kite skillet Ember, cast iron, uncoated: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` [plan] road running, for a marathon (42.2 km): principal's interest in 'sports' is 0.74; utility 0.68
- `accept` Opal tent Ridge, for 4 persons: principal's interest in 'outdoor' is 0.72; utility 0.65
- `accept` Dovre 城市派克大衣 Alder: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` [guide] five days on foot, Osaka (Kyoto is not covered): principal's interest in 'travel' is 0.58; utility 0.53; x_rank position 4
- `accept` Faro 固态硬盘 Falcon，全新，两年质保: principal's interest in 'electronics' is 0.58; utility 0.42; x_rank position 5
- `accept` Nord house blend coffee: exploring 'coffee', which the principal never rated (picked by x_rank)
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` [报告] 大模型市场简报，2026 年第一季度: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 5 not reached yet, 1 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 9 not reached yet, 5 open intents, acceptance so far 33%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
