# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 30 | 663.86 |
| buyer-pull | 199 | 5884.7 |
| friend | 25 | 313.9 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1912 times; 0.3036 of the answered proposals were let through; 63.7 proposals per deal that began with one.
Buyers went looking 1480 times (local search 1062, asked producers 237, asked friends 100, asked reviewers 30, broadcast 51 intents); 7.4 lookups per deal that began with one.
Persons' needs: 64 of 74 met (0.865), 0.594 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 2836.2 |
| physical | maker -> person | 79 | 79 | 2635.03 |
| physical | maker -> reviewer | 22 | 22 | 829.64 |
| physical | reviewer -> person | 11 | 11 | 246.14 |
| information | media -> person | 45 | 45 | 185.64 |
| information | creator -> person | 49 | 49 | 92.95 |
| information | data -> media | 30 | 30 | 36.86 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 64, 'reviewer': 11, 'creator': 14}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 142.49 | 1 | 100.95 | 23 | 1 | 38.03 |
| pagehouse | maker | 6 | 104.75 | 1 | 83.55 | 59 | 1 | 32.15 |
| voltmart | maker | 8 | 517.05 | 1 | 324.45 | 35 | 1 | 153.27 |
| ridgeline | maker | 10 | 358.22 | 3 | 546.6 | 38 | 3 | 96.29 |
| loomworks | maker | 9 | 302.39 | 3 | 491.4 | 44 | 3 | 92.54 |
| hearth | maker | 14 | 349.75 | 2 | 226.5 | 112 | 2 | 113.5 |
| kettle-co | maker | 12 | 292.42 | 3 | 352.95 | 67 | 3 | 79.97 |
| inkwell | maker | 13 | 224.06 | 2 | 166.35 | 78 | 2 | 75.4 |
| circuitry | maker | 9 | 599.42 | 1 | 324.45 | 42 | 1 | 170.03 |
| summit-gear | maker | 7 | 342.83 | 1 | 219 | 14 | 1 | 122.03 |
| inference-weekly | media | 6 | 19.04 | 6 | 7.2 | 1 | 16 | - |
| macro-desk | media | 12 | 42.57 | 6 | 7.98 | 8 | 13 | - |
| lab-notes | media | 11 | 51.84 | 8 | 9.7 | 11 | 16 | - |
| pitchside | media | 4 | 14.4 | 4 | 4.72 | 5 | 11 | - |
| wok-and-whisk | media | 12 | 51.34 | 6 | 7.26 | 15 | 20 | - |
| bench-lab | reviewer | 4 | 96.01 | 7 | 274.97 | 0 | 62 | - |
| trail-tested | reviewer | 7 | 148.8 | 11 | 418.65 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 3 | 8.96 | 10 | 226.76 | 0 | 74 | - |
| c08 | creator | 42 | 69.29 | 5 | 136.01 | 1 | 71 | - |
| c16 | creator | 4 | 12.96 | 9 | 97.74 | 1 | 46 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 18
- goods_units: 270
- goods_spend: 2836.2
- datasets_bought: 30
- data_spend: 36.86
- mean_discount_off_list: 0.1519
- quotes_compared_per_order: 2.0
- production_blocked: 18
- production_blocked_makers: 3
- shortages_reported: 18
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 95
- makers_units_unsold: 170
- makers_unsold_at_cost: 3989.34
- makers_inputs_left: 161
- makers_markdowns: 342

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 27 | 0 | 0 | 21 | 0.521 |
| trail-tested | True | 11 | 418.65 | 11 | 0.031 | 30 | 0 | 0 | 18 | 0.553 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7356
- share_bought_with_test_results: 0.708
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 0
- evidence_requests: 30

## Totals

