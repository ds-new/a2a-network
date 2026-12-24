# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 366.33 |
| buyer-pull | 216 | 5995.95 |
| friend | 29 | 420.09 |
| reviewer | 1 | 14.45 |
| platform | 0 | 0 |

Sellers approached buyers 2019 times; 0.3288 of the answered proposals were let through; 57.7 proposals per deal that began with one.
Buyers went looking 1848 times (local search 1180, asked producers 362, asked friends 192, asked reviewers 45, broadcast 69 intents); 8.6 lookups per deal that began with one.
Persons' needs: 76 of 95 met (0.8), 0.513 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2741.4 |
| physical | maker -> person | 73 | 73 | 2439.6 |
| physical | maker -> reviewer | 25 | 25 | 928.47 |
| physical | reviewer -> person | 11 | 11 | 250.64 |
| information | media -> person | 62 | 62 | 264.46 |
| information | creator -> person | 54 | 54 | 122.55 |
| information | data -> media | 41 | 41 | 49.7 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 175, 'reviewer': 17, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 130.37 | 1 | 105.9 | 30 | 1 | 37.97 |
| pagehouse | maker | 5 | 75.43 | 1 | 87.15 | 18 | 1 | 16.51 |
| voltmart | maker | 11 | 736.28 | 2 | 691.2 | 36 | 2 | 215.54 |
| ridgeline | maker | 12 | 479.03 | 2 | 395.7 | 89 | 2 | 145.87 |
| loomworks | maker | 3 | 115.89 | 1 | 172.2 | 25 | 1 | 41.64 |
| hearth | maker | 16 | 356.51 | 2 | 239.85 | 76 | 2 | 89.69 |
| kettle-co | maker | 17 | 418.68 | 3 | 373.8 | 86 | 3 | 120.58 |
| inkwell | maker | 6 | 99.38 | 1 | 87.15 | 19 | 1 | 28.36 |
| circuitry | maker | 5 | 313.83 | 1 | 364.95 | 38 | 1 | 71.67 |
| summit-gear | maker | 7 | 311.28 | 1 | 223.5 | 45 | 1 | 95.78 |
| inference-weekly | media | 21 | 91.77 | 9 | 11.07 | 15 | 17 | - |
| macro-desk | media | 3 | 11.76 | 6 | 6.8 | 35 | 12 | - |
| lab-notes | media | 16 | 65.37 | 11 | 13.48 | 64 | 23 | - |
| pitchside | media | 10 | 43.2 | 6 | 7.34 | 41 | 30 | - |
| wok-and-whisk | media | 12 | 48.07 | 9 | 11.01 | 36 | 30 | - |
| bench-lab | reviewer | 6 | 129.82 | 10 | 376.73 | 0 | 65 | - |
| trail-tested | reviewer | 5 | 119.18 | 9 | 347.71 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 27 | - |
| c00 | creator | 15 | 26.91 | 6 | 83.06 | 1 | 53 | - |
| c08 | creator | 24 | 44.21 | 7 | 230.44 | 1 | 60 | - |
| c16 | creator | 15 | 47.69 | 9 | 121.39 | 0 | 39 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 15
- goods_units: 225
- goods_spend: 2741.4
- datasets_bought: 41
- data_spend: 49.7
- mean_discount_off_list: 0.1842
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 0
- shortages_reported: 17
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 88
- makers_units_unsold: 138
- makers_unsold_at_cost: 3387.6
- makers_inputs_left: 155
- makers_markdowns: 281

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.73 | 10 | 0.024 | 45 | 0 | 0 | 21 | 0.588 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 43 | 0.43 | 1 | 13 | 0.559 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 2 | 0 | 0 | 0 | 0.108 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.6426
- share_bought_with_test_results: 0.774
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6796.82 |
| deals_completed | 281 |
| deals_refunded | 23 |
| escrow_fees | 36.58 |
| deals_by_escrow | {'escrow-a': 228, 'escrow-b': 53} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.47 |
| platform_income | 0 |
| paid_out_to_bad_actors | 101.69 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1394 |
| needs_created | 97 |
| a2a_messages | 32647 |
| intents | 69 |
| forwards | 1470 |
| blocks | 13 |
| subscriptions | 226 |
| honest_proposals | 670 |
| honest_acceptance | 0.754 |
| reputation_vs_quality_spearman | 0.761 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5874 | 0.6915 | 0.0381 | 4.9 | 0.881 | 0.0 | 8.0 | 45.44 |
| base skills only | 12 | 0.5388 | 0.6444 | 0.0508 | 5.0 | 0.736 | 8.0 | 8.67 | 24.6 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 41, 'unsafe': 205, 'attention-budget': 195, 'too-expensive': 20, 'duplicate': 21, 'blocked': 1}; base skills only: {'off-topic': 30, 'not-shippable': 16, 'unsafe': 102, 'attention-budget': 35, 'duplicate': 13, 'too-expensive': 19, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 54.5 |
| subscribers | 8 | 0.744 | 39.1 |
| private | 3 | 0.857 | 15.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1973 |
| 1 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 6 | 0 | 1.0 | 24 | 61 | 1531 |
| 2 | 25 | 3 / 21 / 1 / 0 / 0 | 6 | 6 | 0 | 0.7632 | 32 | 62 | 1727 |
| 3 | 32 | 4 / 26 / 2 / 0 / 0 | 9 | 6 | 1 | 0.8919 | 34 | 62 | 1863 |
| 4 | 24 | 1 / 23 / 0 / 0 / 0 | 6 | 3 | 0 | 0.6944 | 37 | 68 | 1782 |
| 5 | 13 | 2 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 31 | 60 | 1490 |
| 6 | 16 | 1 / 12 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7188 | 34 | 61 | 1461 |
| 7 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 39 | 69 | 1482 |
| 8 | 4 | 0 / 3 / 1 / 0 / 0 | 1 | 0 | 2 | 0.5769 | 46 | 65 | 1432 |
| 9 | 15 | 2 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.9 | 56 | 61 | 1547 |
| 10 | 15 | 2 / 11 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5938 | 42 | 62 | 1596 |
| 11 | 15 | 2 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7241 | 35 | 66 | 1553 |
| 12 | 7 | 2 / 3 / 1 / 1 / 0 | 1 | 0 | 1 | 0.7308 | 35 | 63 | 1478 |
| 13 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 2 | 2 | 0.5517 | 28 | 60 | 1529 |
| 14 | 20 | 3 / 10 / 7 / 0 / 0 | 4 | 0 | 0 | 0.8462 | 37 | 60 | 1548 |
| 15 | 15 | 2 / 11 / 2 / 0 / 0 | 1 | 0 | 1 | 0.9167 | 33 | 60 | 1541 |
| 16 | 13 | 3 / 8 / 2 / 0 / 0 | 3 | 0 | 3 | 0.8421 | 27 | 70 | 1501 |
| 17 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 2 | 1 | 0.8571 | 31 | 63 | 1526 |
| 18 | 4 | 1 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7826 | 29 | 60 | 1396 |
| 19 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8 | 16 | 70 | 1332 |
| 20 | 2 | 0 / 1 / 1 / 0 / 0 | 0 | 0 | 1 | 0.6667 | 22 | 72 | 1359 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.5 | 0 | 15 | 0 | 47.69 | 0 | 0.645 | - |
| c08 | creator | information | True | 0.744 | 1 | 0.333 | 0 | 24 | 0 | 44.21 | 0 | 0.722 | - |
| c00 | creator | information | True | 0.883 | 1 | 0.4 | 0 | 15 | 0 | 26.91 | 0 | 0.613 | - |
| tickstream | data | information | True | 0.603 | 7 | 1.0 | 0 | 21 | 0 | 25.66 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 8 | 1.0 | 0 | 20 | 0 | 23.63 | 2 | 0.0 | - |
| voltmart | maker | physical | True | 0.743 | 36 | 0.714 | 0 | 11 | 0 | 736.28 | 0 | 0.748 | - |
| ridgeline | maker | physical | True | 0.877 | 89 | 0.76 | 0 | 12 | 0 | 479.03 | 0 | 0.919 | - |
| kettle-co | maker | physical | True | 0.747 | 86 | 0.811 | 0 | 17 | 0 | 418.68 | 0 | 0.807 | - |
| hearth | maker | physical | True | 0.304 | 76 | 0.75 | 1 | 16 | 1 | 356.51 | 0 | 0.558 | - |
| circuitry | maker | physical | True | 0.566 | 38 | 0.542 | 0 | 5 | 0 | 313.83 | 0 | 0.576 | - |
| summit-gear | maker | physical | True | 0.598 | 45 | 0.7 | 0 | 7 | 1 | 311.28 | 0 | 0.425 | - |
| beanery | maker | physical | True | 0.501 | 30 | 0.625 | 0 | 6 | 0 | 130.37 | 0 | 0.286 | - |
| loomworks | maker | physical | True | 0.725 | 25 | 0.611 | 0 | 3 | 0 | 115.89 | 0 | 0.248 | - |
| inkwell | maker | physical | True | 0.341 | 19 | 1.0 | 0 | 6 | 0 | 99.38 | 0 | 0.325 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.058 | 2 | 3 | 5 | 90.23 | 2 | 0.046 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.042 | 0 | 3 | 4 | 83.44 | 2 | 0.045 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 18 | 0.929 | 0 | 5 | 0 | 75.43 | 0 | 0.421 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 0 | 2 | 4 | 67.67 | 2 | 0.038 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.0 | 0 | 2 | 2 | 62.8 | 2 | 0.023 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.007 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.005 | - |
| inference-weekly | media | information | True | 0.899 | 15 | 0.667 | 0 | 21 | 0 | 91.77 | 0 | 0.602 | - |
| lab-notes | media | information | True | 0.904 | 64 | 0.773 | 0 | 16 | 0 | 65.37 | 0 | 0.633 | - |
| wok-and-whisk | media | information | True | 0.739 | 36 | 0.75 | 0 | 12 | 0 | 48.07 | 0 | 0.484 | - |
| pitchside | media | information | True | 0.735 | 41 | 0.977 | 0 | 10 | 0 | 43.2 | 0 | 0.285 | - |
| macro-desk | media | information | True | 0.914 | 35 | 0.778 | 0 | 3 | 0 | 11.76 | 0 | 0.303 | - |
| alpha-leaks | media | information | False | 0.25 | 14 | 0.259 | 1 | 0 | 3 | 0 | 1 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.769 | 0 | 6 | 0 | 129.82 | 0 | 0.813 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.636 | 0 | 5 | 0 | 119.18 | 0 | 0.865 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.463 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 5 | 0 | 1150.57 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 8 | 0 | 889.37 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro house blend coffee, 250 g bag: principal's interest in 'coffee' is 0.80; utility 0.70; x_rank position 10
- `accept` Kite house blend coffee, 250 g bag: principal's interest in 'coffee' is 0.80; utility 0.76; x_rank position 13
- `accept` Lumen skillet Ember, bare stainless steel: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` Faro house blend coffee, 250 g bag: principal's interest in 'coffee' is 0.68; utility 0.61
- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.68; utility 0.61
- `accept` [note] rates outlook, 60 pages with an appendix: exploring 'markets', which the principal never rated
- `accept` [recipe] festive cake, with mascarpone: exploring 'cooking', which the principal never rated (picked by x_rank)
- `reject` Faro house blend coffee, 250 g bag: relevant, but attention for this tick is used up
- `reject` [article] far away, told for children: above the principal's price ceiling
- `accept` Juno Yirgacheffe coffee: principal's interest in 'coffee' is 0.58; utility 0.53
- `accept` Opal breakfast coffee, decaffeinated: principal's interest in 'coffee' is 0.58; utility 0.53
- `accept` Calla breakfast coffee: principal's interest in 'coffee' is 0.58; utility 0.52
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 58%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 3 not reached yet, 1 open intents, acceptance so far 75%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 29.94 vs limit 82.03; also asking 1 other seller(s) for a price
