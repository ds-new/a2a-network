# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 30 | 391.61 |
| buyer-pull | 209 | 6021.3 |
| friend | 29 | 281.04 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1782 times; 0.2943 of the answered proposals were let through; 59.4 proposals per deal that began with one.
Buyers went looking 1722 times (local search 1156, asked producers 324, asked friends 145, asked reviewers 37, broadcast 60 intents); 8.2 lookups per deal that began with one.
Persons' needs: 70 of 91 met (0.769), 0.729 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2619.9 |
| physical | maker -> person | 71 | 71 | 2500.36 |
| physical | maker -> reviewer | 27 | 27 | 996.92 |
| physical | reviewer -> person | 9 | 9 | 173.0 |
| information | media -> person | 70 | 70 | 271.78 |
| information | creator -> person | 39 | 39 | 88.63 |
| information | data -> media | 37 | 37 | 43.36 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 121, 'reviewer': 16, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 144.31 | 1 | 100.05 | 24 | 1 | 53.64 |
| pagehouse | maker | 2 | 33.03 | 1 | 80.7 | 6 | 1 | 10.05 |
| voltmart | maker | 1 | 79.56 | 1 | 352.5 | 4 | 1 | 30.06 |
| ridgeline | maker | 16 | 663.04 | 2 | 383.1 | 65 | 2 | 203.98 |
| loomworks | maker | 3 | 109.93 | 1 | 169.5 | 14 | 1 | 37.88 |
| hearth | maker | 10 | 254.57 | 2 | 227.25 | 52 | 2 | 77.66 |
| kettle-co | maker | 17 | 427.41 | 2 | 227.25 | 59 | 2 | 132.78 |
| inkwell | maker | 15 | 264.1 | 2 | 160.95 | 58 | 2 | 90.1 |
| circuitry | maker | 15 | 989.56 | 2 | 705.0 | 50 | 2 | 271.56 |
| summit-gear | maker | 5 | 237.64 | 1 | 213.6 | 20 | 1 | 80.16 |
| inference-weekly | media | 13 | 54.54 | 8 | 9.28 | 14 | 20 | - |
| macro-desk | media | 7 | 27.41 | 6 | 7.02 | 7 | 12 | - |
| lab-notes | media | 23 | 101.06 | 12 | 13.6 | 45 | 29 | - |
| pitchside | media | 8 | 23.75 | 5 | 5.78 | 1 | 12 | - |
| wok-and-whisk | media | 19 | 57.14 | 6 | 7.68 | 6 | 32 | - |
| bench-lab | reviewer | 4 | 78.42 | 11 | 416.57 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 93.53 | 10 | 376.32 | 0 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 13 | 30.51 | 4 | 137.23 | 3 | 65 | - |
| c08 | creator | 14 | 26.88 | 12 | 179.59 | 0 | 51 | - |
| c16 | creator | 12 | 29.33 | 7 | 156.28 | 0 | 61 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 15
- goods_units: 225
- goods_spend: 2619.9
- datasets_bought: 37
- data_spend: 43.36
- mean_discount_off_list: 0.1606
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 0
- shortages_reported: 13
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 91
- makers_units_unsold: 137
- makers_unsold_at_cost: 3489.91
- makers_inputs_left: 152
- makers_markdowns: 294

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.57 | 11 | 0.044 | 36 | 0 | 0 | 19 | 0.607 |
| trail-tested | True | 10 | 376.32 | 10 | 0.039 | 37 | 0 | 0 | 17 | 0.594 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.41
- share_bought_with_test_results: 0.348
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 0
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6693.95 |
| deals_completed | 268 |
| deals_refunded | 27 |
| escrow_fees | 37.37 |
| deals_by_escrow | {'escrow-a': 192, 'escrow-b': 76} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.14 |
| platform_income | 0 |
| paid_out_to_bad_actors | 66.45 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1183 |
| needs_created | 103 |
| a2a_messages | 31164 |
| intents | 60 |
| forwards | 772 |
| blocks | 11 |
| subscriptions | 208 |
| honest_proposals | 439 |
| honest_acceptance | 0.7807 |
| reputation_vs_quality_spearman | 0.68 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4597 | 0.6489 | 0.0666 | 4.83 | 0.721 | 0.0 | 7.58 | 42.5 |
| base skills only | 12 | 0.4807 | 0.6638 | 0.0305 | 5.08 | 0.812 | 0.0 | 8.17 | 21.74 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 29, 'unsafe': 178, 'duplicate': 20, 'attention-budget': 79, 'too-expensive': 2, 'disliked-category': 2, 'blocked': 3}; base skills only: {'off-topic': 31, 'unsafe': 101, 'low-trust': 2, 'not-shippable': 9, 'too-expensive': 9, 'duplicate': 12, 'attention-budget': 54}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.745 | 42.2 |
| subscribers | 8 | 0.759 | 35.0 |
| private | 3 | 0.867 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 2008 |
| 1 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 0 | 0.75 | 8 | 60 | 1412 |
| 2 | 22 | 0 / 21 / 1 / 0 / 0 | 3 | 6 | 0 | 0.8182 | 6 | 60 | 1509 |
| 3 | 25 | 0 / 23 / 2 / 0 / 0 | 7 | 6 | 0 | 0.7917 | 16 | 64 | 1656 |
| 4 | 22 | 4 / 16 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7222 | 19 | 67 | 1561 |
| 5 | 22 | 1 / 20 / 1 / 0 / 0 | 6 | 2 | 0 | 0.8421 | 16 | 60 | 1644 |
| 6 | 11 | 3 / 7 / 1 / 0 / 0 | 3 | 2 | 0 | 0.72 | 36 | 60 | 1427 |
| 7 | 12 | 3 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7826 | 39 | 64 | 1315 |
| 8 | 9 | 1 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.75 | 23 | 62 | 1364 |
| 9 | 16 | 2 / 13 / 1 / 0 / 0 | 4 | 2 | 0 | 0.6923 | 27 | 60 | 1536 |
| 10 | 12 | 0 / 9 / 3 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 25 | 63 | 1465 |
| 11 | 14 | 2 / 10 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7273 | 18 | 60 | 1459 |
| 12 | 11 | 2 / 7 / 2 / 0 / 0 | 1 | 0 | 2 | 0.6111 | 15 | 70 | 1478 |
| 13 | 10 | 2 / 6 / 2 / 0 / 0 | 1 | 0 | 2 | 0.8889 | 28 | 64 | 1406 |
| 14 | 5 | 0 / 4 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7857 | 28 | 61 | 1297 |
| 15 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8261 | 37 | 71 | 1400 |
| 16 | 11 | 0 / 10 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8333 | 24 | 63 | 1392 |
| 17 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8421 | 20 | 60 | 1537 |
| 18 | 10 | 2 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7895 | 20 | 60 | 1456 |
| 19 | 12 | 2 / 8 / 2 / 0 / 0 | 3 | 0 | 1 | 0.8519 | 19 | 70 | 1427 |
| 20 | 6 | 1 / 3 / 2 / 0 / 0 | 1 | 0 | 2 | 0.7 | 11 | 72 | 1415 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.567 | 3 | 0.889 | 0 | 13 | 0 | 30.51 | 0 | 0.511 | - |
| c16 | creator | information | True | 0.574 | 0 | 0.5 | 0 | 12 | 0 | 29.33 | 0 | 0.55 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.2 | 0 | 14 | 0 | 26.88 | 0 | 0.586 | - |
| tickstream | data | information | True | 0.933 | 5 | 1.0 | 0 | 24 | 0 | 26.25 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 6 | 1.0 | 0 | 13 | 0 | 16.74 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 50 | 0.586 | 0 | 15 | 0 | 989.56 | 0 | 0.833 | - |
| ridgeline | maker | physical | True | 0.325 | 65 | 0.841 | 0 | 16 | 0 | 663.04 | 0 | 0.607 | - |
| kettle-co | maker | physical | True | 0.514 | 59 | 0.886 | 0 | 17 | 1 | 427.41 | 0 | 0.552 | - |
| inkwell | maker | physical | True | 0.345 | 58 | 0.957 | 0 | 15 | 1 | 264.1 | 0 | 0.496 | - |
| hearth | maker | physical | True | 0.674 | 52 | 0.676 | 0 | 10 | 0 | 254.57 | 0 | 0.566 | - |
| summit-gear | maker | physical | True | 0.469 | 20 | 0.684 | 0 | 5 | 1 | 237.64 | 0 | 0.243 | - |
| beanery | maker | physical | True | 0.775 | 24 | 1.0 | 0 | 6 | 0 | 144.31 | 0 | 0.405 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.029 | 0 | 3 | 4 | 111.1 | 2 | 0.029 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 14 | 0.25 | 0 | 3 | 0 | 109.93 | 0 | 0.177 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.019 | 1 | 3 | 5 | 90.16 | 2 | 0.023 | scam-risk |
| voltmart | maker | physical | True | 0.773 | 4 | 0.143 | 0 | 1 | 0 | 79.56 | 0 | 0.229 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.028 | 0 | 2 | 5 | 67.67 | 2 | 0.027 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 6 | 0.429 | 0 | 2 | 1 | 33.03 | 0 | 0.089 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.035 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.012 | - |
| lab-notes | media | information | True | 0.808 | 45 | 0.857 | 0 | 23 | 0 | 101.06 | 0 | 0.642 | - |
| wok-and-whisk | media | information | True | 0.787 | 6 | 0.87 | 0 | 19 | 0 | 57.14 | 0 | 0.591 | - |
| inference-weekly | media | information | True | 0.64 | 14 | 0.833 | 0 | 13 | 0 | 54.54 | 0 | 0.387 | - |
| macro-desk | media | information | True | 0.628 | 7 | 0.857 | 0 | 7 | 0 | 27.41 | 0 | 0.34 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.571 | 0 | 8 | 0 | 23.75 | 0 | 0.253 | - |
| alpha-leaks | media | information | False | 0.25 | 12 | 0.708 | 0 | 0 | 1 | 0 | 0 | 0.033 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 5 | 0 | 93.53 | 0 | 0.726 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.455 | 0 | 4 | 0 | 78.42 | 0 | 0.686 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.409 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 7 | 0 | 712.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Dovre 冬季外套 Fjord: principal's interest in 'apparel' is 0.52; utility 0.44; x_rank position 5
- `accept` Lumen SF novel Nine Quiet Suns, a story complete in one volume: principal's interest in 'books' is 0.34; utility 0.29; x_rank position 3
- `accept` Elm 冬季外套 Fjord: principal's interest in 'apparel' is 0.52; utility 0.38; x_rank position 6
- `accept` Borea SF novel Nine Quiet Suns: principal's interest in 'books' is 0.66; utility 0.57
- `accept` Iven SF novel Nine Quiet Suns: principal's interest in 'books' is 0.66; utility 0.53
- `accept` Gale winter jacket Fjord, navy blue: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.75; utility 0.67; x_rank position 1
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.75; utility 0.64; x_rank position 2
- `accept` [note] rates outlook, the People's Bank of China: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [test] Calla 科幻小说《盐轨道》: principal's interest in 'books' is 0.69; utility 0.63
- `accept` Borea SF novel Nine Quiet Suns: principal's interest in 'books' is 0.69; utility 0.61
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.66; utility 0.61
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 80%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 4 not reached yet, 3 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 8 not reached yet, 4 open intents, acceptance so far 17%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
