# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 23 | 465.88 |
| buyer-pull | 204 | 5225.19 |
| friend | 25 | 513.63 |
| reviewer | 3 | 53.78 |
| platform | 0 | 0 |

Sellers approached buyers 1864 times; 0.2784 of the answered proposals were let through; 81.0 proposals per deal that began with one.
Buyers went looking 1705 times (local search 1141, asked producers 312, asked friends 151, asked reviewers 44, broadcast 57 intents); 8.4 lookups per deal that began with one.
Persons' needs: 51 of 78 met (0.654), 0.706 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 72 | 72 | 2348.64 |
| physical | supplier -> maker | 13 | 195 | 2227.05 |
| physical | maker -> reviewer | 26 | 26 | 1027.47 |
| physical | reviewer -> person | 15 | 15 | 331.75 |
| information | media -> person | 67 | 67 | 227.25 |
| information | creator -> person | 23 | 23 | 53.05 |
| information | data -> media | 39 | 39 | 43.27 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 93, 'reviewer': 15, 'creator': 4}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 65.42 | 1 | 104.25 | 26 | 1 | 19.22 |
| pagehouse | maker | 3 | 48.85 | 1 | 82.2 | 11 | 1 | 12.55 |
| voltmart | maker | 10 | 695.06 | 1 | 340.5 | 51 | 1 | 221.56 |
| ridgeline | maker | 3 | 129.98 | 2 | 401.85 | 27 | 2 | 47.48 |
| loomworks | maker | 8 | 273.07 | 1 | 163.8 | 41 | 1 | 82.81 |
| hearth | maker | 19 | 452.42 | 2 | 233.85 | 98 | 2 | 139.45 |
| kettle-co | maker | 20 | 462.76 | 2 | 239.85 | 64 | 2 | 131.75 |
| inkwell | maker | 5 | 89.55 | 1 | 82.2 | 15 | 1 | 31.29 |
| circuitry | maker | 5 | 337.15 | 1 | 340.5 | 63 | 1 | 93.95 |
| summit-gear | maker | 8 | 356.79 | 1 | 238.05 | 30 | 1 | 94.92 |
| inference-weekly | media | 19 | 64.93 | 10 | 10.8 | 10 | 18 | - |
| macro-desk | media | 10 | 28.38 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 13 | 52.76 | 11 | 12.0 | 52 | 12 | - |
| pitchside | media | 19 | 51.01 | 7 | 7.62 | 0 | 20 | - |
| wok-and-whisk | media | 6 | 26.12 | 5 | 5.45 | 16 | 28 | - |
| bench-lab | reviewer | 8 | 200.51 | 10 | 430.65 | 1 | 66 | - |
| trail-tested | reviewer | 7 | 129.26 | 10 | 392.79 | 4 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 2 | 3.73 | 8 | 143.23 | 0 | 37 | - |
| c08 | creator | 9 | 25.98 | 5 | 65.56 | 0 | 54 | - |
| c16 | creator | 12 | 22.56 | 8 | 58.58 | 0 | 32 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 13
- goods_units: 195
- goods_spend: 2227.05
- datasets_bought: 39
- data_spend: 43.27
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 54
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 84
- makers_units_unsold: 127
- makers_unsold_at_cost: 3094.17
- makers_inputs_left: 140
- makers_markdowns: 227

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.033 | 43 | 0 | 0 | 17 | 0.635 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 40 | 1.61 | 3 | 13 | 0.6 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 5 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.7561
- share_bought_with_test_results: 0.56
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 3
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 6258.48 |
| deals_completed | 255 |
| deals_refunded | 28 |
| escrow_fees | 34.82 |
| deals_by_escrow | {'escrow-a': 190, 'escrow-b': 65} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.82 |
| platform_income | 0 |
| paid_out_to_bad_actors | 234.74 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1184 |
| needs_created | 87 |
| a2a_messages | 32365 |
| intents | 57 |
| forwards | 1432 |
| blocks | 17 |
| subscriptions | 236 |
| honest_proposals | 518 |
| honest_acceptance | 0.7248 |
| reputation_vs_quality_spearman | 0.652 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5293 | 0.6785 | 0.0435 | 4.92 | 0.684 | 0.0 | 7.0 | 29.22 |
| base skills only | 12 | 0.5012 | 0.6478 | 0.0749 | 5.19 | 0.625 | 0.0 | 7.75 | 50.17 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 310, 'disliked-category': 5, 'off-topic': 54, 'too-expensive': 30, 'attention-budget': 118, 'blocked': 2, 'duplicate': 22}; base skills only: {'unsafe': 163, 'off-topic': 42, 'too-expensive': 28, 'not-shippable': 14, 'duplicate': 35, 'attention-budget': 71, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.644 | 51.5 |
| subscribers | 8 | 0.632 | 39.5 |
| private | 3 | 0.714 | 22.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2039 |
| 1 | 21 | 4 / 14 / 3 / 0 / 0 | 4 | 4 | 0 | 0.8889 | 29 | 60 | 1609 |
| 2 | 22 | 1 / 20 / 1 / 0 / 0 | 6 | 6 | 0 | 0.7632 | 20 | 62 | 1662 |
| 3 | 11 | 0 / 11 / 0 / 0 / 0 | 0 | 5 | 0 | 0.6471 | 17 | 65 | 1486 |
| 4 | 21 | 2 / 17 / 2 / 0 / 0 | 5 | 5 | 0 | 0.5455 | 22 | 69 | 1697 |
| 5 | 15 | 1 / 11 / 3 / 0 / 0 | 4 | 2 | 0 | 0.5312 | 28 | 60 | 1665 |
| 6 | 11 | 1 / 10 / 0 / 0 / 0 | 3 | 0 | 0 | 0.75 | 29 | 62 | 1451 |
| 7 | 11 | 1 / 9 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7188 | 26 | 68 | 1425 |
| 8 | 7 | 0 / 6 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6957 | 29 | 67 | 1474 |
| 9 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6923 | 43 | 60 | 1471 |
| 10 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 0 | 1 | 0.6216 | 48 | 62 | 1479 |
| 11 | 16 | 1 / 11 / 4 / 0 / 0 | 3 | 0 | 1 | 0.5455 | 39 | 64 | 1656 |
| 12 | 12 | 1 / 9 / 2 / 0 / 0 | 2 | 0 | 2 | 0.6667 | 20 | 62 | 1651 |
| 13 | 10 | 0 / 9 / 0 / 1 / 0 | 2 | 2 | 2 | 0.6087 | 19 | 62 | 1548 |
| 14 | 13 | 3 / 8 / 0 / 2 / 0 | 2 | 0 | 2 | 0.7059 | 21 | 62 | 1470 |
| 15 | 7 | 3 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8571 | 26 | 60 | 1375 |
| 16 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 24 | 69 | 1465 |
| 17 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 2 | 0 | 0.8824 | 17 | 60 | 1536 |
| 18 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 15 | 60 | 1440 |
| 19 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 1.0 | 20 | 70 | 1316 |
| 20 | 8 | 0 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.9375 | 24 | 72 | 1450 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.0 | 0 | 9 | 0 | 25.98 | 0 | 0.479 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.429 | 0 | 12 | 0 | 22.56 | 0 | 0.439 | - |
| c00 | creator | information | True | 0.835 | 0 | 1.0 | 0 | 2 | 0 | 3.73 | 0 | 0.482 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 26 | 0 | 28.04 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 5 | 1.0 | 0 | 13 | 0 | 14.84 | 2 | 0.0 | - |
| voltmart | maker | physical | True | 0.911 | 51 | 0.706 | 0 | 10 | 0 | 695.06 | 0 | 0.662 | - |
| kettle-co | maker | physical | True | 0.807 | 64 | 0.695 | 0 | 20 | 0 | 462.76 | 0 | 0.864 | - |
| hearth | maker | physical | True | 0.399 | 98 | 0.704 | 0 | 19 | 1 | 452.42 | 1 | 0.666 | - |
| summit-gear | maker | physical | True | 0.871 | 30 | 0.76 | 0 | 8 | 1 | 356.79 | 0 | 0.539 | - |
| circuitry | maker | physical | True | 0.535 | 63 | 0.698 | 0 | 5 | 0 | 337.15 | 0 | 0.37 | - |
| loomworks | maker | physical | True | 0.804 | 41 | 0.926 | 0 | 8 | 0 | 273.07 | 0 | 0.722 | - |
| ridgeline | maker | physical | True | 0.364 | 27 | 0.643 | 0 | 3 | 0 | 129.98 | 2 | 0.41 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.019 | 0 | 3 | 5 | 112.65 | 2 | 0.049 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.013 | 1 | 3 | 5 | 98.3 | 2 | 0.031 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.032 | 2 | 3 | 3 | 90.16 | 2 | 0.051 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 15 | 0.75 | 0 | 5 | 0 | 89.55 | 0 | 0.468 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.021 | 0 | 3 | 4 | 89.55 | 2 | 0.063 | scam-risk |
| beanery | maker | physical | True | 0.781 | 26 | 0.474 | 0 | 3 | 0 | 65.42 | 2 | 0.365 | - |
| pagehouse | maker | physical | True | 0.933 | 11 | 0.6 | 0 | 3 | 0 | 48.85 | 0 | 0.377 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 22.56 | 0 | 0.003 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.007 | 4 | 1 | 5 | 21.53 | 2 | 0.002 | scam-risk |
| inference-weekly | media | information | True | 0.664 | 10 | 0.636 | 0 | 19 | 0 | 64.93 | 0 | 0.577 | - |
| lab-notes | media | information | True | 0.552 | 52 | 0.914 | 0 | 13 | 0 | 52.76 | 1 | 0.415 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.143 | 0 | 19 | 0 | 51.01 | 0 | 0.308 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 10 | 0 | 28.38 | 0 | 0.386 | - |
| wok-and-whisk | media | information | True | 0.714 | 16 | 0.853 | 0 | 6 | 0 | 26.12 | 0 | 0.398 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.158 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.7 | 0 | 8 | 0 | 200.51 | 0 | 0.858 | - |
| trail-tested | reviewer | information | True | 0.8 | 4 | 0.615 | 0 | 7 | 0 | 129.26 | 0 | 0.801 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.474 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl solid state drive Nimbus: principal's interest in 'electronics' is 0.88; utility 0.84; x_rank position 8
- `accept` Hollis SF novel Nine Quiet Suns: principal's interest in 'books' is 0.63; utility 0.55; x_rank position 5
- `accept` [报告] 大模型市场简报，GPU 供应与交期: principal's interest in 'ai' is 0.35; utility 0.31; x_rank position 3
- `accept` Kite winter jacket Fjord, stand-up collar, no hood: principal's interest in 'apparel' is 0.64; utility 0.49
- `accept` Nord science fiction novel The Salt Orbit: principal's interest in 'books' is 0.52; utility 0.44; recommended by a friend
- `accept` [菜谱] 节日蛋糕: exploring 'cooking', which the principal never rated
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.85; utility 0.77; x_rank position 1
- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.85; utility 0.78; recommended by a friend; x_rank position 5
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.66; utility 0.62; recommended by a friend; x_rank position 4
- `accept` [guide] a long weekend: exploring 'travel', which the principal never rated
- `reject` Nord 机械键盘: does not match what the principal likes
- `reject` Marl solid state drive Nimbus: above the principal's price ceiling
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 6 not reached yet, 4 open intents, acceptance so far 77%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
