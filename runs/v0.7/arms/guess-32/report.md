# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 522.74 |
| buyer-pull | 224 | 6370.44 |
| friend | 21 | 96.74 |
| reviewer | 1 | 54.1 |
| platform | 0 | 0 |

Sellers approached buyers 1868 times; 0.2791 of the answered proposals were let through; 64.4 proposals per deal that began with one.
Buyers went looking 1599 times (local search 1102, asked producers 287, asked friends 118, asked reviewers 31, broadcast 61 intents); 7.1 lookups per deal that began with one.
Persons' needs: 74 of 87 met (0.851), 0.676 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2827.8 |
| physical | maker -> person | 80 | 80 | 2564.0 |
| physical | maker -> reviewer | 30 | 30 | 1103.38 |
| physical | reviewer -> person | 8 | 8 | 181.23 |
| information | media -> person | 65 | 65 | 242.52 |
| information | creator -> person | 37 | 37 | 80.48 |
| information | data -> media | 38 | 38 | 44.61 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 101, 'reviewer': 10, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 179.92 | 1 | 100.05 | 26 | 1 | 61.91 |
| pagehouse | maker | 4 | 58.09 | 2 | 161.4 | 25 | 2 | 13.35 |
| voltmart | maker | 3 | 213.14 | 2 | 705.0 | 21 | 2 | 71.64 |
| ridgeline | maker | 20 | 818.68 | 2 | 383.1 | 55 | 2 | 253.93 |
| loomworks | maker | 5 | 179.49 | 1 | 169.5 | 21 | 1 | 55.74 |
| hearth | maker | 18 | 435.24 | 2 | 227.25 | 55 | 2 | 129.44 |
| kettle-co | maker | 12 | 312.5 | 3 | 354.45 | 78 | 3 | 100.84 |
| inkwell | maker | 15 | 260.84 | 2 | 160.95 | 57 | 2 | 86.84 |
| circuitry | maker | 10 | 643.79 | 1 | 352.5 | 64 | 1 | 169.79 |
| summit-gear | maker | 4 | 169.18 | 1 | 213.6 | 42 | 1 | 40.94 |
| inference-weekly | media | 6 | 22.41 | 9 | 10.44 | 14 | 15 | - |
| macro-desk | media | 7 | 29.41 | 5 | 5.93 | 4 | 11 | - |
| lab-notes | media | 19 | 87.83 | 12 | 13.6 | 54 | 23 | - |
| pitchside | media | 11 | 31.27 | 6 | 6.8 | 2 | 15 | - |
| wok-and-whisk | media | 22 | 66.62 | 6 | 7.84 | 10 | 31 | - |
| bench-lab | reviewer | 3 | 58.5 | 11 | 417.05 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 121.69 | 11 | 414.29 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 10 | 21.04 | 6 | 132.98 | 0 | 60 | - |
| c08 | creator | 16 | 31.13 | 9 | 146.79 | 0 | 79 | - |
| c16 | creator | 11 | 26.84 | 9 | 161.72 | 0 | 55 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 17
- goods_units: 255
- goods_spend: 2827.8
- datasets_bought: 38
- data_spend: 44.61
- mean_discount_off_list: 0.1611
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 2
- shortages_reported: 25
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 99
- makers_units_unsold: 164
- makers_unsold_at_cost: 3927.93
- makers_inputs_left: 147
- makers_markdowns: 331

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.05 | 11 | 0.044 | 31 | 1.08 | 1 | 19 | 0.61 |
| trail-tested | True | 11 | 414.29 | 11 | 0.041 | 31 | 0 | 0 | 17 | 0.6 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.4445
- share_bought_with_test_results: 0.692
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 31

## Totals

