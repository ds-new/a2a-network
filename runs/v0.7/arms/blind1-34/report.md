# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 49 | 654.27 |
| buyer-pull | 180 | 6018.81 |
| friend | 20 | 245.84 |
| reviewer | 3 | 54.72 |
| platform | 0 | 0 |

Sellers approached buyers 1829 times; 0.272 of the answered proposals were let through; 37.3 proposals per deal that began with one.
Buyers went looking 1348 times (local search 1079, asked producers 144, asked friends 41, asked reviewers 42, broadcast 42 intents); 7.5 lookups per deal that began with one.
Persons' needs: 81 of 99 met (0.818), 0.654 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 2851.5 |
| physical | maker -> person | 74 | 74 | 2448.48 |
| physical | maker -> reviewer | 25 | 25 | 996.87 |
| physical | reviewer -> person | 11 | 11 | 306.98 |
| information | media -> person | 65 | 65 | 248.61 |
| information | creator -> person | 23 | 23 | 76.78 |
| information | data -> media | 36 | 36 | 44.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 108, 'reviewer': 3, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 13 | 277.92 | 2 | 201.3 | 24 | 2 | 82.79 |
| pagehouse | maker | 2 | 36.23 | 1 | 87.6 | 7 | 1 | 12.03 |
| voltmart | maker | 1 | 77.95 | 1 | 353.85 | 8 | 1 | 28.45 |
| ridgeline | maker | 17 | 654.5 | 2 | 396.45 | 80 | 2 | 182.51 |
| loomworks | maker | 8 | 297.93 | 1 | 167.85 | 53 | 1 | 106.86 |
| hearth | maker | 12 | 272.93 | 4 | 498.9 | 58 | 4 | 60.12 |
| kettle-co | maker | 5 | 132.76 | 4 | 475.5 | 57 | 4 | 45.61 |
| inkwell | maker | 8 | 141.35 | 1 | 87.6 | 26 | 1 | 45.31 |
| circuitry | maker | 8 | 547.69 | 1 | 353.85 | 20 | 1 | 161.92 |
| summit-gear | maker | 12 | 557.68 | 1 | 228.6 | 28 | 1 | 169.96 |
| inference-weekly | media | 6 | 21.81 | 8 | 9.68 | 42 | 24 | - |
| macro-desk | media | 5 | 22.2 | 5 | 5.75 | 22 | 12 | - |
| lab-notes | media | 23 | 67.55 | 11 | 13.07 | 17 | 32 | - |
| pitchside | media | 10 | 32.38 | 7 | 9.24 | 7 | 12 | - |
| wok-and-whisk | media | 21 | 98.2 | 5 | 6.68 | 37 | 26 | - |
| bench-lab | reviewer | 5 | 142.18 | 10 | 362.53 | 4 | 68 | - |
| trail-tested | reviewer | 6 | 163.01 | 8 | 384.97 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 4 | 13.16 | 5 | 52.48 | 0 | 62 | - |
| c08 | creator | 10 | 31.57 | 9 | 162.02 | 8 | 41 | - |
| c16 | creator | 9 | 30.13 | 8 | 150.03 | 0 | 28 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 18
- goods_units: 270
- goods_spend: 2851.5
- datasets_bought: 36
- data_spend: 44.42
- mean_discount_off_list: 0.1788
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 2
- shortages_reported: 17
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 88
- makers_units_unsold: 179
- makers_unsold_at_cost: 3967.39
- makers_inputs_left: 159
- makers_markdowns: 264

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 362.53 | 10 | 0.037 | 42 | 2.12 | 4 | 18 | 0.532 |
| trail-tested | True | 8 | 384.97 | 8 | 0.025 | 37 | 0 | 0 | 11 | 0.492 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.109 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.5929
- share_bought_with_test_results: 0.538
- refunded_need_purchases: 64
- bought_via_reviewer_endorsement: 4
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 6973.64 |
| deals_completed | 252 |
| deals_refunded | 89 |
| escrow_fees | 39.07 |
| deals_by_escrow | {'escrow-a': 181, 'escrow-b': 71} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.16 |
| platform_income | 0 |
| paid_out_to_bad_actors | 171.19 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1192 |
| needs_created | 104 |
| a2a_messages | 31486 |
| intents | 42 |
| forwards | 1040 |
| blocks | 18 |
| subscriptions | 210 |
| honest_proposals | 509 |
| honest_acceptance | 0.7908 |
| reputation_vs_quality_spearman | 0.601 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4556 | 0.6592 | 0.0495 | 4.41 | 0.778 | 0.0 | 7.25 | 18.31 |
| base skills only | 12 | 0.4451 | 0.6346 | 0.0576 | 5.03 | 0.867 | 0.0 | 7.17 | 12.0 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 169, 'attention-budget': 51, 'off-topic': 58, 'too-expensive': 13, 'duplicate': 29, 'blocked': 3}; base skills only: {'not-shippable': 31, 'unsafe': 99, 'off-topic': 9, 'duplicate': 25, 'too-expensive': 18, 'attention-budget': 29, 'disliked-category': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.804 | 46.6 |
| subscribers | 8 | 0.784 | 32.2 |
| private | 3 | 1.0 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 0 / 7 / 0 / 0 / 0 | 0 | 1 | 0 | 0.8 | 2 | 60 | 2046 |
| 1 | 18 | 3 / 13 / 2 / 0 / 0 | 5 | 4 | 0 | 1.0 | 21 | 60 | 1544 |
| 2 | 27 | 5 / 20 / 2 / 0 / 0 | 7 | 6 | 0 | 0.8824 | 28 | 60 | 1747 |
| 3 | 17 | 0 / 16 / 1 / 0 / 0 | 4 | 6 | 0 | 0.875 | 17 | 60 | 1459 |
| 4 | 19 | 2 / 15 / 2 / 0 / 0 | 5 | 2 | 0 | 0.7059 | 22 | 63 | 1504 |
| 5 | 6 | 2 / 3 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5 | 11 | 60 | 1237 |
| 6 | 10 | 4 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.625 | 29 | 60 | 1371 |
| 7 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7333 | 41 | 68 | 1420 |
| 8 | 12 | 3 / 8 / 1 / 0 / 0 | 5 | 0 | 1 | 0.8 | 26 | 64 | 1463 |
| 9 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 2 | 0 | 0.8462 | 41 | 60 | 1567 |
| 10 | 16 | 4 / 10 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8095 | 32 | 60 | 1567 |
| 11 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9 | 26 | 60 | 1342 |
| 12 | 6 | 1 / 4 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6522 | 18 | 66 | 1458 |
| 13 | 15 | 1 / 11 / 2 / 1 / 0 | 2 | 2 | 0 | 0.7647 | 21 | 60 | 1611 |
| 14 | 7 | 3 / 3 / 1 / 0 / 0 | 2 | 0 | 1 | 1.0 | 13 | 60 | 1407 |
| 15 | 10 | 3 / 7 / 0 / 0 / 0 | 4 | 0 | 0 | 0.8636 | 30 | 60 | 1441 |
| 16 | 12 | 3 / 8 / 1 / 0 / 0 | 0 | 0 | 1 | 0.76 | 44 | 68 | 1539 |
| 17 | 11 | 2 / 6 / 1 / 2 / 0 | 2 | 2 | 3 | 1.0 | 28 | 60 | 1500 |
| 18 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 0 | 4 | 0.7857 | 20 | 60 | 1414 |
| 19 | 11 | 4 / 7 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8095 | 19 | 70 | 1358 |
| 20 | 11 | 3 / 8 / 0 / 0 / 0 | 3 | 0 | 1 | 1.0 | 20 | 72 | 1491 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 8 | 1.0 | 0 | 10 | 0 | 31.57 | 0 | 0.585 | - |
| c16 | creator | information | True | 0.636 | 0 | - | 0 | 9 | 0 | 30.13 | 0 | 0.58 | - |
| c00 | creator | information | True | 0.562 | 0 | - | 0 | 4 | 0 | 13.16 | 0 | 0.4 | - |
| tickstream | data | information | True | 0.743 | 6 | 1.0 | 0 | 22 | 0 | 26.61 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 5 | 1.0 | 0 | 14 | 0 | 17.45 | 2 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 80 | 0.667 | 1 | 17 | 14 | 654.5 | 0 | 0.855 | - |
| summit-gear | maker | physical | True | 0.402 | 28 | 0.944 | 0 | 12 | 0 | 557.68 | 0 | 0.625 | - |
| circuitry | maker | physical | True | 0.6 | 20 | 0.6 | 0 | 8 | 6 | 547.69 | 0 | 0.445 | - |
| loomworks | maker | physical | True | 0.461 | 53 | 0.649 | 0 | 8 | 2 | 297.93 | 0 | 0.67 | - |
| beanery | maker | physical | True | 0.34 | 24 | 0.895 | 0 | 13 | 10 | 277.92 | 1 | 0.587 | - |
| hearth | maker | physical | True | 0.828 | 58 | 0.711 | 0 | 12 | 5 | 272.93 | 7 | 0.804 | - |
| inkwell | maker | physical | True | 0.89 | 26 | 1.0 | 0 | 8 | 1 | 141.35 | 1 | 0.686 | - |
| kettle-co | maker | physical | True | 0.815 | 57 | 0.667 | 0 | 5 | 4 | 132.76 | 9 | 0.498 | - |
| brandz-outlet | maker | physical | False | 0.05 | 252 | 0.015 | 3 | 4 | 6 | 126.16 | 2 | 0.054 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.008 | 0 | 3 | 6 | 112.78 | 2 | 0.036 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.0 | 1 | 3 | 9 | 89.78 | 2 | 0.04 | scam-risk |
| voltmart | maker | physical | True | 0.49 | 8 | 0.333 | 0 | 1 | 0 | 77.95 | 1 | 0.198 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.043 | 0 | 2 | 6 | 67.67 | 2 | 0.017 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 7 | 0.667 | 0 | 2 | 2 | 36.23 | 1 | 0.247 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 3 | 21.57 | 0 | 0.002 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 255 | 0.022 | 2 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.614 | 37 | 0.935 | 0 | 21 | 0 | 98.2 | 0 | 0.741 | - |
| lab-notes | media | information | True | 0.687 | 17 | 0.882 | 0 | 23 | 0 | 67.55 | 0 | 0.554 | - |
| pitchside | media | information | True | 0.551 | 7 | 1.0 | 0 | 10 | 0 | 32.38 | 0 | 0.295 | - |
| macro-desk | media | information | True | 0.714 | 22 | 0.818 | 0 | 5 | 0 | 22.2 | 0 | 0.306 | - |
| inference-weekly | media | information | True | 0.576 | 42 | 0.951 | 0 | 6 | 0 | 21.81 | 0 | 0.193 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 6 | 4 | 163.01 | 0 | 0.883 | - |
| bench-lab | reviewer | information | True | 0.8 | 4 | 0.75 | 0 | 5 | 6 | 142.18 | 0 | 0.918 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.416 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 9 | 0 | 1793.55 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 1043.71 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Hollis winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.32; utility 0.29; recommended by a friend; x_rank position 4
- `accept` [note] central banks, for the next twelve months: principal's interest in 'markets' is 0.36; utility 0.31; x_rank position 5
- `accept` [test] Nord 科幻小说《盐轨道》: exploring 'books', which the principal never rated (picked by x_rank)
- `accept` Hollis trail shoe Kestrel: principal's interest in 'outdoor' is 0.70; utility 0.63
- `accept` Hollis tent Ridge, 1.4 kg: principal's interest in 'outdoor' is 0.70; utility 0.63
- `accept` Elm frying pan Hearth, cast iron, uncoated: principal's interest in 'home' is 0.62; utility 0.54
- `accept` [report] state of large models: principal's interest in 'ai' is 0.73; utility 0.67; x_rank position 3
- `accept` [report] state of large models, raw data as CSV included: principal's interest in 'ai' is 0.73; utility 0.52; x_rank position 2
- `reject` [菜谱] 夹层蛋糕，40 分钟完成: above the principal's price ceiling
- `accept` Pike frying pan Hearth, bare stainless steel: principal's interest in 'home' is 0.61; utility 0.56
- `accept` Hollis city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.58; utility 0.44
- `reject` [plan] road running: relevant, but attention for this tick is used up
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 22.24; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 3 not reached yet, 3 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