| metric | value |
|---|---|
| gmv | 6862.46 |
| deals_completed | 254 |
| deals_refunded | 24 |
| escrow_fees | 38.2 |
| deals_by_escrow | {'escrow-a': 175, 'escrow-b': 79} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.61 |
| platform_income | 0 |
| paid_out_to_bad_actors | 71.48 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1356 |
| needs_created | 80 |
| a2a_messages | 31383 |
| intents | 51 |
| forwards | 1242 |
| blocks | 11 |
| subscriptions | 203 |
| honest_proposals | 562 |
| honest_acceptance | 0.7096 |
| reputation_vs_quality_spearman | 0.702 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5236 | 0.6685 | 0.0403 | 4.92 | 0.936 | 0.0 | 8.5 | 48.31 |
| base skills only | 12 | 0.5233 | 0.6564 | 0.0442 | 5.02 | 0.741 | 0.0 | 6.83 | 44.61 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 206, 'off-topic': 46, 'attention-budget': 161, 'too-expensive': 24, 'duplicate': 26, 'blocked': 4}; base skills only: {'unsafe': 204, 'not-shippable': 76, 'attention-budget': 66, 'too-expensive': 20, 'duplicate': 17, 'off-topic': 14, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.927 | 56.4 |
| subscribers | 8 | 0.828 | 32.6 |
| private | 3 | 0.5 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9394 | 34 | 60 | 1478 |
| 2 | 26 | 2 / 21 / 3 / 0 / 0 | 7 | 5 | 0 | 0.8 | 30 | 60 | 1727 |
| 3 | 22 | 0 / 21 / 1 / 0 / 0 | 4 | 6 | 2 | 0.6875 | 26 | 62 | 1604 |
| 4 | 26 | 4 / 21 / 1 / 0 / 0 | 6 | 2 | 1 | 0.5333 | 34 | 66 | 1800 |
| 5 | 14 | 1 / 9 / 4 / 0 / 0 | 2 | 1 | 0 | 0.6111 | 26 | 64 | 1535 |
| 6 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5833 | 16 | 66 | 1405 |
| 7 | 10 | 2 / 7 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6471 | 27 | 64 | 1386 |
| 8 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7143 | 33 | 65 | 1427 |
| 9 | 10 | 2 / 8 / 0 / 0 / 0 | 1 | 2 | 0 | 0.7727 | 37 | 64 | 1449 |
| 10 | 17 | 2 / 14 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7778 | 42 | 62 | 1525 |
| 11 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7027 | 40 | 61 | 1419 |
| 12 | 6 | 1 / 4 / 1 / 0 / 0 | 3 | 0 | 0 | 0.5172 | 34 | 70 | 1423 |
| 13 | 10 | 0 / 9 / 1 / 0 / 0 | 3 | 2 | 1 | 0.8095 | 33 | 60 | 1510 |
| 14 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7917 | 27 | 64 | 1358 |
| 15 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 1 | 0.6957 | 21 | 64 | 1297 |
| 16 | 8 | 1 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6957 | 24 | 70 | 1376 |
| 17 | 9 | 2 / 4 / 3 / 0 / 0 | 0 | 0 | 1 | 0.8824 | 21 | 60 | 1348 |
| 18 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 21 | 60 | 1340 |
| 19 | 14 | 2 / 10 / 2 / 0 / 0 | 2 | 0 | 2 | 0.7778 | 18 | 75 | 1508 |
| 20 | 8 | 1 / 5 / 2 / 0 / 0 | 4 | 0 | 3 | 0.7 | 12 | 68 | 1452 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.714 | 0 | 42 | 0 | 69.29 | 0 | 0.851 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.6 | 0 | 4 | 0 | 12.96 | 0 | 0.469 | - |
| c00 | creator | information | True | 0.855 | 0 | 0.6 | 0 | 3 | 0 | 8.96 | 0 | 0.603 | - |
| tickstream | data | information | True | 0.791 | 5 | 1.0 | 0 | 15 | 0 | 18.41 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 3 | 1.0 | 0 | 15 | 0 | 18.15 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 42 | 0.55 | 0 | 9 | 1 | 599.42 | 0 | 0.616 | - |
| voltmart | maker | physical | True | 0.742 | 35 | 0.703 | 0 | 8 | 0 | 517.05 | 0 | 0.835 | - |
| ridgeline | maker | physical | True | 0.711 | 38 | 0.528 | 0 | 10 | 1 | 358.22 | 2 | 0.542 | - |
| hearth | maker | physical | True | 0.796 | 112 | 0.802 | 0 | 14 | 1 | 349.75 | 0 | 0.799 | - |
| summit-gear | maker | physical | True | 0.75 | 14 | 0.667 | 0 | 7 | 0 | 342.83 | 0 | 0.408 | - |
| loomworks | maker | physical | True | 0.876 | 44 | 0.683 | 0 | 9 | 0 | 302.39 | 5 | 0.671 | - |
| kettle-co | maker | physical | True | 0.871 | 67 | 0.7 | 0 | 12 | 0 | 292.42 | 3 | 0.793 | - |
| inkwell | maker | physical | True | 0.682 | 78 | 0.925 | 0 | 13 | 0 | 224.06 | 0 | 0.7 | - |
| beanery | maker | physical | True | 0.943 | 23 | 0.48 | 0 | 7 | 0 | 142.49 | 0 | 0.499 | - |
| pagehouse | maker | physical | True | 0.77 | 59 | 0.781 | 0 | 6 | 0 | 104.75 | 0 | 0.545 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.042 | 0 | 3 | 5 | 93.68 | 2 | 0.065 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.014 | 1 | 2 | 5 | 67.67 | 2 | 0.029 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.013 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 266 | 0.021 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.014 | 0 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.809 | 11 | 0.824 | 0 | 11 | 0 | 51.84 | 0 | 0.5 | - |
| wok-and-whisk | media | information | True | 0.597 | 15 | 0.793 | 0 | 12 | 0 | 51.34 | 0 | 0.566 | - |
| macro-desk | media | information | True | 0.726 | 8 | 0.615 | 0 | 12 | 0 | 42.57 | 0 | 0.336 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.5 | 0 | 6 | 0 | 19.04 | 0 | 0.2 | - |
| pitchside | media | information | True | 0.584 | 5 | 0.667 | 0 | 4 | 0 | 14.4 | 0 | 0.236 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.444 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.636 | 0 | 7 | 0 | 148.8 | 0 | 0.886 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 4 | 0 | 96.01 | 0 | 0.808 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.45 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 11 | 0 | 2097.28 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 642.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite city parka Alder: principal's interest in 'apparel' is 0.58; utility 0.54; recommended by a friend; x_rank position 4
- `accept` Hollis 机械键盘: principal's interest in 'electronics' is 0.66; utility 0.62; x_rank position 6
- `accept` Juno USB-C 旅行充电器: principal's interest in 'electronics' is 0.66; utility 0.45; x_rank position 5
- `accept` [guide] five days on foot, for June to August: principal's interest in 'travel' is 0.90; utility 0.83
- `accept` Hollis winter jacket Fjord: principal's interest in 'apparel' is 0.54; utility 0.41
- `accept` Aster city parka Alder: principal's interest in 'apparel' is 0.54; utility 0.41
- `accept` Pike USB-C 充电器: principal's interest in 'electronics' is 0.80; utility 0.57; x_rank position 1
- `accept` [recipe] layer cake, nut-free kitchen tested: principal's interest in 'cooking' is 0.65; utility 0.65; recommended by a friend; x_rank position 3
- `accept` [article] far away, on Mars and its rovers: principal's interest in 'science' is 0.63; utility 0.56; x_rank position 2
- `accept` Marl Yirgacheffe coffee: principal's interest in 'coffee' is 0.61; utility 0.57
- `accept` Hollis winter jacket Fjord: principal's interest in 'apparel' is 0.65; utility 0.44
- `accept` [guide] five days on foot: exploring 'travel', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 83%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 46%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
