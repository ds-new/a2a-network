# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 827.15 |
| buyer-pull | 190 | 5336.01 |
| friend | 21 | 200.0 |
| reviewer | 2 | 32.8 |
| platform | 0 | 0 |

Sellers approached buyers 1990 times; 0.2954 of the answered proposals were let through; 49.8 proposals per deal that began with one.
Buyers went looking 1243 times (local search 1041, asked producers 97, asked friends 27, asked reviewers 44, broadcast 34 intents); 6.5 lookups per deal that began with one.
Persons' needs: 74 of 95 met (0.779), 0.608 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 78 | 78 | 2585.21 |
| physical | supplier -> maker | 14 | 210 | 2316.45 |
| physical | maker -> reviewer | 24 | 24 | 957.95 |
| physical | reviewer -> person | 8 | 8 | 207.7 |
| information | media -> person | 43 | 43 | 171.78 |
| information | creator -> person | 52 | 52 | 115.39 |
| information | data -> media | 34 | 34 | 41.48 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 85, 'reviewer': 4, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 104.35 | 1 | 105.15 | 33 | 1 | 27.35 |
| pagehouse | maker | 10 | 170.1 | 1 | 78.6 | 32 | 1 | 51.82 |
| voltmart | maker | 2 | 162.42 | 1 | 326.55 | 32 | 1 | 63.42 |
| ridgeline | maker | 8 | 348.75 | 2 | 386.55 | 106 | 2 | 126.0 |
| loomworks | maker | 19 | 648.27 | 2 | 332.4 | 89 | 2 | 204.64 |
| hearth | maker | 14 | 358.77 | 2 | 233.4 | 70 | 2 | 116.27 |
| kettle-co | maker | 9 | 213.18 | 2 | 233.4 | 34 | 2 | 69.66 |
| inkwell | maker | 8 | 127.11 | 1 | 78.6 | 35 | 1 | 30.31 |
| circuitry | maker | 10 | 706.23 | 1 | 326.55 | 78 | 1 | 226.92 |
| summit-gear | maker | 6 | 272.28 | 1 | 215.25 | 31 | 1 | 81.58 |
| inference-weekly | media | 10 | 50.14 | 4 | 4.92 | 18 | 10 | - |
| macro-desk | media | 11 | 38.94 | 8 | 9.97 | 12 | 14 | - |
| lab-notes | media | 3 | 13.1 | 10 | 12.43 | 26 | 15 | - |
| pitchside | media | 10 | 34.04 | 7 | 7.76 | 33 | 12 | - |
| wok-and-whisk | media | 9 | 32.79 | 5 | 6.4 | 14 | 12 | - |
| bench-lab | reviewer | 4 | 103.54 | 9 | 343.56 | 6 | 64 | - |
| trail-tested | reviewer | 4 | 102.82 | 11 | 478.37 | 6 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 8 | 19.31 | 4 | 151.4 | 0 | 34 | - |
| c08 | creator | 27 | 56.06 | 7 | 216.07 | 0 | 49 | - |
| c16 | creator | 17 | 36.91 | 10 | 124.46 | 0 | 48 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 14
- goods_units: 210
- goods_spend: 2316.45
- datasets_bought: 34
- data_spend: 41.48
- mean_discount_off_list: 0.1598
- quotes_compared_per_order: 2.0
- production_blocked: 9
- production_blocked_makers: 0
- shortages_reported: 9
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 93
- makers_units_unsold: 125
- makers_unsold_at_cost: 2996.15
- makers_inputs_left: 148
- makers_markdowns: 189

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.56 | 9 | 0.03 | 44 | 1.64 | 2 | 19 | 0.592 |
| trail-tested | True | 11 | 478.37 | 11 | 0.035 | 43 | 0 | 0 | 14 | 0.561 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 18
- mean_true_quality_bought: 0.548
- share_bought_with_test_results: 0.611
- refunded_need_purchases: 118
- bought_via_reviewer_endorsement: 2
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 6395.96 |
| deals_completed | 253 |
| deals_refunded | 143 |
| escrow_fees | 35.93 |
| deals_by_escrow | {'escrow-a': 176, 'escrow-b': 77} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.88 |
| platform_income | 0 |
| paid_out_to_bad_actors | 270.19 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1274 |
| needs_created | 105 |
| a2a_messages | 32749 |
| intents | 34 |
| forwards | 1065 |
| blocks | 23 |
| subscriptions | 229 |
| honest_proposals | 663 |
| honest_acceptance | 0.8363 |
| reputation_vs_quality_spearman | 0.495 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4822 | 0.6495 | 0.048 | 4.55 | 0.619 | 0.0 | 7.08 | 8.69 |
| base skills only | 12 | 0.4627 | 0.6485 | 0.0605 | 5.32 | 0.906 | 0.0 | 8.0 | 19.17 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 193, 'off-topic': 44, 'attention-budget': 62, 'too-expensive': 10, 'duplicate': 23, 'disliked-category': 1, 'blocked': 1}; base skills only: {'unsafe': 215, 'off-topic': 6, 'duplicate': 22, 'not-shippable': 8, 'attention-budget': 26, 'disliked-category': 1, 'too-expensive': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.911 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.685 | 60.4 |
| subscribers | 8 | 0.852 | 37.0 |
| private | 3 | 1.0 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 3 / 2 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2027 |
| 1 | 21 | 7 / 14 / 0 / 0 / 0 | 3 | 4 | 0 | 1.0 | 43 | 60 | 1602 |
| 2 | 23 | 3 / 19 / 1 / 0 / 0 | 9 | 5 | 0 | 1.0 | 38 | 60 | 1759 |
| 3 | 20 | 5 / 15 / 0 / 0 / 0 | 3 | 6 | 0 | 0.8077 | 40 | 62 | 1696 |
| 4 | 21 | 4 / 17 / 0 / 0 / 0 | 7 | 4 | 0 | 0.7143 | 47 | 64 | 1858 |
| 5 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 1 | 0 | 0.6842 | 13 | 60 | 1598 |
| 6 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6364 | 15 | 62 | 1504 |
| 7 | 10 | 1 / 7 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5217 | 29 | 66 | 1523 |
| 8 | 12 | 3 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.875 | 26 | 64 | 1625 |
| 9 | 17 | 0 / 14 / 3 / 0 / 0 | 2 | 2 | 0 | 1.0 | 34 | 63 | 1698 |
| 10 | 13 | 3 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 1.0 | 35 | 60 | 1474 |
| 11 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 36 | 60 | 1316 |
| 12 | 12 | 1 / 10 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7619 | 37 | 66 | 1499 |
| 13 | 12 | 3 / 9 / 0 / 0 / 0 | 1 | 2 | 0 | 1.0 | 44 | 60 | 1580 |
| 14 | 13 | 2 / 10 / 1 / 0 / 0 | 2 | 0 | 3 | 0.9444 | 30 | 60 | 1450 |
| 15 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 3 | 0.8 | 31 | 60 | 1395 |
| 16 | 8 | 1 / 6 / 1 / 0 / 0 | 1 | 0 | 2 | 0.84 | 39 | 72 | 1458 |
| 17 | 6 | 2 / 3 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9412 | 27 | 60 | 1338 |
| 18 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9 | 18 | 60 | 1316 |
| 19 | 15 | 1 / 10 / 2 / 2 / 0 | 2 | 0 | 0 | 0.7667 | 42 | 75 | 1558 |
| 20 | 3 | 0 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7895 | 33 | 68 | 1475 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.501 | 0 | - | 0 | 27 | 0 | 56.06 | 0 | 0.796 | - |
| c16 | creator | information | True | 0.731 | 0 | - | 0 | 17 | 0 | 36.91 | 0 | 0.625 | - |
| c00 | creator | information | True | 0.781 | 0 | - | 0 | 8 | 0 | 19.31 | 0 | 0.579 | - |
| fieldwire | data | information | True | 0.927 | 4 | 1.0 | 0 | 18 | 0 | 21.04 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 16 | 0 | 20.1 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 78 | 0.825 | 0 | 10 | 8 | 706.23 | 0 | 0.671 | - |
| loomworks | maker | physical | True | 0.501 | 89 | 0.8 | 0 | 19 | 10 | 648.27 | 0 | 0.777 | - |
| hearth | maker | physical | True | 0.458 | 70 | 0.829 | 0 | 14 | 7 | 358.77 | 0 | 0.581 | - |
| ridgeline | maker | physical | True | 0.665 | 106 | 0.764 | 0 | 8 | 6 | 348.75 | 0 | 0.805 | - |
| summit-gear | maker | physical | True | 0.616 | 31 | 1.0 | 0 | 6 | 1 | 272.28 | 0 | 0.474 | - |
| kettle-co | maker | physical | True | 0.416 | 34 | 0.778 | 0 | 9 | 7 | 213.18 | 0 | 0.484 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.05 | 2 | 5 | 12 | 177.8 | 2 | 0.079 | scam-risk |
| pagehouse | maker | physical | True | 0.873 | 32 | 1.0 | 0 | 10 | 5 | 170.1 | 0 | 0.585 | - |
| voltmart | maker | physical | True | 0.796 | 32 | 0.5 | 0 | 2 | 13 | 162.42 | 0 | 0.375 | - |
| inkwell | maker | physical | True | 0.861 | 35 | 0.9 | 0 | 8 | 2 | 127.11 | 0 | 0.502 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.021 | 2 | 3 | 22 | 112.65 | 2 | 0.041 | scam-risk |
| beanery | maker | physical | True | 0.896 | 33 | 0.8 | 0 | 5 | 2 | 104.35 | 0 | 0.556 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.027 | 2 | 2 | 6 | 67.47 | 2 | 0.056 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 3 | 45.11 | 0 | 0.055 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.007 | 2 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 2 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.754 | 18 | 1.0 | 0 | 10 | 0 | 50.14 | 0 | 0.396 | - |
| macro-desk | media | information | True | 0.671 | 12 | 1.0 | 0 | 11 | 0 | 38.94 | 0 | 0.544 | - |
| pitchside | media | information | True | 0.933 | 33 | 0.862 | 0 | 10 | 0 | 34.04 | 0 | 0.478 | - |
| wok-and-whisk | media | information | True | 0.598 | 14 | 0.833 | 0 | 9 | 0 | 32.79 | 0 | 0.43 | - |
| lab-notes | media | information | True | 0.699 | 26 | 0.957 | 0 | 3 | 0 | 13.1 | 0 | 0.431 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.25 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 6 | 0.25 | 0 | 4 | 8 | 103.54 | 0 | 0.855 | - |
| trail-tested | reviewer | information | True | 0.8 | 6 | 0.75 | 0 | 4 | 18 | 102.82 | 0 | 0.868 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.425 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 864.01 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 4 | 0 | 715.36 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl mechanical keyboard, clicky blue switches: principal's interest in 'electronics' is 0.75; utility 0.54; x_rank position 9
- `accept` Dovre city parka Alder: principal's interest in 'apparel' is 0.70; utility 0.51; x_rank position 14
- `accept` [open box] Hollis dome tent Alta, 4 season: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Marl mechanical keyboard, clicky blue switches: principal's interest in 'electronics' is 0.61; utility 0.47
- `accept` [report] state of large models: principal's interest in 'ai' is 0.50; utility 0.46
- `reject` [报告] 大模型市场简报，2026 年 7 月至 9 月的数据: relevant, but attention for this tick is used up
- `reject` Lumen compact keyboard, silent switches: relevant, but attention for this tick is used up
- `reject` Pike city parka Alder: relevant, but attention for this tick is used up
- `reject` Lumen 机械键盘: relevant, but attention for this tick is used up
- `accept` Lumen city parka Alder: principal's interest in 'apparel' is 0.61; utility 0.55
- `accept` Pike city parka Alder: principal's interest in 'apparel' is 0.61; utility 0.51
- `accept` Borea winter jacket Fjord: principal's interest in 'apparel' is 0.61; utility 0.51
- `produce` coffee: 5 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 70%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 80%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.11 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 2 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
