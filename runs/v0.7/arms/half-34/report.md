# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 617.23 |
| buyer-pull | 190 | 5549.53 |
| friend | 29 | 479.77 |
| reviewer | 2 | 76.65 |
| platform | 0 | 0 |

Sellers approached buyers 1912 times; 0.3061 of the answered proposals were let through; 45.5 proposals per deal that began with one.
Buyers went looking 1710 times (local search 1125, asked producers 326, asked friends 160, asked reviewers 38, broadcast 61 intents); 9.0 lookups per deal that began with one.
Persons' needs: 76 of 95 met (0.8), 0.632 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 82 | 82 | 2640.22 |
| physical | supplier -> maker | 15 | 225 | 2504.85 |
| physical | maker -> reviewer | 25 | 25 | 995.66 |
| physical | reviewer -> person | 8 | 8 | 176.15 |
| information | media -> person | 70 | 70 | 271.33 |
| information | creator -> person | 26 | 26 | 88.54 |
| information | data -> media | 37 | 37 | 46.43 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 138, 'reviewer': 7, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 315.61 | 2 | 201.3 | 50 | 2 | 79.35 |
| pagehouse | maker | 2 | 35.03 | 1 | 89.25 | 7 | 1 | 10.83 |
| voltmart | maker | 1 | 77.95 | 1 | 353.85 | 6 | 1 | 28.45 |
| ridgeline | maker | 22 | 779.24 | 3 | 564.3 | 125 | 3 | 219.35 |
| loomworks | maker | 8 | 289.05 | 1 | 167.85 | 86 | 1 | 97.98 |
| hearth | maker | 4 | 106.01 | 2 | 233.4 | 19 | 2 | 32.86 |
| kettle-co | maker | 9 | 216.17 | 2 | 229.05 | 32 | 2 | 58.1 |
| inkwell | maker | 10 | 168.72 | 1 | 89.25 | 27 | 1 | 49.67 |
| circuitry | maker | 9 | 568.83 | 1 | 353.85 | 16 | 1 | 133.56 |
| summit-gear | maker | 15 | 681.82 | 1 | 222.75 | 30 | 1 | 202.57 |
| inference-weekly | media | 8 | 29.8 | 5 | 6.05 | 32 | 7 | - |
| macro-desk | media | 9 | 37.8 | 5 | 5.91 | 22 | 12 | - |
| lab-notes | media | 18 | 52.84 | 9 | 10.95 | 11 | 28 | - |
| pitchside | media | 5 | 17.66 | 6 | 7.95 | 5 | 11 | - |
| wok-and-whisk | media | 30 | 129.44 | 12 | 15.57 | 75 | 43 | - |
| bench-lab | reviewer | 4 | 65.33 | 10 | 361.32 | 0 | 68 | - |
| trail-tested | reviewer | 4 | 109.84 | 8 | 384.97 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 6 | 20.44 | 7 | 57.49 | 1 | 62 | - |
| c08 | creator | 10 | 32.92 | 7 | 189.47 | 8 | 48 | - |
| c16 | creator | 10 | 33.12 | 10 | 178.79 | 1 | 54 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 15
- goods_units: 225
- goods_spend: 2504.85
- datasets_bought: 37
- data_spend: 46.43
- mean_discount_off_list: 0.1677
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 0
- shortages_reported: 14
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 96
- makers_units_unsold: 130
- makers_unsold_at_cost: 3185.83
- makers_inputs_left: 155
- makers_markdowns: 259

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 361.32 | 10 | 0.032 | 38 | 0.68 | 1 | 18 | 0.504 |
| trail-tested | True | 8 | 384.97 | 8 | 0.025 | 31 | 1.62 | 1 | 11 | 0.506 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.5161
- share_bought_with_test_results: 0.593
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 2
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6723.18 |
| deals_completed | 263 |
| deals_refunded | 26 |
| escrow_fees | 38.52 |
| deals_by_escrow | {'escrow-a': 172, 'escrow-b': 91} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.6 |
| platform_income | 0 |
| paid_out_to_bad_actors | 110.73 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1267 |
| needs_created | 101 |
| a2a_messages | 31815 |
| intents | 61 |
| forwards | 1121 |
| blocks | 17 |
| subscriptions | 199 |
| honest_proposals | 566 |
| honest_acceptance | 0.7392 |
| reputation_vs_quality_spearman | 0.588 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4415 | 0.6977 | 0.0409 | 4.56 | 0.735 | 0.0 | 7.67 | 18.85 |
| base skills only | 12 | 0.433 | 0.6607 | 0.041 | 5.13 | 0.87 | 0.0 | 7.83 | 25.43 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 187, 'too-expensive': 17, 'duplicate': 32, 'attention-budget': 103, 'off-topic': 64, 'blocked': 4}; base skills only: {'off-topic': 69, 'not-shippable': 28, 'unsafe': 90, 'duplicate': 25, 'attention-budget': 58, 'too-expensive': 17, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.776 | 51.6 |
| subscribers | 8 | 0.771 | 34.4 |
| private | 3 | 1.0 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 1 | 0 | 0.5714 | 2 | 60 | 2008 |
| 1 | 16 | 1 / 12 / 3 / 0 / 0 | 2 | 4 | 0 | 1.0 | 20 | 60 | 1478 |
| 2 | 23 | 1 / 21 / 1 / 0 / 0 | 7 | 6 | 0 | 1.0 | 23 | 61 | 1611 |
| 3 | 15 | 1 / 13 / 1 / 0 / 0 | 2 | 5 | 0 | 0.72 | 17 | 62 | 1488 |
| 4 | 23 | 4 / 15 / 4 / 0 / 0 | 6 | 3 | 0 | 0.6667 | 28 | 67 | 1611 |
| 5 | 13 | 2 / 10 / 1 / 0 / 0 | 7 | 0 | 0 | 0.3421 | 20 | 60 | 1446 |
| 6 | 15 | 1 / 11 / 3 / 0 / 0 | 5 | 0 | 0 | 0.7179 | 46 | 62 | 1465 |
| 7 | 15 | 4 / 8 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7083 | 39 | 66 | 1494 |
| 8 | 8 | 3 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7632 | 44 | 64 | 1462 |
| 9 | 18 | 2 / 15 / 1 / 0 / 0 | 2 | 2 | 1 | 0.8378 | 41 | 60 | 1625 |
| 10 | 19 | 3 / 13 / 2 / 1 / 0 | 1 | 0 | 1 | 0.9 | 38 | 60 | 1558 |
| 11 | 14 | 1 / 10 / 3 / 0 / 0 | 2 | 0 | 2 | 0.6 | 28 | 60 | 1477 |
| 12 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.88 | 38 | 66 | 1498 |
| 13 | 9 | 1 / 7 / 0 / 1 / 0 | 0 | 2 | 1 | 0.6087 | 19 | 60 | 1487 |
| 14 | 10 | 3 / 6 / 1 / 0 / 0 | 2 | 0 | 2 | 0.6429 | 25 | 64 | 1461 |
| 15 | 11 | 4 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7667 | 35 | 60 | 1500 |
| 16 | 14 | 3 / 10 / 1 / 0 / 0 | 4 | 0 | 2 | 0.9524 | 28 | 69 | 1580 |
| 17 | 13 | 4 / 8 / 1 / 0 / 0 | 2 | 2 | 1 | 0.8846 | 36 | 60 | 1542 |
| 18 | 2 | 1 / 1 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6923 | 18 | 60 | 1362 |
| 19 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 1 | 0.875 | 11 | 70 | 1288 |
| 20 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 10 | 72 | 1374 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.636 | 1 | 0.143 | 0 | 10 | 0 | 33.12 | 0 | 0.533 | - |
| c08 | creator | information | True | 0.622 | 8 | 0.25 | 0 | 10 | 0 | 32.92 | 0 | 0.593 | - |
| c00 | creator | information | True | 0.562 | 1 | 0.143 | 0 | 6 | 0 | 20.44 | 0 | 0.416 | - |
| fieldwire | data | information | True | 0.86 | 8 | 1.0 | 0 | 20 | 0 | 25.33 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.743 | 5 | 1.0 | 0 | 17 | 0 | 20.73 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 125 | 0.823 | 2 | 22 | 2 | 779.24 | 0 | 0.803 | - |
| summit-gear | maker | physical | True | 0.402 | 30 | 0.87 | 0 | 15 | 0 | 681.82 | 0 | 0.518 | - |
| circuitry | maker | physical | True | 0.6 | 16 | 0.824 | 0 | 9 | 0 | 568.83 | 0 | 0.626 | - |
| beanery | maker | physical | True | 0.34 | 50 | 0.841 | 0 | 16 | 0 | 315.61 | 0 | 0.599 | - |
| loomworks | maker | physical | True | 0.461 | 86 | 0.792 | 0 | 8 | 0 | 289.05 | 0 | 0.637 | - |
| kettle-co | maker | physical | True | 0.815 | 32 | 0.714 | 0 | 9 | 0 | 216.17 | 0 | 0.658 | - |
| inkwell | maker | physical | True | 0.89 | 27 | 0.88 | 0 | 10 | 0 | 168.72 | 0 | 0.561 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.047 | 0 | 4 | 4 | 111.09 | 2 | 0.073 | scam-risk |
| hearth | maker | physical | True | 0.828 | 19 | 0.6 | 0 | 4 | 0 | 106.01 | 0 | 0.579 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.007 | 0 | 3 | 5 | 89.19 | 2 | 0.032 | scam-risk |
| voltmart | maker | physical | True | 0.49 | 6 | 0.833 | 0 | 1 | 0 | 77.95 | 0 | 0.164 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.0 | 1 | 2 | 5 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.014 | 3 | 1 | 6 | 45.11 | 2 | 0.008 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.007 | 2 | 1 | 2 | 44.98 | 2 | 0.002 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 7 | 0.667 | 0 | 2 | 0 | 35.03 | 0 | 0.202 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.011 | - |
| wok-and-whisk | media | information | True | 0.614 | 75 | 0.833 | 0 | 30 | 0 | 129.44 | 0 | 0.759 | - |
| lab-notes | media | information | True | 0.687 | 11 | 0.6 | 0 | 18 | 0 | 52.84 | 0 | 0.449 | - |
| macro-desk | media | information | True | 0.714 | 22 | 0.6 | 0 | 9 | 0 | 37.8 | 0 | 0.448 | - |
| inference-weekly | media | information | True | 0.576 | 32 | 0.711 | 0 | 8 | 0 | 29.8 | 0 | 0.293 | - |
| pitchside | media | information | True | 0.551 | 5 | 1.0 | 0 | 5 | 0 | 17.66 | 0 | 0.2 | - |
| alpha-leaks | media | information | False | 0.25 | 23 | 0.073 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 4 | 1 | 109.84 | 0 | 0.463 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 65.33 | 0 | 0.784 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.462 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 10 | 0 | 1833.25 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 3 | 0 | 399.24 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 1 | 0 | 132.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 1 | 0 | 127.76 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [article] looking up, text only: principal's interest in 'science' is 0.74; utility 0.64
- `accept` [recipe] layer cake, nut-free kitchen tested: principal's interest in 'cooking' is 0.38; utility 0.36
- `accept` [note] central banks, the European Central Bank: principal's interest in 'markets' is 0.26; utility 0.22
- `buy` [guide] a long weekend: best match for need '旅行攻略，我儿子六岁': fit 0.85, trust 0.85, list 6.17 vs limit 5.99
- `accept` [recipe] layer cake, nut-free kitchen tested: principal's interest in 'cooking' is 0.90; utility 0.84
- `accept` Elm science fiction novel The Salt Orbit: exploring 'books', which the principal never rated
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.82; utility 0.72; x_rank position 1
- `accept` Faro trail runner Moss: principal's interest in 'outdoor' is 0.74; utility 0.69; x_rank position 11
- `accept` [note] central banks: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.56; utility 0.52
- `reject` [article] looking up: relevant, but attention for this tick is used up
- `reject` [文章] 遥远之处，纯文字: relevant, but attention for this tick is used up
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 18.95; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.32 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
