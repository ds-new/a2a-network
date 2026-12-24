# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 39 | 817.04 |
| buyer-pull | 195 | 5653.85 |
| friend | 20 | 272.25 |
| reviewer | 2 | 47.16 |
| platform | 0 | 0 |

Sellers approached buyers 2150 times; 0.3476 of the answered proposals were let through; 55.1 proposals per deal that began with one.
Buyers went looking 1686 times (local search 1129, asked producers 310, asked friends 148, asked reviewers 43, broadcast 56 intents); 8.6 lookups per deal that began with one.
Persons' needs: 80 of 97 met (0.825), 0.613 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2648.1 |
| physical | maker -> person | 71 | 71 | 2496.3 |
| physical | maker -> reviewer | 26 | 26 | 1026.0 |
| physical | reviewer -> person | 10 | 10 | 238.39 |
| information | media -> person | 56 | 56 | 234.17 |
| information | creator -> person | 37 | 37 | 97.04 |
| information | data -> media | 41 | 41 | 50.3 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 147, 'reviewer': 14, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 84.64 | 1 | 105.15 | 75 | 1 | 24.43 |
| pagehouse | maker | 10 | 170.32 | 1 | 78.6 | 37 | 1 | 56.12 |
| voltmart | maker | 4 | 258.68 | 1 | 326.55 | 39 | 1 | 65.91 |
| ridgeline | maker | 9 | 363.39 | 2 | 386.55 | 105 | 2 | 110.06 |
| loomworks | maker | 17 | 575.38 | 2 | 332.4 | 96 | 2 | 176.41 |
| hearth | maker | 15 | 374.29 | 2 | 233.4 | 82 | 2 | 116.71 |
| kettle-co | maker | 8 | 183.86 | 2 | 233.4 | 59 | 2 | 56.3 |
| inkwell | maker | 3 | 51.7 | 1 | 78.6 | 23 | 1 | 15.4 |
| circuitry | maker | 13 | 916.21 | 2 | 653.1 | 94 | 2 | 277.94 |
| summit-gear | maker | 4 | 205.0 | 1 | 220.35 | 42 | 1 | 76.31 |
| inference-weekly | media | 3 | 15.0 | 9 | 11.07 | 44 | 15 | - |
| macro-desk | media | 8 | 30.01 | 4 | 4.76 | 7 | 11 | - |
| lab-notes | media | 9 | 41.28 | 10 | 12.35 | 13 | 17 | - |
| pitchside | media | 11 | 39.42 | 7 | 7.76 | 33 | 16 | - |
| wok-and-whisk | media | 25 | 102.55 | 11 | 14.36 | 31 | 21 | - |
| bench-lab | reviewer | 3 | 68.92 | 9 | 343.43 | 0 | 66 | - |
| trail-tested | reviewer | 7 | 167.96 | 11 | 478.54 | 1 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 18 | 50.58 | 9 | 173.82 | 2 | 34 | - |
| c08 | creator | 10 | 20.94 | 6 | 238.43 | 1 | 57 | - |
| c16 | creator | 9 | 23.6 | 8 | 107.63 | 5 | 130 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 15
- goods_units: 225
- goods_spend: 2648.1
- datasets_bought: 41
- data_spend: 50.3
- mean_discount_off_list: 0.1602
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 0
- shortages_reported: 13
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 87
- makers_units_unsold: 145
- makers_unsold_at_cost: 3506.48
- makers_inputs_left: 147
- makers_markdowns: 319

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.43 | 9 | 0.03 | 43 | 1.26 | 2 | 19 | 0.528 |
| trail-tested | True | 11 | 478.54 | 11 | 0.033 | 43 | 0 | 0 | 14 | 0.563 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.5258
- share_bought_with_test_results: 0.63
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 2
- evidence_requests: 43

## Totals

