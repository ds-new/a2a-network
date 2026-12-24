# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 534.87 |
| buyer-pull | 211 | 6585.45 |
| friend | 19 | 252.07 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1895 times; 0.2869 of the answered proposals were let through; 55.7 proposals per deal that began with one.
Buyers went looking 1797 times (local search 1177, asked producers 340, asked friends 175, asked reviewers 39, broadcast 66 intents); 8.5 lookups per deal that began with one.
Persons' needs: 75 of 96 met (0.781), 0.587 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2967.6 |
| physical | maker -> person | 85 | 85 | 2750.61 |
| physical | maker -> reviewer | 25 | 25 | 996.62 |
| physical | reviewer -> person | 10 | 10 | 265.66 |
| information | media -> person | 63 | 63 | 253.27 |
| information | creator -> person | 28 | 28 | 93.81 |
| information | data -> media | 36 | 36 | 44.82 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 122, 'reviewer': 8, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 18 | 385.73 | 2 | 201.3 | 29 | 2 | 123.74 |
| pagehouse | maker | 2 | 36.23 | 1 | 87.6 | 10 | 1 | 12.03 |
| voltmart | maker | 3 | 194.23 | 1 | 353.85 | 12 | 1 | 49.14 |
| ridgeline | maker | 16 | 643.27 | 2 | 396.45 | 95 | 2 | 191.86 |
| loomworks | maker | 9 | 337.71 | 1 | 167.85 | 58 | 1 | 126.51 |
| hearth | maker | 7 | 149.83 | 4 | 498.9 | 54 | 4 | 35.51 |
| kettle-co | maker | 12 | 295.86 | 2 | 237.75 | 48 | 2 | 79.46 |
| inkwell | maker | 10 | 174.85 | 1 | 87.6 | 25 | 1 | 56.89 |
| circuitry | maker | 9 | 612.94 | 2 | 707.7 | 25 | 2 | 187.9 |
| summit-gear | maker | 11 | 488.01 | 1 | 228.6 | 47 | 1 | 136.05 |
| inference-weekly | media | 4 | 13.28 | 8 | 9.68 | 35 | 20 | - |
| macro-desk | media | 4 | 15.57 | 5 | 5.83 | 20 | 12 | - |
| lab-notes | media | 18 | 53.19 | 8 | 9.63 | 13 | 15 | - |
| pitchside | media | 8 | 29.57 | 6 | 7.81 | 6 | 13 | - |
| wok-and-whisk | media | 29 | 138.3 | 9 | 11.87 | 52 | 46 | - |
| bench-lab | reviewer | 4 | 81.31 | 10 | 362.53 | 0 | 65 | - |
| trail-tested | reviewer | 6 | 182.9 | 8 | 384.72 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 1 | 3.11 | 7 | 89.86 | 1 | 60 | - |
| c08 | creator | 18 | 58.16 | 10 | 231.82 | 9 | 52 | - |
| c16 | creator | 9 | 29.45 | 8 | 139.28 | 1 | 38 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 17
- goods_units: 255
- goods_spend: 2967.6
- datasets_bought: 36
- data_spend: 44.82
- mean_discount_off_list: 0.1782
- quotes_compared_per_order: 2.0
- production_blocked: 32
- production_blocked_makers: 3
- shortages_reported: 32
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 97
- makers_units_unsold: 179
- makers_unsold_at_cost: 4121.69
- makers_inputs_left: 135
- makers_markdowns: 313

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 362.53 | 10 | 0.038 | 39 | 0 | 0 | 18 | 0.545 |
| trail-tested | True | 8 | 384.72 | 8 | 0.025 | 34 | 0 | 0 | 11 | 0.501 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.4884
- share_bought_with_test_results: 0.538
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 7372.39 |
| deals_completed | 264 |
| deals_refunded | 24 |
| escrow_fees | 41.8 |
| deals_by_escrow | {'escrow-a': 181, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.74 |
| platform_income | 0 |
| paid_out_to_bad_actors | 150.0 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1323 |
| needs_created | 102 |
| a2a_messages | 31987 |
| intents | 66 |
| forwards | 1061 |
| blocks | 15 |
| subscriptions | 203 |
| honest_proposals | 552 |
| honest_acceptance | 0.699 |
| reputation_vs_quality_spearman | 0.644 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4392 | 0.6623 | 0.0415 | 4.58 | 0.82 | 0.0 | 7.42 | 15.69 |
| base skills only | 12 | 0.4445 | 0.6572 | 0.0489 | 5.04 | 0.739 | 4.0 | 8.08 | 14.81 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 164, 'attention-budget': 95, 'off-topic': 61, 'too-expensive': 19, 'blocked': 8, 'duplicate': 32}; base skills only: {'off-topic': 79, 'not-shippable': 64, 'unsafe': 89, 'duplicate': 20, 'attention-budget': 42, 'too-expensive': 11, 'disliked-category': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 47.9 |
| subscribers | 8 | 0.73 | 35.5 |
| private | 3 | 0.727 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 1 | 0 | 0.6364 | 2 | 60 | 2068 |
| 1 | 17 | 0 / 15 / 2 / 0 / 0 | 5 | 4 | 0 | 0.8667 | 20 | 60 | 1510 |
| 2 | 21 | 3 / 18 / 0 / 0 / 0 | 8 | 6 | 0 | 1.0 | 26 | 61 | 1648 |
| 3 | 20 | 2 / 15 / 3 / 0 / 0 | 0 | 5 | 0 | 0.5926 | 18 | 62 | 1533 |
| 4 | 18 | 2 / 15 / 1 / 0 / 0 | 5 | 3 | 0 | 0.6522 | 27 | 67 | 1552 |
| 5 | 16 | 4 / 12 / 0 / 0 / 0 | 4 | 2 | 1 | 0.4222 | 33 | 60 | 1582 |
| 6 | 18 | 1 / 14 / 3 / 0 / 0 | 4 | 0 | 2 | 0.6452 | 32 | 62 | 1482 |
| 7 | 8 | 3 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 0.5588 | 22 | 62 | 1339 |
| 8 | 12 | 1 / 11 / 0 / 0 / 0 | 3 | 0 | 0 | 0.64 | 27 | 62 | 1470 |
| 9 | 20 | 5 / 15 / 0 / 0 / 0 | 3 | 2 | 1 | 0.75 | 45 | 60 | 1642 |
| 10 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7778 | 32 | 65 | 1416 |
| 11 | 8 | 1 / 7 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5588 | 30 | 61 | 1386 |
| 12 | 14 | 1 / 13 / 0 / 0 / 0 | 2 | 0 | 3 | 0.65 | 27 | 68 | 1581 |
| 13 | 14 | 1 / 13 / 0 / 0 / 0 | 4 | 2 | 5 | 0.8421 | 21 | 60 | 1599 |
| 14 | 10 | 1 / 6 / 3 / 0 / 0 | 2 | 0 | 0 | 0.64 | 35 | 60 | 1454 |
| 15 | 8 | 2 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8824 | 29 | 60 | 1453 |
| 16 | 14 | 3 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.9615 | 43 | 68 | 1653 |
| 17 | 8 | 1 / 5 / 2 / 0 / 0 | 1 | 0 | 3 | 0.8947 | 24 | 60 | 1387 |
| 18 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 0 | 2 | 0.72 | 26 | 60 | 1449 |
| 19 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7727 | 21 | 75 | 1387 |
| 20 | 7 | 0 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 12 | 68 | 1396 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 9 | 0.6 | 0 | 18 | 0 | 58.16 | 0 | 0.717 | - |
| c16 | creator | information | True | 0.636 | 1 | 0.143 | 0 | 9 | 0 | 29.45 | 0 | 0.566 | - |
| c00 | creator | information | True | 0.562 | 1 | 0.375 | 0 | 1 | 0 | 3.11 | 0 | 0.409 | - |
| fieldwire | data | information | True | 0.86 | 7 | 1.0 | 0 | 19 | 0 | 24.05 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.743 | 5 | 1.0 | 0 | 17 | 0 | 20.41 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 95 | 0.737 | 1 | 16 | 1 | 643.27 | 0 | 0.816 | - |
| circuitry | maker | physical | True | 0.6 | 25 | 0.556 | 0 | 9 | 0 | 612.94 | 0 | 0.581 | - |
| summit-gear | maker | physical | True | 0.402 | 47 | 0.923 | 0 | 11 | 0 | 488.01 | 0 | 0.481 | - |
| beanery | maker | physical | True | 0.34 | 29 | 0.773 | 1 | 18 | 1 | 385.73 | 1 | 0.561 | - |
| loomworks | maker | physical | True | 0.461 | 58 | 0.698 | 1 | 9 | 1 | 337.71 | 0 | 0.61 | - |
| kettle-co | maker | physical | True | 0.815 | 48 | 0.757 | 0 | 12 | 0 | 295.86 | 3 | 0.698 | - |
| voltmart | maker | physical | True | 0.49 | 12 | 0.714 | 0 | 3 | 0 | 194.23 | 1 | 0.331 | - |
| inkwell | maker | physical | True | 0.89 | 25 | 0.889 | 0 | 10 | 0 | 174.85 | 1 | 0.681 | - |
| hearth | maker | physical | True | 0.828 | 54 | 0.673 | 0 | 7 | 0 | 149.83 | 10 | 0.685 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.029 | 0 | 3 | 4 | 112.65 | 2 | 0.051 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.007 | 1 | 4 | 4 | 104.07 | 2 | 0.082 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.014 | 2 | 2 | 4 | 67.67 | 2 | 0.016 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.027 | 1 | 2 | 5 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 2 | 2 | 2 | 45.05 | 2 | 0.04 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 10 | 0.8 | 0 | 2 | 0 | 36.23 | 1 | 0.257 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.02 | - |
| wok-and-whisk | media | information | True | 0.614 | 52 | 0.87 | 0 | 29 | 0 | 138.3 | 0 | 0.712 | - |
| lab-notes | media | information | True | 0.687 | 13 | 0.609 | 0 | 18 | 0 | 53.19 | 0 | 0.501 | - |
| pitchside | media | information | True | 0.551 | 6 | 1.0 | 0 | 8 | 0 | 29.57 | 0 | 0.321 | - |
| macro-desk | media | information | True | 0.714 | 20 | 0.289 | 0 | 4 | 0 | 15.57 | 0 | 0.308 | - |
| inference-weekly | media | information | True | 0.576 | 35 | 0.825 | 0 | 4 | 0 | 13.28 | 0 | 0.14 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.31 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 6 | 0 | 182.9 | 0 | 0.898 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 4 | 0 | 81.31 | 0 | 0.873 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.492 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 10 | 0 | 2145.63 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 7 | 0 | 807.15 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.47; utility 0.41; x_rank position 4
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.45; utility 0.42; x_rank position 5
- `accept` Elm 帐篷 Ridge，四季帐: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Aster skillet Ember: principal's interest in 'home' is 0.69; utility 0.64
- `accept` Opal trail runner Moss, EU 44: principal's interest in 'outdoor' is 0.61; utility 0.57; recommended by a friend
- `accept` Aster 越野跑鞋 Kestrel，女款: principal's interest in 'outdoor' is 0.61; utility 0.56
- `accept` [report] LLM market brief, text only, no data files: principal's interest in 'ai' is 0.82; utility 0.74
- `accept` [report] LLM market brief, where training data comes from: principal's interest in 'ai' is 0.82; utility 0.70
- `reject` [report] LLM market brief, figures of July to September 2026: above the principal's price ceiling
- `accept` [report] LLM market brief, figures of July to September 2026: principal's interest in 'ai' is 0.55; utility 0.50
- `accept` [report] LLM market brief, where training data comes from: principal's interest in 'ai' is 0.55; utility 0.50
- `reject` Calla 越野跑鞋 Moss: relevant, but attention for this tick is used up
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 31.22; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 2 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
