# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 28 | 452.86 |
| buyer-pull | 218 | 5992.11 |
| friend | 22 | 127.49 |
| reviewer | 1 | 54.0 |
| platform | 0 | 0 |

Sellers approached buyers 1777 times; 0.306 of the answered proposals were let through; 63.5 proposals per deal that began with one.
Buyers went looking 1613 times (local search 1105, asked producers 288, asked friends 123, asked reviewers 35, broadcast 62 intents); 7.4 lookups per deal that began with one.
Persons' needs: 76 of 89 met (0.854), 0.592 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2539.2 |
| physical | maker -> person | 71 | 71 | 2412.83 |
| physical | maker -> reviewer | 29 | 29 | 1064.93 |
| physical | reviewer -> person | 10 | 10 | 217.27 |
| information | media -> person | 71 | 71 | 265.69 |
| information | creator -> person | 35 | 35 | 80.12 |
| information | data -> media | 39 | 39 | 46.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 114, 'reviewer': 16, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 113.01 | 1 | 100.05 | 32 | 1 | 39.47 |
| pagehouse | maker | 3 | 48.86 | 1 | 80.7 | 8 | 1 | 13.78 |
| voltmart | maker | 3 | 196.11 | 1 | 352.5 | 10 | 1 | 51.11 |
| ridgeline | maker | 16 | 661.3 | 2 | 383.1 | 49 | 2 | 200.77 |
| loomworks | maker | 3 | 105.58 | 1 | 169.5 | 19 | 1 | 31.33 |
| hearth | maker | 16 | 362.22 | 2 | 227.25 | 36 | 2 | 94.54 |
| kettle-co | maker | 14 | 367.57 | 2 | 227.25 | 70 | 2 | 115.68 |
| inkwell | maker | 13 | 229.42 | 1 | 80.25 | 31 | 1 | 78.37 |
| circuitry | maker | 13 | 874.64 | 2 | 705.0 | 51 | 2 | 252.14 |
| summit-gear | maker | 4 | 183.19 | 1 | 213.6 | 38 | 1 | 58.71 |
| inference-weekly | media | 9 | 34.71 | 9 | 10.44 | 14 | 11 | - |
| macro-desk | media | 11 | 43.56 | 6 | 7.02 | 6 | 13 | - |
| lab-notes | media | 14 | 63.48 | 9 | 10.38 | 41 | 25 | - |
| pitchside | media | 10 | 29.4 | 6 | 7.14 | 1 | 13 | - |
| wok-and-whisk | media | 27 | 86.33 | 9 | 11.44 | 15 | 33 | - |
| bench-lab | reviewer | 4 | 75.79 | 11 | 416.57 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 139.98 | 10 | 376.32 | 0 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 8 | 16.78 | 5 | 136.6 | 0 | 53 | - |
| c08 | creator | 9 | 17.34 | 15 | 171.19 | 0 | 52 | - |
| c16 | creator | 18 | 44.59 | 8 | 149.67 | 0 | 50 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 14
- goods_units: 210
- goods_spend: 2539.2
- datasets_bought: 39
- data_spend: 46.42
- mean_discount_off_list: 0.16
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 0
- shortages_reported: 16
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 90
- makers_units_unsold: 119
- makers_unsold_at_cost: 2906.57
- makers_inputs_left: 157
- makers_markdowns: 209

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.57 | 11 | 0.044 | 35 | 1.08 | 1 | 19 | 0.609 |
| trail-tested | True | 10 | 376.32 | 10 | 0.039 | 35 | 0 | 0 | 17 | 0.585 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.4925
- share_bought_with_test_results: 0.767
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 1
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6626.46 |
| deals_completed | 269 |
| deals_refunded | 33 |
| escrow_fees | 37.06 |
| deals_by_escrow | {'escrow-a': 193, 'escrow-b': 76} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.23 |
| platform_income | 0 |
| paid_out_to_bad_actors | 42.38 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1096 |
| needs_created | 99 |
| a2a_messages | 31010 |
| intents | 62 |
| forwards | 789 |
| blocks | 12 |
| subscriptions | 216 |
| honest_proposals | 432 |
| honest_acceptance | 0.7778 |
| reputation_vs_quality_spearman | 0.722 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4766 | 0.6395 | 0.056 | 4.82 | 0.86 | 0.0 | 7.83 | 40.17 |
| base skills only | 12 | 0.4914 | 0.6704 | 0.0446 | 4.98 | 0.848 | 0.0 | 7.75 | 30.09 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 11, 'unsafe': 213, 'duplicate': 32, 'attention-budget': 94, 'too-expensive': 4, 'blocked': 1}; base skills only: {'off-topic': 49, 'unsafe': 128, 'low-trust': 2, 'not-shippable': 11, 'duplicate': 27, 'attention-budget': 47, 'too-expensive': 5, 'blocked': 3, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.925 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.894 | 44.8 |
| subscribers | 8 | 0.75 | 35.8 |
| private | 3 | 0.929 | 19.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 2008 |
| 1 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 0 | 0.75 | 8 | 60 | 1412 |
| 2 | 22 | 0 / 21 / 1 / 0 / 0 | 3 | 6 | 0 | 0.8182 | 6 | 60 | 1509 |
| 3 | 23 | 1 / 20 / 2 / 0 / 0 | 7 | 6 | 0 | 0.7917 | 17 | 64 | 1631 |
| 4 | 23 | 4 / 17 / 2 / 0 / 0 | 3 | 5 | 0 | 0.8 | 29 | 68 | 1597 |
| 5 | 17 | 1 / 15 / 1 / 0 / 0 | 7 | 2 | 0 | 0.96 | 16 | 60 | 1611 |
| 6 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 2 | 0 | 0.75 | 21 | 60 | 1368 |
| 7 | 12 | 1 / 11 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 20 | 64 | 1265 |
| 8 | 10 | 5 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7419 | 31 | 62 | 1446 |
| 9 | 18 | 1 / 16 / 1 / 0 / 0 | 4 | 2 | 1 | 0.8148 | 40 | 61 | 1618 |
| 10 | 19 | 4 / 14 / 1 / 0 / 0 | 4 | 0 | 1 | 0.8889 | 39 | 65 | 1522 |
| 11 | 17 | 2 / 11 / 4 / 0 / 0 | 2 | 0 | 2 | 0.6364 | 18 | 60 | 1410 |
| 12 | 8 | 0 / 6 / 2 / 0 / 0 | 0 | 0 | 0 | 0.6296 | 12 | 71 | 1366 |
| 13 | 13 | 0 / 13 / 0 / 0 / 0 | 2 | 2 | 3 | 0.8214 | 34 | 60 | 1517 |
| 14 | 2 | 0 / 2 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6923 | 15 | 60 | 1297 |
| 15 | 19 | 3 / 13 / 3 / 0 / 0 | 4 | 0 | 1 | 0.9474 | 24 | 60 | 1466 |
| 16 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9474 | 19 | 72 | 1372 |
| 17 | 8 | 1 / 5 / 1 / 1 / 0 | 1 | 2 | 0 | 0.9231 | 25 | 60 | 1421 |
| 18 | 11 | 1 / 10 / 0 / 0 / 0 | 1 | 0 | 0 | 0.619 | 16 | 60 | 1421 |
| 19 | 12 | 1 / 8 / 3 / 0 / 0 | 4 | 0 | 2 | 0.625 | 17 | 70 | 1425 |
| 20 | 3 | 1 / 2 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6364 | 21 | 72 | 1328 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.667 | 0 | 18 | 0 | 44.59 | 0 | 0.574 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.4 | 0 | 9 | 0 | 17.34 | 0 | 0.497 | - |
| c00 | creator | information | True | 0.567 | 0 | 0.857 | 0 | 8 | 0 | 16.78 | 0 | 0.514 | - |
| tickstream | data | information | True | 0.933 | 4 | 1.0 | 0 | 22 | 0 | 24.21 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 7 | 1.0 | 0 | 17 | 0 | 21.82 | 2 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 51 | 0.676 | 0 | 13 | 0 | 874.64 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.325 | 49 | 0.868 | 0 | 16 | 2 | 661.3 | 0 | 0.454 | - |
| kettle-co | maker | physical | True | 0.514 | 70 | 0.889 | 0 | 14 | 0 | 367.57 | 0 | 0.548 | - |
| hearth | maker | physical | True | 0.674 | 36 | 0.735 | 0 | 16 | 0 | 362.22 | 0 | 0.624 | - |
| inkwell | maker | physical | True | 0.345 | 31 | 0.933 | 0 | 13 | 0 | 229.42 | 0 | 0.461 | - |
| voltmart | maker | physical | True | 0.773 | 10 | 0.545 | 0 | 3 | 0 | 196.11 | 0 | 0.484 | - |
| summit-gear | maker | physical | True | 0.469 | 38 | 0.565 | 0 | 4 | 1 | 183.19 | 0 | 0.173 | - |
| beanery | maker | physical | True | 0.775 | 32 | 1.0 | 0 | 5 | 0 | 113.01 | 0 | 0.343 | - |
| loomworks | maker | physical | True | 0.409 | 19 | 0.818 | 0 | 3 | 1 | 105.58 | 0 | 0.086 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.006 | 1 | 3 | 7 | 90.16 | 2 | 0.02 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.042 | 1 | 3 | 5 | 87.28 | 2 | 0.028 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.028 | 0 | 2 | 5 | 67.67 | 2 | 0.024 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.041 | 0 | 2 | 5 | 67.67 | 2 | 0.012 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 8 | 0.727 | 0 | 3 | 1 | 48.86 | 0 | 0.145 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.006 | - |
| wok-and-whisk | media | information | True | 0.787 | 15 | 0.812 | 0 | 27 | 0 | 86.33 | 0 | 0.711 | - |
| lab-notes | media | information | True | 0.808 | 41 | 0.796 | 0 | 14 | 0 | 63.48 | 0 | 0.524 | - |
| macro-desk | media | information | True | 0.628 | 6 | 0.923 | 0 | 11 | 0 | 43.56 | 0 | 0.323 | - |
| inference-weekly | media | information | True | 0.64 | 14 | 0.85 | 0 | 9 | 0 | 34.71 | 0 | 0.39 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.111 | 0 | 10 | 0 | 29.4 | 0 | 0.34 | - |
| alpha-leaks | media | information | False | 0.25 | 16 | 0.577 | 0 | 0 | 1 | 0 | 1 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 6 | 0 | 139.98 | 0 | 0.724 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 4 | 0 | 75.79 | 0 | 0.72 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.48 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 6 | 0 | 632.07 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Dovre city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.53; utility 0.38; x_rank position 5
- `accept` Pike 城市派克大衣 Alder，L 码: principal's interest in 'apparel' is 0.53; utility 0.38; x_rank position 11
- `accept` [plan] steady miles: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` Aster science fiction novel The Salt Orbit: principal's interest in 'books' is 0.71; utility 0.58
- `accept` Pike 城市派克大衣 Alder，L 码: principal's interest in 'apparel' is 0.69; utility 0.52
- `accept` [report] state of large models, first quarter of 2026: exploring 'ai', which the principal never rated
- `reject` [test] Borea mechanical keyboard: the same text in another offer
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.81; utility 0.72; x_rank position 2
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.81; utility 0.74; x_rank position 3
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.65; utility 0.61
- `accept` [简报] 央行动向: principal's interest in 'markets' is 0.65; utility 0.61
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.65; utility 0.60
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 78%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 2 open intents, acceptance so far 40%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
