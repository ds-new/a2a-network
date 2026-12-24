# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 446.89 |
| buyer-pull | 218 | 6774.08 |
| friend | 31 | 392.86 |
| reviewer | 1 | 18.43 |
| platform | 0 | 0 |

Sellers approached buyers 1936 times; 0.3151 of the answered proposals were let through; 66.8 proposals per deal that began with one.
Buyers went looking 1719 times (local search 1142, asked producers 319, asked friends 154, asked reviewers 40, broadcast 64 intents); 7.9 lookups per deal that began with one.
Persons' needs: 82 of 97 met (0.845), 0.537 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 19 | 285 | 3205.35 |
| physical | maker -> person | 81 | 81 | 2716.21 |
| physical | maker -> reviewer | 25 | 25 | 996.62 |
| physical | reviewer -> person | 11 | 11 | 280.33 |
| information | media -> person | 68 | 68 | 260.66 |
| information | creator -> person | 37 | 37 | 125.41 |
| information | data -> media | 38 | 38 | 47.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 159, 'reviewer': 8, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 18 | 376.27 | 2 | 201.3 | 56 | 2 | 114.28 |
| pagehouse | maker | 3 | 50.56 | 1 | 87.6 | 6 | 1 | 14.26 |
| voltmart | maker | 2 | 139.69 | 1 | 353.85 | 13 | 1 | 40.69 |
| ridgeline | maker | 18 | 687.06 | 2 | 396.45 | 97 | 2 | 185.7 |
| loomworks | maker | 12 | 429.93 | 1 | 167.85 | 50 | 1 | 146.79 |
| hearth | maker | 3 | 74.15 | 4 | 498.9 | 54 | 4 | 21.9 |
| kettle-co | maker | 12 | 290.05 | 4 | 475.5 | 57 | 4 | 79.15 |
| inkwell | maker | 7 | 126.5 | 1 | 87.6 | 21 | 1 | 42.56 |
| circuitry | maker | 10 | 655.37 | 2 | 707.7 | 19 | 2 | 180.83 |
| summit-gear | maker | 11 | 498.84 | 1 | 228.6 | 46 | 1 | 146.88 |
| inference-weekly | media | 5 | 17.33 | 8 | 9.68 | 37 | 16 | - |
| macro-desk | media | 7 | 31.41 | 5 | 5.83 | 26 | 16 | - |
| lab-notes | media | 16 | 45.24 | 8 | 9.71 | 19 | 10 | - |
| pitchside | media | 9 | 31.23 | 7 | 9.17 | 17 | 15 | - |
| wok-and-whisk | media | 31 | 130.13 | 10 | 13.29 | 57 | 41 | - |
| bench-lab | reviewer | 6 | 128.65 | 10 | 362.53 | 0 | 67 | - |
| trail-tested | reviewer | 5 | 149.89 | 8 | 384.72 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 3 | 10.04 | 7 | 63.25 | 0 | 68 | - |
| c08 | creator | 18 | 59.53 | 11 | 258.34 | 9 | 66 | - |
| c16 | creator | 16 | 52.19 | 9 | 140.11 | 0 | 45 | - |

## Supply chain (derived demand)

