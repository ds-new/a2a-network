# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 27 | 388.09 |
| buyer-pull | 208 | 5746.26 |
| friend | 22 | 265.12 |
| reviewer | 2 | 41.46 |
| platform | 0 | 0 |

Sellers approached buyers 1924 times; 0.2768 of the answered proposals were let through; 71.3 proposals per deal that began with one.
Buyers went looking 1710 times (local search 1128, asked producers 325, asked friends 156, asked reviewers 38, broadcast 63 intents); 8.2 lookups per deal that began with one.
Persons' needs: 81 of 95 met (0.853), 0.605 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2458.74 |
| physical | supplier -> maker | 14 | 210 | 2337.0 |
| physical | maker -> reviewer | 25 | 25 | 995.66 |
| physical | reviewer -> person | 11 | 11 | 257.19 |
| information | media -> person | 65 | 65 | 242.51 |
| information | creator -> person | 31 | 31 | 104.99 |
| information | data -> media | 36 | 36 | 44.84 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 131, 'reviewer': 13, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 17 | 349.61 | 2 | 201.3 | 46 | 2 | 99.64 |
| pagehouse | maker | 2 | 35.03 | 1 | 89.25 | 5 | 1 | 10.83 |
| voltmart | maker | 3 | 199.28 | 1 | 353.85 | 10 | 1 | 54.19 |
| ridgeline | maker | 20 | 756.35 | 2 | 396.45 | 113 | 2 | 219.8 |
| loomworks | maker | 6 | 226.37 | 1 | 167.85 | 66 | 1 | 80.18 |
| hearth | maker | 7 | 164.63 | 2 | 233.4 | 36 | 2 | 48.11 |
| kettle-co | maker | 10 | 242.06 | 2 | 229.05 | 58 | 2 | 64.49 |
| inkwell | maker | 10 | 166.36 | 1 | 89.25 | 34 | 1 | 47.31 |
| circuitry | maker | 7 | 482.18 | 1 | 353.85 | 20 | 1 | 145.91 |
| summit-gear | maker | 9 | 424.41 | 1 | 222.75 | 30 | 1 | 136.86 |
| inference-weekly | media | 4 | 12.98 | 8 | 9.68 | 37 | 18 | - |
| macro-desk | media | 5 | 21.67 | 5 | 5.99 | 20 | 12 | - |
| lab-notes | media | 25 | 75.2 | 10 | 12.13 | 16 | 16 | - |
| pitchside | media | 6 | 21.49 | 5 | 6.59 | 3 | 10 | - |
| wok-and-whisk | media | 25 | 108.11 | 8 | 10.45 | 50 | 29 | - |
| bench-lab | reviewer | 6 | 119.33 | 10 | 361.32 | 0 | 68 | - |
| trail-tested | reviewer | 5 | 136.26 | 8 | 384.97 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 2 | 6.93 | 7 | 58.14 | 0 | 61 | - |
| c08 | creator | 14 | 46.38 | 6 | 193.83 | 11 | 46 | - |
| c16 | creator | 15 | 48.84 | 8 | 144.43 | 0 | 48 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 14
- goods_units: 210
- goods_spend: 2337.0
- datasets_bought: 36
- data_spend: 44.84
- mean_discount_off_list: 0.1689
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 0
- shortages_reported: 17
- input_needs_opened: 52
- orders_by_first_touch: {'buyer-pull': 50}
- makers_units_sold: 91
- makers_units_unsold: 132
- makers_unsold_at_cost: 3277.63
- makers_inputs_left: 143
- makers_markdowns: 280

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 361.32 | 10 | 0.032 | 38 | 1.26 | 2 | 18 | 0.564 |
| trail-tested | True | 8 | 384.97 | 8 | 0.025 | 32 | 0.46 | 1 | 11 | 0.523 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 1 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6081
- share_bought_with_test_results: 0.68
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 3
- evidence_requests: 38

## Totals

