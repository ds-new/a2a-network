# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 627.72 |
| buyer-pull | 174 | 5100.09 |
| friend | 21 | 487.87 |
| reviewer | 1 | 37.6 |
| platform | 0 | 0 |

Sellers approached buyers 1870 times; 0.264 of the answered proposals were let through; 46.8 proposals per deal that began with one.
Buyers went looking 1226 times (local search 1006, asked producers 115, asked friends 33, asked reviewers 35, broadcast 37 intents); 7.0 lookups per deal that began with one.
Persons' needs: 74 of 88 met (0.841), 0.716 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 71 | 71 | 2514.64 |
| physical | supplier -> maker | 13 | 195 | 2126.55 |
| physical | maker -> reviewer | 26 | 26 | 950.55 |
| physical | reviewer -> person | 13 | 13 | 341.18 |
| information | media -> person | 39 | 39 | 145.42 |
| information | creator -> person | 47 | 47 | 141.63 |
| information | data -> media | 27 | 27 | 33.31 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 62, 'reviewer': 1, 'creator': 21}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 133.24 | 1 | 99.45 | 64 | 1 | 46.15 |
| pagehouse | maker | 6 | 103.51 | 1 | 81.3 | 18 | 1 | 33.27 |
| voltmart | maker | 10 | 697.37 | 1 | 324.9 | 29 | 1 | 218.39 |
| ridgeline | maker | 14 | 569.24 | 2 | 382.05 | 67 | 2 | 172.33 |
| loomworks | maker | 11 | 388.3 | 1 | 165 | 21 | 1 | 128.55 |
| hearth | maker | 11 | 241.24 | 2 | 225.3 | 48 | 2 | 57.55 |
| kettle-co | maker | 16 | 389.95 | 2 | 225.3 | 77 | 2 | 125.79 |
| inkwell | maker | 4 | 70.78 | 1 | 81.3 | 24 | 1 | 23.56 |
| circuitry | maker | 3 | 219.53 | 1 | 324.9 | 32 | 1 | 71.03 |
| summit-gear | maker | 6 | 267.17 | 1 | 217.05 | 40 | 1 | 72.7 |
| inference-weekly | media | 1 | 3.07 | 6 | 7.92 | 14 | 13 | - |
| macro-desk | media | 6 | 25.15 | 7 | 7.91 | 21 | 13 | - |
| lab-notes | media | 5 | 21.03 | 3 | 3.96 | 7 | 7 | - |
| pitchside | media | 6 | 32.52 | 6 | 7.5 | 20 | 16 | - |
| wok-and-whisk | media | 21 | 62.18 | 5 | 6.02 | 8 | 36 | - |
| bench-lab | reviewer | 6 | 137.78 | 9 | 328.76 | 5 | 65 | - |
| trail-tested | reviewer | 7 | 201.48 | 11 | 417.76 | 1 | 70 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 20 | 63.82 | 9 | 159.66 | 22 | 35 | - |
| c08 | creator | 15 | 37.04 | 6 | 85.32 | 0 | 44 | - |
| c16 | creator | 12 | 37.58 | 7 | 49.15 | 6 | 31 | - |

## Supply chain (derived demand)

