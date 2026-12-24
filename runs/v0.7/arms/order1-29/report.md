# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 36 | 529.74 |
| buyer-pull | 208 | 5328.32 |
| friend | 30 | 416.32 |
| reviewer | 1 | 34.89 |
| platform | 0 | 0 |

Sellers approached buyers 1917 times; 0.3133 of the answered proposals were let through; 53.2 proposals per deal that began with one.
Buyers went looking 1733 times (local search 1159, asked producers 326, asked friends 144, asked reviewers 43, broadcast 61 intents); 8.3 lookups per deal that began with one.
Persons' needs: 79 of 97 met (0.814), 0.595 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2506.5 |
| physical | maker -> person | 70 | 70 | 2349.57 |
| physical | maker -> reviewer | 22 | 22 | 856.77 |
| physical | reviewer -> person | 6 | 6 | 124.14 |
| information | media -> person | 87 | 87 | 336.32 |
| information | creator -> person | 36 | 36 | 89.39 |
| information | data -> media | 40 | 40 | 46.58 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 136, 'reviewer': 10, 'creator': 23}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 79.82 | 1 | 102.6 | 45 | 1 | 19.78 |
| pagehouse | maker | 6 | 102.12 | 1 | 82.8 | 10 | 1 | 30.6 |
| voltmart | maker | 12 | 800.09 | 2 | 646.8 | 72 | 2 | 238.73 |
| ridgeline | maker | 14 | 560.46 | 2 | 393.6 | 63 | 2 | 187.39 |
| loomworks | maker | 5 | 174.43 | 1 | 171.3 | 42 | 1 | 50.68 |
| hearth | maker | 12 | 256.56 | 2 | 231.45 | 61 | 2 | 68.36 |
| kettle-co | maker | 17 | 413.22 | 2 | 231.45 | 84 | 2 | 134.85 |
| inkwell | maker | 3 | 47.49 | 1 | 82.8 | 17 | 1 | 12.27 |
| circuitry | maker | 1 | 73.78 | 1 | 342.75 | 12 | 1 | 24.28 |
| summit-gear | maker | 6 | 259.37 | 1 | 220.95 | 25 | 1 | 67.91 |
| inference-weekly | media | 19 | 80.64 | 8 | 8.56 | 28 | 18 | - |
| macro-desk | media | 10 | 40.13 | 5 | 6.71 | 32 | 12 | - |
| lab-notes | media | 22 | 66.76 | 7 | 8.01 | 8 | 13 | - |
| pitchside | media | 6 | 18.96 | 6 | 7.18 | 1 | 14 | - |
| wok-and-whisk | media | 30 | 120.58 | 14 | 16.12 | 58 | 45 | - |
| bench-lab | reviewer | 2 | 48.91 | 9 | 390.42 | 0 | 69 | - |
| trail-tested | reviewer | 4 | 74.62 | 9 | 330.33 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 39 | - |
| c00 | creator | 3 | 4.99 | 7 | 98.21 | 0 | 82 | - |
| c08 | creator | 17 | 53.73 | 7 | 167.33 | 11 | 85 | - |
| c16 | creator | 16 | 28.91 | 8 | 96.93 | 2 | 37 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 14
- goods_units: 210
- goods_spend: 2506.5
- datasets_bought: 40
- data_spend: 46.58
- mean_discount_off_list: 0.1703
- quotes_compared_per_order: 2.0
- production_blocked: 19
- production_blocked_makers: 0
- shortages_reported: 19
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 80
- makers_units_unsold: 142
- makers_unsold_at_cost: 3576.44
- makers_inputs_left: 144
- makers_markdowns: 288

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 390.42 | 9 | 0.034 | 43 | 1.74 | 1 | 18 | 0.574 |
| trail-tested | True | 9 | 330.33 | 9 | 0.044 | 40 | 0 | 0 | 17 | 0.602 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.601
- share_bought_with_test_results: 0.808
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 1
- evidence_requests: 43

## Totals

