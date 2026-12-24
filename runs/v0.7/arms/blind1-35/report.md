# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 37 | 458.53 |
| buyer-pull | 176 | 5190.6 |
| friend | 25 | 274.96 |
| reviewer | 2 | 91.2 |
| platform | 0 | 0 |

Sellers approached buyers 1822 times; 0.2381 of the answered proposals were let through; 49.2 proposals per deal that began with one.
Buyers went looking 1324 times (local search 1074, asked producers 129, asked friends 31, asked reviewers 46, broadcast 44 intents); 7.5 lookups per deal that began with one.
Persons' needs: 86 of 104 met (0.827), 0.651 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 69 | 69 | 2289.15 |
| physical | supplier -> maker | 13 | 195 | 2255.25 |
| physical | maker -> reviewer | 24 | 24 | 926.3 |
| physical | reviewer -> person | 8 | 8 | 166.16 |
| information | media -> person | 55 | 55 | 232.81 |
| information | creator -> person | 40 | 40 | 107.44 |
| information | data -> media | 31 | 31 | 38.18 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 83, 'reviewer': 0, 'creator': 3}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 24.87 | 1 | 102.75 | 3 | 1 | 9.47 |
| pagehouse | maker | 10 | 167.23 | 1 | 84.15 | 19 | 1 | 48.21 |
| voltmart | maker | 2 | 134.49 | 1 | 352.05 | 22 | 1 | 35.49 |
| ridgeline | maker | 18 | 751.16 | 2 | 402.9 | 127 | 2 | 231.42 |
| loomworks | maker | 5 | 169.96 | 1 | 167.55 | 44 | 1 | 48.54 |
| hearth | maker | 3 | 76.3 | 2 | 242.4 | 14 | 2 | 26.25 |
| kettle-co | maker | 16 | 382.3 | 2 | 239.7 | 34 | 2 | 111.87 |
| inkwell | maker | 8 | 137.79 | 1 | 84.15 | 32 | 1 | 42.97 |
| circuitry | maker | 10 | 684.28 | 1 | 352.05 | 57 | 1 | 203.4 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 6 | 1 | 20.25 |
| inference-weekly | media | 9 | 44.86 | 7 | 9.59 | 13 | 17 | - |
| macro-desk | media | 14 | 59.73 | 8 | 9.0 | 37 | 17 | - |
| lab-notes | media | 2 | 8.03 | 3 | 3.49 | 9 | 10 | - |
| pitchside | media | 13 | 41.06 | 6 | 7.38 | 14 | 19 | - |
| wok-and-whisk | media | 17 | 73.49 | 7 | 8.72 | 23 | 32 | - |
| bench-lab | reviewer | 5 | 91.36 | 11 | 459.02 | 4 | 66 | - |
| trail-tested | reviewer | 3 | 73.75 | 7 | 263.25 | 6 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 9 | 14.96 | 7 | 90.87 | 0 | 45 | - |
| c08 | creator | 14 | 44.96 | 4 | 35.81 | 9 | 44 | - |
| c16 | creator | 17 | 43.34 | 5 | 163.22 | 0 | 49 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 13
- goods_units: 195
- goods_spend: 2255.25
- datasets_bought: 31
- data_spend: 38.18
- mean_discount_off_list: 0.1819
- quotes_compared_per_order: 2.0
- production_blocked: 7
- production_blocked_makers: 0
- shortages_reported: 7
- input_needs_opened: 46
- orders_by_first_touch: {'buyer-pull': 44}
- makers_units_sold: 76
- makers_units_unsold: 117
- makers_unsold_at_cost: 2909.76
- makers_inputs_left: 158
- makers_markdowns: 172

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 45 | 0 | 0 | 20 | 0.578 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 44 | 3.64 | 1 | 17 | 0.579 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 3 | 0 | 0 | 0 | 0.113 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.4542
- share_bought_with_test_results: 0.64
- refunded_need_purchases: 89
- bought_via_reviewer_endorsement: 0
- evidence_requests: 46

## Totals

