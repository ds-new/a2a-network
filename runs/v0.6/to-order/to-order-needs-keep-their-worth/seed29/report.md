# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 51 | 807.41 |
| buyer-pull | 192 | 5299.89 |
| friend | 27 | 288.87 |
| reviewer | 1 | 29.86 |
| platform | 0 | 0 |

Sellers approached buyers 1981 times; 0.3397 of the answered proposals were let through; 38.8 proposals per deal that began with one.
Buyers went looking 1797 times (local search 1180, asked producers 338, asked friends 167, asked reviewers 45, broadcast 67 intents); 9.4 lookups per deal that began with one.
Persons' needs: 79 of 101 met (0.782), 0.595 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2487.15 |
| physical | maker -> person | 73 | 73 | 2414.29 |
| physical | maker -> reviewer | 21 | 21 | 868.47 |
| physical | reviewer -> person | 8 | 8 | 198.51 |
| information | media -> person | 93 | 93 | 353.68 |
| information | creator -> person | 24 | 24 | 59.07 |
| information | data -> media | 38 | 38 | 44.86 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 150, 'reviewer': 10, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 75.96 | 1 | 102.6 | 40 | 1 | 15.92 |
| pagehouse | maker | 10 | 166.44 | 1 | 82.8 | 23 | 1 | 48.68 |
| voltmart | maker | 14 | 934.13 | 2 | 646.8 | 80 | 2 | 290.09 |
| ridgeline | maker | 13 | 511.84 | 2 | 393.6 | 61 | 2 | 169.69 |
| loomworks | maker | 9 | 297.32 | 1 | 171.3 | 56 | 1 | 82.89 |
| hearth | maker | 13 | 264.74 | 2 | 231.45 | 71 | 2 | 59.58 |
| kettle-co | maker | 16 | 394.96 | 2 | 231.45 | 90 | 2 | 124.7 |
| inkwell | maker | 2 | 35.17 | 1 | 82.8 | 14 | 1 | 10.97 |
| circuitry | maker | 1 | 73.78 | 1 | 323.4 | 13 | 1 | 24.28 |
| summit-gear | maker | 6 | 258.1 | 1 | 220.95 | 23 | 1 | 66.64 |
| inference-weekly | media | 21 | 85.92 | 8 | 8.56 | 36 | 18 | - |
| macro-desk | media | 15 | 61.15 | 7 | 9.41 | 47 | 14 | - |
| lab-notes | media | 24 | 72.2 | 7 | 7.79 | 8 | 20 | - |
| pitchside | media | 8 | 25.27 | 7 | 8.31 | 1 | 17 | - |
| wok-and-whisk | media | 25 | 100.81 | 9 | 10.79 | 40 | 31 | - |
| bench-lab | reviewer | 3 | 50.28 | 9 | 390.42 | 0 | 63 | - |
| trail-tested | reviewer | 5 | 147.18 | 10 | 410.04 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 46 | - |
| c00 | creator | 0 | 0 | 8 | 142.0 | 0 | 86 | - |
| c08 | creator | 12 | 36.27 | 9 | 221.77 | 8 | 54 | - |
| c16 | creator | 12 | 21.64 | 9 | 139.21 | 1 | 61 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2487.15
- datasets_bought: 38
- data_spend: 44.86
- mean_discount_off_list: 0.1677
- quotes_compared_per_order: 2.0
- production_blocked: 18
- production_blocked_makers: 0
- shortages_reported: 18
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 88
- makers_units_unsold: 136
- makers_unsold_at_cost: 3407.97
- makers_inputs_left: 142
- makers_markdowns: 254

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 390.42 | 9 | 0.034 | 45 | 0.6 | 1 | 18 | 0.585 |
| trail-tested | True | 10 | 410.04 | 10 | 0.041 | 44 | 0 | 0 | 17 | 0.607 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6375
- share_bought_with_test_results: 0.821
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6426.03 |
| deals_completed | 271 |
| deals_refunded | 24 |
| escrow_fees | 33.74 |
| deals_by_escrow | {'escrow-a': 233, 'escrow-b': 38} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.21 |
| platform_income | 0 |
| paid_out_to_bad_actors | 181.36 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1334 |
| needs_created | 104 |
| a2a_messages | 32434 |
| intents | 67 |
| forwards | 1412 |
| blocks | 20 |
| subscriptions | 230 |
| honest_proposals | 626 |
| honest_acceptance | 0.7986 |
| reputation_vs_quality_spearman | 0.67 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4934 | 0.6742 | 0.0438 | 4.71 | 0.776 | 0.0 | 8.5 | 26.42 |
| base skills only | 12 | 0.4784 | 0.6855 | 0.0631 | 5.41 | 0.788 | 0.0 | 8.0 | 24.23 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 274, 'off-topic': 44, 'duplicate': 6, 'attention-budget': 81, 'too-expensive': 5, 'blocked': 7}; base skills only: {'unsafe': 185, 'duplicate': 2, 'off-topic': 27, 'not-shippable': 25, 'disliked-category': 4, 'too-expensive': 26, 'attention-budget': 77, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.787 | 58.9 |
| subscribers | 8 | 0.791 | 39.0 |
| private | 3 | 0.727 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 2 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 1979 |
| 1 | 17 | 4 / 11 / 2 / 0 / 0 | 3 | 3 | 0 | 0.8611 | 28 | 60 | 1491 |
| 2 | 22 | 4 / 18 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 23 | 60 | 1562 |
| 3 | 21 | 4 / 15 / 2 / 0 / 0 | 5 | 4 | 0 | 0.8 | 38 | 62 | 1595 |
| 4 | 19 | 3 / 14 / 2 / 0 / 0 | 4 | 2 | 1 | 0.7241 | 33 | 65 | 1531 |
| 5 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 3 | 0 | 0.6296 | 16 | 60 | 1429 |
| 6 | 13 | 3 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5588 | 27 | 62 | 1454 |
| 7 | 14 | 4 / 10 / 0 / 0 / 0 | 1 | 1 | 0 | 0.7692 | 33 | 64 | 1571 |
| 8 | 12 | 1 / 10 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8387 | 42 | 65 | 1616 |
| 9 | 17 | 6 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7812 | 45 | 60 | 1570 |
| 10 | 17 | 1 / 13 / 3 / 0 / 0 | 4 | 0 | 1 | 0.8293 | 45 | 60 | 1592 |
| 11 | 10 | 1 / 7 / 2 / 0 / 0 | 0 | 0 | 1 | 0.7391 | 37 | 69 | 1427 |
| 12 | 8 | 2 / 6 / 0 / 0 / 0 | 3 | 0 | 3 | 0.7241 | 41 | 63 | 1497 |
| 13 | 9 | 2 / 5 / 2 / 0 / 0 | 2 | 2 | 0 | 0.7931 | 40 | 66 | 1578 |
| 14 | 13 | 2 / 10 / 1 / 0 / 0 | 3 | 0 | 3 | 0.7941 | 34 | 64 | 1539 |
| 15 | 9 | 0 / 9 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8889 | 26 | 62 | 1439 |
| 16 | 11 | 3 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 0.92 | 21 | 71 | 1467 |
| 17 | 11 | 3 / 7 / 1 / 0 / 0 | 3 | 0 | 1 | 0.8667 | 25 | 61 | 1545 |
| 18 | 10 | 0 / 8 / 1 / 1 / 0 | 2 | 0 | 1 | 0.8667 | 25 | 65 | 1512 |
| 19 | 10 | 1 / 6 / 3 / 0 / 0 | 1 | 0 | 2 | 0.8 | 23 | 75 | 1483 |
| 20 | 12 | 3 / 6 / 3 / 0 / 0 | 2 | 0 | 1 | 0.8824 | 20 | 68 | 1557 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 8 | 0.619 | 0 | 12 | 0 | 36.27 | 0 | 0.651 | - |
| c16 | creator | information | True | 0.829 | 1 | 0.429 | 0 | 12 | 0 | 21.64 | 0 | 0.577 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.371 | - |
| tickstream | data | information | True | 0.854 | 7 | 1.0 | 0 | 20 | 0 | 22.86 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 7 | 1.0 | 0 | 18 | 0 | 21.62 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 80 | 0.934 | 0 | 14 | 0 | 934.13 | 0 | 0.692 | - |
| ridgeline | maker | physical | True | 0.789 | 61 | 0.707 | 0 | 13 | 0 | 511.84 | 0 | 0.76 | - |
| kettle-co | maker | physical | True | 0.406 | 90 | 0.783 | 1 | 16 | 1 | 394.96 | 0 | 0.576 | - |
| loomworks | maker | physical | True | 0.834 | 56 | 0.806 | 0 | 9 | 0 | 297.32 | 0 | 0.578 | - |
| hearth | maker | physical | True | 0.857 | 71 | 0.854 | 0 | 13 | 0 | 264.74 | 0 | 0.846 | - |
| summit-gear | maker | physical | True | 0.569 | 23 | 0.75 | 0 | 6 | 0 | 258.1 | 0 | 0.39 | - |
| pagehouse | maker | physical | True | 0.653 | 23 | 0.889 | 0 | 10 | 0 | 166.44 | 0 | 0.65 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.032 | 4 | 2 | 2 | 90.09 | 2 | 0.012 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.012 | 3 | 2 | 2 | 87.95 | 2 | 0.031 | scam-risk |
| beanery | maker | physical | True | 0.935 | 40 | 0.72 | 0 | 4 | 0 | 75.96 | 0 | 0.581 | - |
| circuitry | maker | physical | True | 0.737 | 13 | 0.714 | 0 | 1 | 0 | 73.78 | 0 | 0.304 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.034 | 0 | 2 | 6 | 67.67 | 2 | 0.032 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 14 | 0.5 | 0 | 2 | 0 | 35.17 | 0 | 0.154 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.007 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 249 | 0.007 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.631 | 40 | 0.885 | 0 | 25 | 0 | 100.81 | 0 | 0.623 | - |
| inference-weekly | media | information | True | 0.611 | 36 | 0.976 | 0 | 21 | 0 | 85.92 | 0 | 0.543 | - |
| lab-notes | media | information | True | 0.559 | 8 | 0.692 | 0 | 24 | 0 | 72.2 | 0 | 0.561 | - |
| macro-desk | media | information | True | 0.642 | 47 | 0.898 | 0 | 15 | 0 | 61.15 | 0 | 0.716 | - |
| pitchside | media | information | True | 0.888 | 1 | 0.25 | 0 | 8 | 0 | 25.27 | 0 | 0.18 | - |
| alpha-leaks | media | information | False | 0.25 | 13 | 0.346 | 1 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.385 | 0 | 5 | 0 | 147.18 | 0 | 0.92 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 3 | 1 | 50.28 | 0 | 0.507 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.336 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 3 | 0 | 965.34 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 5 | 0 | 726.85 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 4 | 0 | 526.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Juno 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.47; utility 0.35; x_rank position 5
- `accept` Marl USB-C travel charger: principal's interest in 'electronics' is 0.47; utility 0.42; x_rank position 8
- `accept` [test] Gale table lamp Orbit, daylight white: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` [note] central banks: exploring 'markets', which the principal never rated
- `reject` [recipe] festive cake: relevant, but attention for this tick is used up
- `reject` [recipe] layer cake: relevant, but attention for this tick is used up
- `accept` Aster house blend coffee, 250 g bag: principal's interest in 'coffee' is 0.47; utility 0.44; recommended by a friend; x_rank position 12
- `accept` [test] Aster lamp Dusk, with a 1.5 m power cord: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` Lumen 早餐咖啡，脱咖啡因: principal's interest in 'coffee' is 0.47; utility 0.44
- `accept` Marl city parka Alder: principal's interest in 'apparel' is 0.83; utility 0.63
- `accept` [report] state of large models: exploring 'ai', which the principal never rated
- `reject` Juno winter jacket Fjord, 90% down: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 4 not reached yet, 2 open intents, acceptance so far 79%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 25.4 vs limit 68.65; also asking 1 other seller(s) for a price
