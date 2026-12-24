# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 15 | 185.88 |
| buyer-pull | 231 | 5575.18 |
| friend | 31 | 255.77 |
| reviewer | 3 | 128.84 |
| platform | 0 | 0 |

Sellers approached buyers 1715 times; 0.2589 of the answered proposals were let through; 114.3 proposals per deal that began with one.
Buyers went looking 1888 times (local search 1205, asked producers 374, asked friends 196, asked reviewers 45, broadcast 68 intents); 8.2 lookups per deal that began with one.
Persons' needs: 68 of 95 met (0.716), 0.632 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2475.3 |
| physical | maker -> person | 62 | 62 | 2005.52 |
| physical | maker -> reviewer | 26 | 26 | 964.32 |
| physical | reviewer -> person | 13 | 13 | 272.44 |
| information | media -> person | 76 | 76 | 283.0 |
| information | creator -> person | 45 | 45 | 95.96 |
| information | data -> media | 42 | 42 | 49.13 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 112, 'reviewer': 17, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 127.86 | 1 | 100.05 | 25 | 1 | 37.19 |
| pagehouse | maker | 4 | 64.79 | 3 | 242.1 | 19 | 3 | 18.83 |
| voltmart | maker | 1 | 79.56 | 1 | 352.5 | 6 | 1 | 30.06 |
| ridgeline | maker | 18 | 757.87 | 2 | 383.1 | 41 | 2 | 247.02 |
| loomworks | maker | 3 | 110.45 | 1 | 169.5 | 20 | 1 | 38.4 |
| hearth | maker | 20 | 476.21 | 3 | 354.45 | 50 | 3 | 127.39 |
| kettle-co | maker | 6 | 150.6 | 2 | 227.25 | 44 | 2 | 46.65 |
| inkwell | maker | 12 | 208.77 | 1 | 80.25 | 31 | 1 | 68.57 |
| circuitry | maker | 10 | 668.94 | 1 | 352.5 | 33 | 1 | 187.94 |
| summit-gear | maker | 1 | 54.19 | 1 | 213.6 | 11 | 1 | 21.19 |
| inference-weekly | media | 8 | 33.24 | 8 | 9.28 | 15 | 8 | - |
| macro-desk | media | 9 | 36.8 | 6 | 7.02 | 6 | 11 | - |
| lab-notes | media | 20 | 90.29 | 13 | 15.13 | 41 | 22 | - |
| pitchside | media | 13 | 38.59 | 8 | 8.5 | 2 | 23 | - |
| wok-and-whisk | media | 26 | 77.63 | 7 | 9.2 | 9 | 35 | - |
| bench-lab | reviewer | 6 | 119.39 | 11 | 416.58 | 0 | 65 | - |
| trail-tested | reviewer | 7 | 151.29 | 11 | 411.72 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 40 | - |
| c00 | creator | 12 | 25.1 | 7 | 127.52 | 0 | 69 | - |
| c08 | creator | 23 | 44.36 | 6 | 97.22 | 0 | 77 | - |
| c16 | creator | 10 | 25.06 | 8 | 158.01 | 0 | 67 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 16
- goods_units: 240
- goods_spend: 2475.3
- datasets_bought: 42
- data_spend: 49.13
- mean_discount_off_list: 0.1595
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 3
- shortages_reported: 22
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 81
- makers_units_unsold: 146
- makers_unsold_at_cost: 3168.36
- makers_inputs_left: 169
- makers_markdowns: 255

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.58 | 11 | 0.044 | 45 | 0.58 | 1 | 19 | 0.568 |
| trail-tested | True | 11 | 411.72 | 11 | 0.041 | 45 | 2.19 | 2 | 17 | 0.573 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.4586
- share_bought_with_test_results: 0.704
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 2
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6145.67 |
| deals_completed | 280 |
| deals_refunded | 29 |
| escrow_fees | 34.13 |
| deals_by_escrow | {'escrow-a': 202, 'escrow-b': 78} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.25 |
| platform_income | 0 |
| paid_out_to_bad_actors | 111.09 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1075 |
| needs_created | 109 |
| a2a_messages | 31866 |
| intents | 68 |
| forwards | 785 |
| blocks | 20 |
| subscriptions | 217 |
| honest_proposals | 364 |
| honest_acceptance | 0.6526 |
| reputation_vs_quality_spearman | 0.729 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4728 | 0.6836 | 0.067 | 4.68 | 0.705 | 0.0 | 8.17 | 38.77 |
| base skills only | 12 | 0.4778 | 0.6431 | 0.0462 | 4.89 | 0.725 | 0.0 | 8.17 | 23.22 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 14, 'blocked': 7, 'unsafe': 169, 'attention-budget': 89, 'duplicate': 18, 'too-expensive': 5}; base skills only: {'off-topic': 51, 'unsafe': 137, 'not-shippable': 14, 'attention-budget': 58, 'blocked': 10, 'duplicate': 10, 'too-expensive': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.92 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.66 | 39.2 |
| subscribers | 8 | 0.767 | 36.2 |
| private | 3 | 0.8 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2028 |
| 1 | 13 | 0 / 12 / 1 / 0 / 0 | 4 | 2 | 0 | 0.8333 | 6 | 60 | 1373 |
| 2 | 26 | 0 / 26 / 0 / 0 / 0 | 4 | 6 | 0 | 0.55 | 5 | 61 | 1580 |
| 3 | 24 | 0 / 22 / 2 / 0 / 0 | 6 | 6 | 0 | 0.5789 | 12 | 63 | 1582 |
| 4 | 24 | 1 / 23 / 0 / 0 / 0 | 4 | 6 | 0 | 1.0 | 15 | 67 | 1620 |
| 5 | 22 | 0 / 21 / 1 / 0 / 0 | 5 | 4 | 0 | 0.9091 | 14 | 60 | 1669 |
| 6 | 13 | 3 / 10 / 0 / 0 / 0 | 4 | 0 | 1 | 0.7619 | 22 | 60 | 1448 |
| 7 | 13 | 1 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6154 | 25 | 64 | 1380 |
| 8 | 21 | 1 / 14 / 6 / 0 / 0 | 2 | 0 | 0 | 0.7407 | 26 | 62 | 1626 |
| 9 | 16 | 2 / 12 / 2 / 0 / 0 | 4 | 0 | 1 | 0.6296 | 40 | 61 | 1510 |
| 10 | 13 | 0 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6522 | 32 | 63 | 1569 |
| 11 | 11 | 3 / 5 / 3 / 0 / 0 | 1 | 0 | 1 | 0.5278 | 31 | 65 | 1476 |
| 12 | 7 | 1 / 4 / 1 / 1 / 0 | 1 | 0 | 4 | 0.4324 | 22 | 63 | 1406 |
| 13 | 8 | 0 / 7 / 1 / 0 / 0 | 3 | 2 | 3 | 0.6667 | 18 | 60 | 1426 |
| 14 | 13 | 1 / 10 / 2 / 0 / 0 | 3 | 0 | 3 | 0.5333 | 23 | 61 | 1514 |
| 15 | 8 | 0 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 0.75 | 28 | 63 | 1408 |
| 16 | 9 | 1 / 4 / 4 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 9 | 69 | 1449 |
| 17 | 8 | 0 / 6 / 1 / 1 / 0 | 1 | 0 | 1 | 0.7273 | 4 | 60 | 1393 |
| 18 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6 | 7 | 64 | 1343 |
| 19 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6154 | 13 | 78 | 1406 |
| 20 | 15 | 0 / 10 / 4 / 1 / 0 | 3 | 0 | 1 | 0.6667 | 8 | 72 | 1660 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.677 | 0 | 0.25 | 0 | 23 | 0 | 44.36 | 0 | 0.598 | - |
| c00 | creator | information | True | 0.567 | 0 | 1.0 | 0 | 12 | 0 | 25.1 | 0 | 0.54 | - |
| c16 | creator | information | True | 0.574 | 0 | 0.5 | 0 | 10 | 0 | 25.06 | 0 | 0.628 | - |
| tickstream | data | information | True | 0.933 | 4 | 1.0 | 0 | 28 | 0 | 30.55 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 7 | 1.0 | 0 | 14 | 0 | 18.16 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 41 | 0.853 | 0 | 18 | 1 | 757.87 | 2 | 0.609 | - |
| circuitry | maker | physical | True | 0.756 | 33 | 0.522 | 0 | 10 | 1 | 668.94 | 0 | 0.657 | - |
| hearth | maker | physical | True | 0.674 | 50 | 0.673 | 0 | 20 | 0 | 476.21 | 1 | 0.77 | - |
| inkwell | maker | physical | True | 0.345 | 31 | 0.667 | 2 | 12 | 2 | 208.77 | 0 | 0.356 | - |
| kettle-co | maker | physical | True | 0.514 | 44 | 0.383 | 0 | 6 | 0 | 150.6 | 0 | 0.479 | - |
| beanery | maker | physical | True | 0.775 | 25 | 1.0 | 0 | 6 | 0 | 127.86 | 0 | 0.427 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.079 | 0 | 3 | 4 | 112.65 | 2 | 0.052 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.019 | 0 | 3 | 5 | 110.53 | 2 | 0.059 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 20 | 0.846 | 0 | 3 | 0 | 110.45 | 1 | 0.279 | - |
| voltmart | maker | physical | True | 0.773 | 6 | 0.583 | 0 | 1 | 0 | 79.56 | 1 | 0.339 | - |
| pagehouse | maker | physical | True | 0.59 | 19 | 0.3 | 1 | 4 | 1 | 64.79 | 6 | 0.184 | - |
| summit-gear | maker | physical | True | 0.469 | 11 | 0.294 | 0 | 1 | 0 | 54.19 | 1 | 0.166 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 66 | 0.0 | 0 | 1 | 0 | 22.49 | 0 | 0.019 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.014 | 2 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.022 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.808 | 41 | 0.833 | 0 | 20 | 0 | 90.29 | 0 | 0.658 | - |
| wok-and-whisk | media | information | True | 0.787 | 9 | 0.68 | 0 | 26 | 0 | 77.63 | 0 | 0.769 | - |
| pitchside | media | information | True | 0.937 | 2 | 0.0 | 0 | 13 | 0 | 38.59 | 0 | 0.347 | - |
| macro-desk | media | information | True | 0.628 | 6 | 1.0 | 0 | 9 | 0 | 36.8 | 0 | 0.295 | - |
| inference-weekly | media | information | True | 0.64 | 15 | 0.773 | 0 | 8 | 0 | 33.24 | 0 | 0.353 | - |
| alpha-leaks | media | information | False | 0.25 | 15 | 0.571 | 1 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.846 | 0 | 7 | 0 | 151.29 | 0 | 0.832 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.462 | 0 | 6 | 0 | 119.39 | 0 | 0.806 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.453 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 6 | 0 | 1463.84 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 919.23 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite 冬季外套 Fjord，藏青色: principal's interest in 'apparel' is 0.63; utility 0.46; x_rank position 7
- `accept` Nord 冬季外套 Fjord: principal's interest in 'apparel' is 0.63; utility 0.46; x_rank position 16
- `accept` Gale house blend coffee: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` Dovre science fiction novel The Salt Orbit, first part of a series, ends open: principal's interest in 'books' is 0.73; utility 0.62
- `accept` Nord 冬季外套 Fjord: principal's interest in 'apparel' is 0.59; utility 0.45
- `accept` Kite 冬季外套 Fjord，藏青色: principal's interest in 'apparel' is 0.59; utility 0.45
- `accept` [菜谱] 节日蛋糕，黄油奶油霜，六个鸡蛋: principal's interest in 'cooking' is 0.73; utility 0.67; x_rank position 1
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.73; utility 0.68; x_rank position 3
- `accept` [报告] 大模型市场简报，GPU 供应与交期: principal's interest in 'ai' is 0.48; utility 0.40; x_rank position 2
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.70; utility 0.65
- `accept` [note] rates outlook, two pages: principal's interest in 'markets' is 0.70; utility 0.65
- `accept` [报告] 大模型市场简报: exploring 'ai', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.79, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