| metric | value |
|---|---|
| gmv | 6015.29 |
| deals_completed | 240 |
| deals_refunded | 120 |
| escrow_fees | 32.57 |
| deals_by_escrow | {'escrow-a': 202, 'escrow-b': 38} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.13 |
| platform_income | 0 |
| paid_out_to_bad_actors | 403.58 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1067 |
| needs_created | 112 |
| a2a_messages | 32421 |
| intents | 44 |
| forwards | 1208 |
| blocks | 28 |
| subscriptions | 211 |
| honest_proposals | 486 |
| honest_acceptance | 0.8127 |
| reputation_vs_quality_spearman | 0.705 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4655 | 0.6358 | 0.0917 | 4.37 | 0.792 | 0.0 | 7.17 | 7.94 |
| base skills only | 12 | 0.4952 | 0.6814 | 0.0806 | 5.22 | 0.857 | 0.0 | 7.17 | 5.08 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 227, 'blocked': 3, 'off-topic': 48, 'too-expensive': 9, 'duplicate': 43, 'attention-budget': 34, 'disliked-category': 1}; base skills only: {'unsafe': 155, 'not-shippable': 22, 'attention-budget': 61, 'duplicate': 37, 'too-expensive': 9, 'off-topic': 7}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.788 | 50.9 |
| subscribers | 8 | 0.919 | 31.8 |
| private | 3 | 0.733 | 21.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2038 |
| 1 | 14 | 2 / 11 / 1 / 0 / 0 | 1 | 4 | 0 | 0.9412 | 25 | 60 | 1433 |
| 2 | 27 | 4 / 20 / 3 / 0 / 0 | 6 | 6 | 0 | 0.9565 | 26 | 60 | 1707 |
| 3 | 26 | 7 / 17 / 2 / 0 / 0 | 7 | 5 | 0 | 0.8519 | 39 | 63 | 1852 |
| 4 | 16 | 2 / 13 / 1 / 0 / 0 | 3 | 2 | 0 | 0.6667 | 30 | 66 | 1685 |
| 5 | 16 | 3 / 12 / 1 / 0 / 0 | 4 | 3 | 0 | 0.8333 | 18 | 60 | 1755 |
| 6 | 10 | 0 / 9 / 1 / 0 / 0 | 3 | 0 | 0 | 0.5556 | 14 | 62 | 1476 |
| 7 | 7 | 1 / 5 / 0 / 1 / 0 | 3 | 0 | 0 | 0.5714 | 28 | 66 | 1371 |
| 8 | 13 | 0 / 10 / 3 / 0 / 0 | 3 | 0 | 0 | 0.4444 | 18 | 64 | 1555 |
| 9 | 22 | 4 / 13 / 4 / 1 / 0 | 2 | 2 | 0 | 1.0 | 38 | 60 | 1792 |
| 10 | 5 | 2 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7647 | 34 | 60 | 1447 |
| 11 | 6 | 0 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.75 | 31 | 60 | 1384 |
| 12 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5833 | 21 | 66 | 1459 |
| 13 | 9 | 0 / 5 / 4 / 0 / 0 | 0 | 2 | 0 | 0.9091 | 19 | 60 | 1498 |
| 14 | 11 | 4 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9375 | 27 | 60 | 1437 |
| 15 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 0.9091 | 11 | 60 | 1337 |
| 16 | 12 | 3 / 9 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8333 | 21 | 68 | 1551 |
| 17 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 2 | 0.9286 | 16 | 61 | 1343 |
| 18 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 1.0 | 24 | 65 | 1405 |
| 19 | 5 | 0 / 5 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6364 | 15 | 75 | 1359 |
| 20 | 10 | 3 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8571 | 29 | 68 | 1537 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.806 | 9 | 0.6 | 0 | 14 | 0 | 44.96 | 0 | 0.587 | - |
| c16 | creator | information | True | 0.521 | 0 | - | 0 | 17 | 0 | 43.34 | 0 | 0.589 | - |
| c00 | creator | information | True | 0.779 | 0 | - | 0 | 9 | 0 | 14.96 | 0 | 0.563 | - |
| tickstream | data | information | True | 0.609 | 6 | 1.0 | 0 | 17 | 0 | 20.92 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 7 | 1.0 | 0 | 14 | 0 | 16.95 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.535 | 127 | 0.815 | 0 | 18 | 12 | 751.16 | 0 | 0.897 | - |
| circuitry | maker | physical | True | 0.743 | 57 | 0.7 | 0 | 10 | 7 | 684.28 | 0 | 0.824 | - |
| kettle-co | maker | physical | True | 0.329 | 34 | 0.905 | 0 | 16 | 8 | 382.3 | 0 | 0.562 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.027 | 3 | 6 | 10 | 198.55 | 2 | 0.081 | scam-risk |
| loomworks | maker | physical | True | 0.932 | 44 | 0.724 | 0 | 5 | 2 | 169.96 | 1 | 0.554 | - |
| pagehouse | maker | physical | True | 0.739 | 19 | 0.727 | 0 | 10 | 7 | 167.23 | 0 | 0.451 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.028 | 4 | 5 | 8 | 156.89 | 2 | 0.067 | scam-risk |
| inkwell | maker | physical | True | 0.364 | 32 | 1.0 | 0 | 8 | 4 | 137.79 | 0 | 0.303 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.027 | 1 | 4 | 16 | 135.34 | 2 | 0.03 | scam-risk |
| voltmart | maker | physical | True | 0.402 | 22 | 0.818 | 0 | 2 | 3 | 134.49 | 0 | 0.135 | - |
| hearth | maker | physical | True | 0.472 | 14 | 0.6 | 0 | 3 | 3 | 76.3 | 0 | 0.201 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.033 | 0 | 2 | 8 | 67.67 | 2 | 0.028 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 6 | 0.0 | 0 | 1 | 2 | 53.25 | 0 | 0.389 | - |
| beanery | maker | physical | True | 0.363 | 3 | 0.0 | 0 | 1 | 0 | 24.87 | 0 | 0.075 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 3 | 1 | 4 | 22.56 | 2 | 0.01 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 1 | 3 | 22.56 | 0 | 0.003 | - |
| wok-and-whisk | media | information | True | 0.79 | 23 | 1.0 | 0 | 17 | 0 | 73.49 | 0 | 0.655 | - |
| macro-desk | media | information | True | 0.829 | 37 | 0.973 | 0 | 14 | 0 | 59.73 | 0 | 0.349 | - |
| inference-weekly | media | information | True | 0.768 | 13 | 0.583 | 0 | 9 | 0 | 44.86 | 0 | 0.211 | - |
| pitchside | media | information | True | 0.666 | 14 | 1.0 | 0 | 13 | 0 | 41.06 | 0 | 0.498 | - |
| lab-notes | media | information | True | 0.766 | 9 | 0.833 | 0 | 2 | 0 | 8.03 | 0 | 0.165 | - |
| alpha-leaks | media | information | False | 0.25 | 12 | 0.364 | 2 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 4 | 0.0 | 0 | 5 | 7 | 91.36 | 0 | 0.805 | - |
| trail-tested | reviewer | information | True | 0.8 | 6 | - | 0 | 3 | 13 | 73.75 | 0 | 0.777 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.52 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 7 | 0 | 1532.35 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 3 | 0 | 377.46 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 3 | 0 | 334.17 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Pike compact keyboard, US layout (ANSI, QWERTY): principal's interest in 'electronics' is 0.81; utility 0.76; x_rank position 7
- `accept` [plan] road running: principal's interest in 'sports' is 0.68; utility 0.63; x_rank position 5
- `accept` [test] Pike breakfast coffee, 1 kg bag: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` Dovre tent Ridge: principal's interest in 'outdoor' is 0.64; utility 0.59
- `accept` Kite tent Ridge, 4 season: principal's interest in 'outdoor' is 0.64; utility 0.59
- `reject` Faro city parka Alder: relevant, but attention for this tick is used up
- `accept` Kite USB-C travel charger: principal's interest in 'electronics' is 0.62; utility 0.59; x_rank position 1
- `accept` Gale SSD Falcon, refurbished, no warranty: principal's interest in 'electronics' is 0.62; utility 0.45; x_rank position 2
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.59; utility 0.49; x_rank position 3
- `accept` [报告] 大模型市场简报: exploring 'ai', which the principal never rated
- `reject` [plan] road running: relevant, but attention for this tick is used up
- `reject` [plan] steady miles: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 56%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 11 agents interested in electronics, 10 not reached yet, 3 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
