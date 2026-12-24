# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 16 | 349.11 |
| buyer-pull | 219 | 6388.03 |
| friend | 18 | 132.18 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1748 times; 0.2837 of the answered proposals were let through; 109.2 proposals per deal that began with one.
Buyers went looking 1530 times (local search 1081, asked producers 258, asked friends 105, asked reviewers 32, broadcast 54 intents); 7.0 lookups per deal that began with one.
Persons' needs: 80 of 87 met (0.92), 0.625 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2827.8 |
| physical | maker -> person | 79 | 79 | 2517.18 |
| physical | maker -> reviewer | 28 | 28 | 1035.37 |
| physical | reviewer -> person | 8 | 8 | 187.07 |
| information | media -> person | 53 | 53 | 186.51 |
| information | creator -> person | 34 | 34 | 75.54 |
| information | data -> media | 34 | 34 | 39.85 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 93, 'reviewer': 9, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 182.32 | 1 | 100.05 | 33 | 1 | 66.04 |
| pagehouse | maker | 5 | 72.87 | 2 | 161.4 | 22 | 2 | 16.03 |
| voltmart | maker | 3 | 217.14 | 2 | 705.0 | 21 | 2 | 68.64 |
| ridgeline | maker | 20 | 807.46 | 2 | 383.1 | 29 | 2 | 248.67 |
| loomworks | maker | 5 | 178.4 | 1 | 169.5 | 27 | 1 | 54.65 |
| hearth | maker | 17 | 402.89 | 2 | 227.25 | 46 | 2 | 117.69 |
| kettle-co | maker | 14 | 357.96 | 3 | 354.45 | 62 | 3 | 110.11 |
| inkwell | maker | 13 | 233.94 | 2 | 160.95 | 50 | 2 | 81.64 |
| circuitry | maker | 9 | 614.2 | 1 | 352.5 | 42 | 1 | 182.7 |
| summit-gear | maker | 2 | 89.13 | 1 | 213.6 | 22 | 1 | 26.89 |
| inference-weekly | media | 6 | 26.18 | 9 | 10.44 | 14 | 11 | - |
| macro-desk | media | 5 | 19.69 | 6 | 7.02 | 6 | 11 | - |
| lab-notes | media | 10 | 44.56 | 8 | 9.11 | 27 | 17 | - |
| pitchside | media | 13 | 37.21 | 6 | 6.8 | 2 | 15 | - |
| wok-and-whisk | media | 19 | 55.09 | 5 | 6.48 | 15 | 25 | - |
| bench-lab | reviewer | 4 | 80.74 | 11 | 417.05 | 0 | 65 | - |
| trail-tested | reviewer | 4 | 105.23 | 11 | 414.29 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 9 | 18.93 | 6 | 136.45 | 0 | 49 | - |
| c08 | creator | 12 | 23.35 | 8 | 139.96 | 0 | 77 | - |
| c16 | creator | 13 | 32.57 | 9 | 161.56 | 0 | 40 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 17
- goods_units: 255
- goods_spend: 2827.8
- datasets_bought: 34
- data_spend: 39.85
- mean_discount_off_list: 0.1611
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 1
- shortages_reported: 17
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 97
- makers_units_unsold: 148
- makers_unsold_at_cost: 3723.48
- makers_inputs_left: 166
- makers_markdowns: 282

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.05 | 11 | 0.044 | 31 | 0 | 0 | 19 | 0.615 |
| trail-tested | True | 11 | 414.29 | 11 | 0.041 | 32 | 0 | 0 | 17 | 0.611 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.4313
- share_bought_with_test_results: 0.621
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 6869.32 |
| deals_completed | 253 |
| deals_refunded | 28 |
| escrow_fees | 38.18 |
| deals_by_escrow | {'escrow-a': 178, 'escrow-b': 75} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 5.09 |
| platform_income | 0 |
| paid_out_to_bad_actors | 171.07 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1161 |
| needs_created | 95 |
| a2a_messages | 30697 |
| intents | 54 |
| forwards | 906 |
| blocks | 15 |
| subscriptions | 221 |
| honest_proposals | 430 |
| honest_acceptance | 0.7094 |
| reputation_vs_quality_spearman | 0.719 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4714 | 0.6612 | 0.0664 | 4.84 | 0.93 | 0.0 | 7.08 | 36.5 |
| base skills only | 12 | 0.4973 | 0.6804 | 0.0449 | 5.21 | 0.909 | 0.0 | 7.42 | 15.19 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 30, 'unsafe': 202, 'blocked': 8, 'attention-budget': 99, 'too-expensive': 4, 'duplicate': 18}; base skills only: {'off-topic': 43, 'unsafe': 121, 'not-shippable': 23, 'too-expensive': 5, 'attention-budget': 74, 'blocked': 4, 'duplicate': 12, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.936 | 42.5 |
| subscribers | 8 | 0.885 | 37.2 |
| private | 3 | 0.929 | 18.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2046 |
| 1 | 18 | 0 / 18 / 0 / 0 / 0 | 5 | 2 | 0 | 0.75 | 7 | 60 | 1449 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 3 | 6 | 0 | 0.6842 | 6 | 61 | 1573 |
| 3 | 20 | 0 / 20 / 0 / 0 / 0 | 5 | 6 | 1 | 0.7407 | 18 | 63 | 1581 |
| 4 | 23 | 1 / 21 / 1 / 0 / 0 | 5 | 6 | 0 | 0.875 | 21 | 67 | 1689 |
| 5 | 13 | 1 / 8 / 4 / 0 / 0 | 5 | 0 | 0 | 0.84 | 21 | 60 | 1523 |
| 6 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 2 | 1 | 0.8696 | 32 | 60 | 1428 |
| 7 | 19 | 3 / 15 / 1 / 0 / 0 | 6 | 0 | 1 | 0.6471 | 31 | 60 | 1464 |
| 8 | 12 | 0 / 12 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8125 | 19 | 60 | 1399 |
| 9 | 15 | 2 / 13 / 0 / 0 / 0 | 3 | 2 | 2 | 0.75 | 24 | 61 | 1505 |
| 10 | 13 | 0 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7857 | 44 | 64 | 1574 |
| 11 | 17 | 4 / 13 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7429 | 42 | 60 | 1468 |
| 12 | 9 | 0 / 9 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5556 | 26 | 66 | 1335 |
| 13 | 10 | 0 / 8 / 2 / 0 / 0 | 1 | 2 | 0 | 0.8333 | 24 | 60 | 1387 |
| 14 | 4 | 0 / 4 / 0 / 0 / 0 | 2 | 0 | 2 | 0.4231 | 24 | 60 | 1326 |
| 15 | 12 | 0 / 9 / 3 / 0 / 0 | 4 | 0 | 2 | 0.7586 | 33 | 60 | 1378 |
| 16 | 6 | 0 / 4 / 2 / 0 / 0 | 1 | 0 | 0 | 0.625 | 18 | 68 | 1307 |
| 17 | 10 | 0 / 8 / 2 / 0 / 0 | 0 | 2 | 0 | 0.7619 | 14 | 60 | 1417 |
| 18 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4545 | 6 | 60 | 1274 |
| 19 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.3333 | 8 | 68 | 1266 |
| 20 | 1 | 0 / 1 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5 | 8 | 72 | 1308 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.143 | 0 | 13 | 0 | 32.57 | 0 | 0.585 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.4 | 0 | 12 | 0 | 23.35 | 0 | 0.579 | - |
| c00 | creator | information | True | 0.567 | 0 | 1.0 | 0 | 9 | 0 | 18.93 | 0 | 0.485 | - |
| tickstream | data | information | True | 0.933 | 5 | 1.0 | 0 | 23 | 0 | 25.22 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 7 | 1.0 | 0 | 11 | 0 | 14.29 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 29 | 0.839 | 0 | 20 | 1 | 807.46 | 2 | 0.657 | - |
| circuitry | maker | physical | True | 0.756 | 42 | 0.788 | 0 | 9 | 0 | 614.2 | 0 | 0.917 | - |
| hearth | maker | physical | True | 0.674 | 46 | 0.756 | 0 | 17 | 0 | 402.89 | 1 | 0.734 | - |
| kettle-co | maker | physical | True | 0.514 | 62 | 0.75 | 0 | 14 | 1 | 357.96 | 0 | 0.511 | - |
| inkwell | maker | physical | True | 0.345 | 50 | 0.806 | 1 | 13 | 1 | 233.94 | 0 | 0.537 | - |
| voltmart | maker | physical | True | 0.773 | 21 | 0.593 | 0 | 3 | 0 | 217.14 | 3 | 0.583 | - |
| beanery | maker | physical | True | 0.775 | 33 | 0.958 | 0 | 8 | 0 | 182.32 | 0 | 0.487 | - |
| loomworks | maker | physical | True | 0.409 | 27 | 0.737 | 0 | 5 | 1 | 178.4 | 1 | 0.262 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.055 | 0 | 4 | 4 | 155.87 | 2 | 0.109 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.022 | 0 | 3 | 5 | 90.16 | 2 | 0.06 | scam-risk |
| summit-gear | maker | physical | True | 0.469 | 22 | 0.8 | 0 | 2 | 0 | 89.13 | 1 | 0.127 | - |
| pagehouse | maker | physical | True | 0.59 | 22 | 0.435 | 0 | 5 | 0 | 72.87 | 3 | 0.377 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.048 | 0 | 2 | 4 | 67.67 | 2 | 0.035 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 252 | 0.0 | 2 | 1 | 2 | 45.11 | 1 | 0.008 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 14.21 | 0 | 0.02 | - |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.787 | 15 | 0.625 | 0 | 19 | 0 | 55.09 | 0 | 0.748 | - |
| lab-notes | media | information | True | 0.808 | 27 | 0.667 | 0 | 10 | 0 | 44.56 | 0 | 0.609 | - |
| pitchside | media | information | True | 0.937 | 2 | 0.545 | 0 | 13 | 0 | 37.21 | 0 | 0.354 | - |
| inference-weekly | media | information | True | 0.64 | 14 | 0.714 | 0 | 6 | 0 | 26.18 | 0 | 0.338 | - |
| macro-desk | media | information | True | 0.628 | 6 | 1.0 | 0 | 5 | 0 | 19.69 | 0 | 0.246 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.476 | 0 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.438 | 0 | 4 | 1 | 105.23 | 0 | 0.456 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.25 | 0 | 4 | 1 | 80.74 | 0 | 0.654 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.505 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 919.23 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl city parka Alder, black: principal's interest in 'apparel' is 0.71; utility 0.52; x_rank position 4
- `accept` Hollis city parka Alder, black: principal's interest in 'apparel' is 0.71; utility 0.52; x_rank position 13
- `accept` [test] Iven Yirgacheffe coffee: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.77; utility 0.72
- `accept` Hollis city parka Alder, black: principal's interest in 'apparel' is 0.64; utility 0.48
- `accept` Marl city parka Alder, black: principal's interest in 'apparel' is 0.64; utility 0.48
- `accept` [recipe] festive cake, no nuts: principal's interest in 'cooking' is 0.84; utility 0.77; x_rank position 1
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.84; utility 0.77; x_rank position 2
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.84; utility 0.79; x_rank position 3
- `accept` [简报] 央行动向: principal's interest in 'markets' is 0.72; utility 0.67
- `accept` [note] central banks, for the coming week: principal's interest in 'markets' is 0.72; utility 0.67
- `accept` Marl SF novel Nine Quiet Suns: principal's interest in 'books' is 0.71; utility 0.64; recommended by a friend
- `produce` coffee: 4 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 82%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
