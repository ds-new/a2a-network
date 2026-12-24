# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 22 | 345.94 |
| buyer-pull | 215 | 5515.95 |
| friend | 18 | 212.9 |
| reviewer | 2 | 76.91 |
| platform | 0 | 0 |

Sellers approached buyers 1737 times; 0.2721 of the answered proposals were let through; 79.0 proposals per deal that began with one.
Buyers went looking 1644 times (local search 1133, asked producers 303, asked friends 120, asked reviewers 33, broadcast 55 intents); 7.6 lookups per deal that began with one.
Persons' needs: 72 of 89 met (0.809), 0.736 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2348.1 |
| physical | maker -> person | 74 | 74 | 2304.93 |
| physical | maker -> reviewer | 26 | 26 | 967.95 |
| physical | reviewer -> person | 7 | 7 | 182.06 |
| information | media -> person | 52 | 52 | 197.7 |
| information | creator -> person | 49 | 49 | 110.66 |
| information | data -> media | 34 | 34 | 40.3 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 91, 'reviewer': 11, 'creator': 4}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 120.8 | 1 | 100.05 | 28 | 1 | 45.53 |
| pagehouse | maker | 5 | 73.46 | 2 | 161.4 | 24 | 2 | 15.4 |
| voltmart | maker | 2 | 136.06 | 1 | 352.5 | 10 | 1 | 37.06 |
| ridgeline | maker | 20 | 808.37 | 2 | 383.1 | 45 | 2 | 254.07 |
| loomworks | maker | 3 | 116.9 | 1 | 169.5 | 19 | 1 | 42.65 |
| hearth | maker | 17 | 414.44 | 2 | 227.25 | 46 | 2 | 122.22 |
| kettle-co | maker | 15 | 371.97 | 2 | 227.25 | 43 | 2 | 114.01 |
| inkwell | maker | 14 | 250.06 | 2 | 160.95 | 58 | 2 | 88.16 |
| circuitry | maker | 8 | 541.34 | 1 | 352.5 | 41 | 1 | 155.84 |
| summit-gear | maker | 5 | 210.55 | 1 | 213.6 | 18 | 1 | 53.07 |
| inference-weekly | media | 7 | 29.29 | 6 | 6.96 | 9 | 22 | - |
| macro-desk | media | 8 | 30.77 | 7 | 8.35 | 7 | 13 | - |
| lab-notes | media | 13 | 62.06 | 9 | 10.01 | 37 | 26 | - |
| pitchside | media | 9 | 26.7 | 6 | 7.14 | 0 | 22 | - |
| wok-and-whisk | media | 15 | 43.55 | 6 | 7.84 | 6 | 29 | - |
| bench-lab | reviewer | 3 | 61.51 | 11 | 417.05 | 0 | 67 | - |
| trail-tested | reviewer | 4 | 119.41 | 11 | 414.88 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 19 | 40.39 | 7 | 123.36 | 0 | 57 | - |
| c08 | creator | 10 | 19.26 | 6 | 139.37 | 0 | 79 | - |
| c16 | creator | 20 | 49.63 | 7 | 150.12 | 0 | 54 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 15
- goods_units: 225
- goods_spend: 2348.1
- datasets_bought: 34
- data_spend: 40.3
- mean_discount_off_list: 0.1593
- quotes_compared_per_order: 2.0
- production_blocked: 11
- production_blocked_makers: 0
- shortages_reported: 11
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 94
- makers_units_unsold: 146
- makers_unsold_at_cost: 3397.63
- makers_inputs_left: 141
- makers_markdowns: 262

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.05 | 11 | 0.044 | 33 | 1.08 | 1 | 19 | 0.596 |
| trail-tested | True | 11 | 414.88 | 11 | 0.041 | 33 | 0.68 | 1 | 17 | 0.596 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.3886
- share_bought_with_test_results: 0.542
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 2
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 6151.7 |
| deals_completed | 257 |
| deals_refunded | 29 |
| escrow_fees | 34.27 |
| deals_by_escrow | {'escrow-a': 184, 'escrow-b': 73} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.58 |
| platform_income | 0 |
| paid_out_to_bad_actors | 68.01 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1107 |
| needs_created | 100 |
| a2a_messages | 30816 |
| intents | 55 |
| forwards | 959 |
| blocks | 17 |
| subscriptions | 209 |
| honest_proposals | 407 |
| honest_acceptance | 0.7269 |
| reputation_vs_quality_spearman | 0.567 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4728 | 0.6639 | 0.0586 | 4.81 | 0.818 | 0.0 | 6.58 | 32.78 |
| base skills only | 12 | 0.4878 | 0.6739 | 0.0426 | 5.31 | 0.8 | 0.0 | 8.58 | 23.12 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 17, 'unsafe': 175, 'blocked': 16, 'attention-budget': 107, 'too-expensive': 6, 'duplicate': 6}; base skills only: {'off-topic': 47, 'unsafe': 167, 'not-shippable': 27, 'too-expensive': 11, 'attention-budget': 51, 'blocked': 4, 'duplicate': 7}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.916 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 41.2 |
| subscribers | 8 | 0.778 | 34.9 |
| private | 3 | 0.786 | 16.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2046 |
| 1 | 18 | 0 / 18 / 0 / 0 / 0 | 5 | 2 | 0 | 0.75 | 7 | 60 | 1449 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 3 | 6 | 0 | 0.6842 | 6 | 61 | 1573 |
| 3 | 23 | 1 / 22 / 0 / 0 / 0 | 5 | 6 | 0 | 0.7692 | 16 | 63 | 1611 |
| 4 | 19 | 1 / 17 / 1 / 0 / 0 | 4 | 6 | 0 | 0.95 | 13 | 67 | 1605 |
| 5 | 15 | 1 / 11 / 3 / 0 / 0 | 5 | 0 | 0 | 0.9474 | 16 | 60 | 1473 |
| 6 | 13 | 0 / 13 / 0 / 0 / 0 | 2 | 2 | 0 | 0.7619 | 16 | 60 | 1298 |
| 7 | 15 | 3 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7619 | 28 | 62 | 1401 |
| 8 | 11 | 2 / 9 / 0 / 0 / 0 | 3 | 0 | 0 | 0.8182 | 31 | 61 | 1429 |
| 9 | 14 | 2 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.9 | 34 | 61 | 1464 |
| 10 | 13 | 0 / 9 / 3 / 1 / 0 | 1 | 0 | 0 | 0.8 | 17 | 62 | 1418 |
| 11 | 8 | 2 / 6 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6552 | 39 | 69 | 1433 |
| 12 | 15 | 2 / 10 / 3 / 0 / 0 | 2 | 0 | 2 | 0.8182 | 30 | 64 | 1539 |
| 13 | 12 | 0 / 8 / 4 / 0 / 0 | 3 | 2 | 1 | 0.8333 | 22 | 60 | 1415 |
| 14 | 8 | 0 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.4286 | 21 | 60 | 1355 |
| 15 | 4 | 1 / 3 / 0 / 0 / 0 | 3 | 0 | 1 | 0.76 | 29 | 60 | 1295 |
| 16 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6316 | 23 | 68 | 1387 |
| 17 | 8 | 1 / 7 / 0 / 0 / 0 | 0 | 2 | 1 | 0.6429 | 12 | 60 | 1450 |
| 18 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 2 | 0.7778 | 25 | 61 | 1406 |
| 19 | 10 | 0 / 7 / 2 / 1 / 0 | 1 | 0 | 2 | 0.3636 | 7 | 74 | 1359 |
| 20 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5263 | 11 | 73 | 1410 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.0 | 0 | 20 | 0 | 49.63 | 0 | 0.547 | - |
| c00 | creator | information | True | 0.567 | 0 | 1.0 | 0 | 19 | 0 | 40.39 | 0 | 0.588 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.0 | 0 | 10 | 0 | 19.26 | 0 | 0.49 | - |
| tickstream | data | information | True | 0.933 | 8 | 1.0 | 0 | 20 | 0 | 21.65 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 8 | 1.0 | 0 | 14 | 0 | 18.31 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 45 | 0.809 | 0 | 20 | 1 | 808.37 | 2 | 0.638 | - |
| circuitry | maker | physical | True | 0.756 | 41 | 0.704 | 0 | 8 | 0 | 541.34 | 0 | 0.998 | - |
| hearth | maker | physical | True | 0.674 | 46 | 0.762 | 0 | 17 | 0 | 414.44 | 1 | 0.735 | - |
| kettle-co | maker | physical | True | 0.514 | 43 | 0.744 | 0 | 15 | 0 | 371.97 | 0 | 0.613 | - |
| inkwell | maker | physical | True | 0.345 | 58 | 0.732 | 1 | 14 | 1 | 250.06 | 0 | 0.597 | - |
| summit-gear | maker | physical | True | 0.469 | 18 | 0.714 | 0 | 5 | 0 | 210.55 | 1 | 0.319 | - |
| voltmart | maker | physical | True | 0.773 | 10 | 0.538 | 0 | 2 | 0 | 136.06 | 2 | 0.467 | - |
| beanery | maker | physical | True | 0.775 | 28 | 0.812 | 0 | 5 | 0 | 120.8 | 0 | 0.424 | - |
| loomworks | maker | physical | True | 0.409 | 19 | 0.933 | 0 | 3 | 0 | 116.9 | 1 | 0.241 | - |
| pagehouse | maker | physical | True | 0.59 | 24 | 0.435 | 0 | 5 | 0 | 73.46 | 4 | 0.454 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.007 | 3 | 2 | 3 | 67.67 | 2 | 0.015 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.028 | 1 | 2 | 5 | 67.67 | 2 | 0.026 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.035 | 1 | 2 | 6 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.014 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.001 | - |
| lab-notes | media | information | True | 0.808 | 37 | 0.82 | 0 | 13 | 0 | 62.06 | 1 | 0.534 | - |
| wok-and-whisk | media | information | True | 0.787 | 6 | 0.708 | 0 | 15 | 0 | 43.55 | 0 | 0.519 | - |
| macro-desk | media | information | True | 0.628 | 7 | 0.917 | 0 | 8 | 0 | 30.77 | 0 | 0.338 | - |
| inference-weekly | media | information | True | 0.64 | 9 | 0.923 | 0 | 7 | 0 | 29.29 | 0 | 0.344 | - |
| pitchside | media | information | True | 0.937 | 0 | 0.375 | 0 | 9 | 0 | 26.7 | 0 | 0.332 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.5 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 1 | 4 | 2 | 119.41 | 0 | 0.36 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 3 | 0 | 61.51 | 0 | 0.802 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.354 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 6 | 0 | 1463.84 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 8 | 0 | 792.67 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro winter jacket Fjord: principal's interest in 'apparel' is 0.59; utility 0.53
- `accept` Aster city parka Alder, black: principal's interest in 'apparel' is 0.59; utility 0.43
- `accept` Opal 城市派克大衣 Alder: principal's interest in 'apparel' is 0.59; utility 0.43
- `accept` Marl SF novel Nine Quiet Suns: principal's interest in 'books' is 0.70; utility 0.62
- `accept` Faro SF novel Nine Quiet Suns: principal's interest in 'books' is 0.70; utility 0.62
- `accept` Nord 科幻小说《盐轨道》: principal's interest in 'books' is 0.70; utility 0.62
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.72; utility 0.68; recommended by a friend; x_rank position 1
- `accept` Calla 越野跑鞋 Moss: principal's interest in 'outdoor' is 0.74; utility 0.66; x_rank position 2
- `accept` Gale winter jacket Fjord: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` Nord Yirgacheffe coffee, whole beans: principal's interest in 'coffee' is 0.73; utility 0.66
- `accept` [note] central banks: principal's interest in 'markets' is 0.65; utility 0.60
- `accept` [test] Calla 科幻小说《盐轨道》: principal's interest in 'books' is 0.65; utility 0.60; recommended by a friend
- `produce` coffee: 3 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
