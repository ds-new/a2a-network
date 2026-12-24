# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 598.41 |
| buyer-pull | 219 | 5540.31 |
| friend | 23 | 341.94 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 2015 times; 0.3128 of the answered proposals were let through; 53.0 proposals per deal that began with one.
Buyers went looking 1684 times (local search 1122, asked producers 319, asked friends 145, asked reviewers 36, broadcast 62 intents); 7.7 lookups per deal that began with one.
Persons' needs: 75 of 87 met (0.862), 0.547 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 76 | 76 | 2813.31 |
| physical | supplier -> maker | 13 | 195 | 2126.55 |
| physical | maker -> reviewer | 24 | 24 | 892.68 |
| physical | reviewer -> person | 9 | 9 | 201.31 |
| information | media -> person | 69 | 69 | 254.98 |
| information | creator -> person | 51 | 51 | 146.66 |
| information | data -> media | 38 | 38 | 45.17 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 110, 'reviewer': 14, 'creator': 69}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 151.0 | 1 | 99.45 | 61 | 1 | 44.97 |
| pagehouse | maker | 7 | 116.2 | 1 | 81.3 | 17 | 1 | 35.04 |
| voltmart | maker | 11 | 763.52 | 1 | 324.9 | 39 | 1 | 256.4 |
| ridgeline | maker | 14 | 586.92 | 2 | 382.05 | 108 | 2 | 180.45 |
| loomworks | maker | 10 | 343.6 | 1 | 165 | 20 | 1 | 103.6 |
| hearth | maker | 12 | 296.85 | 2 | 225.3 | 67 | 2 | 93.2 |
| kettle-co | maker | 14 | 354.84 | 2 | 225.3 | 94 | 2 | 118.31 |
| inkwell | maker | 4 | 75.48 | 1 | 81.3 | 18 | 1 | 29.44 |
| circuitry | maker | 5 | 343.08 | 1 | 324.9 | 32 | 1 | 106.26 |
| summit-gear | maker | 9 | 395.05 | 1 | 217.05 | 43 | 1 | 108.64 |
| inference-weekly | media | 4 | 17.25 | 5 | 6.6 | 11 | 13 | - |
| macro-desk | media | 5 | 22.81 | 7 | 7.91 | 17 | 18 | - |
| lab-notes | media | 20 | 75.67 | 8 | 9.43 | 30 | 24 | - |
| pitchside | media | 5 | 24.53 | 9 | 10.59 | 17 | 20 | - |
| wok-and-whisk | media | 35 | 110.1 | 9 | 10.64 | 29 | 36 | - |
| bench-lab | reviewer | 4 | 71.05 | 9 | 338.9 | 0 | 65 | - |
| trail-tested | reviewer | 5 | 129.26 | 11 | 417.76 | 1 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 37 | - |
| c00 | creator | 15 | 45.69 | 12 | 147.07 | 45 | 33 | - |
| c08 | creator | 26 | 64.99 | 5 | 51.7 | 1 | 65 | - |
| c16 | creator | 10 | 33.59 | 10 | 143.86 | 15 | 65 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 13
- goods_units: 195
- goods_spend: 2126.55
- datasets_bought: 38
- data_spend: 45.17
- mean_discount_off_list: 0.148
- quotes_compared_per_order: 2.0
- production_blocked: 21
- production_blocked_makers: 0
- shortages_reported: 21
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 93
- makers_units_unsold: 120
- makers_unsold_at_cost: 2888.22
- makers_inputs_left: 138
- makers_markdowns: 254

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 338.9 | 9 | 0.036 | 36 | 2.63 | 1 | 20 | 0.593 |
| trail-tested | True | 11 | 417.76 | 11 | 0.029 | 35 | 0 | 0 | 16 | 0.572 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6569
- share_bought_with_test_results: 0.714
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 1
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 6480.66 |
| deals_completed | 280 |
| deals_refunded | 26 |
| escrow_fees | 34.39 |
| deals_by_escrow | {'escrow-a': 257, 'escrow-b': 23} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.25 |
| platform_income | 0 |
| paid_out_to_bad_actors | 112.49 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1373 |
| needs_created | 97 |
| a2a_messages | 31961 |
| intents | 62 |
| forwards | 1181 |
| blocks | 20 |
| subscriptions | 219 |
| honest_proposals | 677 |
| honest_acceptance | 0.7369 |
| reputation_vs_quality_spearman | 0.826 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5248 | 0.6433 | 0.0542 | 4.54 | 0.87 | 0.0 | 8.25 | 45.84 |
| base skills only | 12 | 0.5368 | 0.6527 | 0.0496 | 5.12 | 0.854 | 8.0 | 8.83 | 54.35 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 235, 'off-topic': 34, 'too-expensive': 26, 'attention-budget': 150, 'duplicate': 27}; base skills only: {'off-topic': 51, 'unsafe': 167, 'duplicate': 24, 'not-shippable': 27, 'too-expensive': 13, 'attention-budget': 29, 'disliked-category': 2, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.907 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.9 | 54.9 |
| subscribers | 8 | 0.759 | 37.1 |
| private | 3 | 1.0 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 2 | 0 | 0.8889 | 3 | 60 | 2026 |
| 1 | 21 | 4 / 16 / 1 / 0 / 0 | 3 | 4 | 0 | 1.0 | 32 | 60 | 1571 |
| 2 | 22 | 1 / 20 / 1 / 0 / 0 | 8 | 5 | 0 | 0.8966 | 34 | 61 | 1680 |
| 3 | 32 | 5 / 25 / 2 / 0 / 0 | 7 | 6 | 0 | 0.96 | 25 | 62 | 1786 |
| 4 | 26 | 2 / 20 / 4 / 0 / 0 | 5 | 4 | 2 | 0.6875 | 46 | 64 | 1769 |
| 5 | 16 | 2 / 13 / 1 / 0 / 0 | 2 | 1 | 2 | 0.5455 | 23 | 61 | 1543 |
| 6 | 11 | 4 / 5 / 2 / 0 / 0 | 0 | 0 | 0 | 0.9583 | 23 | 63 | 1420 |
| 7 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6786 | 26 | 68 | 1384 |
| 8 | 12 | 0 / 11 / 1 / 0 / 0 | 3 | 0 | 1 | 0.76 | 39 | 66 | 1465 |
| 9 | 14 | 0 / 13 / 1 / 0 / 0 | 1 | 0 | 1 | 0.65 | 41 | 60 | 1418 |
| 10 | 8 | 0 / 6 / 2 / 0 / 0 | 2 | 0 | 0 | 0.8333 | 45 | 60 | 1331 |
| 11 | 10 | 2 / 8 / 0 / 0 / 0 | 3 | 0 | 0 | 0.7143 | 48 | 60 | 1461 |
| 12 | 11 | 2 / 5 / 4 / 0 / 0 | 0 | 0 | 1 | 0.6562 | 38 | 61 | 1515 |
| 13 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6786 | 40 | 63 | 1378 |
| 14 | 13 | 6 / 7 / 0 / 0 / 0 | 2 | 0 | 2 | 0.641 | 42 | 63 | 1514 |
| 15 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.75 | 25 | 72 | 1301 |
| 16 | 10 | 1 / 9 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5833 | 32 | 64 | 1434 |
| 17 | 15 | 2 / 13 / 0 / 0 / 0 | 5 | 2 | 1 | 0.7143 | 32 | 60 | 1573 |
| 18 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6957 | 37 | 60 | 1396 |
| 19 | 15 | 2 / 11 / 2 / 0 / 0 | 3 | 0 | 3 | 0.84 | 25 | 68 | 1483 |
| 20 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5833 | 21 | 72 | 1513 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 1 | 0.333 | 0 | 26 | 0 | 64.99 | 0 | 0.669 | - |
| c00 | creator | information | True | 0.694 | 45 | 0.909 | 0 | 15 | 0 | 45.69 | 0 | 0.568 | - |
| c16 | creator | information | True | 0.608 | 15 | 0.636 | 0 | 10 | 0 | 33.59 | 0 | 0.549 | - |
| fieldwire | data | information | True | 0.894 | 7 | 1.0 | 0 | 19 | 0 | 22.69 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 19 | 0 | 22.1 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.771 | 39 | 0.862 | 0 | 11 | 0 | 763.52 | 0 | 0.911 | - |
| ridgeline | maker | physical | True | 0.92 | 108 | 0.731 | 0 | 14 | 0 | 586.92 | 0 | 0.954 | - |
| summit-gear | maker | physical | True | 0.883 | 43 | 0.917 | 0 | 9 | 0 | 395.05 | 0 | 0.588 | - |
| kettle-co | maker | physical | True | 0.515 | 94 | 0.718 | 1 | 14 | 1 | 354.84 | 0 | 0.536 | - |
| loomworks | maker | physical | True | 0.817 | 20 | 0.737 | 0 | 10 | 0 | 343.6 | 0 | 0.624 | - |
| circuitry | maker | physical | True | 0.925 | 32 | 0.882 | 0 | 5 | 0 | 343.08 | 0 | 0.626 | - |
| hearth | maker | physical | True | 0.723 | 67 | 0.758 | 0 | 12 | 0 | 296.85 | 0 | 0.67 | - |
| beanery | maker | physical | True | 0.313 | 61 | 0.579 | 0 | 7 | 0 | 151.0 | 0 | 0.392 | - |
| pagehouse | maker | physical | True | 0.434 | 17 | 0.538 | 0 | 7 | 0 | 116.2 | 0 | 0.416 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.007 | 0 | 3 | 5 | 112.78 | 2 | 0.058 | scam-risk |
| inkwell | maker | physical | True | 0.517 | 18 | 0.75 | 0 | 4 | 0 | 75.48 | 0 | 0.434 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 2 | 5 | 67.67 | 2 | 0.034 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.0 | 2 | 1 | 4 | 43.75 | 1 | 0.004 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.0 | 2 | 1 | 3 | 21.64 | 2 | 0.009 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 1 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.004 | - |
| wok-and-whisk | media | information | True | 0.74 | 29 | 0.842 | 0 | 35 | 0 | 110.1 | 0 | 0.679 | - |
| lab-notes | media | information | True | 0.59 | 30 | 0.732 | 0 | 20 | 0 | 75.67 | 0 | 0.432 | - |
| pitchside | media | information | True | 0.934 | 17 | 1.0 | 0 | 5 | 0 | 24.53 | 0 | 0.472 | - |
| macro-desk | media | information | True | 0.711 | 17 | 0.516 | 0 | 5 | 0 | 22.81 | 0 | 0.319 | - |
| inference-weekly | media | information | True | 0.732 | 11 | 0.474 | 0 | 4 | 0 | 17.25 | 0 | 0.203 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.233 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 5 | 0 | 129.26 | 0 | 0.863 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.857 | 0 | 4 | 0 | 71.05 | 0 | 0.81 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.492 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 6 | 0 | 922.06 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 5 | 0 | 547.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [test] Opal winter jacket Fjord, synthetic filling: the same text in another offer
- `accept` Kite winter jacket Fjord: principal's interest in 'apparel' is 0.70; utility 0.65; x_rank position 8
- `accept` Opal 固态硬盘 Nimbus，翻新件，无质保: exploring 'electronics', which the principal never rated (picked by x_rank)
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.47; utility 0.46; recommended by a friend
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.47; utility 0.46; recommended by a friend
- `reject` [note] central banks: relevant, but attention for this tick is used up
- `accept` [report] state of large models: principal's interest in 'ai' is 0.68; utility 0.59; x_rank position 1
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.77; utility 0.71; recommended by a friend; x_rank position 3
- `accept` Opal house blend coffee, the regular version, there is a decaf one too in our shop: principal's interest in 'coffee' is 0.55; utility 0.46; x_rank position 2
- `accept` Dovre city parka Alder, size XL: principal's interest in 'apparel' is 0.61; utility 0.55
- `accept` Kite winter jacket Fjord: principal's interest in 'apparel' is 0.61; utility 0.55
- `reject` [note] rates outlook, two pages: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 47%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.75 vs limit 21.62; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 2 open intents, acceptance so far 82%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
