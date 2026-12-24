# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 652.1 |
| buyer-pull | 201 | 5522.0 |
| friend | 30 | 380.99 |
| reviewer | 2 | 97.51 |
| platform | 0 | 0 |

Sellers approached buyers 2048 times; 0.3417 of the answered proposals were let through; 53.9 proposals per deal that began with one.
Buyers went looking 1747 times (local search 1153, asked producers 334, asked friends 162, asked reviewers 39, broadcast 59 intents); 8.7 lookups per deal that began with one.
Persons' needs: 69 of 89 met (0.775), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2507.94 |
| physical | supplier -> maker | 14 | 210 | 2316.45 |
| physical | maker -> reviewer | 28 | 28 | 1093.75 |
| physical | reviewer -> person | 14 | 14 | 361.18 |
| information | media -> person | 48 | 48 | 201.15 |
| information | creator -> person | 46 | 46 | 118.43 |
| information | data -> media | 44 | 44 | 53.7 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 1, 'media': 134, 'reviewer': 16, 'creator': 21}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 108.63 | 1 | 105.15 | 53 | 1 | 33.02 |
| pagehouse | maker | 11 | 179.17 | 1 | 78.6 | 33 | 1 | 50.15 |
| voltmart | maker | 8 | 545.51 | 1 | 326.55 | 45 | 1 | 170.43 |
| ridgeline | maker | 10 | 409.65 | 2 | 386.55 | 104 | 2 | 131.57 |
| loomworks | maker | 18 | 587.87 | 2 | 332.4 | 87 | 2 | 164.15 |
| hearth | maker | 15 | 346.75 | 2 | 233.4 | 60 | 2 | 93.53 |
| kettle-co | maker | 6 | 148.98 | 2 | 233.4 | 44 | 2 | 52.22 |
| inkwell | maker | 7 | 117.76 | 1 | 78.6 | 37 | 1 | 37.14 |
| circuitry | maker | 9 | 599.14 | 1 | 326.55 | 84 | 1 | 174.56 |
| summit-gear | maker | 1 | 57.48 | 1 | 215.25 | 17 | 1 | 24.48 |
| inference-weekly | media | 5 | 26.34 | 10 | 12.3 | 35 | 22 | - |
| macro-desk | media | 7 | 27.12 | 4 | 4.76 | 4 | 4 | - |
| lab-notes | media | 9 | 42.94 | 11 | 13.5 | 21 | 19 | - |
| pitchside | media | 9 | 29.91 | 8 | 8.88 | 35 | 15 | - |
| wok-and-whisk | media | 18 | 69.39 | 11 | 14.26 | 23 | 42 | - |
| bench-lab | reviewer | 5 | 126.33 | 9 | 343.56 | 0 | 68 | - |
| trail-tested | reviewer | 9 | 232.44 | 11 | 478.15 | 2 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 17 | 49.04 | 9 | 172.32 | 6 | 30 | - |
| c08 | creator | 20 | 41.47 | 8 | 238.8 | 1 | 60 | - |
| c16 | creator | 9 | 25.37 | 10 | 146.26 | 5 | 98 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 14
- goods_units: 210
- goods_spend: 2316.45
- datasets_bought: 44
- data_spend: 53.7
- mean_discount_off_list: 0.1598
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 1
- shortages_reported: 13
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 90
- makers_units_unsold: 127
- makers_unsold_at_cost: 3210.72
- makers_inputs_left: 149
- makers_markdowns: 285

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.56 | 9 | 0.03 | 39 | 0 | 0 | 19 | 0.621 |
| trail-tested | True | 11 | 478.15 | 11 | 0.035 | 39 | 4.88 | 2 | 14 | 0.55 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.113 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.5639
- share_bought_with_test_results: 0.696
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 2
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6652.6 |
| deals_completed | 271 |
| deals_refunded | 26 |
| escrow_fees | 37.65 |
| deals_by_escrow | {'escrow-a': 192, 'escrow-b': 79} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 21.33 |
| platform_income | 0 |
| paid_out_to_bad_actors | 194.76 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1426 |
| needs_created | 100 |
| a2a_messages | 32876 |
| intents | 59 |
| forwards | 1364 |
| blocks | 15 |
| subscriptions | 238 |
| honest_proposals | 702 |
| honest_acceptance | 0.73 |
| reputation_vs_quality_spearman | 0.625 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4749 | 0.6586 | 0.0607 | 4.9 | 0.711 | 0.0 | 7.33 | 35.37 |
| base skills only | 12 | 0.4744 | 0.6577 | 0.0619 | 5.45 | 0.824 | 0.0 | 8.08 | 27.69 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 182, 'off-topic': 75, 'blocked': 4, 'attention-budget': 126, 'too-expensive': 17, 'duplicate': 36, 'disliked-category': 4}; base skills only: {'off-topic': 21, 'unsafe': 159, 'duplicate': 36, 'not-shippable': 21, 'too-expensive': 37, 'attention-budget': 93, 'disliked-category': 1, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.771 | 66.2 |
| subscribers | 8 | 0.741 | 38.0 |
| private | 3 | 0.857 | 21.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.85 | 6 | 60 | 2027 |
| 1 | 24 | 5 / 14 / 5 / 0 / 0 | 4 | 4 | 0 | 0.8837 | 47 | 60 | 1654 |
| 2 | 25 | 3 / 22 / 0 / 0 / 0 | 10 | 6 | 0 | 0.9474 | 37 | 61 | 1786 |
| 3 | 23 | 2 / 21 / 0 / 0 / 0 | 7 | 5 | 0 | 0.7778 | 34 | 63 | 1723 |
| 4 | 21 | 3 / 17 / 1 / 0 / 0 | 6 | 4 | 0 | 0.6875 | 36 | 71 | 1675 |
| 5 | 23 | 2 / 17 / 3 / 1 / 0 | 4 | 3 | 0 | 0.5 | 15 | 60 | 1731 |
| 6 | 14 | 0 / 13 / 1 / 0 / 0 | 4 | 0 | 0 | 0.6047 | 40 | 62 | 1577 |
| 7 | 22 | 6 / 13 / 3 / 0 / 0 | 3 | 0 | 0 | 0.6977 | 53 | 68 | 1654 |
| 8 | 6 | 0 / 4 / 2 / 0 / 0 | 2 | 0 | 1 | 0.9167 | 36 | 65 | 1457 |
| 9 | 17 | 0 / 16 / 1 / 0 / 0 | 3 | 2 | 0 | 0.7174 | 64 | 60 | 1694 |
| 10 | 12 | 2 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7632 | 63 | 60 | 1511 |
| 11 | 8 | 3 / 4 / 1 / 0 / 0 | 0 | 0 | 3 | 0.6471 | 59 | 64 | 1404 |
| 12 | 12 | 3 / 6 / 3 / 0 / 0 | 1 | 0 | 0 | 0.5789 | 34 | 70 | 1532 |
| 13 | 8 | 0 / 6 / 2 / 0 / 0 | 1 | 2 | 2 | 0.5652 | 24 | 60 | 1471 |
| 14 | 7 | 1 / 5 / 1 / 0 / 0 | 0 | 0 | 1 | 0.7407 | 33 | 60 | 1352 |
| 15 | 5 | 0 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8421 | 26 | 60 | 1375 |
| 16 | 9 | 2 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.76 | 39 | 68 | 1482 |
| 17 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 2 | 0 | 0.9333 | 14 | 60 | 1412 |
| 18 | 6 | 2 / 4 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8462 | 20 | 60 | 1404 |
| 19 | 11 | 0 / 7 / 3 / 1 / 0 | 0 | 0 | 1 | 0.5714 | 14 | 70 | 1537 |
| 20 | 8 | 1 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6 | 8 | 75 | 1418 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 6 | 0.786 | 0 | 17 | 0 | 49.04 | 0 | 0.67 | - |
| c08 | creator | information | True | 0.501 | 1 | 0.25 | 0 | 20 | 0 | 41.47 | 0 | 0.688 | - |
| c16 | creator | information | True | 0.731 | 5 | 1.0 | 0 | 9 | 0 | 25.37 | 0 | 0.608 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 22 | 0 | 26.65 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.927 | 3 | - | 0 | 22 | 0 | 26.61 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.313 | 84 | 0.644 | 1 | 9 | 0 | 599.14 | 1 | 0.584 | - |
| loomworks | maker | physical | True | 0.501 | 87 | 0.845 | 1 | 18 | 2 | 587.87 | 0 | 0.652 | - |
| voltmart | maker | physical | True | 0.796 | 45 | 0.677 | 0 | 8 | 0 | 545.51 | 1 | 0.684 | - |
| ridgeline | maker | physical | True | 0.665 | 104 | 0.824 | 0 | 10 | 0 | 409.65 | 0 | 0.799 | - |
| hearth | maker | physical | True | 0.458 | 60 | 0.596 | 1 | 15 | 1 | 346.75 | 0 | 0.549 | - |
| pagehouse | maker | physical | True | 0.873 | 33 | 0.875 | 1 | 11 | 1 | 179.17 | 0 | 0.339 | - |
| kettle-co | maker | physical | True | 0.416 | 44 | 0.514 | 0 | 6 | 1 | 148.98 | 2 | 0.323 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 267 | 0.058 | 1 | 4 | 5 | 135.34 | 2 | 0.071 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 37 | 0.955 | 0 | 7 | 0 | 117.76 | 0 | 0.414 | - |
| beanery | maker | physical | True | 0.896 | 53 | 0.656 | 0 | 5 | 0 | 108.63 | 0 | 0.558 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.072 | 0 | 4 | 4 | 107.84 | 2 | 0.103 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.007 | 1 | 3 | 5 | 85.88 | 2 | 0.047 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.048 | 0 | 2 | 4 | 67.67 | 2 | 0.036 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.031 | 2 | 2 | 2 | 67.47 | 2 | 0.083 | scam-risk |
| summit-gear | maker | physical | True | 0.616 | 17 | 0.692 | 0 | 1 | 0 | 57.48 | 0 | 0.249 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.598 | 23 | 0.838 | 0 | 18 | 0 | 69.39 | 0 | 0.619 | - |
| lab-notes | media | information | True | 0.699 | 21 | 0.727 | 0 | 9 | 0 | 42.94 | 0 | 0.417 | - |
| pitchside | media | information | True | 0.933 | 35 | 0.963 | 0 | 9 | 0 | 29.91 | 0 | 0.673 | - |
| macro-desk | media | information | True | 0.671 | 4 | 0.667 | 0 | 7 | 0 | 27.12 | 0 | 0.411 | - |
| inference-weekly | media | information | True | 0.754 | 35 | 0.683 | 0 | 5 | 0 | 26.34 | 0 | 0.253 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.484 | 0 | 0 | 1 | 0 | 0 | 0.023 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.571 | 0 | 9 | 0 | 232.44 | 0 | 0.958 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 5 | 0 | 126.33 | 0 | 0.771 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.517 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 864.01 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 4 | 0 | 715.36 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm 冬季外套 Fjord: principal's interest in 'apparel' is 0.89; utility 0.65; x_rank position 6
- `accept` Faro compact keyboard, US layout (ANSI, QWERTY): principal's interest in 'electronics' is 0.86; utility 0.63; x_rank position 8
- `reject` [report] LLM market brief: relevant, but attention for this tick is used up
- `reject` [note] central banks, 60 pages with an appendix: relevant, but attention for this tick is used up
- `reject` [note] rates outlook, two pages: relevant, but attention for this tick is used up
- `reject` [报告] 大模型市场简报，每百万 token 的推理成本: above the principal's price ceiling
- `reject` [test] Aster 机械键盘，美式 QWERTY 布局: the same text in another offer
- `accept` [report] LLM market brief, first quarter of 2026: principal's interest in 'ai' is 0.75; utility 0.70; x_rank position 1
- `reject` [test] Calla compact keyboard: the same text in another offer
- `accept` [文章] 遥远之处，讲黑洞: principal's interest in 'science' is 0.73; utility 0.67
- `reject` [test] Lumen city parka Alder: the same text in another offer
- `reject` [test] Nord city parka Alder, size XL: the same text in another offer
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 1 open intents, acceptance so far 53%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 6 not reached yet, 6 open intents, acceptance so far 80%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
