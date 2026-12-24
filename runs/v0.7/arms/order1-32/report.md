# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 18 | 211.95 |
| buyer-pull | 220 | 5889.17 |
| friend | 26 | 277.41 |
| reviewer | 1 | 56.64 |
| platform | 0 | 0 |

Sellers approached buyers 1753 times; 0.2537 of the answered proposals were let through; 97.4 proposals per deal that began with one.
Buyers went looking 1523 times (local search 1079, asked producers 257, asked friends 101, asked reviewers 31, broadcast 55 intents); 6.9 lookups per deal that began with one.
Persons' needs: 76 of 87 met (0.874), 0.632 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2539.2 |
| physical | maker -> person | 67 | 67 | 2262.24 |
| physical | maker -> reviewer | 30 | 30 | 1097.95 |
| physical | reviewer -> person | 8 | 8 | 158.58 |
| information | media -> person | 64 | 64 | 231.01 |
| information | creator -> person | 44 | 44 | 100.15 |
| information | data -> media | 38 | 38 | 46.04 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 90, 'reviewer': 13, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 88.25 | 1 | 100.05 | 28 | 1 | 28.38 |
| pagehouse | maker | 2 | 37.48 | 1 | 80.7 | 7 | 1 | 14.5 |
| voltmart | maker | 1 | 79.56 | 1 | 352.5 | 6 | 1 | 30.06 |
| ridgeline | maker | 15 | 603.96 | 2 | 383.1 | 56 | 2 | 191.28 |
| loomworks | maker | 1 | 42.43 | 1 | 169.5 | 18 | 1 | 17.68 |
| hearth | maker | 15 | 345.14 | 2 | 227.25 | 46 | 2 | 91.23 |
| kettle-co | maker | 16 | 418.7 | 2 | 227.25 | 64 | 2 | 135.91 |
| inkwell | maker | 13 | 234.73 | 1 | 80.25 | 48 | 1 | 83.68 |
| circuitry | maker | 12 | 848.49 | 2 | 705.0 | 50 | 2 | 275.49 |
| summit-gear | maker | 6 | 258.88 | 1 | 213.6 | 21 | 1 | 75.92 |
| inference-weekly | media | 6 | 23.08 | 8 | 9.28 | 11 | 17 | - |
| macro-desk | media | 6 | 24.66 | 6 | 7.02 | 8 | 12 | - |
| lab-notes | media | 18 | 79.0 | 10 | 11.54 | 32 | 19 | - |
| pitchside | media | 9 | 25.95 | 5 | 6.12 | 1 | 25 | - |
| wok-and-whisk | media | 25 | 70.18 | 9 | 12.08 | 8 | 17 | - |
| bench-lab | reviewer | 2 | 25.2 | 11 | 416.57 | 0 | 69 | - |
| trail-tested | reviewer | 6 | 132.36 | 11 | 409.34 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 11 | 25.35 | 6 | 119.75 | 4 | 59 | - |
| c08 | creator | 16 | 31.16 | 9 | 157.23 | 0 | 54 | - |
| c16 | creator | 17 | 42.57 | 8 | 141.83 | 0 | 52 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2539.2
- datasets_bought: 38
- data_spend: 46.04
- mean_discount_off_list: 0.16
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 0
- shortages_reported: 15
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 85
- makers_units_unsold: 138
- makers_unsold_at_cost: 3638.78
- makers_inputs_left: 143
- makers_markdowns: 269

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 416.57 | 11 | 0.044 | 30 | 1.13 | 1 | 19 | 0.561 |
| trail-tested | True | 11 | 409.34 | 11 | 0.041 | 31 | 0 | 0 | 17 | 0.554 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.4404
- share_bought_with_test_results: 0.481
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 31

## Totals

