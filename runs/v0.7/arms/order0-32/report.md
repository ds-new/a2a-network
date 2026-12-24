# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 24 | 417.72 |
| buyer-pull | 225 | 5627.52 |
| friend | 23 | 211.03 |
| reviewer | 2 | 77.96 |
| platform | 0 | 0 |

Sellers approached buyers 1740 times; 0.2778 of the answered proposals were let through; 72.5 proposals per deal that began with one.
Buyers went looking 1664 times (local search 1133, asked producers 307, asked friends 132, asked reviewers 33, broadcast 59 intents); 7.4 lookups per deal that began with one.
Persons' needs: 71 of 88 met (0.807), 0.718 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2348.1 |
| physical | maker -> person | 76 | 76 | 2322.32 |
| physical | maker -> reviewer | 28 | 28 | 1035.96 |
| physical | reviewer -> person | 11 | 11 | 249.52 |
| information | media -> person | 60 | 60 | 227.7 |
| information | creator -> person | 46 | 46 | 105.56 |
| information | data -> media | 38 | 38 | 45.07 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 85, 'reviewer': 12, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 158.93 | 1 | 100.05 | 31 | 1 | 51.13 |
| pagehouse | maker | 5 | 74.0 | 2 | 161.4 | 34 | 2 | 15.94 |
| voltmart | maker | 2 | 137.82 | 1 | 352.5 | 5 | 1 | 38.82 |
| ridgeline | maker | 21 | 851.15 | 2 | 383.1 | 45 | 2 | 266.05 |
| loomworks | maker | 3 | 116.9 | 1 | 169.5 | 21 | 1 | 42.65 |
| hearth | maker | 15 | 377.11 | 2 | 227.25 | 36 | 2 | 117.71 |
| kettle-co | maker | 16 | 407.57 | 2 | 227.25 | 41 | 2 | 130.65 |
| inkwell | maker | 17 | 290.94 | 2 | 160.95 | 73 | 2 | 97.74 |
| circuitry | maker | 9 | 594.91 | 1 | 352.5 | 41 | 1 | 163.41 |
| summit-gear | maker | 1 | 54.19 | 1 | 213.6 | 13 | 1 | 21.19 |
| inference-weekly | media | 9 | 35.82 | 8 | 9.28 | 10 | 16 | - |
| macro-desk | media | 5 | 21.74 | 10 | 11.86 | 8 | 16 | - |
| lab-notes | media | 14 | 69.4 | 8 | 9.11 | 32 | 24 | - |
| pitchside | media | 12 | 34.24 | 6 | 7.14 | 1 | 14 | - |
| wok-and-whisk | media | 20 | 62.67 | 6 | 7.68 | 2 | 38 | - |
| bench-lab | reviewer | 5 | 88.52 | 11 | 417.05 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 159.48 | 11 | 414.88 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 14 | 32.83 | 7 | 123.65 | 2 | 74 | - |
| c08 | creator | 15 | 29.01 | 10 | 149.22 | 0 | 63 | - |
| c16 | creator | 17 | 42.36 | 7 | 154.44 | 0 | 53 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 15
- goods_units: 225
- goods_spend: 2348.1
- datasets_bought: 38
- data_spend: 45.07
- mean_discount_off_list: 0.1593
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 96
- makers_units_unsold: 134
- makers_unsold_at_cost: 3034.71
- makers_inputs_left: 151
- makers_markdowns: 242

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.05 | 11 | 0.044 | 33 | 1.8 | 2 | 19 | 0.585 |
| trail-tested | True | 11 | 414.88 | 11 | 0.041 | 33 | 0 | 0 | 17 | 0.593 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.4103
- share_bought_with_test_results: 0.52
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 2
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 6334.23 |
| deals_completed | 274 |
| deals_refunded | 32 |
| escrow_fees | 35.33 |
| deals_by_escrow | {'escrow-a': 193, 'escrow-b': 81} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 7.65 |
| platform_income | 0 |
| paid_out_to_bad_actors | 68.01 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1089 |
| needs_created | 99 |
| a2a_messages | 30908 |
| intents | 59 |
| forwards | 834 |
| blocks | 19 |
| subscriptions | 218 |
| honest_proposals | 411 |
| honest_acceptance | 0.764 |
| reputation_vs_quality_spearman | 0.655 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.477 | 0.6534 | 0.0619 | 4.68 | 0.818 | 0.0 | 7.75 | 39.65 |
| base skills only | 12 | 0.4927 | 0.6695 | 0.0469 | 5.16 | 0.795 | 0.0 | 8.33 | 21.92 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 13, 'unsafe': 185, 'blocked': 15, 'attention-budget': 90, 'too-expensive': 4, 'duplicate': 19}; base skills only: {'off-topic': 50, 'unsafe': 126, 'not-shippable': 36, 'too-expensive': 6, 'attention-budget': 43, 'duplicate': 12, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.92 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.851 | 39.2 |
| subscribers | 8 | 0.741 | 40.1 |
| private | 3 | 0.786 | 16.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2046 |
| 1 | 18 | 0 / 18 / 0 / 0 / 0 | 5 | 2 | 0 | 0.75 | 7 | 60 | 1449 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 3 | 6 | 0 | 0.6842 | 6 | 61 | 1573 |
| 3 | 23 | 1 / 22 / 0 / 0 / 0 | 5 | 6 | 0 | 0.7692 | 16 | 63 | 1612 |
| 4 | 19 | 1 / 17 / 1 / 0 / 0 | 4 | 6 | 0 | 0.95 | 13 | 67 | 1597 |
| 5 | 15 | 1 / 11 / 3 / 0 / 0 | 5 | 0 | 0 | 0.9474 | 16 | 60 | 1452 |
| 6 | 14 | 0 / 14 / 0 / 0 / 0 | 2 | 2 | 0 | 0.7222 | 16 | 60 | 1303 |
| 7 | 13 | 2 / 10 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7273 | 30 | 62 | 1367 |
| 8 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.72 | 37 | 61 | 1433 |
| 9 | 17 | 1 / 14 / 2 / 0 / 0 | 3 | 2 | 0 | 0.92 | 41 | 61 | 1606 |
| 10 | 18 | 3 / 10 / 4 / 1 / 0 | 1 | 0 | 0 | 0.8333 | 33 | 62 | 1579 |
| 11 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 2 | 0.6071 | 26 | 63 | 1351 |
| 12 | 15 | 1 / 12 / 2 / 0 / 0 | 3 | 0 | 1 | 0.7222 | 14 | 68 | 1499 |
| 13 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 2 | 2 | 0.9 | 16 | 60 | 1429 |
| 14 | 4 | 0 / 4 / 0 / 0 / 0 | 2 | 0 | 2 | 0.5926 | 18 | 60 | 1263 |
| 15 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8571 | 23 | 60 | 1334 |
| 16 | 12 | 1 / 7 / 4 / 0 / 0 | 2 | 0 | 2 | 1.0 | 29 | 68 | 1418 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 2 | 2 | 0.75 | 19 | 60 | 1405 |
| 18 | 8 | 0 / 8 / 0 / 0 / 0 | 4 | 0 | 1 | 0.8 | 12 | 60 | 1318 |
| 19 | 9 | 2 / 6 / 0 / 1 / 0 | 0 | 0 | 1 | 0.6087 | 19 | 70 | 1331 |
| 20 | 9 | 1 / 6 / 2 / 0 / 0 | 1 | 0 | 2 | 0.5714 | 16 | 72 | 1543 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 0.4 | 0 | 17 | 0 | 42.36 | 0 | 0.579 | - |
| c00 | creator | information | True | 0.567 | 2 | 1.0 | 0 | 14 | 0 | 32.83 | 0 | 0.55 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.167 | 0 | 15 | 0 | 29.01 | 0 | 0.584 | - |
| tickstream | data | information | True | 0.933 | 7 | 1.0 | 0 | 23 | 0 | 25.22 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 9 | 1.0 | 0 | 15 | 0 | 19.47 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 45 | 0.9 | 0 | 21 | 0 | 851.15 | 2 | 0.681 | - |
| circuitry | maker | physical | True | 0.756 | 41 | 0.704 | 0 | 9 | 0 | 594.91 | 0 | 0.915 | - |
| kettle-co | maker | physical | True | 0.514 | 41 | 0.919 | 0 | 16 | 0 | 407.57 | 0 | 0.617 | - |
| hearth | maker | physical | True | 0.674 | 36 | 0.793 | 0 | 15 | 0 | 377.11 | 1 | 0.722 | - |
| inkwell | maker | physical | True | 0.345 | 73 | 0.75 | 1 | 17 | 1 | 290.94 | 0 | 0.523 | - |
| beanery | maker | physical | True | 0.775 | 31 | 0.905 | 0 | 7 | 0 | 158.93 | 0 | 0.419 | - |
| voltmart | maker | physical | True | 0.773 | 5 | 0.25 | 0 | 2 | 0 | 137.82 | 1 | 0.445 | - |
| loomworks | maker | physical | True | 0.409 | 21 | 0.933 | 0 | 3 | 0 | 116.9 | 1 | 0.208 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.015 | 0 | 3 | 6 | 90.16 | 2 | 0.022 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 34 | 0.704 | 0 | 5 | 1 | 74.0 | 4 | 0.304 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 249 | 0.042 | 1 | 2 | 6 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.041 | 1 | 2 | 5 | 67.67 | 2 | 0.016 | scam-risk |
| summit-gear | maker | physical | True | 0.469 | 13 | 0.538 | 0 | 1 | 0 | 54.19 | 1 | 0.174 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.007 | 3 | 1 | 3 | 45.11 | 2 | 0.007 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.006 | - |
| lab-notes | media | information | True | 0.808 | 32 | 0.804 | 0 | 14 | 0 | 69.4 | 1 | 0.541 | - |
| wok-and-whisk | media | information | True | 0.787 | 2 | 0.5 | 0 | 20 | 0 | 62.67 | 0 | 0.674 | - |
| inference-weekly | media | information | True | 0.64 | 10 | 1.0 | 0 | 9 | 0 | 35.82 | 0 | 0.347 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.545 | 0 | 12 | 0 | 34.24 | 0 | 0.363 | - |
| macro-desk | media | information | True | 0.628 | 8 | 0.812 | 0 | 5 | 0 | 21.74 | 0 | 0.198 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.364 | 1 | 0 | 4 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.692 | 0 | 6 | 1 | 159.48 | 0 | 0.592 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 5 | 0 | 88.52 | 0 | 0.764 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.461 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 6 | 0 | 1463.84 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 8 | 0 | 792.67 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno SSD Falcon, SATA III, 2.5 inch, not for M.2 slots: principal's interest in 'electronics' is 0.73; utility 0.53
- `accept` Marl city parka Alder: principal's interest in 'apparel' is 0.62; utility 0.45
- `accept` Hollis city parka Alder: principal's interest in 'apparel' is 0.62; utility 0.45
- `accept` Faro winter jacket Fjord: principal's interest in 'apparel' is 0.62; utility 0.57
- `accept` Lumen winter jacket Fjord: principal's interest in 'apparel' is 0.62; utility 0.57
- `accept` Lumen winter jacket Fjord: principal's interest in 'apparel' is 0.62; utility 0.57
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.72; utility 0.67; x_rank position 3
- `accept` Marl SF novel Nine Quiet Suns: principal's interest in 'books' is 0.63; utility 0.57; recommended by a friend; x_rank position 2
- `reject` Nord USB-C 充电器，65 瓦: relevant, but attention for this tick is used up
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.74; utility 0.68
- `reject` Hollis SF novel Nine Quiet Suns, hardcover: relevant, but attention for this tick is used up
- `reject` [report] state of large models, figures of 2024: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
