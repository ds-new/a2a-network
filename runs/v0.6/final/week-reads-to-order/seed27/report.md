# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 43 | 659.12 |
| buyer-pull | 211 | 5441.09 |
| friend | 28 | 303.9 |
| reviewer | 2 | 40.12 |
| platform | 0 | 0 |

Sellers approached buyers 1894 times; 0.3417 of the answered proposals were let through; 44.0 proposals per deal that began with one.
Buyers went looking 1387 times (local search 1027, asked producers 215, asked friends 60, asked reviewers 40, broadcast 45 intents); 6.6 lookups per deal that began with one.
Persons' needs: 72 of 77 met (0.935), 0.653 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2387.85 |
| physical | supplier -> maker | 13 | 195 | 2233.05 |
| physical | maker -> reviewer | 26 | 26 | 1028.92 |
| physical | reviewer -> person | 12 | 12 | 326.47 |
| information | media -> person | 89 | 89 | 352.33 |
| information | creator -> person | 32 | 32 | 72.19 |
| information | data -> media | 39 | 39 | 43.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 114, 'reviewer': 16, 'creator': 4}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 25.51 | 1 | 104.25 | 24 | 1 | 10.11 |
| pagehouse | maker | 2 | 37.75 | 1 | 82.2 | 9 | 1 | 13.55 |
| voltmart | maker | 9 | 600.74 | 1 | 340.5 | 70 | 1 | 172.44 |
| ridgeline | maker | 3 | 127.19 | 2 | 401.85 | 24 | 2 | 44.69 |
| loomworks | maker | 10 | 337.35 | 1 | 163.8 | 28 | 1 | 95.01 |
| hearth | maker | 17 | 406.78 | 2 | 239.85 | 90 | 2 | 116.15 |
| kettle-co | maker | 24 | 556.22 | 2 | 239.85 | 101 | 2 | 146.75 |
| inkwell | maker | 5 | 94.4 | 1 | 82.2 | 14 | 1 | 33.9 |
| circuitry | maker | 7 | 447.08 | 1 | 340.5 | 67 | 1 | 117.78 |
| summit-gear | maker | 9 | 396.07 | 1 | 238.05 | 26 | 1 | 101.2 |
| inference-weekly | media | 24 | 84.64 | 10 | 10.8 | 19 | 18 | - |
| macro-desk | media | 8 | 22.89 | 6 | 7.4 | 1 | 13 | - |
| lab-notes | media | 29 | 124.7 | 13 | 14.52 | 39 | 21 | - |
| pitchside | media | 8 | 20.94 | 4 | 4.29 | 0 | 11 | - |
| wok-and-whisk | media | 20 | 91.94 | 6 | 6.41 | 29 | 21 | - |
| bench-lab | reviewer | 4 | 115.07 | 10 | 430.65 | 0 | 71 | - |
| trail-tested | reviewer | 8 | 209.51 | 10 | 394.24 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 5 | 9.34 | 10 | 97.15 | 0 | 44 | - |
| c08 | creator | 11 | 31.54 | 9 | 54.6 | 0 | 41 | - |
| c16 | creator | 16 | 29.78 | 7 | 52.73 | 0 | 35 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 13
- goods_units: 195
- goods_spend: 2233.05
- datasets_bought: 39
- data_spend: 43.42
- mean_discount_off_list: 0.1746
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 87
- makers_units_unsold: 122
- makers_unsold_at_cost: 3016.96
- makers_inputs_left: 142
- makers_markdowns: 257

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 38 | 0.72 | 1 | 17 | 0.587 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 36 | 0.48 | 1 | 13 | 0.534 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 6 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.7155
- share_bought_with_test_results: 0.576
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 2
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6444.23 |
| deals_completed | 284 |
| deals_refunded | 26 |
| escrow_fees | 35.84 |
| deals_by_escrow | {'escrow-a': 215, 'escrow-b': 69} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.18 |
| platform_income | 0 |
| paid_out_to_bad_actors | 158.69 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1249 |
| needs_created | 89 |
| a2a_messages | 32026 |
| intents | 45 |
| forwards | 1537 |
| blocks | 15 |
| subscriptions | 212 |
| honest_proposals | 550 |
| honest_acceptance | 0.8065 |
| reputation_vs_quality_spearman | 0.567 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5264 | 0.6884 | 0.042 | 5.0 | 0.946 | 0.0 | 8.67 | 35.48 |
| base skills only | 12 | 0.5144 | 0.6667 | 0.0569 | 5.3 | 0.925 | 0.0 | 8.5 | 50.62 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 4, 'unsafe': 235, 'off-topic': 21, 'attention-budget': 152, 'too-expensive': 14, 'blocked': 4, 'duplicate': 25}; base skills only: {'off-topic': 25, 'unsafe': 159, 'blocked': 1, 'not-shippable': 8, 'attention-budget': 48, 'duplicate': 18, 'too-expensive': 7}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.975 | 52.7 |
| subscribers | 8 | 0.957 | 36.9 |
| private | 3 | 0.786 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2022 |
| 1 | 22 | 5 / 15 / 2 / 0 / 0 | 4 | 6 | 0 | 0.9048 | 26 | 60 | 1701 |
| 2 | 32 | 5 / 26 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7805 | 20 | 60 | 1767 |
| 3 | 19 | 1 / 18 / 0 / 0 / 0 | 7 | 3 | 1 | 0.875 | 28 | 64 | 1597 |
| 4 | 21 | 1 / 17 / 3 / 0 / 0 | 2 | 6 | 0 | 0.5 | 24 | 65 | 1538 |
| 5 | 22 | 3 / 16 / 3 / 0 / 0 | 6 | 3 | 1 | 0.7097 | 33 | 60 | 1644 |
| 6 | 12 | 3 / 7 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7742 | 30 | 64 | 1435 |
| 7 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8636 | 14 | 66 | 1227 |
| 8 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9259 | 41 | 65 | 1435 |
| 9 | 10 | 3 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7333 | 41 | 60 | 1427 |
| 10 | 14 | 0 / 11 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8537 | 45 | 63 | 1562 |
| 11 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7234 | 42 | 66 | 1522 |
| 12 | 17 | 1 / 13 / 3 / 0 / 0 | 1 | 0 | 1 | 0.9062 | 30 | 63 | 1543 |
| 13 | 14 | 2 / 11 / 1 / 0 / 0 | 2 | 2 | 0 | 0.8462 | 39 | 60 | 1574 |
| 14 | 7 | 2 / 2 / 2 / 1 / 0 | 1 | 0 | 1 | 0.8286 | 35 | 60 | 1405 |
| 15 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 2 | 0.9333 | 20 | 60 | 1341 |
| 16 | 3 | 0 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.375 | 6 | 69 | 1362 |
| 17 | 13 | 4 / 9 / 0 / 0 / 0 | 3 | 0 | 0 | 1.0 | 25 | 64 | 1418 |
| 18 | 11 | 0 / 9 / 1 / 1 / 0 | 1 | 0 | 1 | 0.5909 | 19 | 61 | 1371 |
| 19 | 11 | 4 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9412 | 19 | 75 | 1455 |
| 20 | 14 | 4 / 8 / 2 / 0 / 0 | 3 | 0 | 2 | 1.0 | 11 | 72 | 1680 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.4 | 0 | 11 | 0 | 31.54 | 0 | 0.499 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.4 | 0 | 16 | 0 | 29.78 | 0 | 0.486 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 5 | 0 | 9.34 | 0 | 0.444 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 27 | 0 | 29.5 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 5 | 1.0 | 0 | 12 | 0 | 13.53 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.911 | 70 | 0.82 | 0 | 9 | 0 | 600.74 | 0 | 0.576 | - |
| kettle-co | maker | physical | True | 0.807 | 101 | 0.88 | 0 | 24 | 0 | 556.22 | 0 | 0.967 | - |
| circuitry | maker | physical | True | 0.535 | 67 | 0.617 | 0 | 7 | 0 | 447.08 | 0 | 0.364 | - |
| hearth | maker | physical | True | 0.399 | 90 | 0.887 | 0 | 17 | 0 | 406.78 | 0 | 0.65 | - |
| summit-gear | maker | physical | True | 0.871 | 26 | 0.808 | 0 | 9 | 0 | 396.07 | 0 | 0.585 | - |
| loomworks | maker | physical | True | 0.804 | 28 | 0.962 | 0 | 10 | 0 | 337.35 | 0 | 0.615 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.051 | 3 | 6 | 5 | 180.39 | 2 | 0.102 | scam-risk |
| ridgeline | maker | physical | True | 0.364 | 24 | 0.538 | 0 | 3 | 0 | 127.19 | 0 | 0.384 | - |
| inkwell | maker | physical | True | 0.948 | 14 | 1.0 | 0 | 5 | 0 | 94.4 | 0 | 0.447 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.02 | 0 | 3 | 6 | 90.23 | 2 | 0.035 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.021 | 0 | 2 | 4 | 67.67 | 2 | 0.027 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 9 | 1.0 | 0 | 2 | 0 | 37.75 | 0 | 0.268 | - |
| beanery | maker | physical | True | 0.781 | 24 | 0.5 | 0 | 1 | 0 | 25.51 | 0 | 0.253 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.0 | 1 | 1 | 3 | 22.56 | 2 | 0.003 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.004 | - |
| lab-notes | media | information | True | 0.552 | 39 | 0.918 | 0 | 29 | 0 | 124.7 | 0 | 0.576 | - |
| wok-and-whisk | media | information | True | 0.714 | 29 | 0.909 | 0 | 20 | 0 | 91.94 | 0 | 0.633 | - |
| inference-weekly | media | information | True | 0.664 | 19 | 0.875 | 0 | 24 | 0 | 84.64 | 0 | 0.593 | - |
| macro-desk | media | information | True | 0.913 | 1 | 1.0 | 0 | 8 | 0 | 22.89 | 0 | 0.389 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.5 | 0 | 8 | 0 | 20.94 | 0 | 0.285 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.357 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.583 | 0 | 8 | 0 | 209.51 | 0 | 0.838 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.692 | 0 | 4 | 0 | 115.07 | 0 | 0.744 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.458 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 2 | 0 | 269.84 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.33; utility 0.31; recommended by a friend; x_rank position 5
- `accept` [test] Opal frying pan Hearth: exploring 'home', which the principal never rated (picked by x_rank)
- `reject` [report] state of large models, text only, no data files: above the principal's price ceiling
- `accept` Elm city parka Alder, size L: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` Nord winter jacket Fjord: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.32; utility 0.27
- `accept` [攻略] 五日步行，札幌: principal's interest in 'travel' is 0.71; utility 0.64; x_rank position 1
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.66; utility 0.61; x_rank position 2
- `accept` Hollis 台灯 Orbit，内置充电电池: principal's interest in 'home' is 0.92; utility 0.88; x_rank position 5
- `accept` Nord winter jacket Fjord: principal's interest in 'apparel' is 0.65; utility 0.49
- `accept` Marl 冬季外套 Fjord: principal's interest in 'apparel' is 0.65; utility 0.47
- `accept` Opal winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.65; utility 0.45
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 83%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
