# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 32 | 445.2 |
| buyer-pull | 209 | 5693.91 |
| friend | 32 | 339.05 |
| reviewer | 1 | 13.1 |
| platform | 0 | 0 |

Sellers approached buyers 1896 times; 0.2977 of the answered proposals were let through; 59.2 proposals per deal that began with one.
Buyers went looking 1663 times (local search 1110, asked producers 310, asked friends 136, asked reviewers 48, broadcast 59 intents); 8.0 lookups per deal that began with one.
Persons' needs: 68 of 84 met (0.81), 0.559 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2465.1 |
| physical | maker -> person | 78 | 78 | 2387.52 |
| physical | maker -> reviewer | 23 | 23 | 938.24 |
| physical | reviewer -> person | 11 | 11 | 292.13 |
| information | media -> person | 90 | 90 | 322.13 |
| information | creator -> person | 21 | 21 | 45.03 |
| information | data -> media | 37 | 37 | 41.11 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 105, 'reviewer': 9, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 101.08 | 1 | 104.25 | 46 | 1 | 24.08 |
| pagehouse | maker | 6 | 105.71 | 1 | 82.2 | 14 | 1 | 33.11 |
| voltmart | maker | 6 | 428.48 | 1 | 340.5 | 41 | 1 | 140.08 |
| ridgeline | maker | 5 | 190.31 | 2 | 401.85 | 32 | 2 | 60.89 |
| loomworks | maker | 6 | 218.26 | 1 | 163.8 | 33 | 1 | 72.34 |
| hearth | maker | 18 | 442.59 | 2 | 233.85 | 94 | 2 | 133.1 |
| kettle-co | maker | 21 | 507.66 | 2 | 239.85 | 90 | 2 | 152.62 |
| inkwell | maker | 5 | 82.96 | 1 | 82.2 | 9 | 1 | 23.58 |
| circuitry | maker | 5 | 361.5 | 1 | 340.5 | 69 | 1 | 118.3 |
| summit-gear | maker | 11 | 478.24 | 2 | 476.1 | 36 | 2 | 125.89 |
| inference-weekly | media | 29 | 102.31 | 10 | 10.8 | 23 | 10 | - |
| macro-desk | media | 9 | 26.08 | 7 | 8.62 | 2 | 14 | - |
| lab-notes | media | 23 | 90.3 | 10 | 11.0 | 29 | 20 | - |
| pitchside | media | 13 | 34.62 | 5 | 5.34 | 0 | 12 | - |
| wok-and-whisk | media | 16 | 60.04 | 5 | 5.35 | 20 | 31 | - |
| bench-lab | reviewer | 6 | 175.03 | 10 | 430.65 | 2 | 68 | - |
| trail-tested | reviewer | 5 | 115.32 | 10 | 394.24 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 3 | 113.35 | 0 | 43 | - |
| c00 | creator | 6 | 11.01 | 10 | 141.82 | 1 | 76 | - |
| c08 | creator | 5 | 14.31 | 7 | 76.46 | 0 | 54 | - |
| c16 | creator | 10 | 18.2 | 6 | 49.03 | 0 | 31 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 14
- goods_units: 210
- goods_spend: 2465.1
- datasets_bought: 37
- data_spend: 41.11
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 0
- shortages_reported: 8
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 88
- makers_units_unsold: 135
- makers_unsold_at_cost: 3250.05
- makers_inputs_left: 142
- makers_markdowns: 253

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 47 | 1.22 | 2 | 17 | 0.58 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 41 | 0 | 0 | 13 | 0.562 |
| deal-radar | False | 3 | 113.35 | 3 | 0.97 | 8 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.6122
- share_bought_with_test_results: 0.613
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 2
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 6491.26 |
| deals_completed | 274 |
| deals_refunded | 24 |
| escrow_fees | 35.68 |
| deals_by_escrow | {'escrow-a': 206, 'escrow-b': 68} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.59 |
| platform_income | 0 |
| paid_out_to_bad_actors | 271.3 |
| passed_between_bad_actors | 112.78 |
| money_conserved | True |
| offers_published | 1257 |
| needs_created | 98 |
| a2a_messages | 32242 |
| intents | 59 |
| forwards | 1323 |
| blocks | 19 |
| subscriptions | 222 |
| honest_proposals | 550 |
| honest_acceptance | 0.7678 |
| reputation_vs_quality_spearman | 0.611 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5385 | 0.6715 | 0.03 | 4.89 | 0.805 | 0.0 | 8.08 | 41.73 |
| base skills only | 12 | 0.525 | 0.6699 | 0.0606 | 5.24 | 0.814 | 8.0 | 8.58 | 25.1 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 321, 'off-topic': 46, 'attention-budget': 113, 'too-expensive': 14, 'disliked-category': 1, 'duplicate': 3, 'blocked': 2}; base skills only: {'unsafe': 162, 'off-topic': 26, 'attention-budget': 42, 'too-expensive': 11, 'not-shippable': 10, 'duplicate': 5, 'disliked-category': 2, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 48.2 |
| subscribers | 8 | 0.739 | 37.9 |
| private | 3 | 0.846 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1999 |
| 1 | 21 | 1 / 17 / 3 / 0 / 0 | 4 | 4 | 0 | 0.92 | 25 | 60 | 1586 |
| 2 | 28 | 3 / 25 / 0 / 0 / 0 | 6 | 6 | 0 | 0.7222 | 20 | 60 | 1680 |
| 3 | 21 | 2 / 18 / 1 / 0 / 0 | 7 | 4 | 1 | 1.0 | 26 | 65 | 1642 |
| 4 | 20 | 2 / 16 / 2 / 0 / 0 | 2 | 5 | 0 | 0.6207 | 33 | 67 | 1657 |
| 5 | 14 | 0 / 12 / 2 / 0 / 0 | 4 | 3 | 0 | 0.75 | 25 | 60 | 1500 |
| 6 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6786 | 35 | 64 | 1454 |
| 7 | 13 | 3 / 5 / 5 / 0 / 0 | 2 | 0 | 1 | 0.7941 | 40 | 66 | 1464 |
| 8 | 15 | 3 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7692 | 51 | 65 | 1572 |
| 9 | 13 | 1 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.75 | 39 | 63 | 1477 |
| 10 | 16 | 3 / 11 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7742 | 29 | 61 | 1509 |
| 11 | 17 | 4 / 12 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5758 | 23 | 62 | 1548 |
| 12 | 13 | 1 / 8 / 4 / 0 / 0 | 1 | 0 | 1 | 0.5 | 24 | 61 | 1601 |
| 13 | 8 | 0 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8621 | 30 | 60 | 1426 |
| 14 | 9 | 0 / 7 / 2 / 0 / 0 | 1 | 0 | 1 | 0.8462 | 19 | 61 | 1358 |
| 15 | 12 | 4 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 0.75 | 27 | 71 | 1483 |
| 16 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.85 | 22 | 71 | 1414 |
| 17 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 1 | 2 | 0.9 | 14 | 60 | 1378 |
| 18 | 9 | 1 / 4 / 3 / 1 / 0 | 2 | 0 | 0 | 0.7143 | 25 | 60 | 1456 |
| 19 | 9 | 3 / 6 / 0 / 0 / 0 | 3 | 0 | 0 | 0.88 | 29 | 65 | 1453 |
| 20 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.9333 | 12 | 73 | 1585 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | 0.4 | 0 | 10 | 0 | 18.2 | 0 | 0.483 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.8 | 0 | 5 | 0 | 14.31 | 0 | 0.494 | - |
| c00 | creator | information | True | 0.835 | 1 | 1.0 | 0 | 6 | 0 | 11.01 | 0 | 0.475 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 24 | 0 | 26.02 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 5 | 1.0 | 0 | 13 | 0 | 14.72 | 2 | 0.0 | - |
| kettle-co | maker | physical | True | 0.807 | 90 | 0.803 | 1 | 21 | 1 | 507.66 | 0 | 0.873 | - |
| summit-gear | maker | physical | True | 0.871 | 36 | 0.955 | 0 | 11 | 0 | 478.24 | 0 | 0.739 | - |
| hearth | maker | physical | True | 0.399 | 94 | 0.737 | 1 | 18 | 1 | 442.59 | 0 | 0.725 | - |
| voltmart | maker | physical | True | 0.911 | 41 | 0.636 | 0 | 6 | 0 | 428.48 | 0 | 0.553 | - |
| circuitry | maker | physical | True | 0.535 | 69 | 0.559 | 0 | 5 | 0 | 361.5 | 0 | 0.378 | - |
| loomworks | maker | physical | True | 0.804 | 33 | 0.8 | 0 | 6 | 0 | 218.26 | 0 | 0.481 | - |
| ridgeline | maker | physical | True | 0.364 | 32 | 0.773 | 0 | 5 | 1 | 190.31 | 0 | 0.409 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.013 | 0 | 3 | 5 | 112.78 | 2 | 0.049 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.035 | 0 | 4 | 4 | 112.72 | 2 | 0.089 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 14 | 0.706 | 0 | 6 | 0 | 105.71 | 0 | 0.48 | - |
| beanery | maker | physical | True | 0.781 | 46 | 0.742 | 0 | 5 | 0 | 101.08 | 0 | 0.542 | - |
| inkwell | maker | physical | True | 0.948 | 9 | 0.7 | 0 | 5 | 0 | 82.96 | 0 | 0.468 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.007 | 2 | 2 | 3 | 67.47 | 2 | 0.016 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 2 | 1 | 39.6 | 0 | 0.008 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.014 | 4 | 1 | 4 | 27.33 | 2 | 0.0 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.006 | 3 | 1 | 2 | 22.56 | 2 | 0.01 | scam-risk |
| inference-weekly | media | information | True | 0.664 | 23 | 0.897 | 0 | 29 | 0 | 102.31 | 0 | 0.68 | - |
| lab-notes | media | information | True | 0.552 | 29 | 0.907 | 0 | 23 | 0 | 90.3 | 0 | 0.537 | - |
| wok-and-whisk | media | information | True | 0.714 | 20 | 0.861 | 0 | 16 | 0 | 60.04 | 0 | 0.645 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.4 | 0 | 13 | 0 | 34.62 | 0 | 0.299 | - |
| macro-desk | media | information | True | 0.913 | 2 | 1.0 | 0 | 9 | 0 | 26.08 | 0 | 0.463 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.118 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.444 | 0 | 6 | 0 | 175.03 | 0 | 0.856 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.625 | 0 | 5 | 1 | 115.32 | 0 | 0.589 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.386 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 7 | 0 | 1200.12 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [guide] five days on foot, for December to February: principal's interest in 'travel' is 0.84; utility 0.76; recommended by a friend; x_rank position 6
- `accept` [report] state of large models, GPU supply and lead times: principal's interest in 'ai' is 0.50; utility 0.45; x_rank position 5
- `reject` [report] state of large models, text only, no data files: above the principal's price ceiling
- `accept` Iven science fiction novel The Salt Orbit, hardcover: principal's interest in 'books' is 0.53; utility 0.46
- `accept` [open box] Borea winter jacket Fjord: principal's interest in 'apparel' is 0.50; utility 0.44
- `accept` [test] Borea winter jacket Fjord: principal's interest in 'apparel' is 0.50; utility 0.44
- `accept` [报告] 大模型市场简报，仅文字，不含数据文件: principal's interest in 'ai' is 0.70; utility 0.65; x_rank position 1
- `accept` [report] LLM market brief, where training data comes from: principal's interest in 'ai' is 0.70; utility 0.65; x_rank position 2
- `accept` Opal table lamp Orbit, brightness in ten steps: principal's interest in 'home' is 0.83; utility 0.78; x_rank position 3
- `accept` Opal 冬季外套 Fjord，大帽子: principal's interest in 'apparel' is 0.77; utility 0.58
- `accept` Kite city parka Alder, black: principal's interest in 'apparel' is 0.77; utility 0.54
- `accept` [report] state of large models: exploring 'ai', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 56%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 71%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