- input_orders: 57
- goods_lots: 19
- goods_units: 285
- goods_spend: 3205.35
- datasets_bought: 38
- data_spend: 47.68
- mean_discount_off_list: 0.1792
- quotes_compared_per_order: 2.0
- production_blocked: 26
- production_blocked_makers: 4
- shortages_reported: 26
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 57}
- makers_units_sold: 96
- makers_units_unsold: 196
- makers_unsold_at_cost: 4533.82
- makers_inputs_left: 149
- makers_markdowns: 329

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 362.53 | 10 | 0.038 | 40 | 0.55 | 1 | 18 | 0.55 |
| trail-tested | True | 8 | 384.72 | 8 | 0.025 | 34 | 0 | 0 | 11 | 0.518 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.6026
- share_bought_with_test_results: 0.69
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 1
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 7632.26 |
| deals_completed | 279 |
| deals_refunded | 28 |
| escrow_fees | 42.86 |
| deals_by_escrow | {'escrow-a': 192, 'escrow-b': 87} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.37 |
| platform_income | 0 |
| paid_out_to_bad_actors | 103.86 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1397 |
| needs_created | 103 |
| a2a_messages | 32175 |
| intents | 64 |
| forwards | 1053 |
| blocks | 14 |
| subscriptions | 204 |
| honest_proposals | 591 |
| honest_acceptance | 0.7302 |
| reputation_vs_quality_spearman | 0.563 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4457 | 0.6519 | 0.0487 | 4.48 | 0.816 | 0.0 | 8.0 | 17.0 |
| base skills only | 12 | 0.4413 | 0.6298 | 0.0436 | 5.09 | 0.875 | 0.0 | 8.42 | 23.23 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 300, 'attention-budget': 68, 'off-topic': 74, 'blocked': 6, 'too-expensive': 15, 'duplicate': 36}; base skills only: {'off-topic': 60, 'not-shippable': 42, 'unsafe': 90, 'attention-budget': 33, 'duplicate': 22, 'too-expensive': 12, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.854 | 56.0 |
| subscribers | 8 | 0.811 | 36.1 |
| private | 3 | 0.917 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 1 | 0 | 0.6364 | 2 | 60 | 2068 |
| 1 | 17 | 0 / 15 / 2 / 0 / 0 | 5 | 4 | 0 | 0.8667 | 20 | 60 | 1510 |
| 2 | 21 | 3 / 18 / 0 / 0 / 0 | 8 | 6 | 0 | 1.0 | 26 | 61 | 1650 |
| 3 | 20 | 1 / 17 / 2 / 0 / 0 | 0 | 5 | 0 | 0.6429 | 18 | 62 | 1533 |
| 4 | 20 | 3 / 16 / 1 / 0 / 0 | 7 | 3 | 1 | 0.6818 | 31 | 67 | 1561 |
| 5 | 12 | 2 / 9 / 1 / 0 / 0 | 2 | 2 | 0 | 0.3409 | 15 | 60 | 1527 |
| 6 | 15 | 2 / 10 / 3 / 0 / 0 | 4 | 0 | 2 | 0.6842 | 23 | 62 | 1512 |
| 7 | 11 | 2 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5862 | 28 | 64 | 1404 |
| 8 | 19 | 2 / 14 / 3 / 0 / 0 | 6 | 0 | 2 | 0.7333 | 36 | 63 | 1605 |
| 9 | 11 | 0 / 9 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8889 | 38 | 60 | 1418 |
| 10 | 17 | 0 / 14 / 3 / 0 / 0 | 2 | 0 | 3 | 0.9333 | 38 | 60 | 1474 |
| 11 | 8 | 0 / 8 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5278 | 25 | 63 | 1431 |
| 12 | 9 | 1 / 7 / 1 / 0 / 0 | 3 | 0 | 1 | 0.8378 | 39 | 64 | 1509 |
| 13 | 15 | 3 / 10 / 1 / 1 / 0 | 5 | 2 | 1 | 0.7317 | 41 | 64 | 1660 |
| 14 | 11 | 3 / 8 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7407 | 58 | 60 | 1527 |
| 15 | 14 | 1 / 12 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8571 | 38 | 64 | 1506 |
| 16 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.8095 | 18 | 69 | 1494 |
| 17 | 13 | 1 / 11 / 1 / 0 / 0 | 1 | 2 | 0 | 0.8261 | 31 | 60 | 1558 |
| 18 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7812 | 35 | 60 | 1375 |
| 19 | 12 | 2 / 8 / 2 / 0 / 0 | 3 | 0 | 2 | 0.9444 | 20 | 70 | 1419 |
| 20 | 8 | 1 / 4 / 3 / 0 / 0 | 1 | 0 | 1 | 1.0 | 11 | 72 | 1434 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 9 | 0.467 | 0 | 18 | 0 | 59.53 | 0 | 0.769 | - |
| c16 | creator | information | True | 0.636 | 0 | 0.0 | 0 | 16 | 0 | 52.19 | 0 | 0.586 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.0 | 0 | 3 | 0 | 10.04 | 0 | 0.4 | - |
| fieldwire | data | information | True | 0.86 | 4 | 1.0 | 0 | 20 | 0 | 25.46 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.743 | 3 | 1.0 | 0 | 18 | 0 | 21.84 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 97 | 0.836 | 1 | 18 | 1 | 687.06 | 0 | 0.822 | - |
| circuitry | maker | physical | True | 0.6 | 19 | 0.773 | 0 | 10 | 0 | 655.37 | 0 | 0.645 | - |
| summit-gear | maker | physical | True | 0.402 | 46 | 0.907 | 0 | 11 | 0 | 498.84 | 0 | 0.509 | - |
| loomworks | maker | physical | True | 0.461 | 50 | 0.655 | 0 | 12 | 0 | 429.93 | 0 | 0.693 | - |
| beanery | maker | physical | True | 0.34 | 56 | 0.867 | 1 | 18 | 2 | 376.27 | 1 | 0.541 | - |
| kettle-co | maker | physical | True | 0.815 | 57 | 0.735 | 0 | 12 | 0 | 290.05 | 5 | 0.837 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.022 | 1 | 4 | 5 | 148.32 | 2 | 0.053 | scam-risk |
| voltmart | maker | physical | True | 0.49 | 13 | 0.667 | 0 | 2 | 0 | 139.69 | 1 | 0.351 | - |
| inkwell | maker | physical | True | 0.89 | 21 | 1.0 | 0 | 7 | 0 | 126.5 | 1 | 0.503 | - |
| hearth | maker | physical | True | 0.828 | 54 | 0.382 | 0 | 3 | 1 | 74.15 | 11 | 0.332 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.014 | 3 | 2 | 4 | 67.67 | 2 | 0.027 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.0 | 1 | 2 | 5 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 0 | 2 | 4 | 67.67 | 2 | 0.032 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 6 | 0.8 | 0 | 3 | 0 | 50.56 | 1 | 0.209 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.014 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.614 | 57 | 0.912 | 0 | 31 | 0 | 130.13 | 0 | 0.731 | - |
| lab-notes | media | information | True | 0.687 | 19 | 0.828 | 0 | 16 | 0 | 45.24 | 0 | 0.425 | - |
| macro-desk | media | information | True | 0.714 | 26 | 0.468 | 0 | 7 | 0 | 31.41 | 0 | 0.517 | - |
| pitchside | media | information | True | 0.551 | 17 | 1.0 | 0 | 9 | 0 | 31.23 | 0 | 0.266 | - |
| inference-weekly | media | information | True | 0.576 | 37 | 0.957 | 0 | 5 | 0 | 17.33 | 0 | 0.18 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.095 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 5 | 0 | 149.89 | 0 | 0.894 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 6 | 0 | 128.65 | 0 | 0.849 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.469 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 10 | 0 | 2145.63 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 1043.71 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [简报] 利率展望，展望未来十二个月: principal's interest in 'markets' is 0.58; utility 0.51; x_rank position 1
- `accept` [note] rates outlook, the US Federal Reserve: principal's interest in 'markets' is 0.58; utility 0.52; x_rank position 5
- `accept` [open box] Kite winter jacket Fjord: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` Aster 越野跑鞋 Kestrel，女款: principal's interest in 'outdoor' is 0.76; utility 0.70
- `accept` Nord tent Ridge, 3 season: principal's interest in 'outdoor' is 0.76; utility 0.67
- `accept` Gale table lamp Orbit, 6500 K: principal's interest in 'home' is 0.58; utility 0.54
- `reject` [test] Gale table lamp Orbit, 6500 K: the same text in another offer
- `reject` [recipe] layer cake, takes two days, with resting: relevant, but attention for this tick is used up
- `reject` [report] state of large models, raw data as CSV included: above the principal's price ceiling
- `accept` [report] state of large models: principal's interest in 'ai' is 0.58; utility 0.53
- `accept` Kite winter jacket Fjord: principal's interest in 'apparel' is 0.61; utility 0.46
- `accept` Nord table lamp Orbit: principal's interest in 'home' is 0.60; utility 0.44
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 23.13; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 2 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
