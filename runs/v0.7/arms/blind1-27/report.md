# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 24 | 680.32 |
| buyer-pull | 203 | 5017.33 |
| friend | 31 | 244.7 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1799 times; 0.2149 of the answered proposals were let through; 75.0 proposals per deal that began with one.
Buyers went looking 1343 times (local search 1056, asked producers 143, asked friends 56, asked reviewers 46, broadcast 42 intents); 6.6 lookups per deal that began with one.
Persons' needs: 57 of 81 met (0.704), 0.632 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2231.85 |
| physical | maker -> person | 69 | 69 | 2174.79 |
| physical | maker -> reviewer | 21 | 21 | 799.28 |
| physical | reviewer -> person | 15 | 15 | 362.63 |
| information | media -> person | 77 | 77 | 264.5 |
| information | creator -> person | 35 | 35 | 77.86 |
| information | data -> media | 28 | 28 | 31.44 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 31, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 44.4 | 1 | 104.25 | 39 | 1 | 13.6 |
| pagehouse | maker | 7 | 121.65 | 1 | 82.2 | 14 | 1 | 39.19 |
| voltmart | maker | 5 | 345.42 | 1 | 340.5 | 47 | 1 | 102.22 |
| ridgeline | maker | 4 | 159.26 | 2 | 406.65 | 33 | 2 | 57.07 |
| loomworks | maker | 9 | 325.24 | 1 | 163.8 | 28 | 1 | 107.65 |
| hearth | maker | 17 | 409.43 | 2 | 233.85 | 87 | 2 | 118.02 |
| kettle-co | maker | 20 | 465.27 | 2 | 239.85 | 75 | 2 | 137.58 |
| inkwell | maker | 4 | 73.23 | 1 | 82.2 | 14 | 1 | 24.83 |
| circuitry | maker | 6 | 409.89 | 1 | 340.5 | 53 | 1 | 112.89 |
| summit-gear | maker | 8 | 357.33 | 1 | 238.05 | 23 | 1 | 95.46 |
| inference-weekly | media | 25 | 83.95 | 8 | 8.64 | 8 | 14 | - |
| macro-desk | media | 10 | 28.69 | 6 | 7.48 | 0 | 13 | - |
| lab-notes | media | 14 | 51.75 | 5 | 5.52 | 23 | 8 | - |
| pitchside | media | 17 | 44.32 | 6 | 6.57 | 0 | 18 | - |
| wok-and-whisk | media | 11 | 46.11 | 3 | 3.23 | 14 | 29 | - |
| bench-lab | reviewer | 7 | 185.17 | 10 | 419.23 | 3 | 63 | - |
| trail-tested | reviewer | 8 | 175.26 | 9 | 312.04 | 2 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 46 | - |
| c00 | creator | 7 | 12.87 | 12 | 141.48 | 0 | 32 | - |
| c08 | creator | 11 | 31.83 | 8 | 60.19 | 0 | 52 | - |
| c16 | creator | 17 | 31.08 | 8 | 58.5 | 0 | 29 | - |

## Supply chain (derived demand)

- input_orders: 41
- goods_lots: 13
- goods_units: 195
- goods_spend: 2231.85
- datasets_bought: 28
- data_spend: 31.44
- mean_discount_off_list: 0.1707
- quotes_compared_per_order: 2.0
- production_blocked: 11
- production_blocked_makers: 1
- shortages_reported: 11
- input_needs_opened: 42
- orders_by_first_touch: {'buyer-pull': 41}
- makers_units_sold: 87
- makers_units_unsold: 113
- makers_unsold_at_cost: 2694.64
- makers_inputs_left: 151
- makers_markdowns: 208

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 419.23 | 10 | 0.037 | 44 | 0 | 0 | 17 | 0.537 |
| trail-tested | True | 9 | 312.04 | 9 | 0.04 | 39 | 0 | 0 | 13 | 0.534 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 8 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.5876
- share_bought_with_test_results: 0.55
- refunded_need_purchases: 80
- bought_via_reviewer_endorsement: 0
- evidence_requests: 46

## Totals

