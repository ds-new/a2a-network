# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 22 | 299.67 |
| buyer-pull | 226 | 5826.29 |
| friend | 29 | 232.43 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1719 times; 0.2865 of the answered proposals were let through; 78.1 proposals per deal that began with one.
Buyers went looking 1702 times (local search 1141, asked producers 320, asked friends 141, asked reviewers 37, broadcast 63 intents); 7.5 lookups per deal that began with one.
Persons' needs: 72 of 89 met (0.809), 0.583 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2539.2 |
| physical | maker -> person | 62 | 62 | 2151.68 |
| physical | maker -> reviewer | 25 | 25 | 930.09 |
| physical | reviewer -> person | 13 | 13 | 295.74 |
| information | media -> person | 81 | 81 | 294.74 |
| information | creator -> person | 45 | 45 | 102.94 |
| information | data -> media | 37 | 37 | 44.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 108, 'reviewer': 13, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 70.52 | 1 | 100.05 | 22 | 1 | 24.32 |
| pagehouse | maker | 1 | 19.15 | 1 | 80.7 | 4 | 1 | 7.05 |
| voltmart | maker | 2 | 137.82 | 1 | 352.5 | 6 | 1 | 38.82 |
| ridgeline | maker | 14 | 529.15 | 2 | 383.1 | 53 | 2 | 152.4 |
| loomworks | maker | 3 | 101.31 | 1 | 169.5 | 13 | 1 | 29.26 |
| hearth | maker | 16 | 360.79 | 2 | 227.25 | 45 | 2 | 93.3 |
| kettle-co | maker | 12 | 330.47 | 2 | 227.25 | 57 | 2 | 115.25 |
| inkwell | maker | 12 | 212.81 | 1 | 80.25 | 42 | 1 | 76.36 |
| circuitry | maker | 12 | 818.09 | 2 | 705.0 | 44 | 2 | 245.09 |
| summit-gear | maker | 6 | 279.77 | 1 | 213.6 | 18 | 1 | 85.53 |
| inference-weekly | media | 10 | 40.67 | 8 | 9.28 | 12 | 20 | - |
| macro-desk | media | 9 | 44.09 | 7 | 8.35 | 4 | 14 | - |
| lab-notes | media | 14 | 65.23 | 10 | 11.39 | 41 | 23 | - |
| pitchside | media | 9 | 26.71 | 5 | 5.78 | 1 | 12 | - |
| wok-and-whisk | media | 39 | 110.97 | 7 | 9.2 | 20 | 44 | - |
| bench-lab | reviewer | 6 | 127.9 | 11 | 417.16 | 0 | 66 | - |
| trail-tested | reviewer | 7 | 165.92 | 10 | 376.91 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 14 | 33.93 | 9 | 137.14 | 2 | 61 | - |
| c08 | creator | 17 | 32.71 | 11 | 159.91 | 1 | 49 | - |
| c16 | creator | 14 | 34.59 | 11 | 165.77 | 1 | 49 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 14
- goods_units: 210
- goods_spend: 2539.2
- datasets_bought: 37
- data_spend: 44.0
- mean_discount_off_list: 0.16
- quotes_compared_per_order: 2.0
- production_blocked: 24
- production_blocked_makers: 0
- shortages_reported: 24
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 81
- makers_units_unsold: 125
- makers_unsold_at_cost: 3065.15
- makers_inputs_left: 160
- makers_markdowns: 236

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 417.16 | 11 | 0.044 | 37 | 0 | 0 | 19 | 0.603 |
| trail-tested | True | 10 | 376.91 | 10 | 0.039 | 37 | 0 | 0 | 17 | 0.601 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.4895
- share_bought_with_test_results: 0.724
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6358.39 |
| deals_completed | 277 |
| deals_refunded | 34 |
| escrow_fees | 35.27 |
| deals_by_escrow | {'escrow-a': 197, 'escrow-b': 80} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 9.11 |
| platform_income | 0 |
| paid_out_to_bad_actors | 66.27 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1057 |
| needs_created | 101 |
| a2a_messages | 31083 |
| intents | 63 |
| forwards | 887 |
| blocks | 23 |
| subscriptions | 218 |
| honest_proposals | 398 |
| honest_acceptance | 0.7409 |
| reputation_vs_quality_spearman | 0.655 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4733 | 0.6653 | 0.0612 | 4.86 | 0.786 | 0.0 | 7.33 | 45.99 |
| base skills only | 12 | 0.4861 | 0.6576 | 0.0445 | 5.09 | 0.83 | 0.0 | 9.42 | 33.19 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 38, 'blocked': 7, 'unsafe': 140, 'attention-budget': 99, 'too-expensive': 3, 'duplicate': 12}; base skills only: {'off-topic': 46, 'unsafe': 126, 'not-shippable': 11, 'attention-budget': 29, 'too-expensive': 8, 'disliked-category': 3, 'duplicate': 8, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.911 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.826 | 40.6 |
| subscribers | 8 | 0.759 | 35.8 |
| private | 3 | 0.857 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 4 | 60 | 1985 |
| 1 | 16 | 1 / 14 / 1 / 0 / 0 | 2 | 2 | 0 | 0.8 | 7 | 60 | 1401 |
| 2 | 24 | 0 / 22 / 2 / 0 / 0 | 4 | 6 | 0 | 0.7619 | 4 | 61 | 1532 |
| 3 | 32 | 1 / 26 / 5 / 0 / 0 | 7 | 6 | 1 | 0.8182 | 20 | 63 | 1765 |
| 4 | 20 | 2 / 14 / 4 / 0 / 0 | 3 | 5 | 0 | 0.9333 | 21 | 68 | 1609 |
| 5 | 14 | 0 / 14 / 0 / 0 / 0 | 5 | 0 | 1 | 1.0 | 9 | 60 | 1448 |
| 6 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 2 | 0 | 0.7778 | 20 | 60 | 1297 |
| 7 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7895 | 26 | 60 | 1301 |
| 8 | 10 | 3 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8947 | 28 | 60 | 1402 |
| 9 | 21 | 4 / 16 / 1 / 0 / 0 | 5 | 0 | 0 | 0.7143 | 36 | 61 | 1604 |
| 10 | 13 | 3 / 7 / 3 / 0 / 0 | 1 | 0 | 0 | 0.6562 | 29 | 63 | 1483 |
| 11 | 10 | 1 / 9 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5882 | 18 | 66 | 1460 |
| 12 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 2 | 0.5455 | 27 | 67 | 1328 |
| 13 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 2 | 2 | 0.7222 | 35 | 60 | 1453 |
| 14 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.5172 | 23 | 60 | 1410 |
| 15 | 26 | 2 / 18 / 6 / 0 / 0 | 2 | 0 | 2 | 0.9565 | 24 | 63 | 1525 |
| 16 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 3 | 0.5652 | 21 | 67 | 1422 |
| 17 | 10 | 0 / 8 / 2 / 0 / 0 | 1 | 2 | 2 | 0.8947 | 12 | 60 | 1495 |
| 18 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 3 | 0.625 | 13 | 60 | 1346 |
| 19 | 13 | 0 / 13 / 0 / 0 / 0 | 4 | 0 | 1 | 0.76 | 17 | 68 | 1390 |
| 20 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5714 | 4 | 70 | 1427 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 1 | 0.571 | 0 | 14 | 0 | 34.59 | 0 | 0.624 | - |
| c00 | creator | information | True | 0.567 | 2 | 1.0 | 0 | 14 | 0 | 33.93 | 0 | 0.557 | - |
| c08 | creator | information | True | 0.677 | 1 | 0.375 | 0 | 17 | 0 | 32.71 | 0 | 0.566 | - |
| tickstream | data | information | True | 0.933 | 5 | 1.0 | 0 | 21 | 0 | 22.8 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 7 | 1.0 | 0 | 16 | 0 | 20.83 | 2 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 44 | 0.61 | 0 | 12 | 0 | 818.09 | 0 | 0.823 | - |
| ridgeline | maker | physical | True | 0.325 | 53 | 0.809 | 1 | 14 | 1 | 529.15 | 0 | 0.506 | - |
| hearth | maker | physical | True | 0.674 | 45 | 0.75 | 0 | 16 | 0 | 360.79 | 0 | 0.712 | - |
| kettle-co | maker | physical | True | 0.514 | 57 | 0.784 | 1 | 12 | 2 | 330.47 | 0 | 0.472 | - |
| summit-gear | maker | physical | True | 0.469 | 18 | 0.688 | 1 | 6 | 1 | 279.77 | 0 | 0.367 | - |
| inkwell | maker | physical | True | 0.345 | 42 | 0.837 | 0 | 12 | 2 | 212.81 | 0 | 0.45 | - |
| voltmart | maker | physical | True | 0.773 | 6 | 0.091 | 0 | 2 | 0 | 137.82 | 0 | 0.302 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.054 | 1 | 3 | 5 | 102.2 | 2 | 0.028 | scam-risk |
| loomworks | maker | physical | True | 0.409 | 13 | 1.0 | 0 | 3 | 0 | 101.31 | 0 | 0.281 | - |
| beanery | maker | physical | True | 0.775 | 22 | 0.9 | 0 | 3 | 0 | 70.52 | 0 | 0.403 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.028 | 1 | 2 | 6 | 67.67 | 2 | 0.03 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.034 | 2 | 1 | 4 | 31.41 | 2 | 0.007 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 4 | 0.5 | 0 | 1 | 2 | 19.15 | 0 | 0.021 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.0 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 248 | 0.0 | 2 | 0 | 3 | 0 | 0 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.002 | - |
| wok-and-whisk | media | information | True | 0.787 | 20 | 0.833 | 0 | 39 | 0 | 110.97 | 0 | 0.764 | - |
| lab-notes | media | information | True | 0.808 | 41 | 0.783 | 0 | 14 | 0 | 65.23 | 0 | 0.568 | - |
| macro-desk | media | information | True | 0.628 | 4 | 1.0 | 0 | 9 | 0 | 44.09 | 0 | 0.339 | - |
| inference-weekly | media | information | True | 0.64 | 12 | 0.714 | 0 | 10 | 0 | 40.67 | 0 | 0.38 | - |
| pitchside | media | information | True | 0.937 | 1 | 0.375 | 0 | 9 | 0 | 26.71 | 0 | 0.24 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.769 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.7 | 0 | 7 | 1 | 165.92 | 0 | 0.62 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.462 | 0 | 6 | 0 | 127.9 | 0 | 0.759 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.283 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 7 | 0 | 1814.58 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 6 | 0 | 632.07 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Borea USB-C 充电器，三口: principal's interest in 'electronics' is 0.80; utility 0.58
- `accept` Gale winter jacket Fjord, with a hood: principal's interest in 'apparel' is 0.60; utility 0.44
- `accept` Elm winter jacket Fjord, navy blue: principal's interest in 'apparel' is 0.60; utility 0.44
- `accept` Elm winter jacket Fjord, navy blue: principal's interest in 'apparel' is 0.69; utility 0.53
- `accept` Faro dome tent Alta, stands snow load and storm: principal's interest in 'outdoor' is 0.54; utility 0.49
- `accept` [open box] Iven table lamp Orbit, 6500 K: exploring 'home', which the principal never rated
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.62; utility 0.56; x_rank position 4
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.62; utility 0.58; x_rank position 5
- `accept` [note] rates outlook, for the coming week: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [plan] road running: principal's interest in 'sports' is 0.32; utility 0.28; recommended by a friend
- `accept` [plan] road running: principal's interest in 'sports' is 0.32; utility 0.28; recommended by a friend
- `accept` [plan] road running: principal's interest in 'sports' is 0.32; utility 0.27
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 1 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.88; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 6 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
