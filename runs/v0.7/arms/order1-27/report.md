# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 371.62 |
| buyer-pull | 226 | 5824.66 |
| friend | 21 | 291.72 |
| reviewer | 1 | 20.37 |
| platform | 0 | 0 |

Sellers approached buyers 1946 times; 0.2709 of the answered proposals were let through; 74.8 proposals per deal that began with one.
Buyers went looking 1650 times (local search 1115, asked producers 299, asked friends 133, asked reviewers 42, broadcast 61 intents); 7.3 lookups per deal that began with one.
Persons' needs: 65 of 80 met (0.812), 0.6 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2465.1 |
| physical | maker -> person | 69 | 69 | 2215.62 |
| physical | maker -> reviewer | 26 | 26 | 1028.92 |
| physical | reviewer -> person | 14 | 14 | 385.84 |
| information | media -> person | 89 | 89 | 325.17 |
| information | data -> media | 44 | 44 | 48.39 |
| information | creator -> person | 18 | 18 | 39.33 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 122, 'reviewer': 9, 'creator': 4}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 25.51 | 1 | 104.25 | 31 | 1 | 10.11 |
| pagehouse | maker | 7 | 117.72 | 1 | 82.2 | 22 | 1 | 34.14 |
| voltmart | maker | 6 | 450.3 | 1 | 340.5 | 70 | 1 | 166.2 |
| ridgeline | maker | 4 | 164.23 | 2 | 401.85 | 22 | 2 | 56.98 |
| loomworks | maker | 7 | 242.07 | 1 | 163.8 | 32 | 1 | 76.56 |
| hearth | maker | 17 | 402.72 | 2 | 233.85 | 118 | 2 | 107.18 |
| kettle-co | maker | 18 | 445.59 | 2 | 239.85 | 75 | 2 | 141.01 |
| inkwell | maker | 6 | 102.87 | 1 | 82.2 | 19 | 1 | 31.39 |
| circuitry | maker | 6 | 410.62 | 1 | 340.5 | 65 | 1 | 126.52 |
| summit-gear | maker | 13 | 564.09 | 2 | 476.1 | 36 | 2 | 145.74 |
| inference-weekly | media | 23 | 84.93 | 10 | 10.8 | 23 | 10 | - |
| macro-desk | media | 12 | 34.49 | 6 | 7.32 | 0 | 13 | - |
| lab-notes | media | 29 | 112.62 | 13 | 14.16 | 43 | 35 | - |
| pitchside | media | 10 | 26.3 | 7 | 7.53 | 0 | 14 | - |
| wok-and-whisk | media | 15 | 60.04 | 8 | 8.58 | 31 | 32 | - |
| bench-lab | reviewer | 7 | 202.59 | 10 | 430.65 | 2 | 67 | - |
| trail-tested | reviewer | 7 | 180.91 | 10 | 394.24 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 5 | 9.13 | 12 | 129.09 | 0 | 47 | - |
| c08 | creator | 5 | 14.31 | 7 | 54.51 | 0 | 39 | - |
| c16 | creator | 8 | 14.97 | 7 | 52.88 | 0 | 34 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 14
- goods_units: 210
- goods_spend: 2465.1
- datasets_bought: 44
- data_spend: 48.39
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 85
- makers_units_unsold: 129
- makers_unsold_at_cost: 3184.41
- makers_inputs_left: 152
- makers_markdowns: 272

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 41 | 0 | 0 | 17 | 0.581 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 32 | 0.61 | 1 | 13 | 0.584 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 10 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6638
- share_bought_with_test_results: 0.536
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 6508.37 |
| deals_completed | 274 |
| deals_refunded | 31 |
| escrow_fees | 36.16 |
| deals_by_escrow | {'escrow-a': 205, 'escrow-b': 69} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.53 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.44 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1334 |
| needs_created | 92 |
| a2a_messages | 32494 |
| intents | 61 |
| forwards | 1284 |
| blocks | 19 |
| subscriptions | 222 |
| honest_proposals | 600 |
| honest_acceptance | 0.7091 |
| reputation_vs_quality_spearman | 0.593 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5351 | 0.658 | 0.0366 | 4.88 | 0.925 | 0.0 | 7.75 | 46.63 |
| base skills only | 12 | 0.5088 | 0.6533 | 0.067 | 5.15 | 0.7 | 4.0 | 8.08 | 44.6 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 316, 'off-topic': 47, 'attention-budget': 117, 'too-expensive': 14, 'blocked': 8, 'disliked-category': 6, 'duplicate': 24}; base skills only: {'unsafe': 163, 'off-topic': 58, 'not-shippable': 18, 'attention-budget': 58, 'too-expensive': 5, 'duplicate': 21, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.899 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.851 | 47.7 |
| subscribers | 8 | 0.905 | 32.0 |
| private | 3 | 0.5 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1999 |
| 1 | 21 | 1 / 17 / 3 / 0 / 0 | 4 | 4 | 0 | 0.92 | 25 | 60 | 1586 |
| 2 | 27 | 3 / 23 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7297 | 20 | 60 | 1675 |
| 3 | 28 | 2 / 22 / 4 / 0 / 0 | 8 | 4 | 2 | 1.0 | 26 | 65 | 1751 |
| 4 | 21 | 2 / 17 / 2 / 0 / 0 | 2 | 5 | 0 | 0.5385 | 33 | 67 | 1646 |
| 5 | 13 | 1 / 12 / 0 / 0 / 0 | 5 | 3 | 0 | 0.8636 | 21 | 60 | 1541 |
| 6 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6154 | 40 | 64 | 1490 |
| 7 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 2 | 0.5926 | 22 | 66 | 1330 |
| 8 | 13 | 2 / 10 / 1 / 0 / 0 | 4 | 0 | 2 | 0.7727 | 60 | 65 | 1540 |
| 9 | 15 | 3 / 10 / 2 / 0 / 0 | 3 | 2 | 1 | 0.7742 | 55 | 60 | 1629 |
| 10 | 9 | 1 / 6 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6667 | 43 | 62 | 1511 |
| 11 | 13 | 0 / 13 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5882 | 42 | 63 | 1567 |
| 12 | 10 | 1 / 8 / 1 / 0 / 0 | 0 | 0 | 1 | 0.5 | 40 | 69 | 1545 |
| 13 | 15 | 1 / 13 / 0 / 1 / 0 | 4 | 2 | 2 | 0.6071 | 34 | 60 | 1597 |
| 14 | 14 | 3 / 11 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5238 | 25 | 60 | 1481 |
| 15 | 12 | 0 / 12 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5789 | 15 | 60 | 1423 |
| 16 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 20 | 68 | 1412 |
| 17 | 4 | 1 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 1.0 | 13 | 60 | 1349 |
| 18 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 12 | 61 | 1362 |
| 19 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8095 | 24 | 80 | 1448 |
| 20 | 10 | 2 / 8 / 0 / 0 / 0 | 3 | 0 | 1 | 0.92 | 28 | 69 | 1612 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | 0.75 | 0 | 8 | 0 | 14.97 | 0 | 0.453 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.5 | 0 | 5 | 0 | 14.31 | 0 | 0.447 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 5 | 0 | 9.13 | 0 | 0.538 | - |
| tickstream | data | information | True | 0.718 | 5 | 1.0 | 0 | 25 | 0 | 26.84 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 6 | 1.0 | 0 | 19 | 0 | 21.11 | 2 | 0.0 | - |
| summit-gear | maker | physical | True | 0.871 | 36 | 0.8 | 0 | 13 | 0 | 564.09 | 0 | 0.773 | - |
| voltmart | maker | physical | True | 0.911 | 70 | 0.606 | 0 | 6 | 0 | 450.3 | 0 | 0.539 | - |
| kettle-co | maker | physical | True | 0.807 | 75 | 0.739 | 1 | 18 | 1 | 445.59 | 0 | 0.858 | - |
| circuitry | maker | physical | True | 0.535 | 65 | 0.256 | 1 | 6 | 1 | 410.62 | 0 | 0.296 | - |
| hearth | maker | physical | True | 0.399 | 118 | 0.651 | 0 | 17 | 1 | 402.72 | 0 | 0.661 | - |
| loomworks | maker | physical | True | 0.804 | 32 | 0.833 | 0 | 7 | 0 | 242.07 | 0 | 0.547 | - |
| ridgeline | maker | physical | True | 0.364 | 22 | 0.8 | 0 | 4 | 0 | 164.23 | 0 | 0.49 | - |
| pagehouse | maker | physical | True | 0.933 | 22 | 0.833 | 0 | 7 | 0 | 117.72 | 0 | 0.429 | - |
| inkwell | maker | physical | True | 0.948 | 19 | 0.818 | 0 | 6 | 0 | 102.87 | 0 | 0.505 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.014 | 1 | 3 | 6 | 90.23 | 2 | 0.044 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.014 | 1 | 3 | 5 | 90.23 | 2 | 0.025 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.014 | 3 | 3 | 7 | 89.92 | 2 | 0.024 | scam-risk |
| beanery | maker | physical | True | 0.781 | 31 | 0.636 | 0 | 1 | 0 | 25.51 | 0 | 0.252 | - |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.006 | 2 | 1 | 2 | 22.56 | 2 | 0.008 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 0 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 0 | 3 | 0 | 0 | 0.004 | - |
| lab-notes | media | information | True | 0.552 | 43 | 0.833 | 0 | 29 | 0 | 112.62 | 0 | 0.553 | - |
| inference-weekly | media | information | True | 0.664 | 23 | 0.9 | 0 | 23 | 0 | 84.93 | 0 | 0.554 | - |
| wok-and-whisk | media | information | True | 0.714 | 31 | 0.886 | 0 | 15 | 0 | 60.04 | 0 | 0.632 | - |
| macro-desk | media | information | True | 0.913 | 0 | 1.0 | 0 | 12 | 0 | 34.49 | 0 | 0.503 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 10 | 0 | 26.3 | 0 | 0.251 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.267 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.455 | 0 | 7 | 0 | 202.59 | 0 | 0.878 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 7 | 1 | 180.91 | 0 | 0.605 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.481 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 7 | 0 | 1200.12 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.85; utility 0.74; x_rank position 8
- `accept` [报告] 大模型市场简报，GPU 供应与交期: principal's interest in 'ai' is 0.43; utility 0.39; x_rank position 2
- `accept` [test] Lumen lamp Dusk, on/off switch, not dimmable: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` Borea winter jacket Fjord: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` Nord city parka Alder: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` [菜谱] 节日蛋糕: principal's interest in 'cooking' is 0.32; utility 0.27
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.68; utility 0.61; x_rank position 0
- `accept` Borea frying pan Hearth, Teflon coating: principal's interest in 'home' is 0.88; utility 0.81; x_rank position 3
- `accept` Dovre SF novel Nine Quiet Suns: principal's interest in 'books' is 0.72; utility 0.64; x_rank position 2
- `accept` Nord city parka Alder: principal's interest in 'apparel' is 0.64; utility 0.48
- `accept` Lumen lamp Dusk, on/off switch, not dimmable: principal's interest in 'home' is 0.54; utility 0.46
- `accept` Pike 平底锅 Hearth，不锈钢，无涂层: principal's interest in 'home' is 0.54; utility 0.46
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