| metric | value |
|---|---|
| gmv | 5942.35 |
| deals_completed | 258 |
| deals_refunded | 95 |
| escrow_fees | 33.38 |
| deals_by_escrow | {'escrow-a': 191, 'escrow-b': 67} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.27 |
| platform_income | 0 |
| paid_out_to_bad_actors | 173.89 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1092 |
| needs_created | 96 |
| a2a_messages | 32553 |
| intents | 42 |
| forwards | 1377 |
| blocks | 16 |
| subscriptions | 222 |
| honest_proposals | 472 |
| honest_acceptance | 0.7403 |
| reputation_vs_quality_spearman | 0.671 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5295 | 0.6795 | 0.0338 | 5.05 | 0.714 | 0.0 | 8.42 | 40.8 |
| base skills only | 12 | 0.5037 | 0.625 | 0.0614 | 5.24 | 0.692 | 0.0 | 7.92 | 31.38 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 223, 'off-topic': 46, 'attention-budget': 78, 'too-expensive': 7, 'duplicate': 2, 'disliked-category': 1, 'blocked': 1}; base skills only: {'unsafe': 151, 'not-shippable': 16, 'too-expensive': 11, 'attention-budget': 27, 'off-topic': 2, 'duplicate': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.881 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.708 | 47.5 |
| subscribers | 8 | 0.81 | 31.5 |
| private | 3 | 0.5 | 15.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2031 |
| 1 | 17 | 2 / 13 / 2 / 0 / 0 | 2 | 4 | 0 | 1.0 | 25 | 60 | 1548 |
| 2 | 21 | 2 / 18 / 1 / 0 / 0 | 5 | 6 | 0 | 1.0 | 19 | 60 | 1632 |
| 3 | 18 | 3 / 14 / 1 / 0 / 0 | 4 | 5 | 0 | 0.625 | 28 | 63 | 1628 |
| 4 | 17 | 0 / 16 / 1 / 0 / 0 | 2 | 4 | 0 | 0.3043 | 13 | 65 | 1608 |
| 5 | 15 | 2 / 10 / 3 / 0 / 0 | 5 | 0 | 0 | 0.7895 | 19 | 60 | 1569 |
| 6 | 15 | 1 / 10 / 4 / 0 / 0 | 3 | 0 | 1 | 0.3571 | 16 | 62 | 1436 |
| 7 | 20 | 3 / 15 / 2 / 0 / 0 | 1 | 0 | 0 | 1.0 | 32 | 64 | 1520 |
| 8 | 18 | 2 / 13 / 3 / 0 / 0 | 4 | 0 | 2 | 0.9444 | 31 | 63 | 1575 |
| 9 | 11 | 0 / 10 / 1 / 0 / 0 | 1 | 0 | 0 | 0.75 | 34 | 60 | 1519 |
| 10 | 8 | 2 / 4 / 2 / 0 / 0 | 0 | 0 | 0 | 0.9333 | 30 | 60 | 1476 |
| 11 | 16 | 2 / 13 / 1 / 0 / 0 | 2 | 0 | 0 | 0.75 | 51 | 66 | 1688 |
| 12 | 14 | 1 / 12 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7037 | 34 | 62 | 1650 |
| 13 | 13 | 1 / 11 / 1 / 0 / 0 | 1 | 2 | 2 | 0.75 | 21 | 64 | 1571 |
| 14 | 2 | 0 / 2 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8333 | 16 | 60 | 1330 |
| 15 | 7 | 0 / 4 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7778 | 22 | 60 | 1430 |
| 16 | 13 | 1 / 11 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7222 | 28 | 68 | 1616 |
| 17 | 8 | 0 / 6 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8667 | 24 | 60 | 1407 |
| 18 | 4 | 0 / 2 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 12 | 61 | 1304 |
| 19 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4286 | 6 | 75 | 1384 |
| 20 | 11 | 1 / 10 / 0 / 0 / 0 | 1 | 0 | 0 | 0.4286 | 9 | 67 | 1631 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | - | 0 | 11 | 0 | 31.83 | 0 | 0.613 | - |
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 17 | 0 | 31.08 | 0 | 0.552 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 7 | 0 | 12.87 | 0 | 0.597 | - |
| tickstream | data | information | True | 0.718 | 3 | 1.0 | 0 | 18 | 0 | 19.73 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 6 | 1.0 | 0 | 10 | 0 | 11.43 | 1 | 0.0 | - |
| kettle-co | maker | physical | True | 0.807 | 75 | 0.837 | 0 | 20 | 6 | 465.27 | 0 | 0.974 | - |
| circuitry | maker | physical | True | 0.535 | 53 | 0.576 | 0 | 6 | 4 | 409.89 | 0 | 0.39 | - |
| hearth | maker | physical | True | 0.399 | 87 | 0.887 | 0 | 17 | 19 | 409.43 | 1 | 0.565 | - |
| summit-gear | maker | physical | True | 0.871 | 23 | 0.944 | 0 | 8 | 3 | 357.33 | 0 | 0.684 | - |
| voltmart | maker | physical | True | 0.911 | 47 | 0.406 | 0 | 5 | 7 | 345.42 | 0 | 0.468 | - |
| loomworks | maker | physical | True | 0.804 | 28 | 0.773 | 0 | 9 | 0 | 325.24 | 0 | 0.719 | - |
| ridgeline | maker | physical | True | 0.364 | 33 | 0.588 | 0 | 4 | 2 | 159.26 | 0 | 0.482 | - |
| pagehouse | maker | physical | True | 0.933 | 14 | 1.0 | 0 | 7 | 4 | 121.65 | 0 | 0.6 | - |
| inkwell | maker | physical | True | 0.948 | 14 | 0.75 | 0 | 4 | 2 | 73.23 | 0 | 0.454 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.022 | 1 | 2 | 7 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 1 | 2 | 5 | 67.67 | 2 | 0.036 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 257 | 0.0 | 0 | 2 | 6 | 60.23 | 2 | 0.04 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 2 | 2 | 6 | 45.12 | 2 | 0.022 | scam-risk |
| beanery | maker | physical | True | 0.781 | 39 | 0.6 | 0 | 2 | 0 | 44.4 | 0 | 0.444 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.0 | 2 | 0 | 6 | 0 | 2 | 0.003 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.004 | - |
| inference-weekly | media | information | True | 0.664 | 8 | 0.333 | 0 | 25 | 0 | 83.95 | 0 | 0.745 | - |
| lab-notes | media | information | True | 0.552 | 23 | 0.85 | 0 | 14 | 0 | 51.75 | 1 | 0.529 | - |
| wok-and-whisk | media | information | True | 0.714 | 14 | 1.0 | 0 | 11 | 0 | 46.11 | 0 | 0.541 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 17 | 0 | 44.32 | 0 | 0.372 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 10 | 0 | 28.69 | 0 | 0.517 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 3 | 0.0 | 0 | 7 | 7 | 185.17 | 0 | 0.894 | - |
| trail-tested | reviewer | information | True | 0.8 | 2 | - | 0 | 8 | 6 | 175.26 | 0 | 0.928 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.264 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 7 | 0 | 1393.41 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 4 | 0 | 563.42 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen science fiction novel The Salt Orbit, audiobook on CD, 11 hours: principal's interest in 'books' is 0.84; utility 0.77; x_rank position 6
- `accept` [report] state of large models, text only, no data files: principal's interest in 'ai' is 0.30; utility 0.28; x_rank position 3
- `accept` Opal SF novel Nine Quiet Suns: principal's interest in 'books' is 0.84; utility 0.77; x_rank position 9
- `accept` [open box] Nord science fiction novel The Salt Orbit: principal's interest in 'books' is 0.61; utility 0.56
- `accept` [test] Juno lamp Dusk, one brightness: exploring 'home', which the principal never rated
- `reject` [test] Nord 城市派克大衣 Alder: relevant, but attention for this tick is used up
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.81; utility 0.75; x_rank position 1
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.71; utility 0.65; x_rank position 2
- `accept` [test] Juno lamp Dusk, one brightness: principal's interest in 'home' is 0.81; utility 0.70; x_rank position 3
- `accept` Juno lamp Dusk, one brightness: principal's interest in 'home' is 0.63; utility 0.56
- `accept` Marl skillet Ember, aluminium base, gas only: principal's interest in 'home' is 0.63; utility 0.53
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 56%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
