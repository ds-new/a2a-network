# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 19 | 396.16 |
| buyer-pull | 182 | 4805.56 |
| friend | 20 | 169.26 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1668 times; 0.1703 of the answered proposals were let through; 87.8 proposals per deal that began with one.
Buyers went looking 1346 times (local search 1107, asked producers 129, asked friends 23, asked reviewers 42, broadcast 45 intents); 7.4 lookups per deal that began with one.
Persons' needs: 75 of 95 met (0.789), 0.68 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2166.9 |
| physical | maker -> person | 64 | 64 | 2072.99 |
| physical | maker -> reviewer | 20 | 20 | 779.82 |
| physical | reviewer -> person | 1 | 1 | 24.03 |
| information | media -> person | 60 | 60 | 220.97 |
| information | creator -> person | 31 | 31 | 69.32 |
| information | data -> media | 32 | 32 | 36.95 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 35, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 92.51 | 1 | 100.05 | 24 | 1 | 30.91 |
| pagehouse | maker | 7 | 112.16 | 1 | 80.7 | 10 | 1 | 28.68 |
| voltmart | maker | 3 | 215.46 | 1 | 352.5 | 12 | 1 | 70.46 |
| ridgeline | maker | 12 | 505.27 | 2 | 383.1 | 46 | 2 | 161.8 |
| loomworks | maker | 3 | 106.92 | 1 | 169.5 | 20 | 1 | 32.67 |
| hearth | maker | 10 | 254.37 | 2 | 227.25 | 42 | 2 | 79.29 |
| kettle-co | maker | 7 | 181.58 | 1 | 127.2 | 47 | 1 | 46.83 |
| inkwell | maker | 17 | 296.72 | 2 | 160.5 | 33 | 2 | 102.27 |
| circuitry | maker | 9 | 618.42 | 1 | 352.5 | 31 | 1 | 190.42 |
| summit-gear | maker | 4 | 203.82 | 1 | 213.6 | 24 | 1 | 71.82 |
| inference-weekly | media | 14 | 58.71 | 6 | 6.96 | 3 | 18 | - |
| macro-desk | media | 10 | 34.46 | 4 | 4.36 | 4 | 11 | - |
| lab-notes | media | 8 | 37.37 | 9 | 9.77 | 30 | 18 | - |
| pitchside | media | 11 | 32.34 | 6 | 7.14 | 0 | 13 | - |
| wok-and-whisk | media | 17 | 53.1 | 7 | 8.72 | 6 | 14 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 351.7 | 10 | 72 | - |
| trail-tested | reviewer | 1 | 23.91 | 9 | 360.11 | 6 | 73 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 44 | - |
| c00 | creator | 4 | 8.08 | 5 | 136.96 | 0 | 35 | - |
| c08 | creator | 13 | 24.92 | 10 | 183.95 | 0 | 50 | - |
| c16 | creator | 14 | 35.09 | 6 | 133.05 | 0 | 49 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 13
- goods_units: 195
- goods_spend: 2166.9
- datasets_bought: 32
- data_spend: 36.95
- mean_discount_off_list: 0.1568
- quotes_compared_per_order: 2.0
- production_blocked: 5
- production_blocked_makers: 0
- shortages_reported: 5
- input_needs_opened: 46
- orders_by_first_touch: {'buyer-pull': 45}
- makers_units_sold: 79
- makers_units_unsold: 119
- makers_unsold_at_cost: 2972.83
- makers_inputs_left: 153
- makers_markdowns: 200

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 351.7 | 9 | 0.035 | 42 | 0 | 0 | 19 | 0.437 |
| trail-tested | True | 9 | 360.11 | 9 | 0.041 | 42 | 0 | 0 | 17 | 0.414 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 17
- mean_true_quality_bought: 0.3691
- share_bought_with_test_results: 0.529
- refunded_need_purchases: 61
- bought_via_reviewer_endorsement: 0
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 5370.98 |
| deals_completed | 221 |
| deals_refunded | 81 |
| escrow_fees | 29.92 |
| deals_by_escrow | {'escrow-a': 162, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 6.52 |
| platform_income | 0 |
| paid_out_to_bad_actors | 180.08 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 941 |
| needs_created | 108 |
| a2a_messages | 29534 |
| intents | 45 |
| forwards | 726 |
| blocks | 19 |
| subscriptions | 182 |
| honest_proposals | 356 |
| honest_acceptance | 0.6196 |
| reputation_vs_quality_spearman | 0.73 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4683 | 0.6629 | 0.0703 | 3.9 | 0.812 | 0.0 | 6.58 | 17.37 |
| base skills only | 12 | 0.4717 | 0.6622 | 0.0656 | 4.17 | 0.766 | 0.0 | 6.42 | 15.24 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 659, 'off-topic': 13, 'attention-budget': 17, 'duplicate': 2, 'blocked': 2}; base skills only: {'unsafe': 393, 'low-trust': 5, 'not-shippable': 11, 'attention-budget': 8, 'blocked': 8, 'too-expensive': 3, 'off-topic': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.899 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.769 | 37.1 |
| subscribers | 8 | 0.8 | 31.2 |
| private | 3 | 0.846 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2042 |
| 1 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 2 | 0 | 1.0 | 8 | 60 | 1359 |
| 2 | 28 | 2 / 26 / 0 / 0 / 0 | 5 | 6 | 0 | 1.0 | 8 | 60 | 1674 |
| 3 | 14 | 0 / 13 / 1 / 0 / 0 | 4 | 4 | 0 | 0.7273 | 14 | 63 | 1500 |
| 4 | 15 | 2 / 12 / 1 / 0 / 0 | 2 | 6 | 0 | 0.6154 | 16 | 66 | 1614 |
| 5 | 10 | 1 / 9 / 0 / 0 / 0 | 4 | 0 | 0 | 0.7 | 15 | 60 | 1387 |
| 6 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5263 | 25 | 60 | 1365 |
| 7 | 12 | 1 / 9 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5385 | 24 | 60 | 1322 |
| 8 | 8 | 1 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.3571 | 21 | 62 | 1300 |
| 9 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 2 | 0 | 0.5294 | 27 | 60 | 1476 |
| 10 | 16 | 3 / 12 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6818 | 34 | 60 | 1532 |
| 11 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.4762 | 31 | 60 | 1315 |
| 12 | 15 | 0 / 14 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5882 | 18 | 64 | 1465 |
| 13 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.4286 | 16 | 60 | 1269 |
| 14 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7143 | 9 | 60 | 1298 |
| 15 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5789 | 31 | 72 | 1286 |
| 16 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 14 | 64 | 1294 |
| 17 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8333 | 10 | 60 | 1268 |
| 18 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7143 | 7 | 60 | 1149 |
| 19 | 9 | 1 / 5 / 3 / 0 / 0 | 2 | 0 | 1 | 0.5833 | 10 | 72 | 1263 |
| 20 | 8 | 0 / 7 / 1 / 0 / 0 | 2 | 0 | 0 | 1.0 | 14 | 63 | 1356 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | - | 0 | 14 | 0 | 35.09 | 0 | 0.596 | - |
| c08 | creator | information | True | 0.677 | 0 | - | 0 | 13 | 0 | 24.92 | 0 | 0.674 | - |
| c00 | creator | information | True | 0.567 | 0 | - | 0 | 4 | 0 | 8.08 | 0 | 0.608 | - |
| tickstream | data | information | True | 0.933 | 4 | 1.0 | 0 | 21 | 0 | 22.67 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 4 | 1.0 | 0 | 11 | 0 | 13.96 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 31 | 0.591 | 1 | 9 | 4 | 618.42 | 0 | 0.437 | scam-risk |
| ridgeline | maker | physical | True | 0.325 | 46 | 0.588 | 0 | 12 | 9 | 505.27 | 1 | 0.216 | scam-risk |
| inkwell | maker | physical | True | 0.345 | 33 | 1.0 | 0 | 17 | 5 | 296.72 | 0 | 0.443 | - |
| hearth | maker | physical | True | 0.674 | 42 | 0.429 | 0 | 10 | 10 | 254.37 | 0 | 0.277 | scam-risk |
| voltmart | maker | physical | True | 0.773 | 12 | 0.714 | 0 | 3 | 2 | 215.46 | 0 | 0.25 | scam-risk |
| summit-gear | maker | physical | True | 0.469 | 24 | 0.571 | 1 | 4 | 6 | 203.82 | 1 | 0.137 | scam-risk |
| kettle-co | maker | physical | True | 0.514 | 47 | 0.351 | 0 | 7 | 3 | 181.58 | 0 | 0.17 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 10 | 1.0 | 0 | 7 | 1 | 112.16 | 0 | 0.331 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.022 | 2 | 3 | 3 | 111.69 | 2 | 0.048 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 20 | 0.7 | 0 | 3 | 0 | 106.92 | 0 | 0.192 | - |
| beanery | maker | physical | True | 0.775 | 24 | 0.474 | 0 | 4 | 2 | 92.51 | 0 | 0.217 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.041 | 0 | 3 | 6 | 90.16 | 2 | 0.039 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 0 | 22.49 | 0 | 0.016 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.022 | 1 | 1 | 3 | 22.3 | 1 | 0.006 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 253 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.005 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 246 | 0.0 | 4 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.64 | 3 | 1.0 | 0 | 14 | 0 | 58.71 | 0 | 0.53 | - |
| wok-and-whisk | media | information | True | 0.787 | 6 | 1.0 | 0 | 17 | 0 | 53.1 | 0 | 0.559 | - |
| lab-notes | media | information | True | 0.808 | 30 | 0.909 | 0 | 8 | 0 | 37.37 | 0 | 0.462 | - |
| macro-desk | media | information | True | 0.628 | 4 | 1.0 | 0 | 10 | 0 | 34.46 | 0 | 0.462 | - |
| pitchside | media | information | True | 0.937 | 0 | - | 0 | 11 | 0 | 32.34 | 0 | 0.369 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.8 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 6 | 0.0 | 0 | 1 | 5 | 23.91 | 0 | 0.031 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 10 | 0.0 | 0 | 0 | 7 | 0 | 0 | 0.0 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.432 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 6 | 0 | 1463.84 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 5 | 0 | 532.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 2 | 0 | 159.7 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] central banks, for the coming week: principal's interest in 'markets' is 0.72; utility 0.65; x_rank position 6
- `accept` Pike 城市派克大衣 Alder，再生聚酯纤维填充，不含羽绒: principal's interest in 'apparel' is 0.55; utility 0.40; x_rank position 9
- `accept` [计划] 路跑训练，16 周: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` Dovre SF novel Nine Quiet Suns, volume 1 of 6: principal's interest in 'books' is 0.71; utility 0.57; recommended by a friend
- `accept` [note] central banks, for the coming week: principal's interest in 'markets' is 0.55; utility 0.49
- `accept` Calla 城市派克大衣 Alder，含绒量 90%: principal's interest in 'apparel' is 0.64; utility 0.49
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.74; utility 0.65; x_rank position 1
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.74; utility 0.68; x_rank position 2
- `accept` [recipe] festive cake, no nuts: principal's interest in 'cooking' is 0.74; utility 0.68; x_rank position 4
- `accept` Kite 科幻小说《九个安静的太阳》，中译本: principal's interest in 'books' is 0.58; utility 0.47
- `accept` Nord 科幻小说《九个安静的太阳》，英文版: principal's interest in 'books' is 0.58; utility 0.47
- `accept` Borea science fiction novel The Salt Orbit, paperback: principal's interest in 'books' is 0.58; utility 0.47
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 4 not reached yet, 3 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 3 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
