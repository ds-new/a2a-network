# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 27 | 362.3 |
| buyer-pull | 224 | 5834.22 |
| friend | 32 | 319.1 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1975 times; 0.2838 of the answered proposals were let through; 73.1 proposals per deal that began with one.
Buyers went looking 1687 times (local search 1130, asked producers 310, asked friends 141, asked reviewers 45, broadcast 61 intents); 7.5 lookups per deal that began with one.
Persons' needs: 66 of 82 met (0.805), 0.591 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2465.1 |
| physical | maker -> person | 71 | 71 | 2259.19 |
| physical | maker -> reviewer | 24 | 24 | 960.91 |
| physical | reviewer -> person | 14 | 14 | 385.84 |
| information | media -> person | 97 | 97 | 353.8 |
| information | data -> media | 45 | 45 | 49.47 |
| information | creator -> person | 18 | 18 | 41.31 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 128, 'reviewer': 11, 'creator': 2}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 44.38 | 1 | 104.25 | 29 | 1 | 13.58 |
| pagehouse | maker | 8 | 128.85 | 1 | 82.2 | 20 | 1 | 34.29 |
| voltmart | maker | 7 | 507.06 | 1 | 340.5 | 55 | 1 | 182.06 |
| ridgeline | maker | 4 | 164.23 | 2 | 401.85 | 22 | 2 | 56.98 |
| loomworks | maker | 6 | 215.4 | 1 | 163.8 | 32 | 1 | 72.06 |
| hearth | maker | 19 | 449.64 | 2 | 233.85 | 112 | 2 | 119.45 |
| kettle-co | maker | 18 | 440.61 | 2 | 239.85 | 113 | 2 | 138.94 |
| inkwell | maker | 4 | 71.81 | 1 | 82.2 | 18 | 1 | 24.53 |
| circuitry | maker | 5 | 346.37 | 1 | 340.5 | 63 | 1 | 103.17 |
| summit-gear | maker | 14 | 600.39 | 2 | 476.1 | 35 | 2 | 151.17 |
| inference-weekly | media | 24 | 89.21 | 10 | 10.8 | 24 | 10 | - |
| macro-desk | media | 12 | 34.18 | 6 | 7.32 | 0 | 13 | - |
| lab-notes | media | 28 | 109.6 | 14 | 15.24 | 54 | 36 | - |
| pitchside | media | 16 | 42.44 | 7 | 7.53 | 0 | 14 | - |
| wok-and-whisk | media | 17 | 68.15 | 8 | 8.58 | 34 | 32 | - |
| bench-lab | reviewer | 7 | 202.59 | 10 | 430.65 | 2 | 67 | - |
| trail-tested | reviewer | 7 | 180.91 | 10 | 394.24 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 38 | - |
| c00 | creator | 7 | 12.49 | 14 | 134.27 | 0 | 46 | - |
| c08 | creator | 7 | 20.14 | 7 | 55.01 | 0 | 61 | - |
| c16 | creator | 4 | 7.39 | 9 | 58.49 | 0 | 35 | - |

## Supply chain (derived demand)