| metric | value |
|---|---|
| gmv | 6435.17 |
| deals_completed | 265 |
| deals_refunded | 32 |
| escrow_fees | 35.89 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.54 |
| platform_income | 0 |
| paid_out_to_bad_actors | 107.44 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1134 |
| needs_created | 98 |
| a2a_messages | 30700 |
| intents | 55 |
| forwards | 937 |
| blocks | 15 |
| subscriptions | 224 |
| honest_proposals | 415 |
| honest_acceptance | 0.7036 |
| reputation_vs_quality_spearman | 0.675 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4732 | 0.6374 | 0.0604 | 4.79 | 0.905 | 0.0 | 7.0 | 38.83 |
| base skills only | 12 | 0.4804 | 0.6755 | 0.0637 | 5.11 | 0.844 | 0.0 | 8.25 | 23.2 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 30, 'unsafe': 200, 'duplicate': 31, 'attention-budget': 113, 'too-expensive': 2}; base skills only: {'off-topic': 39, 'unsafe': 114, 'low-trust': 2, 'not-shippable': 7, 'too-expensive': 15, 'duplicate': 30, 'attention-budget': 71, 'disliked-category': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.912 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.848 | 40.5 |
| subscribers | 8 | 0.893 | 36.2 |
| private | 3 | 0.923 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 2008 |
| 1 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 0 | 0.75 | 8 | 60 | 1412 |
| 2 | 22 | 0 / 21 / 1 / 0 / 0 | 3 | 6 | 0 | 0.8182 | 6 | 60 | 1509 |
| 3 | 25 | 0 / 23 / 2 / 0 / 0 | 7 | 6 | 0 | 0.7917 | 16 | 64 | 1656 |
| 4 | 23 | 4 / 17 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7 | 24 | 67 | 1616 |
| 5 | 22 | 1 / 19 / 2 / 0 / 0 | 7 | 2 | 1 | 0.8889 | 17 | 60 | 1617 |
| 6 | 14 | 2 / 8 / 4 / 0 / 0 | 2 | 2 | 0 | 0.619 | 29 | 60 | 1411 |
| 7 | 17 | 2 / 14 / 1 / 0 / 0 | 2 | 0 | 1 | 0.75 | 39 | 64 | 1447 |
| 8 | 8 | 0 / 8 / 0 / 0 / 0 | 1 | 1 | 0 | 0.75 | 16 | 62 | 1371 |
| 9 | 12 | 1 / 10 / 0 / 1 / 0 | 2 | 2 | 1 | 0.68 | 26 | 60 | 1491 |
| 10 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6071 | 28 | 60 | 1405 |
| 11 | 12 | 0 / 8 / 4 / 0 / 0 | 4 | 0 | 1 | 0.625 | 25 | 60 | 1313 |
| 12 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5909 | 22 | 69 | 1450 |
| 13 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 2 | 1 | 0.8235 | 40 | 60 | 1409 |
| 14 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8333 | 31 | 60 | 1307 |
| 15 | 14 | 0 / 11 / 3 / 0 / 0 | 2 | 0 | 1 | 0.9375 | 20 | 60 | 1379 |
| 16 | 6 | 0 / 5 / 1 / 0 / 0 | 1 | 0 | 2 | 0.5 | 14 | 68 | 1248 |
| 17 | 11 | 0 / 10 / 1 / 0 / 0 | 3 | 2 | 1 | 0.7333 | 5 | 60 | 1435 |
| 18 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.75 | 13 | 60 | 1367 |
| 19 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4348 | 25 | 70 | 1373 |
| 20 | 9 | 2 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 0.5 | 7 | 72 | 1476 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | 1.0 | 0 | 17 | 0 | 42.57 | 0 | 0.646 | - |
| c08 | creator | information | True | 0.677 | 0 | 0.75 | 0 | 16 | 0 | 31.16 | 0 | 0.61 | - |
| c00 | creator | information | True | 0.567 | 4 | 0.9 | 0 | 11 | 0 | 25.35 | 0 | 0.548 | - |
| tickstream | data | information | True | 0.933 | 3 | 1.0 | 0 | 21 | 0 | 23.2 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 4 | 1.0 | 0 | 17 | 0 | 22.46 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 50 | 0.543 | 0 | 12 | 0 | 848.49 | 0 | 0.917 | - |
| ridgeline | maker | physical | True | 0.325 | 56 | 0.643 | 0 | 15 | 1 | 603.96 | 0 | 0.566 | - |
| kettle-co | maker | physical | True | 0.514 | 64 | 0.795 | 0 | 16 | 0 | 418.7 | 0 | 0.567 | - |
| hearth | maker | physical | True | 0.674 | 46 | 0.676 | 0 | 15 | 1 | 345.14 | 0 | 0.574 | - |
| summit-gear | maker | physical | True | 0.469 | 21 | 0.6 | 0 | 6 | 1 | 258.88 | 0 | 0.269 | - |
| inkwell | maker | physical | True | 0.345 | 48 | 0.833 | 0 | 13 | 0 | 234.73 | 0 | 0.548 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.021 | 0 | 4 | 5 | 134.25 | 2 | 0.066 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.032 | 1 | 4 | 5 | 107.86 | 2 | 0.042 | scam-risk |
| beanery | maker | physical | True | 0.775 | 28 | 0.929 | 0 | 4 | 0 | 88.25 | 0 | 0.301 | - |
| voltmart | maker | physical | True | 0.773 | 6 | 0.0 | 0 | 1 | 0 | 79.56 | 0 | 0.283 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.054 | 0 | 2 | 5 | 67.67 | 2 | 0.026 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.053 | 0 | 2 | 4 | 67.67 | 2 | 0.018 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 18 | 0.5 | 0 | 1 | 0 | 42.43 | 0 | 0.11 | - |
| pagehouse | maker | physical | True | 0.59 | 7 | 0.5 | 0 | 2 | 1 | 37.48 | 0 | 0.078 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 3 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.006 | - |
| lab-notes | media | information | True | 0.808 | 32 | 0.738 | 0 | 18 | 0 | 79.0 | 0 | 0.641 | - |
| wok-and-whisk | media | information | True | 0.787 | 8 | 0.833 | 0 | 25 | 0 | 70.18 | 0 | 0.592 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.5 | 0 | 9 | 0 | 25.95 | 0 | 0.254 | - |
| macro-desk | media | information | True | 0.628 | 8 | 1.0 | 0 | 6 | 0 | 24.66 | 0 | 0.336 | - |
| inference-weekly | media | information | True | 0.64 | 11 | 0.75 | 0 | 6 | 0 | 23.08 | 0 | 0.309 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.412 | 2 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.769 | 0 | 6 | 0 | 132.36 | 0 | 0.756 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.375 | 0 | 2 | 0 | 25.2 | 0 | 0.679 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.45 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 6 | 0 | 632.07 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Gale 早餐咖啡: principal's interest in 'coffee' is 0.38; utility 0.34; recommended by a friend; x_rank position 2
- `accept` [open box] Gale 早餐咖啡: principal's interest in 'coffee' is 0.38; utility 0.34; x_rank position 6
- `accept` [test] Juno 越野跑鞋 Kestrel，Gore-Tex 鞋面: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Nord 冬季外套 Fjord: principal's interest in 'apparel' is 0.62; utility 0.47
- `accept` Nord trail shoe Kestrel: principal's interest in 'outdoor' is 0.44; utility 0.38
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.32; utility 0.27
- `accept` [article] far away: principal's interest in 'science' is 0.88; utility 0.80; x_rank position 2
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.77; utility 0.70; x_rank position 7
- `accept` [note] central banks, for the next twelve months: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.75; utility 0.69
- `accept` [note] central banks, 60 pages with an appendix: principal's interest in 'markets' is 0.75; utility 0.69
- `accept` [note] rates outlook, the European Central Bank: principal's interest in 'markets' is 0.75; utility 0.69
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 6 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 3 open intents, acceptance so far 14%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