- input_orders: 40
- goods_lots: 13
- goods_units: 195
- goods_spend: 2126.55
- datasets_bought: 27
- data_spend: 33.31
- mean_discount_off_list: 0.148
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 1
- shortages_reported: 6
- input_needs_opened: 43
- orders_by_first_touch: {'buyer-pull': 40}
- makers_units_sold: 93
- makers_units_unsold: 117
- makers_unsold_at_cost: 2713.59
- makers_inputs_left: 141
- makers_markdowns: 227

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 328.76 | 9 | 0.036 | 33 | 0 | 0 | 20 | 0.649 |
| trail-tested | True | 11 | 417.76 | 11 | 0.029 | 35 | 0.75 | 1 | 16 | 0.565 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 18
- mean_true_quality_bought: 0.6079
- share_bought_with_test_results: 0.556
- refunded_need_purchases: 50
- bought_via_reviewer_endorsement: 0
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6253.28 |
| deals_completed | 236 |
| deals_refunded | 75 |
| escrow_fees | 33.22 |
| deals_by_escrow | {'escrow-a': 213, 'escrow-b': 23} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.55 |
| platform_income | 0 |
| paid_out_to_bad_actors | 153.34 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1205 |
| needs_created | 99 |
| a2a_messages | 30919 |
| intents | 37 |
| forwards | 1312 |
| blocks | 17 |
| subscriptions | 221 |
| honest_proposals | 533 |
| honest_acceptance | 0.7938 |
| reputation_vs_quality_spearman | 0.684 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5102 | 0.6609 | 0.0621 | 4.6 | 0.826 | 0.0 | 6.83 | 39.98 |
| base skills only | 12 | 0.5195 | 0.6502 | 0.0632 | 5.15 | 0.857 | 0.0 | 7.33 | 45.54 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 169, 'off-topic': 48, 'too-expensive': 19, 'duplicate': 22, 'attention-budget': 77, 'blocked': 3}; base skills only: {'unsafe': 158, 'not-shippable': 30, 'duplicate': 29, 'too-expensive': 11, 'attention-budget': 43, 'disliked-category': 8, 'off-topic': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.865 | 50.8 |
| subscribers | 8 | 0.759 | 34.2 |
| private | 3 | 1.0 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 2 | 0 | 1.0 | 3 | 60 | 2047 |
| 1 | 10 | 1 / 9 / 0 / 0 / 0 | 1 | 4 | 0 | 1.0 | 30 | 60 | 1444 |
| 2 | 22 | 4 / 17 / 1 / 0 / 0 | 7 | 5 | 0 | 1.0 | 34 | 61 | 1751 |
| 3 | 23 | 5 / 16 / 2 / 0 / 0 | 4 | 6 | 0 | 0.9286 | 26 | 60 | 1596 |
| 4 | 16 | 1 / 15 / 0 / 0 / 0 | 4 | 4 | 0 | 0.5833 | 20 | 62 | 1648 |
| 5 | 17 | 3 / 14 / 0 / 0 / 0 | 5 | 1 | 0 | 0.7097 | 28 | 60 | 1454 |
| 6 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7059 | 23 | 62 | 1335 |
| 7 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.4118 | 24 | 68 | 1296 |
| 8 | 11 | 5 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.75 | 30 | 65 | 1384 |
| 9 | 8 | 2 / 6 / 0 / 0 / 0 | 1 | 2 | 0 | 0.8125 | 36 | 60 | 1406 |
| 10 | 15 | 4 / 9 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8667 | 35 | 60 | 1421 |
| 11 | 12 | 2 / 9 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8947 | 27 | 60 | 1492 |
| 12 | 12 | 2 / 9 / 1 / 0 / 0 | 0 | 0 | 0 | 0.7727 | 30 | 66 | 1454 |
| 13 | 7 | 1 / 5 / 1 / 0 / 0 | 0 | 0 | 0 | 0.8125 | 13 | 60 | 1304 |
| 14 | 6 | 1 / 3 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8889 | 17 | 61 | 1301 |
| 15 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.76 | 33 | 71 | 1419 |
| 16 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 1.0 | 23 | 63 | 1324 |
| 17 | 10 | 0 / 10 / 0 / 0 / 0 | 1 | 2 | 1 | 0.9091 | 23 | 60 | 1431 |
| 18 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 2 | 0.8889 | 19 | 60 | 1413 |
| 19 | 12 | 2 / 6 / 4 / 0 / 0 | 3 | 0 | 0 | 0.7273 | 31 | 75 | 1486 |
| 20 | 9 | 2 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8235 | 28 | 73 | 1513 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.694 | 22 | 0.944 | 0 | 20 | 0 | 63.82 | 0 | 0.603 | - |
| c16 | creator | information | True | 0.608 | 6 | 0.667 | 0 | 12 | 0 | 37.58 | 0 | 0.522 | - |
| c08 | creator | information | True | 0.784 | 0 | - | 0 | 15 | 0 | 37.04 | 0 | 0.601 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 14 | 0 | 17.19 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.894 | 4 | 1.0 | 0 | 13 | 0 | 15.85 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.771 | 29 | 0.714 | 0 | 10 | 5 | 697.37 | 0 | 0.779 | - |
| ridgeline | maker | physical | True | 0.92 | 67 | 0.711 | 0 | 14 | 8 | 569.24 | 0 | 0.94 | - |
| kettle-co | maker | physical | True | 0.515 | 77 | 0.62 | 0 | 16 | 10 | 389.95 | 0 | 0.742 | - |
| loomworks | maker | physical | True | 0.817 | 21 | 0.556 | 0 | 11 | 1 | 388.3 | 0 | 0.755 | - |
| summit-gear | maker | physical | True | 0.883 | 40 | 0.885 | 1 | 6 | 3 | 267.17 | 0 | 0.32 | - |
| hearth | maker | physical | True | 0.723 | 48 | 0.848 | 0 | 11 | 2 | 241.24 | 2 | 0.804 | - |
| circuitry | maker | physical | True | 0.925 | 32 | 0.812 | 0 | 3 | 4 | 219.53 | 0 | 0.544 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.042 | 1 | 4 | 5 | 152.57 | 2 | 0.052 | scam-risk |
| beanery | maker | physical | True | 0.313 | 64 | 0.8 | 0 | 6 | 1 | 133.24 | 0 | 0.435 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.034 | 1 | 3 | 6 | 112.78 | 2 | 0.052 | scam-risk |
| pagehouse | maker | physical | True | 0.434 | 18 | 0.889 | 0 | 6 | 2 | 103.51 | 0 | 0.453 | - |
| inkwell | maker | physical | True | 0.517 | 24 | 1.0 | 0 | 4 | 1 | 70.78 | 0 | 0.463 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 4 | 2 | 7 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.015 | 1 | 1 | 3 | 22.56 | 2 | 0.024 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 257 | 0.007 | 2 | 0 | 4 | 0 | 2 | 0.002 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.74 | 8 | 1.0 | 0 | 21 | 0 | 62.18 | 0 | 0.547 | - |
| pitchside | media | information | True | 0.934 | 20 | 0.95 | 0 | 6 | 0 | 32.52 | 0 | 0.407 | - |
| macro-desk | media | information | True | 0.711 | 21 | 0.789 | 0 | 6 | 0 | 25.15 | 0 | 0.356 | - |
| lab-notes | media | information | True | 0.59 | 7 | 1.0 | 0 | 5 | 0 | 21.03 | 0 | 0.227 | - |
| inference-weekly | media | information | True | 0.732 | 14 | 0.923 | 0 | 1 | 0 | 3.07 | 0 | 0.115 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.375 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 1 | - | 0 | 7 | 4 | 201.48 | 0 | 0.949 | - |
| bench-lab | reviewer | information | True | 0.8 | 5 | 0.333 | 0 | 6 | 5 | 137.78 | 0 | 0.574 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.514 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 5 | 0 | 547.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Pike 冬季外套 Fjord: principal's interest in 'apparel' is 0.76; utility 0.70; x_rank position 5
- `accept` Juno table lamp Orbit, rechargeable battery: principal's interest in 'home' is 0.86; utility 0.80; x_rank position 6
- `accept` Elm city parka Alder: principal's interest in 'apparel' is 0.76; utility 0.56; x_rank position 4
- `accept` Hollis house blend coffee: principal's interest in 'coffee' is 0.66; utility 0.58
- `accept` [article] far away: exploring 'science', which the principal never rated
- `reject` [note] central banks, two pages: relevant, but attention for this tick is used up
- `accept` [report] LLM market brief, text only, no data files: principal's interest in 'ai' is 0.68; utility 0.58; recommended by a friend; x_rank position 2
- `accept` Pike house blend coffee, Swiss water process, 99.9% caffeine-free: principal's interest in 'coffee' is 0.52; utility 0.46; x_rank position 1
- `accept` [report] state of large models, raw data as CSV included: principal's interest in 'ai' is 0.68; utility 0.60; x_rank position 3
- `accept` [note] rates outlook, the European Central Bank: principal's interest in 'markets' is 0.62; utility 0.57
- `accept` [简报] 利率展望: principal's interest in 'markets' is 0.62; utility 0.57
- `accept` [test] Iven 帐篷 Ridge，5.8 公斤: exploring 'outdoor', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 72%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