| metric | value |
|---|---|
| gmv | 6790.3 |
| deals_completed | 256 |
| deals_refunded | 26 |
| escrow_fees | 38.32 |
| deals_by_escrow | {'escrow-a': 177, 'escrow-b': 79} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.99 |
| platform_income | 0 |
| paid_out_to_bad_actors | 105.28 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1570 |
| needs_created | 104 |
| a2a_messages | 32319 |
| intents | 56 |
| forwards | 1239 |
| blocks | 13 |
| subscriptions | 220 |
| honest_proposals | 798 |
| honest_acceptance | 0.7476 |
| reputation_vs_quality_spearman | 0.52 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4813 | 0.6378 | 0.0462 | 4.9 | 0.69 | 0.0 | 6.67 | 12.21 |
| base skills only | 12 | 0.4858 | 0.6616 | 0.0532 | 5.44 | 0.927 | 0.0 | 7.83 | 26.83 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 330, 'off-topic': 58, 'blocked': 7, 'attention-budget': 88, 'too-expensive': 16, 'duplicate': 36}; base skills only: {'off-topic': 33, 'unsafe': 202, 'not-shippable': 22, 'duplicate': 28, 'attention-budget': 67, 'too-expensive': 17, 'blocked': 4, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.774 | 65.2 |
| subscribers | 8 | 0.862 | 35.2 |
| private | 3 | 0.933 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8947 | 6 | 60 | 2026 |
| 1 | 20 | 6 / 12 / 2 / 0 / 0 | 4 | 3 | 0 | 0.8889 | 47 | 60 | 1631 |
| 2 | 23 | 5 / 18 / 0 / 0 / 0 | 6 | 7 | 1 | 0.9459 | 26 | 60 | 1649 |
| 3 | 27 | 1 / 25 / 1 / 0 / 0 | 9 | 5 | 0 | 0.8293 | 45 | 62 | 1716 |
| 4 | 15 | 2 / 13 / 0 / 0 / 0 | 4 | 4 | 1 | 0.7647 | 46 | 66 | 1659 |
| 5 | 18 | 2 / 16 / 0 / 0 / 0 | 7 | 3 | 0 | 0.6579 | 50 | 62 | 1672 |
| 6 | 17 | 1 / 14 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6744 | 29 | 65 | 1618 |
| 7 | 13 | 1 / 10 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5 | 34 | 67 | 1531 |
| 8 | 12 | 0 / 10 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7391 | 39 | 68 | 1509 |
| 9 | 21 | 4 / 14 / 3 / 0 / 0 | 4 | 0 | 2 | 0.7586 | 63 | 60 | 1577 |
| 10 | 6 | 2 / 4 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5238 | 50 | 61 | 1351 |
| 11 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 2 | 0.5714 | 50 | 62 | 1338 |
| 12 | 11 | 4 / 6 / 0 / 1 / 0 | 2 | 0 | 0 | 0.7273 | 60 | 61 | 1528 |
| 13 | 7 | 0 / 6 / 0 / 1 / 0 | 0 | 2 | 1 | 0.7083 | 43 | 64 | 1476 |
| 14 | 13 | 4 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8056 | 48 | 64 | 1577 |
| 15 | 6 | 0 / 5 / 1 / 0 / 0 | 1 | 0 | 2 | 0.7222 | 20 | 60 | 1412 |
| 16 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7857 | 38 | 69 | 1434 |
| 17 | 13 | 0 / 10 / 3 / 0 / 0 | 3 | 2 | 1 | 0.7647 | 24 | 60 | 1478 |
| 18 | 3 | 2 / 1 / 0 / 0 / 0 | 1 | 0 | 0 | 0.9286 | 20 | 61 | 1307 |
| 19 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8947 | 29 | 74 | 1354 |
| 20 | 5 | 0 / 5 / 0 / 0 / 0 | 3 | 0 | 0 | 0.7 | 31 | 73 | 1476 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 2 | 0.625 | 0 | 18 | 0 | 50.58 | 0 | 0.725 | - |
| c16 | creator | information | True | 0.731 | 5 | 1.0 | 0 | 9 | 0 | 23.6 | 0 | 0.601 | - |
| c08 | creator | information | True | 0.501 | 1 | 0.2 | 0 | 10 | 0 | 20.94 | 0 | 0.605 | - |
| fieldwire | data | information | True | 0.927 | 5 | 1.0 | 0 | 22 | 0 | 26.68 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 19 | 0 | 23.21 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 94 | 0.76 | 0 | 13 | 0 | 916.21 | 0 | 0.573 | - |
| loomworks | maker | physical | True | 0.501 | 96 | 0.845 | 1 | 17 | 2 | 575.38 | 0 | 0.636 | - |
| hearth | maker | physical | True | 0.458 | 82 | 0.706 | 0 | 15 | 0 | 374.29 | 0 | 0.588 | - |
| ridgeline | maker | physical | True | 0.665 | 105 | 0.9 | 0 | 9 | 0 | 363.39 | 0 | 0.805 | - |
| voltmart | maker | physical | True | 0.796 | 39 | 0.882 | 0 | 4 | 0 | 258.68 | 0 | 0.551 | - |
| summit-gear | maker | physical | True | 0.616 | 42 | 0.963 | 0 | 4 | 0 | 205.0 | 0 | 0.427 | - |
| kettle-co | maker | physical | True | 0.416 | 59 | 0.795 | 1 | 8 | 2 | 183.86 | 0 | 0.294 | - |
| pagehouse | maker | physical | True | 0.873 | 37 | 0.909 | 0 | 10 | 0 | 170.32 | 0 | 0.4 | - |
| beanery | maker | physical | True | 0.896 | 75 | 0.271 | 1 | 4 | 1 | 84.64 | 0 | 0.354 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.047 | 0 | 3 | 5 | 82.2 | 2 | 0.044 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.02 | 1 | 2 | 5 | 67.67 | 2 | 0.03 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.015 | 0 | 2 | 4 | 67.67 | 2 | 0.028 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.038 | 2 | 2 | 2 | 67.47 | 2 | 0.111 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 23 | 0.857 | 0 | 3 | 0 | 51.7 | 0 | 0.188 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.039 | 2 | 1 | 2 | 22.49 | 2 | 0.004 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.598 | 31 | 0.898 | 0 | 25 | 0 | 102.55 | 0 | 0.625 | - |
| lab-notes | media | information | True | 0.699 | 13 | 0.636 | 0 | 9 | 0 | 41.28 | 0 | 0.448 | - |
| pitchside | media | information | True | 0.933 | 33 | 1.0 | 0 | 11 | 0 | 39.42 | 0 | 0.592 | - |
| macro-desk | media | information | True | 0.671 | 7 | 0.692 | 0 | 8 | 0 | 30.01 | 0 | 0.517 | - |
| inference-weekly | media | information | True | 0.754 | 44 | 0.604 | 0 | 3 | 0 | 15.0 | 0 | 0.334 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.467 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 7 | 2 | 167.96 | 0 | 0.574 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 3 | 0 | 68.92 | 0 | 0.731 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.468 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 974.76 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 5 | 0 | 934.61 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.59; utility 0.51; x_rank position 6
- `reject` [报告] 大模型市场简报: relevant, but attention for this tick is used up
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `accept` Faro USB-C travel charger, plug type G: principal's interest in 'electronics' is 0.68; utility 0.52
- `accept` [报告] 大模型现状，2026 年第一季度: principal's interest in 'ai' is 0.52; utility 0.48; recommended by a friend
- `reject` [报告] 大模型现状: relevant, but attention for this tick is used up
- `accept` Pike USB-C charger: principal's interest in 'electronics' is 0.75; utility 0.67; x_rank position 1
- `accept` [报告] 大模型现状，附原始数据 CSV: principal's interest in 'ai' is 0.79; utility 0.74; x_rank position 2
- `accept` [report] state of large models: principal's interest in 'ai' is 0.79; utility 0.69; x_rank position 3
- `accept` Elm science fiction novel The Salt Orbit: principal's interest in 'books' is 0.80; utility 0.75
- `accept` [article] far away: principal's interest in 'science' is 0.72; utility 0.67
- `accept` [article] looking up, full of tensor equations: principal's interest in 'science' is 0.72; utility 0.67
- `produce` coffee: 8 agents interested in coffee, 3 not reached yet, 2 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.63 vs limit 22.69; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 3 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