| metric | value |
|---|---|
| gmv | 6440.93 |
| deals_completed | 259 |
| deals_refunded | 26 |
| escrow_fees | 36.63 |
| deals_by_escrow | {'escrow-a': 171, 'escrow-b': 88} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.82 |
| platform_income | 0 |
| paid_out_to_bad_actors | 130.36 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1317 |
| needs_created | 101 |
| a2a_messages | 31535 |
| intents | 63 |
| forwards | 1000 |
| blocks | 12 |
| subscriptions | 198 |
| honest_proposals | 563 |
| honest_acceptance | 0.692 |
| reputation_vs_quality_spearman | 0.64 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4579 | 0.6553 | 0.0421 | 4.52 | 0.812 | 0.0 | 7.0 | 17.1 |
| base skills only | 12 | 0.4384 | 0.6348 | 0.0357 | 5.23 | 0.894 | 0.0 | 8.33 | 25.35 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 162, 'too-expensive': 25, 'duplicate': 39, 'attention-budget': 82, 'off-topic': 99, 'blocked': 1}; base skills only: {'off-topic': 74, 'not-shippable': 43, 'unsafe': 124, 'attention-budget': 48, 'too-expensive': 15, 'duplicate': 21, 'blocked': 1, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.921 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.872 | 47.8 |
| subscribers | 8 | 0.816 | 31.5 |
| private | 3 | 0.9 | 15.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 1 | 0 | 0.5714 | 2 | 60 | 2008 |
| 1 | 16 | 1 / 12 / 3 / 0 / 0 | 2 | 4 | 0 | 1.0 | 20 | 60 | 1478 |
| 2 | 23 | 1 / 21 / 1 / 0 / 0 | 7 | 6 | 0 | 1.0 | 23 | 61 | 1611 |
| 3 | 16 | 2 / 12 / 2 / 0 / 0 | 2 | 5 | 0 | 0.6364 | 18 | 62 | 1498 |
| 4 | 21 | 1 / 14 / 6 / 0 / 0 | 6 | 3 | 1 | 0.6154 | 30 | 67 | 1585 |
| 5 | 16 | 3 / 12 / 1 / 0 / 0 | 6 | 0 | 0 | 0.4146 | 19 | 60 | 1524 |
| 6 | 18 | 4 / 14 / 0 / 0 / 0 | 4 | 0 | 0 | 0.6429 | 34 | 62 | 1497 |
| 7 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.64 | 28 | 66 | 1287 |
| 8 | 8 | 1 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5556 | 23 | 64 | 1385 |
| 9 | 17 | 2 / 14 / 1 / 0 / 0 | 2 | 2 | 0 | 0.7917 | 34 | 60 | 1632 |
| 10 | 8 | 0 / 8 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7931 | 30 | 63 | 1401 |
| 11 | 11 | 1 / 9 / 1 / 0 / 0 | 1 | 0 | 1 | 0.65 | 31 | 61 | 1453 |
| 12 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 0.72 | 42 | 72 | 1529 |
| 13 | 16 | 2 / 12 / 1 / 1 / 0 | 3 | 2 | 3 | 0.6279 | 42 | 60 | 1649 |
| 14 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5217 | 38 | 60 | 1414 |
| 15 | 11 | 3 / 7 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8519 | 45 | 59 | 1443 |
| 16 | 11 | 1 / 9 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8 | 16 | 68 | 1444 |
| 17 | 13 | 0 / 13 / 0 / 0 / 0 | 2 | 2 | 1 | 0.9167 | 24 | 60 | 1539 |
| 18 | 16 | 2 / 13 / 1 / 0 / 0 | 4 | 0 | 3 | 0.6552 | 22 | 60 | 1486 |
| 19 | 3 | 0 / 2 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9 | 14 | 70 | 1240 |
| 20 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 28 | 72 | 1432 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.636 | 0 | 0.143 | 0 | 15 | 0 | 48.84 | 0 | 0.577 | - |
| c08 | creator | information | True | 0.622 | 11 | 0.227 | 0 | 14 | 0 | 46.38 | 0 | 0.673 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.143 | 0 | 2 | 0 | 6.93 | 0 | 0.365 | - |
| tickstream | data | information | True | 0.743 | 4 | 1.0 | 0 | 22 | 0 | 26.68 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 4 | 1.0 | 0 | 14 | 0 | 17.8 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 113 | 0.779 | 0 | 20 | 0 | 756.35 | 0 | 0.935 | - |
| circuitry | maker | physical | True | 0.6 | 20 | 0.875 | 0 | 7 | 0 | 482.18 | 0 | 0.463 | - |
| summit-gear | maker | physical | True | 0.402 | 30 | 0.818 | 0 | 9 | 0 | 424.41 | 0 | 0.476 | - |
| beanery | maker | physical | True | 0.34 | 46 | 0.667 | 0 | 17 | 0 | 349.61 | 0 | 0.659 | - |
| kettle-co | maker | physical | True | 0.815 | 58 | 0.548 | 0 | 10 | 0 | 242.06 | 0 | 0.766 | - |
| loomworks | maker | physical | True | 0.461 | 66 | 0.698 | 0 | 6 | 0 | 226.37 | 0 | 0.575 | - |
| voltmart | maker | physical | True | 0.49 | 10 | 1.0 | 0 | 3 | 0 | 199.28 | 0 | 0.264 | - |
| inkwell | maker | physical | True | 0.89 | 34 | 0.906 | 0 | 10 | 0 | 166.36 | 0 | 0.613 | - |
| hearth | maker | physical | True | 0.828 | 36 | 0.522 | 0 | 7 | 0 | 164.63 | 0 | 0.71 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.068 | 0 | 3 | 5 | 112.78 | 2 | 0.058 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.008 | 0 | 3 | 4 | 112.65 | 2 | 0.055 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.015 | 1 | 2 | 5 | 67.67 | 2 | 0.015 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.014 | 3 | 2 | 7 | 62.81 | 2 | 0.009 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 5 | 0.667 | 0 | 2 | 0 | 35.03 | 0 | 0.192 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 21.29 | 0 | 0.032 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.0 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.614 | 50 | 0.86 | 0 | 25 | 0 | 108.11 | 0 | 0.783 | - |
| lab-notes | media | information | True | 0.687 | 16 | 0.652 | 0 | 25 | 0 | 75.2 | 0 | 0.558 | - |
| macro-desk | media | information | True | 0.714 | 20 | 0.382 | 0 | 5 | 0 | 21.67 | 0 | 0.436 | - |
| pitchside | media | information | True | 0.551 | 3 | 1.0 | 0 | 6 | 0 | 21.49 | 0 | 0.242 | - |
| inference-weekly | media | information | True | 0.576 | 37 | 0.87 | 0 | 4 | 0 | 12.98 | 0 | 0.242 | - |
| alpha-leaks | media | information | False | 0.25 | 34 | 0.127 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 5 | 0 | 136.26 | 0 | 0.819 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.692 | 0 | 6 | 0 | 119.33 | 0 | 0.855 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.443 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 9 | 0 | 1666.24 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 3 | 0 | 399.24 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 1 | 0 | 132.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 1 | 0 | 127.76 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook: principal's interest in 'markets' is 0.44; utility 0.39
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.41; utility 0.38
- `accept` [note] rates outlook, for the coming week: principal's interest in 'markets' is 0.44; utility 0.38
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.88; utility 0.82
- `accept` Lumen 平底锅 Hearth: principal's interest in 'home' is 0.59; utility 0.53
- `accept` Kite 城市派克大衣 Alder: exploring 'apparel', which the principal never rated
- `accept` Pike Yirgacheffe coffee: principal's interest in 'coffee' is 0.71; utility 0.64; recommended by a friend; x_rank position 1
- `accept` [报告] 大模型现状，训练数据来源: principal's interest in 'ai' is 0.70; utility 0.60; x_rank position 2
- `accept` Aster trail shoe Kestrel: principal's interest in 'outdoor' is 0.71; utility 0.66; x_rank position 3
- `accept` Lumen USB-C charger: exploring 'electronics', which the principal never rated
- `reject` [article] looking up, text only: does not match what the principal likes
- `reject` [article] looking up, on the Moon landings: does not match what the principal likes
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 19.74; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 25%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.32 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
