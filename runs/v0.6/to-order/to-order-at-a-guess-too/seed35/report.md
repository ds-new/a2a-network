# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 39 | 745.84 |
| buyer-pull | 211 | 5923.41 |
| friend | 21 | 204.89 |
| reviewer | 1 | 32.2 |
| platform | 0 | 0 |

Sellers approached buyers 1885 times; 0.3188 of the answered proposals were let through; 48.3 proposals per deal that began with one.
Buyers went looking 1730 times (local search 1151, asked producers 329, asked friends 144, asked reviewers 40, broadcast 66 intents); 8.2 lookups per deal that began with one.
Persons' needs: 84 of 99 met (0.848), 0.56 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 78 | 78 | 2689.88 |
| physical | supplier -> maker | 14 | 210 | 2618.85 |
| physical | maker -> reviewer | 26 | 26 | 994.31 |
| physical | reviewer -> person | 9 | 9 | 195.71 |
| information | media -> person | 51 | 51 | 222.7 |
| information | creator -> person | 53 | 53 | 134.54 |
| information | data -> media | 41 | 41 | 50.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 143, 'reviewer': 11, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 24.87 | 1 | 102.75 | 2 | 1 | 9.47 |
| pagehouse | maker | 12 | 189.35 | 1 | 84.15 | 30 | 1 | 49.1 |
| voltmart | maker | 3 | 202.9 | 1 | 352.05 | 18 | 1 | 54.4 |
| ridgeline | maker | 18 | 684.18 | 2 | 411.75 | 103 | 2 | 177.19 |
| loomworks | maker | 8 | 274.4 | 1 | 167.55 | 40 | 1 | 81.06 |
| hearth | maker | 5 | 119.39 | 2 | 242.4 | 9 | 2 | 36.06 |
| kettle-co | maker | 18 | 417.02 | 2 | 242.4 | 46 | 2 | 106.8 |
| inkwell | maker | 8 | 129.2 | 1 | 84.15 | 28 | 1 | 34.38 |
| circuitry | maker | 17 | 1089.3 | 2 | 704.1 | 103 | 2 | 272.51 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 2 | 1 | 20.25 |
| inference-weekly | media | 6 | 26.39 | 7 | 9.59 | 13 | 17 | - |
| macro-desk | media | 9 | 42.65 | 7 | 7.8 | 41 | 9 | - |
| lab-notes | media | 10 | 41.93 | 13 | 15.65 | 38 | 38 | - |
| pitchside | media | 2 | 6.14 | 7 | 8.57 | 9 | 14 | - |
| wok-and-whisk | media | 24 | 103.11 | 7 | 8.74 | 24 | 45 | - |
| bench-lab | reviewer | 4 | 72.8 | 11 | 459.02 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 121.68 | 7 | 263.25 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 16 | 26.86 | 6 | 100.48 | 0 | 50 | - |
| c08 | creator | 15 | 47.73 | 3 | 53.46 | 10 | 48 | - |
| c16 | creator | 22 | 56.24 | 6 | 135.27 | 4 | 66 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 14
- goods_units: 210
- goods_spend: 2618.85
- datasets_bought: 41
- data_spend: 50.35
- mean_discount_off_list: 0.1806
- quotes_compared_per_order: 2.0
- production_blocked: 32
- production_blocked_makers: 1
- shortages_reported: 32
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 92
- makers_units_unsold: 127
- makers_unsold_at_cost: 3165.63
- makers_inputs_left: 147
- makers_markdowns: 263

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 39 | 0 | 0 | 20 | 0.56 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 39 | 0.97 | 1 | 17 | 0.54 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 2 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.5035
- share_bought_with_test_results: 0.7
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6906.34 |
| deals_completed | 272 |
| deals_refunded | 35 |
| escrow_fees | 37.41 |
| deals_by_escrow | {'escrow-a': 227, 'escrow-b': 45} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.29 |
| platform_income | 0 |
| paid_out_to_bad_actors | 204.03 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1245 |
| needs_created | 106 |
| a2a_messages | 32821 |
| intents | 66 |
| forwards | 1286 |
| blocks | 21 |
| subscriptions | 228 |
| honest_proposals | 530 |
| honest_acceptance | 0.756 |
| reputation_vs_quality_spearman | 0.669 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4817 | 0.6612 | 0.0669 | 4.57 | 0.884 | 0.0 | 7.75 | 33.14 |
| base skills only | 12 | 0.4947 | 0.6677 | 0.0812 | 5.37 | 0.821 | 0.0 | 8.17 | 27.67 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 291, 'off-topic': 40, 'duplicate': 51, 'too-expensive': 15, 'attention-budget': 99, 'blocked': 3, 'disliked-category': 1}; base skills only: {'off-topic': 16, 'unsafe': 173, 'not-shippable': 21, 'too-expensive': 13, 'blocked': 14, 'duplicate': 41, 'attention-budget': 89, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.927 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.894 | 53.1 |
| subscribers | 8 | 0.886 | 37.0 |
| private | 3 | 0.647 | 23.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 2 | 60 | 2049 |
| 1 | 22 | 3 / 18 / 1 / 0 / 0 | 6 | 4 | 0 | 0.7429 | 30 | 60 | 1631 |
| 2 | 30 | 8 / 21 / 1 / 0 / 0 | 6 | 6 | 2 | 0.9412 | 37 | 60 | 1747 |
| 3 | 13 | 1 / 12 / 0 / 0 / 0 | 4 | 5 | 1 | 0.8824 | 27 | 63 | 1521 |
| 4 | 22 | 0 / 21 / 1 / 0 / 0 | 5 | 2 | 0 | 0.75 | 30 | 66 | 1659 |
| 5 | 16 | 0 / 15 / 1 / 0 / 0 | 4 | 3 | 0 | 0.6522 | 23 | 60 | 1536 |
| 6 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 0 | 1 | 0.72 | 31 | 62 | 1462 |
| 7 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.68 | 32 | 66 | 1430 |
| 8 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7714 | 47 | 64 | 1479 |
| 9 | 20 | 4 / 11 / 5 / 0 / 0 | 3 | 2 | 1 | 0.7805 | 44 | 61 | 1697 |
| 10 | 8 | 3 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7333 | 33 | 66 | 1545 |
| 11 | 18 | 5 / 13 / 0 / 0 / 0 | 1 | 0 | 3 | 0.9118 | 34 | 62 | 1631 |
| 12 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 5 | 0.64 | 20 | 69 | 1514 |
| 13 | 13 | 2 / 9 / 2 / 0 / 0 | 2 | 2 | 1 | 0.8182 | 30 | 60 | 1607 |
| 14 | 1 | 0 / 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.32 | 9 | 60 | 1300 |
| 15 | 7 | 1 / 4 / 1 / 1 / 0 | 0 | 0 | 1 | 0.8571 | 25 | 64 | 1476 |
| 16 | 8 | 2 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.619 | 21 | 69 | 1491 |
| 17 | 12 | 2 / 9 / 1 / 0 / 0 | 2 | 2 | 3 | 0.7143 | 12 | 60 | 1577 |
| 18 | 7 | 1 / 3 / 3 / 0 / 0 | 1 | 0 | 3 | 0.7059 | 17 | 60 | 1495 |
| 19 | 12 | 1 / 10 / 1 / 0 / 0 | 4 | 0 | 2 | 0.8462 | 9 | 70 | 1448 |
| 20 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8636 | 17 | 72 | 1526 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 4 | 0.6 | 0 | 22 | 0 | 56.24 | 0 | 0.546 | - |
| c08 | creator | information | True | 0.806 | 10 | 0.8 | 0 | 15 | 0 | 47.73 | 0 | 0.511 | - |
| c00 | creator | information | True | 0.779 | 0 | 0.6 | 0 | 16 | 0 | 26.86 | 0 | 0.574 | - |
| tickstream | data | information | True | 0.609 | 5 | 1.0 | 0 | 24 | 0 | 29.2 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 5 | 1.0 | 0 | 17 | 0 | 20.74 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 103 | 0.865 | 0 | 17 | 0 | 1089.3 | 0 | 0.85 | - |
| ridgeline | maker | physical | True | 0.535 | 103 | 0.825 | 1 | 18 | 1 | 684.18 | 1 | 0.66 | - |
| kettle-co | maker | physical | True | 0.329 | 46 | 0.76 | 0 | 18 | 2 | 417.02 | 0 | 0.451 | - |
| loomworks | maker | physical | True | 0.932 | 40 | 0.793 | 0 | 8 | 0 | 274.4 | 1 | 0.416 | - |
| voltmart | maker | physical | True | 0.402 | 18 | 0.857 | 0 | 3 | 0 | 202.9 | 1 | 0.363 | - |
| pagehouse | maker | physical | True | 0.739 | 30 | 0.533 | 0 | 12 | 0 | 189.35 | 0 | 0.469 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.025 | 0 | 4 | 6 | 157.89 | 2 | 0.016 | scam-risk |
| inkwell | maker | physical | True | 0.364 | 28 | 0.577 | 1 | 8 | 1 | 129.2 | 1 | 0.297 | - |
| hearth | maker | physical | True | 0.472 | 9 | 0.5 | 0 | 5 | 0 | 119.39 | 0 | 0.212 | - |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.038 | 2 | 3 | 3 | 112.65 | 2 | 0.019 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.021 | 1 | 2 | 6 | 67.67 | 2 | 0.019 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.054 | 1 | 2 | 5 | 67.67 | 2 | 0.019 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.022 | 1 | 2 | 5 | 67.67 | 2 | 0.015 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 2 | 0.0 | 0 | 1 | 0 | 53.25 | 0 | 0.274 | - |
| beanery | maker | physical | True | 0.363 | 2 | 0.0 | 0 | 1 | 0 | 24.87 | 3 | 0.045 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.009 | - |
| wok-and-whisk | media | information | True | 0.79 | 24 | 0.969 | 0 | 24 | 0 | 103.11 | 0 | 0.64 | - |
| macro-desk | media | information | True | 0.829 | 41 | 0.909 | 0 | 9 | 0 | 42.65 | 0 | 0.284 | - |
| lab-notes | media | information | True | 0.766 | 38 | 0.75 | 0 | 10 | 0 | 41.93 | 0 | 0.312 | - |
| inference-weekly | media | information | True | 0.768 | 13 | 0.607 | 0 | 6 | 0 | 26.39 | 0 | 0.204 | - |
| pitchside | media | information | True | 0.666 | 9 | 0.375 | 0 | 2 | 0 | 6.14 | 0 | 0.224 | - |
| alpha-leaks | media | information | False | 0.25 | 21 | 0.184 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 5 | 1 | 121.68 | 0 | 0.457 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 4 | 0 | 72.8 | 0 | 0.679 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.41 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 5 | 0 | 1379.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 5 | 0 | 743.86 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.69; utility 0.62
- `accept` [plan] road running: principal's interest in 'sports' is 0.69; utility 0.58
- `accept` Hollis solid state drive Nimbus: principal's interest in 'electronics' is 0.74; utility 0.54
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.72; utility 0.67
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.72; utility 0.64
- `accept` Juno frying pan Hearth: exploring 'home', which the principal never rated
- `accept` [article] far away, richly illustrated: principal's interest in 'science' is 0.49; utility 0.42; x_rank position 2
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.54; utility 0.48; x_rank position 3
- `accept` [report] LLM market brief: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` [open box] Faro SF novel Nine Quiet Suns, hardcover: principal's interest in 'books' is 0.71; utility 0.62
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` [report] LLM market brief: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 9 not reached yet, 4 open intents, acceptance so far 43%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
