# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 653.04 |
| buyer-pull | 196 | 5011.22 |
| friend | 34 | 422.6 |
| reviewer | 2 | 40.27 |
| platform | 0 | 0 |

Sellers approached buyers 1950 times; 0.3389 of the answered proposals were let through; 48.8 proposals per deal that began with one.
Buyers went looking 1703 times (local search 1128, asked producers 318, asked friends 162, asked reviewers 40, broadcast 55 intents); 8.7 lookups per deal that began with one.
Persons' needs: 77 of 93 met (0.828), 0.623 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> person | 71 | 71 | 2234.38 |
| physical | maker -> reviewer | 25 | 25 | 928.46 |
| physical | reviewer -> person | 13 | 13 | 318.96 |
| information | media -> person | 50 | 50 | 211.61 |
| information | creator -> person | 59 | 59 | 141.48 |
| information | data -> media | 41 | 41 | 49.74 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 149, 'reviewer': 16, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 140.4 | 1 | 105.9 | 35 | 1 | 33.94 |
| pagehouse | maker | 9 | 136.28 | 1 | 87.15 | 19 | 1 | 29.75 |
| voltmart | maker | 5 | 325.39 | 1 | 345.6 | 31 | 1 | 81.85 |
| ridgeline | maker | 8 | 375.9 | 2 | 395.7 | 85 | 2 | 131.5 |
| loomworks | maker | 5 | 171.83 | 1 | 172.2 | 27 | 1 | 52.12 |
| hearth | maker | 15 | 336.43 | 2 | 239.85 | 69 | 2 | 84.3 |
| kettle-co | maker | 11 | 268.57 | 2 | 239.85 | 80 | 2 | 76.7 |
| inkwell | maker | 9 | 145.46 | 1 | 87.15 | 14 | 1 | 39.72 |
| circuitry | maker | 8 | 530.11 | 1 | 345.6 | 40 | 1 | 138.07 |
| summit-gear | maker | 7 | 304.34 | 1 | 223.5 | 31 | 1 | 82.64 |
| inference-weekly | media | 9 | 40.82 | 7 | 8.61 | 9 | 18 | - |
| macro-desk | media | 3 | 11.25 | 6 | 6.73 | 26 | 13 | - |
| lab-notes | media | 13 | 55.71 | 10 | 12.39 | 51 | 23 | - |
| pitchside | media | 17 | 69.88 | 9 | 11.11 | 54 | 16 | - |
| wok-and-whisk | media | 8 | 30.39 | 9 | 10.9 | 34 | 19 | - |
| bench-lab | reviewer | 6 | 154.93 | 10 | 376.72 | 0 | 67 | - |
| trail-tested | reviewer | 7 | 162.23 | 9 | 347.71 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 29 | - |
| c00 | creator | 20 | 35.7 | 4 | 83.44 | 0 | 70 | - |
| c08 | creator | 17 | 31.73 | 9 | 259.37 | 0 | 61 | - |
| c16 | creator | 22 | 69.22 | 4 | 77.14 | 1 | 35 | - |

## Supply chain (derived demand)