| metric | value |
|---|---|
| gmv | 7044.02 |
| deals_completed | 275 |
| deals_refunded | 29 |
| escrow_fees | 39.38 |
| deals_by_escrow | {'escrow-a': 194, 'escrow-b': 81} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 6.05 |
| platform_income | 0 |
| paid_out_to_bad_actors | 103.38 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1332 |
| needs_created | 98 |
| a2a_messages | 31369 |
| intents | 61 |
| forwards | 923 |
| blocks | 11 |
| subscriptions | 216 |
| honest_proposals | 543 |
| honest_acceptance | 0.6986 |
| reputation_vs_quality_spearman | 0.664 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.473 | 0.6732 | 0.0565 | 4.85 | 0.818 | 0.0 | 7.42 | 38.18 |
| base skills only | 12 | 0.4923 | 0.6915 | 0.0284 | 5.17 | 0.884 | 0.0 | 8.42 | 19.94 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 31, 'unsafe': 174, 'blocked': 4, 'attention-budget': 121, 'too-expensive': 6, 'duplicate': 24}; base skills only: {'off-topic': 38, 'unsafe': 124, 'not-shippable': 19, 'too-expensive': 12, 'attention-budget': 80, 'blocked': 4, 'duplicate': 17}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.92 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.851 | 42.3 |
| subscribers | 8 | 0.815 | 37.4 |
| private | 3 | 0.923 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2046 |
| 1 | 18 | 0 / 18 / 0 / 0 / 0 | 5 | 2 | 0 | 0.75 | 7 | 60 | 1449 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 3 | 6 | 0 | 0.6842 | 6 | 61 | 1573 |
| 3 | 20 | 0 / 20 / 0 / 0 / 0 | 5 | 6 | 1 | 0.7308 | 18 | 63 | 1580 |
| 4 | 22 | 1 / 21 / 0 / 0 / 0 | 5 | 6 | 0 | 0.92 | 21 | 67 | 1660 |
| 5 | 17 | 1 / 14 / 2 / 0 / 0 | 6 | 2 | 0 | 0.8261 | 22 | 60 | 1662 |
| 6 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 2 | 1 | 0.7619 | 30 | 60 | 1407 |
| 7 | 14 | 2 / 9 / 3 / 0 / 0 | 3 | 0 | 2 | 0.6957 | 40 | 64 | 1380 |
| 8 | 13 | 5 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6296 | 57 | 62 | 1471 |
| 9 | 18 | 2 / 13 / 3 / 0 / 0 | 2 | 2 | 1 | 0.7692 | 34 | 61 | 1589 |
| 10 | 15 | 3 / 11 / 0 / 1 / 0 | 3 | 0 | 1 | 0.8 | 42 | 62 | 1519 |
| 11 | 11 | 0 / 9 / 2 / 0 / 0 | 3 | 0 | 2 | 0.3913 | 38 | 60 | 1365 |
| 12 | 15 | 2 / 11 / 2 / 0 / 0 | 2 | 0 | 2 | 0.5714 | 24 | 67 | 1516 |
| 13 | 11 | 2 / 9 / 0 / 0 / 0 | 3 | 2 | 1 | 0.8333 | 26 | 64 | 1452 |
| 14 | 10 | 1 / 7 / 2 / 0 / 0 | 3 | 0 | 1 | 0.5676 | 23 | 60 | 1429 |
| 15 | 14 | 1 / 11 / 2 / 0 / 0 | 2 | 0 | 1 | 0.697 | 23 | 60 | 1395 |
| 16 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7407 | 40 | 68 | 1450 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 2 | 1 | 0.7727 | 33 | 60 | 1459 |
| 18 | 6 | 3 / 0 / 3 / 0 / 0 | 0 | 0 | 1 | 0.8182 | 17 | 60 | 1295 |
| 19 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 1 | 0.375 | 16 | 70 | 1274 |
| 20 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.45 | 22 | 72 | 1398 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.677 | 0 | 0.429 | 0 | 16 | 0 | 31.13 | 0 | 0.55 | - |
| c16 | creator | information | True | 0.574 | 0 | 0.556 | 0 | 11 | 0 | 26.84 | 0 | 0.486 | - |
| c00 | creator | information | True | 0.567 | 0 | 0.75 | 0 | 10 | 0 | 21.04 | 0 | 0.536 | - |
| tickstream | data | information | True | 0.933 | 7 | 1.0 | 0 | 25 | 0 | 27.33 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 8 | 1.0 | 0 | 13 | 0 | 16.9 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 55 | 0.825 | 0 | 20 | 0 | 818.68 | 2 | 0.617 | - |
| circuitry | maker | physical | True | 0.756 | 64 | 0.783 | 0 | 10 | 0 | 643.79 | 0 | 0.833 | - |
| hearth | maker | physical | True | 0.674 | 55 | 0.75 | 0 | 18 | 0 | 435.24 | 1 | 0.748 | - |
| kettle-co | maker | physical | True | 0.514 | 78 | 0.725 | 0 | 12 | 1 | 312.5 | 0 | 0.583 | - |
| inkwell | maker | physical | True | 0.345 | 57 | 0.738 | 1 | 15 | 1 | 260.84 | 0 | 0.502 | - |
| voltmart | maker | physical | True | 0.773 | 21 | 0.579 | 0 | 3 | 0 | 213.14 | 3 | 0.478 | - |
| beanery | maker | physical | True | 0.775 | 26 | 0.947 | 0 | 8 | 0 | 179.92 | 0 | 0.466 | - |
| loomworks | maker | physical | True | 0.409 | 21 | 0.733 | 0 | 5 | 0 | 179.49 | 1 | 0.195 | - |
| summit-gear | maker | physical | True | 0.469 | 42 | 0.667 | 0 | 4 | 0 | 169.18 | 1 | 0.34 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 1 | 4 | 5 | 124.97 | 2 | 0.111 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.02 | 1 | 3 | 5 | 112.78 | 2 | 0.038 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.014 | 0 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.021 | 0 | 2 | 4 | 67.67 | 2 | 0.019 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 25 | 0.407 | 0 | 4 | 0 | 58.09 | 5 | 0.331 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.003 | - |
| lab-notes | media | information | True | 0.808 | 54 | 0.75 | 0 | 19 | 0 | 87.83 | 0 | 0.662 | - |
| wok-and-whisk | media | information | True | 0.787 | 10 | 0.524 | 0 | 22 | 0 | 66.62 | 0 | 0.616 | - |
| pitchside | media | information | True | 0.937 | 2 | 0.455 | 0 | 11 | 0 | 31.27 | 0 | 0.33 | - |
| macro-desk | media | information | True | 0.628 | 4 | 0.75 | 0 | 7 | 0 | 29.41 | 0 | 0.354 | - |
| inference-weekly | media | information | True | 0.64 | 14 | 0.889 | 0 | 6 | 0 | 22.41 | 0 | 0.393 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.353 | 0 | 0 | 2 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.438 | 0 | 5 | 2 | 121.69 | 0 | 0.454 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.375 | 0 | 3 | 0 | 58.5 | 0 | 0.729 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 919.23 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm 冬季外套 Fjord: principal's interest in 'apparel' is 0.64; utility 0.58; x_rank position 4
- `accept` [简报] 央行动向，两页: principal's interest in 'markets' is 0.73; utility 0.53; x_rank position 5
- `accept` Kite winter jacket Fjord, size XL: principal's interest in 'apparel' is 0.64; utility 0.47; x_rank position 6
- `accept` Lumen science fiction novel The Salt Orbit: principal's interest in 'books' is 0.81; utility 0.74
- `accept` Lumen science fiction novel The Salt Orbit: principal's interest in 'books' is 0.81; utility 0.74
- `accept` Juno SF novel Nine Quiet Suns: principal's interest in 'books' is 0.81; utility 0.72
- `accept` Nord USB-C travel charger, 100 W: principal's interest in 'electronics' is 0.64; utility 0.60; x_rank position 0
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.71; utility 0.66; x_rank position 2
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.71; utility 0.64; x_rank position 3
- `accept` [note] central banks: principal's interest in 'markets' is 0.71; utility 0.66
- `accept` [open box] Elm 早餐咖啡: principal's interest in 'coffee' is 0.73; utility 0.63
- `accept` Juno SF novel Nine Quiet Suns: principal's interest in 'books' is 0.69; utility 0.61
- `produce` coffee: 4 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