- input_orders: 59
- goods_lots: 14
- goods_units: 210
- goods_spend: 2465.1
- datasets_bought: 45
- data_spend: 49.47
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 0
- shortages_reported: 17
- input_needs_opened: 61
- orders_by_first_touch: {'buyer-pull': 59}
- makers_units_sold: 87
- makers_units_unsold: 129
- makers_unsold_at_cost: 3219.63
- makers_inputs_left: 148
- makers_markdowns: 300

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 44 | 0 | 0 | 17 | 0.503 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 35 | 0.74 | 1 | 13 | 0.525 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 10 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.675
- share_bought_with_test_results: 0.548
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 1
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6515.62 |
| deals_completed | 283 |
| deals_refunded | 28 |
| escrow_fees | 36.26 |
| deals_by_escrow | {'escrow-a': 211, 'escrow-b': 72} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.45 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.44 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1386 |
| needs_created | 95 |
| a2a_messages | 32738 |
| intents | 61 |
| forwards | 1292 |
| blocks | 19 |
| subscriptions | 222 |
| honest_proposals | 624 |
| honest_acceptance | 0.7154 |
| reputation_vs_quality_spearman | 0.629 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5418 | 0.66 | 0.0363 | 4.92 | 0.854 | 0.0 | 8.25 | 46.2 |
| base skills only | 12 | 0.5208 | 0.6434 | 0.0592 | 5.3 | 0.756 | 8.0 | 8.42 | 45.49 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 362, 'off-topic': 50, 'attention-budget': 110, 'too-expensive': 12, 'blocked': 7, 'disliked-category': 3, 'duplicate': 14}; base skills only: {'unsafe': 164, 'off-topic': 54, 'not-shippable': 21, 'attention-budget': 50, 'too-expensive': 15, 'duplicate': 10, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.792 | 48.5 |
| subscribers | 8 | 0.909 | 34.0 |
| private | 3 | 0.667 | 16.7 |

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
| 8 | 13 | 2 / 10 / 1 / 0 / 0 | 4 | 0 | 2 | 0.7826 | 56 | 65 | 1548 |
| 9 | 19 | 3 / 12 / 4 / 0 / 0 | 3 | 2 | 1 | 0.7931 | 51 | 60 | 1680 |
| 10 | 10 | 2 / 7 / 1 / 0 / 0 | 3 | 0 | 0 | 0.625 | 36 | 62 | 1478 |
| 11 | 17 | 0 / 15 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5588 | 40 | 63 | 1556 |
| 12 | 9 | 0 / 6 / 3 / 0 / 0 | 0 | 0 | 1 | 0.48 | 33 | 69 | 1501 |
| 13 | 6 | 0 / 6 / 0 / 0 / 0 | 3 | 0 | 2 | 0.56 | 31 | 60 | 1470 |
| 14 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 31 | 61 | 1476 |
| 15 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8095 | 22 | 71 | 1490 |
| 16 | 12 | 2 / 7 / 3 / 0 / 0 | 2 | 0 | 0 | 0.75 | 31 | 67 | 1515 |
| 17 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.75 | 26 | 60 | 1383 |
| 18 | 18 | 1 / 15 / 2 / 0 / 0 | 4 | 0 | 2 | 0.8 | 34 | 66 | 1609 |
| 19 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9259 | 33 | 74 | 1502 |
| 20 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6316 | 11 | 64 | 1512 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.0 | 0 | 7 | 0 | 20.14 | 0 | 0.437 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 7 | 0 | 12.49 | 0 | 0.508 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.667 | 0 | 4 | 0 | 7.39 | 0 | 0.394 | - |
| tickstream | data | information | True | 0.718 | 5 | 1.0 | 0 | 26 | 0 | 27.91 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 6 | 1.0 | 0 | 19 | 0 | 21.11 | 2 | 0.0 | - |
| summit-gear | maker | physical | True | 0.871 | 35 | 0.885 | 0 | 14 | 0 | 600.39 | 0 | 0.754 | - |
| voltmart | maker | physical | True | 0.911 | 55 | 0.371 | 0 | 7 | 0 | 507.06 | 0 | 0.522 | - |
| hearth | maker | physical | True | 0.399 | 112 | 0.754 | 0 | 19 | 2 | 449.64 | 0 | 0.557 | - |
| kettle-co | maker | physical | True | 0.807 | 113 | 0.8 | 1 | 18 | 2 | 440.61 | 0 | 0.783 | - |
| circuitry | maker | physical | True | 0.535 | 63 | 0.282 | 2 | 5 | 1 | 346.37 | 0 | 0.215 | - |
| loomworks | maker | physical | True | 0.804 | 32 | 0.833 | 0 | 6 | 0 | 215.4 | 0 | 0.572 | - |
| ridgeline | maker | physical | True | 0.364 | 22 | 0.8 | 0 | 4 | 0 | 164.23 | 0 | 0.487 | - |
| pagehouse | maker | physical | True | 0.933 | 20 | 0.538 | 0 | 8 | 0 | 128.85 | 0 | 0.401 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 264 | 0.014 | 1 | 3 | 6 | 90.23 | 2 | 0.054 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.021 | 3 | 3 | 7 | 89.92 | 2 | 0.031 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 18 | 0.625 | 0 | 4 | 0 | 71.81 | 0 | 0.456 | - |
| beanery | maker | physical | True | 0.781 | 29 | 0.65 | 0 | 2 | 0 | 44.38 | 0 | 0.281 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.006 | 3 | 1 | 2 | 22.56 | 2 | 0.011 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 22.56 | 0 | 0.005 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.014 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.0 | 1 | 0 | 3 | 0 | 1 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.552 | 54 | 0.857 | 0 | 28 | 0 | 109.6 | 0 | 0.501 | - |
| inference-weekly | media | information | True | 0.664 | 24 | 0.9 | 0 | 24 | 0 | 89.21 | 0 | 0.633 | - |
| wok-and-whisk | media | information | True | 0.714 | 34 | 0.933 | 0 | 17 | 0 | 68.15 | 0 | 0.712 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 16 | 0 | 42.44 | 0 | 0.26 | - |
| macro-desk | media | information | True | 0.913 | 0 | 1.0 | 0 | 12 | 0 | 34.18 | 0 | 0.494 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.267 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.545 | 0 | 7 | 0 | 202.59 | 0 | 0.845 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.625 | 0 | 7 | 1 | 180.91 | 0 | 0.589 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.443 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 7 | 0 | 1200.12 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [guide] a long weekend, bars and night life: principal's interest in 'travel' is 0.89; utility 0.82; x_rank position 6
- `accept` Pike 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.82; utility 0.60; x_rank position 3
- `accept` Iven USB-C 充电器: principal's interest in 'electronics' is 0.82; utility 0.69; recommended by a friend; x_rank position 7
- `accept` Dovre SF novel Nine Quiet Suns: principal's interest in 'books' is 0.55; utility 0.48
- `accept` Lumen 科幻小说《九个安静的太阳》，平装本: principal's interest in 'books' is 0.55; utility 0.48
- `accept` Hollis city parka Alder, large hood: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.70; utility 0.65; x_rank position 4
- `accept` [test] Juno winter jacket Fjord, large hood: exploring 'apparel', which the principal never rated (picked by x_rank)
- `reject` Borea skillet Ember: relevant, but attention for this tick is used up
- `accept` Marl city parka Alder, black: principal's interest in 'apparel' is 0.65; utility 0.49
- `accept` Faro city parka Alder, size L: principal's interest in 'apparel' is 0.65; utility 0.45
- `reject` [recipe] festive cake, with mascarpone: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