- input_orders: 54
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 41
- data_spend: 49.74
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 1
- shortages_reported: 12
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 54}
- makers_units_sold: 84
- makers_units_unsold: 122
- makers_unsold_at_cost: 2844.3
- makers_inputs_left: 145
- makers_markdowns: 254

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.72 | 10 | 0.024 | 40 | 1.18 | 1 | 21 | 0.578 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 40 | 2.16 | 3 | 13 | 0.549 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.5935
- share_bought_with_test_results: 0.607
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 4
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6127.13 |
| deals_completed | 272 |
| deals_refunded | 25 |
| escrow_fees | 33.38 |
| deals_by_escrow | {'escrow-a': 213, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.76 |
| platform_income | 0 |
| paid_out_to_bad_actors | 199.14 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1295 |
| needs_created | 96 |
| a2a_messages | 32409 |
| intents | 55 |
| forwards | 1503 |
| blocks | 18 |
| subscriptions | 222 |
| honest_proposals | 615 |
| honest_acceptance | 0.7416 |
| reputation_vs_quality_spearman | 0.717 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5805 | 0.6799 | 0.0398 | 4.79 | 0.907 | 0.0 | 7.08 | 36.25 |
| base skills only | 12 | 0.5345 | 0.6801 | 0.0426 | 5.22 | 0.76 | 0.0 | 9.0 | 25.46 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 58, 'unsafe': 217, 'attention-budget': 198, 'too-expensive': 23, 'duplicate': 24, 'blocked': 4}; base skills only: {'not-shippable': 17, 'off-topic': 30, 'unsafe': 99, 'duplicate': 11, 'attention-budget': 47, 'too-expensive': 19}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.905 | 52.9 |
| subscribers | 8 | 0.784 | 44.8 |
| private | 3 | 0.714 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1986 |
| 1 | 19 | 3 / 15 / 1 / 0 / 0 | 4 | 6 | 0 | 0.9583 | 24 | 61 | 1605 |
| 2 | 28 | 8 / 20 / 0 / 0 / 0 | 6 | 6 | 0 | 0.7955 | 33 | 62 | 1762 |
| 3 | 31 | 4 / 22 / 5 / 0 / 0 | 9 | 6 | 1 | 0.9032 | 35 | 62 | 1840 |
| 4 | 17 | 0 / 15 / 1 / 1 / 0 | 6 | 3 | 0 | 0.7561 | 43 | 68 | 1685 |
| 5 | 21 | 4 / 16 / 1 / 0 / 0 | 3 | 2 | 0 | 0.7059 | 33 | 60 | 1671 |
| 6 | 12 | 1 / 8 / 3 / 0 / 0 | 3 | 0 | 0 | 0.7368 | 31 | 60 | 1453 |
| 7 | 19 | 3 / 14 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6615 | 42 | 68 | 1598 |
| 8 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 1 | 0.7826 | 34 | 64 | 1500 |
| 9 | 8 | 0 / 3 / 5 / 0 / 0 | 0 | 0 | 0 | 0.7188 | 37 | 60 | 1446 |
| 10 | 16 | 4 / 9 / 2 / 1 / 0 | 3 | 0 | 0 | 0.5918 | 44 | 60 | 1495 |
| 11 | 15 | 3 / 11 / 1 / 0 / 0 | 1 | 0 | 2 | 0.6579 | 41 | 66 | 1526 |
| 12 | 7 | 1 / 3 / 3 / 0 / 0 | 0 | 0 | 0 | 0.6667 | 17 | 62 | 1510 |
| 13 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6154 | 19 | 60 | 1401 |
| 14 | 11 | 1 / 7 / 3 / 0 / 0 | 2 | 0 | 1 | 0.7647 | 29 | 60 | 1387 |
| 15 | 10 | 3 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6786 | 38 | 72 | 1418 |
| 16 | 9 | 1 / 8 / 0 / 0 / 0 | 3 | 0 | 2 | 0.9259 | 39 | 63 | 1442 |
| 17 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 2 | 2 | 0.7931 | 24 | 60 | 1461 |
| 18 | 10 | 2 / 6 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7222 | 15 | 60 | 1435 |
| 19 | 8 | 0 / 7 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7222 | 17 | 70 | 1405 |
| 20 | 3 | 0 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8421 | 18 | 72 | 1383 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 1 | 0.556 | 0 | 22 | 0 | 69.22 | 0 | 0.729 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.556 | 0 | 20 | 0 | 35.7 | 0 | 0.688 | - |
| c08 | creator | information | True | 0.744 | 0 | 0.5 | 0 | 17 | 0 | 31.73 | 0 | 0.726 | - |
| fieldwire | data | information | True | 0.928 | 4 | 1.0 | 0 | 21 | 0 | 24.88 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.603 | 5 | 1.0 | 0 | 20 | 0 | 24.45 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.566 | 40 | 0.725 | 0 | 8 | 0 | 530.11 | 0 | 0.466 | - |
| ridgeline | maker | physical | True | 0.877 | 85 | 0.744 | 1 | 8 | 1 | 375.9 | 0 | 0.694 | - |
| hearth | maker | physical | True | 0.304 | 69 | 0.644 | 0 | 15 | 0 | 336.43 | 0 | 0.576 | - |
| voltmart | maker | physical | True | 0.743 | 31 | 0.828 | 0 | 5 | 0 | 325.39 | 0 | 0.582 | - |
| summit-gear | maker | physical | True | 0.598 | 31 | 0.885 | 0 | 7 | 0 | 304.34 | 0 | 0.629 | - |
| kettle-co | maker | physical | True | 0.747 | 80 | 0.824 | 0 | 11 | 0 | 268.57 | 0 | 0.769 | - |
| loomworks | maker | physical | True | 0.725 | 27 | 0.68 | 0 | 5 | 0 | 171.83 | 0 | 0.447 | - |
| inkwell | maker | physical | True | 0.341 | 14 | 0.905 | 0 | 9 | 1 | 145.46 | 1 | 0.221 | - |
| beanery | maker | physical | True | 0.501 | 35 | 0.667 | 0 | 7 | 0 | 140.4 | 0 | 0.388 | - |
| pagehouse | maker | physical | True | 0.83 | 19 | 0.75 | 0 | 9 | 0 | 136.28 | 2 | 0.547 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.0 | 0 | 4 | 5 | 130.47 | 2 | 0.032 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 0 | 3 | 5 | 112.78 | 2 | 0.029 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.053 | 1 | 3 | 5 | 90.23 | 2 | 0.049 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.021 | 2 | 1 | 4 | 44.98 | 2 | 0.008 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.014 | 3 | 1 | 2 | 21.36 | 2 | 0.032 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.004 | - |
| pitchside | media | information | True | 0.735 | 54 | 0.927 | 0 | 17 | 0 | 69.88 | 0 | 0.445 | - |
| lab-notes | media | information | True | 0.904 | 51 | 0.793 | 0 | 13 | 0 | 55.71 | 0 | 0.631 | - |
| inference-weekly | media | information | True | 0.899 | 9 | 0.4 | 0 | 9 | 0 | 40.82 | 0 | 0.433 | - |
| wok-and-whisk | media | information | True | 0.739 | 34 | 0.641 | 0 | 8 | 0 | 30.39 | 0 | 0.382 | - |
| macro-desk | media | information | True | 0.914 | 26 | 0.552 | 0 | 3 | 0 | 11.25 | 0 | 0.351 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.294 | 0 | 0 | 1 | 0 | 1 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.727 | 0 | 7 | 0 | 162.23 | 0 | 0.91 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 6 | 0 | 154.93 | 0 | 0.832 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.447 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [recipe] layer cake, almond base: principal's interest in 'cooking' is 0.78; utility 0.71
- `accept` Aster breakfast coffee, decaffeinated: principal's interest in 'coffee' is 0.58; utility 0.52
- `accept` Hollis trail runner Moss: principal's interest in 'outdoor' is 0.56; utility 0.50
- `accept` [plan] road running, for a 10 km race: principal's interest in 'sports' is 0.73; utility 0.67
- `accept` Pike breakfast coffee, in capsules: principal's interest in 'coffee' is 0.65; utility 0.60
- `accept` Pike 平底锅 Hearth，24 厘米: exploring 'home', which the principal never rated
- `accept` [article] looking up, told for children: principal's interest in 'science' is 0.77; utility 0.72; x_rank position 2
- `accept` [open box] Lumen 耶加雪菲咖啡: principal's interest in 'coffee' is 0.74; utility 0.71; x_rank position 3
- `reject` [article] looking up, on black holes: above the principal's price ceiling
- `accept` Aster breakfast coffee, decaffeinated: principal's interest in 'coffee' is 0.74; utility 0.68
- `accept` Marl 招牌拼配咖啡: principal's interest in 'coffee' is 0.74; utility 0.68
- `accept` Nord house blend coffee: principal's interest in 'coffee' is 0.74; utility 0.65
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 71%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