| metric | value |
|---|---|
| gmv | 6309.27 |
| deals_completed | 275 |
| deals_refunded | 28 |
| escrow_fees | 33.23 |
| deals_by_escrow | {'escrow-a': 234, 'escrow-b': 41} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 22.47 |
| platform_income | 0 |
| paid_out_to_bad_actors | 277.35 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1315 |
| needs_created | 102 |
| a2a_messages | 31905 |
| intents | 61 |
| forwards | 1330 |
| blocks | 22 |
| subscriptions | 226 |
| honest_proposals | 582 |
| honest_acceptance | 0.8079 |
| reputation_vs_quality_spearman | 0.687 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4891 | 0.667 | 0.0635 | 4.62 | 0.796 | 0.0 | 7.58 | 24.09 |
| base skills only | 12 | 0.473 | 0.682 | 0.0688 | 5.37 | 0.833 | 0.0 | 9.0 | 8.89 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 295, 'off-topic': 49, 'too-expensive': 7, 'duplicate': 13, 'attention-budget': 85, 'disliked-category': 2, 'blocked': 5}; base skills only: {'unsafe': 180, 'duplicate': 11, 'off-topic': 31, 'not-shippable': 40, 'disliked-category': 5, 'attention-budget': 51, 'too-expensive': 19, 'blocked': 1, 'low-trust': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.922 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.787 | 53.3 |
| subscribers | 8 | 0.872 | 32.4 |
| private | 3 | 0.727 | 20.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 2 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 1979 |
| 1 | 17 | 4 / 11 / 2 / 0 / 0 | 3 | 3 | 0 | 0.8611 | 28 | 60 | 1490 |
| 2 | 21 | 2 / 19 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 23 | 60 | 1519 |
| 3 | 19 | 3 / 15 / 1 / 0 / 0 | 6 | 4 | 0 | 0.8276 | 38 | 62 | 1602 |
| 4 | 19 | 1 / 16 / 2 / 0 / 0 | 3 | 2 | 1 | 0.8261 | 30 | 65 | 1527 |
| 5 | 23 | 1 / 19 / 3 / 0 / 0 | 5 | 5 | 1 | 0.6429 | 19 | 60 | 1659 |
| 6 | 13 | 2 / 6 / 5 / 0 / 0 | 3 | 0 | 0 | 0.5517 | 33 | 62 | 1512 |
| 7 | 19 | 5 / 10 / 4 / 0 / 0 | 2 | 0 | 0 | 0.6977 | 52 | 63 | 1591 |
| 8 | 15 | 2 / 12 / 1 / 0 / 0 | 4 | 0 | 0 | 0.7308 | 43 | 64 | 1574 |
| 9 | 14 | 2 / 11 / 1 / 0 / 0 | 0 | 0 | 0 | 0.7778 | 29 | 60 | 1510 |
| 10 | 14 | 2 / 10 / 2 / 0 / 0 | 3 | 0 | 0 | 0.925 | 39 | 61 | 1500 |
| 11 | 11 | 0 / 10 / 1 / 0 / 0 | 1 | 0 | 2 | 0.75 | 25 | 68 | 1440 |
| 12 | 6 | 2 / 4 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8235 | 24 | 63 | 1426 |
| 13 | 9 | 2 / 7 / 0 / 0 / 0 | 3 | 0 | 2 | 0.8636 | 30 | 60 | 1432 |
| 14 | 14 | 2 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.8696 | 29 | 61 | 1473 |
| 15 | 10 | 0 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.9231 | 22 | 71 | 1442 |
| 16 | 12 | 0 / 12 / 0 / 0 / 0 | 3 | 0 | 2 | 1.0 | 22 | 63 | 1510 |
| 17 | 15 | 4 / 9 / 2 / 0 / 0 | 1 | 2 | 2 | 0.88 | 35 | 60 | 1626 |
| 18 | 8 | 0 / 6 / 2 / 0 / 0 | 3 | 0 | 1 | 0.875 | 22 | 60 | 1339 |
| 19 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.75 | 16 | 68 | 1331 |
| 20 | 7 | 0 / 5 / 1 / 1 / 0 | 2 | 0 | 2 | 0.7273 | 19 | 72 | 1423 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 11 | 0.826 | 0 | 17 | 0 | 53.73 | 0 | 0.601 | - |
| c16 | creator | information | True | 0.829 | 2 | 0.667 | 0 | 16 | 0 | 28.91 | 0 | 0.551 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 3 | 0 | 4.99 | 0 | 0.375 | - |
| fieldwire | data | information | True | 0.932 | 6 | 1.0 | 0 | 23 | 0 | 27.06 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.854 | 5 | 1.0 | 0 | 17 | 0 | 19.12 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 72 | 0.915 | 0 | 12 | 1 | 800.09 | 0 | 0.551 | - |
| ridgeline | maker | physical | True | 0.789 | 63 | 0.821 | 0 | 14 | 0 | 560.46 | 0 | 0.873 | - |
| kettle-co | maker | physical | True | 0.406 | 84 | 0.679 | 1 | 17 | 1 | 413.22 | 0 | 0.587 | - |
| summit-gear | maker | physical | True | 0.569 | 25 | 0.619 | 0 | 6 | 0 | 259.37 | 0 | 0.393 | - |
| hearth | maker | physical | True | 0.857 | 61 | 0.829 | 0 | 12 | 0 | 256.56 | 0 | 0.792 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.056 | 3 | 6 | 6 | 184.54 | 2 | 0.083 | scam-risk |
| loomworks | maker | physical | True | 0.834 | 42 | 0.826 | 0 | 5 | 0 | 174.43 | 0 | 0.594 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.021 | 1 | 3 | 5 | 112.78 | 2 | 0.052 | scam-risk |
| pagehouse | maker | physical | True | 0.653 | 10 | 0.818 | 0 | 6 | 0 | 102.12 | 0 | 0.477 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.012 | 3 | 2 | 3 | 87.95 | 2 | 0.028 | scam-risk |
| beanery | maker | physical | True | 0.935 | 45 | 0.955 | 0 | 4 | 0 | 79.82 | 0 | 0.585 | - |
| circuitry | maker | physical | True | 0.737 | 12 | 0.667 | 0 | 1 | 0 | 73.78 | 0 | 0.325 | - |
| inkwell | maker | physical | True | 0.509 | 17 | 0.846 | 0 | 3 | 0 | 47.49 | 0 | 0.202 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 22.56 | 0 | 0.022 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.027 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.0 | 1 | 0 | 4 | 0 | 1 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.631 | 58 | 0.881 | 0 | 30 | 0 | 120.58 | 0 | 0.766 | - |
| inference-weekly | media | information | True | 0.611 | 28 | 0.811 | 0 | 19 | 0 | 80.64 | 0 | 0.54 | - |
| lab-notes | media | information | True | 0.559 | 8 | 0.824 | 0 | 22 | 0 | 66.76 | 0 | 0.452 | - |
| macro-desk | media | information | True | 0.642 | 32 | 0.963 | 0 | 10 | 0 | 40.13 | 0 | 0.585 | - |
| pitchside | media | information | True | 0.888 | 1 | 0.25 | 0 | 6 | 0 | 18.96 | 0 | 0.22 | - |
| alpha-leaks | media | information | False | 0.25 | 12 | 0.24 | 1 | 0 | 3 | 0 | 0 | 0.003 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 4 | 0 | 74.62 | 0 | 0.846 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.625 | 0 | 2 | 0 | 48.91 | 0 | 0.846 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.445 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 5 | 0 | 867.16 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 5 | 0 | 726.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 2 | 0 | 643.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Gale breakfast coffee, unground: principal's interest in 'coffee' is 0.71; utility 0.64
- `accept` [note] rates outlook, two pages: principal's interest in 'markets' is 0.65; utility 0.59; recommended by a friend
- `accept` Iven solid state drive Nimbus, new, 2 year warranty: principal's interest in 'electronics' is 0.38; utility 0.28
- `accept` Kite city parka Alder: principal's interest in 'apparel' is 0.78; utility 0.59
- `accept` [test] Aster trail runner Moss: exploring 'outdoor', which the principal never rated
- `reject` [recipe] festive cake: relevant, but attention for this tick is used up
- `accept` [文章] 遥远之处，适合 8 岁以上读者: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` Iven house blend coffee: principal's interest in 'coffee' is 0.61; utility 0.54
- `accept` [guide] five days on foot, bars and night life: principal's interest in 'travel' is 0.74; utility 0.34; recommended by a friend
- `accept` [guide] a long weekend, with children under ten: principal's interest in 'travel' is 0.78; utility 0.72
- `accept` [文章] 遥远之处: principal's interest in 'science' is 0.76; utility 0.71
- `accept` [note] rates outlook, for the coming week: exploring 'markets', which the principal never rated
- `produce` coffee: 8 agents interested in coffee, 5 not reached yet, 2 open intents, acceptance so far 86%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 6 not reached yet, 4 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 28.12 vs limit 68.65; also asking 1 other seller(s) for a price
