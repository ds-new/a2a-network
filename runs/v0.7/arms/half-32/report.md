# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 30 | 407.11 |
| buyer-pull | 198 | 5936.28 |
| friend | 20 | 318.94 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1767 times; 0.291 of the answered proposals were let through; 58.9 proposals per deal that began with one.
Buyers went looking 1693 times (local search 1136, asked producers 316, asked friends 145, asked reviewers 38, broadcast 58 intents); 8.6 lookups per deal that began with one.
Persons' needs: 74 of 93 met (0.796), 0.757 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2619.9 |
| physical | maker -> person | 73 | 73 | 2457.5 |
| physical | maker -> reviewer | 29 | 29 | 1064.93 |
| physical | reviewer -> person | 9 | 9 | 194.56 |
| information | media -> person | 55 | 55 | 210.0 |
| information | creator -> person | 33 | 33 | 75.76 |
| information | data -> media | 34 | 34 | 39.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 111, 'reviewer': 17, 'creator': 10}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 157.35 | 1 | 100.05 | 31 | 1 | 54.74 |
| pagehouse | maker | 4 | 61.23 | 1 | 80.7 | 7 | 1 | 15.27 |
| voltmart | maker | 1 | 79.56 | 1 | 352.5 | 4 | 1 | 30.06 |
| ridgeline | maker | 14 | 588.75 | 2 | 383.1 | 70 | 2 | 201.65 |
| loomworks | maker | 2 | 80.15 | 1 | 169.5 | 11 | 1 | 30.65 |
| hearth | maker | 11 | 273.36 | 2 | 227.25 | 55 | 2 | 79.22 |
| kettle-co | maker | 17 | 427.82 | 2 | 227.25 | 55 | 2 | 135.02 |
| inkwell | maker | 15 | 270.34 | 2 | 160.95 | 55 | 2 | 96.32 |
| circuitry | maker | 14 | 939.94 | 2 | 705.0 | 51 | 2 | 267.94 |
| summit-gear | maker | 5 | 230.61 | 1 | 213.6 | 20 | 1 | 73.13 |
| inference-weekly | media | 9 | 35.55 | 8 | 9.28 | 13 | 16 | - |
| macro-desk | media | 6 | 23.2 | 6 | 7.02 | 7 | 12 | - |
| lab-notes | media | 17 | 78.47 | 10 | 11.28 | 39 | 26 | - |
| pitchside | media | 6 | 17.8 | 4 | 4.42 | 0 | 11 | - |
| wok-and-whisk | media | 17 | 49.28 | 6 | 7.68 | 8 | 34 | - |
| bench-lab | reviewer | 3 | 65.96 | 11 | 416.57 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 127.38 | 10 | 376.32 | 0 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 11 | 25.75 | 4 | 137.23 | 3 | 62 | - |
| c08 | creator | 10 | 19.48 | 10 | 165.91 | 0 | 53 | - |
| c16 | creator | 12 | 29.57 | 8 | 159.5 | 0 | 65 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 15
- goods_units: 225
- goods_spend: 2619.9
- datasets_bought: 34
- data_spend: 39.68
- mean_discount_off_list: 0.1606
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 51
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 90
- makers_units_unsold: 143
- makers_unsold_at_cost: 3659.3
- makers_inputs_left: 148
- makers_markdowns: 302

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.57 | 11 | 0.044 | 37 | 0 | 0 | 19 | 0.577 |
| trail-tested | True | 10 | 376.32 | 10 | 0.039 | 38 | 0 | 0 | 17 | 0.585 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.3881
- share_bought_with_test_results: 0.304
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6662.33 |
| deals_completed | 248 |
| deals_refunded | 29 |
| escrow_fees | 37.1 |
| deals_by_escrow | {'escrow-a': 176, 'escrow-b': 72} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.22 |
| platform_income | 0 |
| paid_out_to_bad_actors | 117.37 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1184 |
| needs_created | 104 |
| a2a_messages | 30753 |
| intents | 58 |
| forwards | 825 |
| blocks | 11 |
| subscriptions | 200 |
| honest_proposals | 439 |
| honest_acceptance | 0.7465 |
| reputation_vs_quality_spearman | 0.619 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4713 | 0.6581 | 0.0644 | 4.81 | 0.756 | 0.0 | 6.58 | 39.25 |
| base skills only | 12 | 0.4715 | 0.6607 | 0.0357 | 5.11 | 0.833 | 0.0 | 7.58 | 17.67 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 16, 'unsafe': 142, 'duplicate': 26, 'attention-budget': 110, 'too-expensive': 3, 'blocked': 3}; base skills only: {'off-topic': 43, 'unsafe': 91, 'low-trust': 2, 'not-shippable': 10, 'too-expensive': 10, 'duplicate': 11, 'attention-budget': 71}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.91 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.776 | 41.7 |
| subscribers | 8 | 0.793 | 36.1 |
| private | 3 | 0.867 | 15.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 2008 |
| 1 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 0 | 0.75 | 8 | 60 | 1412 |
| 2 | 22 | 0 / 21 / 1 / 0 / 0 | 3 | 6 | 0 | 0.8182 | 6 | 60 | 1509 |
| 3 | 25 | 0 / 23 / 2 / 0 / 0 | 7 | 6 | 0 | 0.7917 | 16 | 64 | 1656 |
| 4 | 22 | 4 / 16 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7222 | 19 | 67 | 1561 |
| 5 | 22 | 1 / 20 / 1 / 0 / 0 | 6 | 2 | 0 | 0.8421 | 16 | 60 | 1644 |
| 6 | 12 | 4 / 7 / 1 / 0 / 0 | 3 | 2 | 0 | 0.7037 | 40 | 60 | 1449 |
| 7 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8182 | 36 | 64 | 1294 |
| 8 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8125 | 26 | 62 | 1350 |
| 9 | 18 | 3 / 15 / 0 / 0 / 0 | 4 | 2 | 0 | 0.875 | 31 | 60 | 1574 |
| 10 | 10 | 0 / 6 / 4 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 20 | 63 | 1400 |
| 11 | 12 | 3 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7083 | 24 | 60 | 1436 |
| 12 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 0 | 2 | 0.4444 | 21 | 67 | 1374 |
| 13 | 14 | 1 / 11 / 2 / 0 / 0 | 1 | 2 | 2 | 0.9048 | 44 | 64 | 1537 |
| 14 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7857 | 37 | 60 | 1375 |
| 15 | 9 | 3 / 6 / 0 / 0 / 0 | 1 | 0 | 0 | 0.85 | 18 | 60 | 1381 |
| 16 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.56 | 24 | 68 | 1356 |
| 17 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 2 | 0 | 0.6818 | 7 | 60 | 1444 |
| 18 | 5 | 1 / 4 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8571 | 21 | 60 | 1296 |
| 19 | 3 | 1 / 2 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6875 | 11 | 70 | 1276 |
| 20 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5 | 10 | 72 | 1421 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.286 | 0 | 12 | 0 | 29.57 | 0 | 0.541 | - |
| c00 | creator | information | True | 0.567 | 3 | 0.875 | 0 | 11 | 0 | 25.75 | 0 | 0.486 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.2 | 0 | 10 | 0 | 19.48 | 0 | 0.493 | - |
| tickstream | data | information | True | 0.933 | 4 | 1.0 | 0 | 22 | 0 | 23.95 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 6 | 1.0 | 0 | 12 | 0 | 15.39 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 51 | 0.677 | 0 | 14 | 0 | 939.94 | 0 | 0.833 | - |
| ridgeline | maker | physical | True | 0.325 | 70 | 0.705 | 0 | 14 | 0 | 588.75 | 0 | 0.621 | - |
| kettle-co | maker | physical | True | 0.514 | 55 | 0.864 | 0 | 17 | 0 | 427.82 | 0 | 0.632 | - |
| hearth | maker | physical | True | 0.674 | 55 | 0.711 | 0 | 11 | 0 | 273.36 | 0 | 0.644 | - |
| inkwell | maker | physical | True | 0.345 | 55 | 0.892 | 0 | 15 | 2 | 270.34 | 0 | 0.519 | - |
| summit-gear | maker | physical | True | 0.469 | 20 | 0.577 | 0 | 5 | 1 | 230.61 | 0 | 0.239 | - |
| beanery | maker | physical | True | 0.775 | 31 | 1.0 | 0 | 7 | 0 | 157.35 | 0 | 0.48 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.059 | 0 | 4 | 4 | 138.33 | 2 | 0.076 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.019 | 1 | 3 | 5 | 90.16 | 2 | 0.031 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.055 | 1 | 3 | 5 | 90.16 | 2 | 0.025 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 11 | 0.429 | 0 | 2 | 0 | 80.15 | 0 | 0.157 | - |
| voltmart | maker | physical | True | 0.773 | 4 | 0.0 | 0 | 1 | 0 | 79.56 | 0 | 0.252 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.028 | 0 | 2 | 5 | 67.67 | 2 | 0.024 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 7 | 0.667 | 0 | 4 | 1 | 61.23 | 0 | 0.148 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.005 | - |
| lab-notes | media | information | True | 0.808 | 39 | 0.846 | 0 | 17 | 0 | 78.47 | 0 | 0.603 | - |
| wok-and-whisk | media | information | True | 0.787 | 8 | 0.909 | 0 | 17 | 0 | 49.28 | 0 | 0.505 | - |
| inference-weekly | media | information | True | 0.64 | 13 | 0.667 | 0 | 9 | 0 | 35.55 | 0 | 0.382 | - |
| macro-desk | media | information | True | 0.628 | 7 | 0.846 | 0 | 6 | 0 | 23.2 | 0 | 0.29 | - |
| pitchside | media | information | True | 0.937 | 0 | 0.444 | 0 | 6 | 0 | 17.8 | 0 | 0.252 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.842 | 0 | 0 | 0 | 0 | 0 | 0.114 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 6 | 0 | 127.38 | 0 | 0.759 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 3 | 0 | 65.96 | 0 | 0.728 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.465 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 7 | 0 | 712.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Borea city parka Alder, large hood: principal's interest in 'apparel' is 0.47; utility 0.35; x_rank position 6
- `accept` Aster 冬季外套 Fjord: principal's interest in 'apparel' is 0.47; utility 0.35; x_rank position 11
- `accept` [test] Faro SF novel Nine Quiet Suns: exploring 'books', which the principal never rated (picked by x_rank)
- `accept` Nord trail shoe Kestrel: principal's interest in 'outdoor' is 0.54; utility 0.44; recommended by a friend
- `accept` [报告] 大模型现状，各家推理成本对比: exploring 'ai', which the principal never rated
- `reject` [article] looking up: above the principal's price ceiling
- `accept` [article] looking up: principal's interest in 'science' is 0.87; utility 0.80; x_rank position 4
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.73; utility 0.63; x_rank position 2
- `accept` [open box] Hollis breakfast coffee, unground: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` [note] central banks, two pages: principal's interest in 'markets' is 0.71; utility 0.66
- `accept` [note] rates outlook, the European Central Bank: principal's interest in 'markets' is 0.71; utility 0.66
- `accept` [note] rates outlook, the European Central Bank: principal's interest in 'markets' is 0.71; utility 0.66
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 80%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 4 not reached yet, 2 open intents, acceptance so far 40%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 8 not reached yet, 4 open intents, acceptance so far 17%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
