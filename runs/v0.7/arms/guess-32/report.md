# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 23 | 499.53 |
| buyer-pull | 223 | 6305.49 |
| friend | 13 | 70.09 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1854 times; 0.2938 of the answered proposals were let through; 80.6 proposals per deal that began with one.
Buyers went looking 1615 times (local search 1110, asked producers 292, asked friends 121, asked reviewers 32, broadcast 60 intents); 7.2 lookups per deal that began with one.
Persons' needs: 75 of 88 met (0.852), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 2908.5 |
| physical | maker -> person | 70 | 70 | 2296.64 |
| physical | maker -> reviewer | 30 | 30 | 1103.38 |
| physical | reviewer -> person | 10 | 10 | 223.33 |
| information | media -> person | 61 | 61 | 228.69 |
| information | creator -> person | 33 | 33 | 71.16 |
| information | data -> media | 37 | 37 | 43.41 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 101, 'reviewer': 11, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 143.4 | 1 | 100.05 | 33 | 1 | 51.0 |
| pagehouse | maker | 4 | 58.34 | 3 | 242.1 | 35 | 3 | 12.38 |
| voltmart | maker | 3 | 217.14 | 2 | 705.0 | 23 | 2 | 72.14 |
| ridgeline | maker | 21 | 846.71 | 2 | 383.1 | 39 | 2 | 257.21 |
| loomworks | maker | 4 | 146.61 | 1 | 169.5 | 28 | 1 | 47.61 |
| hearth | maker | 16 | 396.32 | 2 | 227.25 | 59 | 2 | 123.06 |
| kettle-co | maker | 12 | 318.02 | 3 | 354.45 | 67 | 3 | 100.78 |
| inkwell | maker | 14 | 242.65 | 2 | 160.95 | 72 | 2 | 79.5 |
| circuitry | maker | 8 | 558.45 | 1 | 352.5 | 52 | 1 | 176.45 |
| summit-gear | maker | 2 | 90.6 | 1 | 213.6 | 29 | 1 | 28.36 |
| inference-weekly | media | 8 | 33.43 | 8 | 9.28 | 14 | 15 | - |
| macro-desk | media | 9 | 38.02 | 5 | 5.69 | 6 | 11 | - |
| lab-notes | media | 12 | 58.47 | 11 | 12.44 | 48 | 26 | - |
| pitchside | media | 8 | 22.99 | 6 | 6.8 | 2 | 15 | - |
| wok-and-whisk | media | 24 | 71.89 | 7 | 9.2 | 9 | 36 | - |
| bench-lab | reviewer | 4 | 75.58 | 11 | 417.05 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 146.37 | 11 | 414.29 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 8 | 17.0 | 8 | 135.91 | 0 | 61 | - |
| c08 | creator | 16 | 30.96 | 5 | 98.71 | 0 | 89 | - |
| c16 | creator | 9 | 22.32 | 7 | 138.32 | 1 | 53 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 18
- goods_units: 270
- goods_spend: 2908.5
- datasets_bought: 37
- data_spend: 43.41
- mean_discount_off_list: 0.1615
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 2
- shortages_reported: 25
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 90
- makers_units_unsold: 173
- makers_unsold_at_cost: 4091.51
- makers_inputs_left: 163
- makers_markdowns: 331

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.05 | 11 | 0.044 | 32 | 0 | 0 | 19 | 0.581 |
| trail-tested | True | 11 | 414.29 | 11 | 0.041 | 32 | 0 | 0 | 17 | 0.558 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.4278
- share_bought_with_test_results: 0.577
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 0
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 6875.11 |
| deals_completed | 259 |
| deals_refunded | 34 |
| escrow_fees | 38.22 |
| deals_by_escrow | {'escrow-a': 189, 'escrow-b': 70} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 3.85 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.68 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1315 |
| needs_created | 99 |
| a2a_messages | 31392 |
| intents | 60 |
| forwards | 946 |
| blocks | 15 |
| subscriptions | 219 |
| honest_proposals | 531 |
| honest_acceptance | 0.7267 |
| reputation_vs_quality_spearman | 0.659 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4741 | 0.6543 | 0.0561 | 4.81 | 0.818 | 0.0 | 6.5 | 34.56 |
| base skills only | 12 | 0.4981 | 0.6755 | 0.0347 | 5.26 | 0.886 | 0.0 | 8.0 | 13.61 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 29, 'unsafe': 225, 'blocked': 6, 'attention-budget': 91, 'too-expensive': 5, 'duplicate': 23}; base skills only: {'off-topic': 42, 'unsafe': 123, 'not-shippable': 30, 'too-expensive': 10, 'attention-budget': 69, 'duplicate': 20, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.907 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.83 | 42.8 |
| subscribers | 8 | 0.893 | 39.5 |
| private | 3 | 0.846 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 4 | 60 | 2046 |
| 1 | 18 | 0 / 18 / 0 / 0 / 0 | 5 | 2 | 0 | 0.75 | 7 | 60 | 1449 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 3 | 6 | 0 | 0.6842 | 6 | 61 | 1573 |
| 3 | 20 | 0 / 20 / 0 / 0 / 0 | 5 | 6 | 1 | 0.7308 | 18 | 63 | 1580 |
| 4 | 22 | 1 / 21 / 0 / 0 / 0 | 5 | 6 | 0 | 0.92 | 21 | 67 | 1660 |
| 5 | 18 | 1 / 15 / 2 / 0 / 0 | 6 | 2 | 0 | 0.84 | 28 | 60 | 1690 |
| 6 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 2 | 1 | 0.7778 | 30 | 60 | 1390 |
| 7 | 14 | 1 / 11 / 2 / 0 / 0 | 3 | 0 | 2 | 0.625 | 41 | 64 | 1356 |
| 8 | 16 | 2 / 12 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 56 | 62 | 1529 |
| 9 | 13 | 0 / 12 / 1 / 0 / 0 | 3 | 2 | 1 | 0.8636 | 35 | 61 | 1597 |
| 10 | 13 | 4 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8056 | 45 | 62 | 1540 |
| 11 | 9 | 2 / 6 / 1 / 0 / 0 | 3 | 0 | 2 | 0.4615 | 31 | 60 | 1396 |
| 12 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 0 | 2 | 0.5556 | 18 | 67 | 1416 |
| 13 | 10 | 1 / 9 / 0 / 0 / 0 | 4 | 2 | 3 | 0.7857 | 33 | 60 | 1380 |
| 14 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6923 | 34 | 60 | 1416 |
| 15 | 11 | 0 / 11 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7692 | 24 | 60 | 1363 |
| 16 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8 | 30 | 68 | 1417 |
| 17 | 10 | 2 / 7 / 1 / 0 / 0 | 2 | 2 | 1 | 1.0 | 27 | 60 | 1467 |
| 18 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 2 | 0.75 | 17 | 60 | 1387 |
| 19 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 2 | 0.3846 | 10 | 70 | 1332 |
| 20 | 3 | 0 / 2 / 1 / 0 / 0 | 1 | 0 | 2 | 0.5652 | 16 | 72 | 1408 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.677 | 0 | 0.429 | 0 | 16 | 0 | 30.96 | 0 | 0.577 | - |
| c16 | creator | information | True | 0.574 | 1 | 0.5 | 0 | 9 | 0 | 22.32 | 0 | 0.511 | - |
| c00 | creator | information | True | 0.567 | 0 | 1.0 | 0 | 8 | 0 | 17.0 | 0 | 0.504 | - |
| tickstream | data | information | True | 0.933 | 6 | 1.0 | 0 | 24 | 0 | 26.11 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 8 | 1.0 | 0 | 13 | 0 | 16.93 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.325 | 39 | 0.8 | 0 | 21 | 0 | 846.71 | 2 | 0.684 | - |
| circuitry | maker | physical | True | 0.756 | 52 | 0.783 | 0 | 8 | 1 | 558.45 | 0 | 0.56 | - |
| hearth | maker | physical | True | 0.674 | 59 | 0.979 | 0 | 16 | 0 | 396.32 | 1 | 0.777 | - |
| kettle-co | maker | physical | True | 0.514 | 67 | 0.85 | 0 | 12 | 1 | 318.02 | 0 | 0.582 | - |
| inkwell | maker | physical | True | 0.345 | 72 | 0.692 | 1 | 14 | 1 | 242.65 | 0 | 0.552 | - |
| voltmart | maker | physical | True | 0.773 | 23 | 0.64 | 0 | 3 | 0 | 217.14 | 3 | 0.417 | - |
| loomworks | maker | physical | True | 0.409 | 28 | 0.682 | 0 | 4 | 0 | 146.61 | 1 | 0.23 | - |
| beanery | maker | physical | True | 0.775 | 33 | 0.857 | 0 | 6 | 0 | 143.4 | 0 | 0.468 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.02 | 1 | 3 | 5 | 112.78 | 2 | 0.036 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.036 | 1 | 3 | 6 | 112.65 | 2 | 0.025 | scam-risk |
| summit-gear | maker | physical | True | 0.469 | 29 | 0.409 | 0 | 2 | 1 | 90.6 | 1 | 0.098 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 249 | 0.014 | 1 | 2 | 6 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.042 | 0 | 2 | 5 | 67.67 | 2 | 0.038 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 35 | 0.5 | 0 | 4 | 0 | 58.34 | 6 | 0.365 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 3 | 0 | 4 | 0 | 2 | 0.003 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.787 | 9 | 0.75 | 0 | 24 | 0 | 71.89 | 0 | 0.695 | - |
| lab-notes | media | information | True | 0.808 | 48 | 0.767 | 0 | 12 | 0 | 58.47 | 0 | 0.632 | - |
| macro-desk | media | information | True | 0.628 | 6 | 0.857 | 0 | 9 | 0 | 38.02 | 0 | 0.386 | - |
| inference-weekly | media | information | True | 0.64 | 14 | 0.773 | 0 | 8 | 0 | 33.43 | 0 | 0.438 | - |
| pitchside | media | information | True | 0.937 | 2 | 0.5 | 0 | 8 | 0 | 22.99 | 0 | 0.308 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.375 | 0 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 6 | 1 | 146.37 | 0 | 0.578 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.143 | 0 | 4 | 0 | 75.58 | 0 | 0.782 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.5 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 10 | 0 | 999.53 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Aster SSD Falcon, refurbished, no warranty: principal's interest in 'electronics' is 0.71; utility 0.52; x_rank position 5
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.33; utility 0.27; x_rank position 4
- `accept` [计划] 路跑训练: principal's interest in 'sports' is 0.33; utility 0.27; x_rank position 6
- `accept` Kite SF novel Nine Quiet Suns, German edition: principal's interest in 'books' is 0.77; utility 0.70
- `reject` [test] Nord 冬季外套 Fjord，鹅绒填充: the same text in another offer
- `accept` Gale city parka Alder, size S: principal's interest in 'apparel' is 0.73; utility 0.55
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.75; utility 0.67; x_rank position 1
- `accept` [recipe] layer cake, vegan, with oat milk: principal's interest in 'cooking' is 0.75; utility 0.69; x_rank position 5
- `accept` [note] central banks, two pages: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [test] Gale 早餐咖啡: principal's interest in 'coffee' is 0.85; utility 0.71
- `accept` [note] central banks: principal's interest in 'markets' is 0.76; utility 0.70
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.76; utility 0.70
- `produce` coffee: 4 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.77, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.80, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
