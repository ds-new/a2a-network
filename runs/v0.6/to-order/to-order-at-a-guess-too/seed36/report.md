# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 588.64 |
| buyer-pull | 180 | 5084.7 |
| friend | 22 | 378.38 |
| reviewer | 2 | 54.86 |
| platform | 0 | 0 |

Sellers approached buyers 1861 times; 0.3315 of the answered proposals were let through; 44.3 proposals per deal that began with one.
Buyers went looking 1592 times (local search 1096, asked producers 289, asked friends 120, asked reviewers 32, broadcast 55 intents); 8.8 lookups per deal that began with one.
Persons' needs: 76 of 85 met (0.894), 0.605 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 68 | 68 | 2244.34 |
| physical | supplier -> maker | 13 | 195 | 2244.15 |
| physical | maker -> reviewer | 22 | 22 | 913.29 |
| physical | reviewer -> person | 11 | 11 | 303.77 |
| information | media -> person | 68 | 68 | 274.37 |
| information | creator -> person | 27 | 27 | 83.71 |
| information | data -> media | 37 | 37 | 42.95 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 156, 'reviewer': 9, 'creator': 20}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 163.12 | 1 | 102.75 | 57 | 1 | 39.92 |
| pagehouse | maker | 13 | 223.45 | 1 | 79.5 | 46 | 1 | 70.05 |
| voltmart | maker | 10 | 710.33 | 1 | 328.2 | 30 | 1 | 235.81 |
| ridgeline | maker | 6 | 266.69 | 2 | 417.45 | 34 | 2 | 85.19 |
| loomworks | maker | 6 | 200.46 | 1 | 177.3 | 19 | 1 | 55.32 |
| hearth | maker | 13 | 293.43 | 2 | 245.55 | 75 | 2 | 70.77 |
| kettle-co | maker | 6 | 143.97 | 2 | 245.55 | 17 | 2 | 45.42 |
| inkwell | maker | 5 | 78.78 | 1 | 79.5 | 17 | 1 | 19.58 |
| circuitry | maker | 4 | 304.41 | 1 | 328.2 | 31 | 1 | 106.41 |
| summit-gear | maker | 9 | 389.59 | 1 | 240.15 | 29 | 1 | 100.55 |
| inference-weekly | media | 4 | 18.08 | 6 | 6.9 | 29 | 24 | - |
| macro-desk | media | 8 | 38.57 | 5 | 5.37 | 13 | 12 | - |
| lab-notes | media | 12 | 46.59 | 10 | 11.74 | 34 | 33 | - |
| pitchside | media | 9 | 33.57 | 6 | 6.96 | 29 | 11 | - |
| wok-and-whisk | media | 35 | 133.87 | 10 | 11.98 | 25 | 35 | - |
| bench-lab | reviewer | 4 | 93.39 | 10 | 422.97 | 0 | 68 | - |
| trail-tested | reviewer | 7 | 208.77 | 8 | 354.3 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 5 | 11.86 | 6 | 165.33 | 1 | 97 | - |
| c08 | creator | 13 | 44.0 | 10 | 220.7 | 13 | 78 | - |
| c16 | creator | 9 | 26.16 | 7 | 169.01 | 0 | 73 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 13
- goods_units: 195
- goods_spend: 2244.15
- datasets_bought: 37
- data_spend: 42.95
- mean_discount_off_list: 0.1713
- quotes_compared_per_order: 2.0
- production_blocked: 19
- production_blocked_makers: 0
- shortages_reported: 19
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 50}
- makers_units_sold: 80
- makers_units_unsold: 128
- makers_unsold_at_cost: 3153.97
- makers_inputs_left: 143
- makers_markdowns: 195

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 422.97 | 10 | 0.031 | 32 | 0.93 | 1 | 21 | 0.634 |
| trail-tested | True | 8 | 354.3 | 8 | 0.018 | 32 | 1.25 | 2 | 16 | 0.58 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6879
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 2
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 6106.58 |
| deals_completed | 246 |
| deals_refunded | 28 |
| escrow_fees | 32.15 |
| deals_by_escrow | {'escrow-a': 214, 'escrow-b': 32} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.22 |
| platform_income | 0 |
| paid_out_to_bad_actors | 224.3 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1151 |
| needs_created | 93 |
| a2a_messages | 31129 |
| intents | 55 |
| forwards | 1221 |
| blocks | 22 |
| subscriptions | 205 |
| honest_proposals | 509 |
| honest_acceptance | 0.8351 |
| reputation_vs_quality_spearman | 0.81 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5159 | 0.6636 | 0.0568 | 4.26 | 0.844 | 0.0 | 7.42 | 25.43 |
| base skills only | 12 | 0.5085 | 0.6768 | 0.0751 | 5.07 | 0.95 | 0.0 | 7.08 | 22.82 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 200, 'off-topic': 9, 'attention-budget': 84, 'duplicate': 10, 'too-expensive': 14, 'blocked': 6, 'low-trust': 1}; base skills only: {'off-topic': 23, 'unsafe': 195, 'not-shippable': 26, 'attention-budget': 27, 'duplicate': 11, 'too-expensive': 6, 'blocked': 2, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.886 | 49.0 |
| subscribers | 8 | 0.926 | 36.4 |
| private | 3 | 0.857 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 2 | 60 | 2026 |
| 1 | 20 | 3 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.8889 | 26 | 60 | 1570 |
| 2 | 14 | 2 / 12 / 0 / 0 / 0 | 4 | 6 | 0 | 1.0 | 20 | 60 | 1434 |
| 3 | 17 | 2 / 13 / 2 / 0 / 0 | 4 | 4 | 0 | 0.875 | 18 | 62 | 1533 |
| 4 | 21 | 1 / 19 / 1 / 0 / 0 | 6 | 4 | 0 | 0.625 | 31 | 63 | 1647 |
| 5 | 16 | 5 / 11 / 0 / 0 / 0 | 3 | 0 | 1 | 0.6538 | 20 | 62 | 1515 |
| 6 | 18 | 1 / 16 / 1 / 0 / 0 | 5 | 0 | 0 | 0.8846 | 35 | 64 | 1437 |
| 7 | 10 | 2 / 6 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6111 | 34 | 64 | 1361 |
| 8 | 13 | 2 / 9 / 2 / 0 / 0 | 5 | 0 | 2 | 0.7931 | 30 | 64 | 1457 |
| 9 | 12 | 4 / 6 / 2 / 0 / 0 | 3 | 0 | 0 | 0.8158 | 47 | 60 | 1444 |
| 10 | 14 | 4 / 9 / 0 / 1 / 0 | 1 | 0 | 1 | 0.8261 | 30 | 62 | 1500 |
| 11 | 8 | 2 / 6 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7895 | 23 | 64 | 1380 |
| 12 | 10 | 2 / 6 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 22 | 63 | 1502 |
| 13 | 4 | 0 / 2 / 2 / 0 / 0 | 0 | 0 | 2 | 0.875 | 4 | 63 | 1273 |
| 14 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 2 | 0.9444 | 23 | 60 | 1354 |
| 15 | 11 | 3 / 7 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8889 | 24 | 73 | 1477 |
| 16 | 10 | 2 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9474 | 25 | 66 | 1528 |
| 17 | 9 | 3 / 6 / 0 / 0 / 0 | 0 | 2 | 4 | 1.0 | 33 | 60 | 1503 |
| 18 | 15 | 0 / 13 / 2 / 0 / 0 | 5 | 0 | 2 | 1.0 | 19 | 60 | 1493 |
| 19 | 4 | 2 / 1 / 1 / 0 / 0 | 0 | 0 | 1 | 0.9524 | 28 | 73 | 1280 |
| 20 | 7 | 1 / 6 / 0 / 0 / 0 | 3 | 0 | 0 | 0.8333 | 15 | 75 | 1415 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 13 | 1.0 | 0 | 13 | 0 | 44.0 | 0 | 0.728 | - |
| c16 | creator | information | True | 0.869 | 0 | 1.0 | 0 | 9 | 0 | 26.16 | 0 | 0.741 | - |
| c00 | creator | information | True | 0.624 | 1 | 0.0 | 0 | 5 | 0 | 11.86 | 0 | 0.57 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 19 | 0 | 21.92 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.649 | 5 | 1.0 | 0 | 18 | 0 | 20.66 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.42 | 30 | 0.778 | 0 | 10 | 0 | 710.33 | 0 | 0.516 | - |
| summit-gear | maker | physical | True | 0.764 | 29 | 0.92 | 0 | 9 | 0 | 389.59 | 0 | 0.611 | - |
| circuitry | maker | physical | True | 0.341 | 31 | 0.355 | 3 | 4 | 2 | 304.41 | 0 | 0.185 | scam-risk |
| hearth | maker | physical | True | 0.907 | 75 | 0.85 | 0 | 13 | 1 | 293.43 | 1 | 0.762 | - |
| ridgeline | maker | physical | True | 0.302 | 34 | 0.818 | 0 | 6 | 1 | 266.69 | 1 | 0.328 | - |
| pagehouse | maker | physical | True | 0.634 | 46 | 0.906 | 0 | 13 | 0 | 223.45 | 0 | 0.472 | - |
| loomworks | maker | physical | True | 0.872 | 19 | 1.0 | 0 | 6 | 0 | 200.46 | 0 | 0.572 | - |
| beanery | maker | physical | True | 0.824 | 57 | 0.867 | 0 | 8 | 0 | 163.12 | 1 | 0.647 | - |
| kettle-co | maker | physical | True | 0.707 | 17 | 0.8 | 0 | 6 | 0 | 143.97 | 2 | 0.638 | - |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.02 | 2 | 3 | 4 | 112.78 | 2 | 0.098 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.022 | 1 | 3 | 6 | 112.78 | 2 | 0.031 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.041 | 2 | 2 | 2 | 89.31 | 2 | 0.039 | scam-risk |
| inkwell | maker | physical | True | 0.85 | 17 | 0.667 | 0 | 5 | 0 | 78.78 | 1 | 0.366 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.0 | 3 | 1 | 3 | 22.56 | 2 | 0.002 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 1 | 1 | 20.17 | 0 | 0.003 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.035 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.658 | 25 | 0.936 | 0 | 35 | 0 | 133.87 | 0 | 0.865 | - |
| lab-notes | media | information | True | 0.67 | 34 | 0.895 | 0 | 12 | 0 | 46.59 | 0 | 0.555 | - |
| macro-desk | media | information | True | 0.668 | 13 | 0.8 | 0 | 8 | 0 | 38.57 | 0 | 0.155 | - |
| pitchside | media | information | True | 0.7 | 29 | 0.968 | 0 | 9 | 0 | 33.57 | 0 | 0.595 | - |
| inference-weekly | media | information | True | 0.74 | 29 | 0.867 | 0 | 4 | 0 | 18.08 | 0 | 0.202 | - |
| alpha-leaks | media | information | False | 0.25 | 14 | 0.37 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.857 | 0 | 7 | 0 | 208.77 | 0 | 0.911 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 4 | 1 | 93.39 | 0 | 0.515 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.442 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 988.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm USB-C travel charger: principal's interest in 'electronics' is 0.63; utility 0.46
- `accept` [report] state of large models: principal's interest in 'ai' is 0.55; utility 0.46
- `reject` [报告] 大模型现状，每百万 token 的推理成本: above the principal's price ceiling
- `accept` Faro USB-C 充电器: principal's interest in 'electronics' is 0.50; utility 0.46
- `accept` Elm USB-C travel charger: principal's interest in 'electronics' is 0.50; utility 0.38
- `accept` [plan] road running, 8 weeks: exploring 'sports', which the principal never rated
- `buy` Faro table lamp Orbit: best match for need '床头灯，可调光的': fit 1.00, trust 0.80, list 26.82 vs limit 32.04, tested quality 0.75 from 1 report(s)
- `buy` Nord 早餐咖啡，这是普通版，低因版请看本店另一款: best match for need 'coffee: a small pack, 300 g at most, not decaf': fit 1.00, trust 0.81, list 19.32 vs limit 21.36, tested quality 0.80 from 1 report(s); also asking 2 other seller(s) for a price
- `accept` [plan] steady miles, for runners with 60 km a week behind them: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.75; utility 0.71; recommended by a friend
- `accept` [report] LLM market brief, text only, no data files: exploring 'ai', which the principal never rated
- `reject` Lumen SF novel Nine Quiet Suns: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 83%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.28 vs limit 24.89; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 74%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
