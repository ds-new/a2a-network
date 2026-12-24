# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 590.8 |
| buyer-pull | 222 | 5548.12 |
| friend | 38 | 438.18 |
| reviewer | 5 | 125.31 |
| platform | 0 | 0 |

Sellers approached buyers 1926 times; 0.3117 of the answered proposals were let through; 56.6 proposals per deal that began with one.
Buyers went looking 1584 times (local search 1087, asked producers 274, asked friends 126, asked reviewers 37, broadcast 60 intents); 7.1 lookups per deal that began with one.
Persons' needs: 68 of 81 met (0.84), 0.588 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 80 | 80 | 2617.09 |
| physical | supplier -> maker | 15 | 225 | 2424.3 |
| physical | maker -> reviewer | 26 | 26 | 961.94 |
| physical | reviewer -> person | 8 | 8 | 211.56 |
| information | media -> person | 74 | 74 | 320.32 |
| information | creator -> person | 59 | 59 | 121.61 |
| information | data -> media | 37 | 37 | 45.59 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 84, 'reviewer': 12, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 108.75 | 1 | 100.95 | 29 | 1 | 21.36 |
| pagehouse | maker | 11 | 192.29 | 1 | 82.8 | 70 | 1 | 63.51 |
| voltmart | maker | 6 | 367.13 | 1 | 324.45 | 33 | 1 | 86.24 |
| ridgeline | maker | 8 | 310.56 | 2 | 382.8 | 37 | 2 | 95.55 |
| loomworks | maker | 10 | 351.47 | 2 | 327.6 | 38 | 2 | 119.45 |
| hearth | maker | 23 | 554.08 | 3 | 352.5 | 119 | 3 | 160.23 |
| kettle-co | maker | 7 | 164.26 | 2 | 226.95 | 57 | 2 | 39.31 |
| inkwell | maker | 9 | 149.86 | 1 | 82.8 | 61 | 1 | 44.2 |
| circuitry | maker | 11 | 762.47 | 1 | 324.45 | 42 | 1 | 250.19 |
| summit-gear | maker | 5 | 247.08 | 1 | 219 | 14 | 1 | 82.08 |
| inference-weekly | media | 9 | 29.14 | 6 | 7.2 | 1 | 16 | - |
| macro-desk | media | 14 | 61.31 | 8 | 10.64 | 14 | 15 | - |
| lab-notes | media | 16 | 74.77 | 10 | 12.24 | 29 | 21 | - |
| pitchside | media | 5 | 19.63 | 3 | 3.51 | 5 | 10 | - |
| wok-and-whisk | media | 30 | 130.94 | 10 | 12.0 | 25 | 31 | - |
| bench-lab | reviewer | 5 | 108.19 | 7 | 272.42 | 0 | 65 | - |
| trail-tested | reviewer | 3 | 102.31 | 11 | 417.48 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 7 | 21.32 | 11 | 234.15 | 1 | 70 | - |
| c08 | creator | 44 | 71.95 | 6 | 138.89 | 1 | 87 | - |
| c16 | creator | 8 | 24.75 | 8 | 86.52 | 2 | 89 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 15
- goods_units: 225
- goods_spend: 2424.3
- datasets_bought: 37
- data_spend: 45.59
- mean_discount_off_list: 0.1514
- quotes_compared_per_order: 2.0
- production_blocked: 21
- production_blocked_makers: 0
- shortages_reported: 21
- input_needs_opened: 54
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 96
- makers_units_unsold: 132
- makers_unsold_at_cost: 3170.31
- makers_inputs_left: 153
- makers_markdowns: 258

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 272.42 | 7 | 0.037 | 33 | 2.31 | 3 | 21 | 0.644 |
| trail-tested | True | 11 | 417.48 | 11 | 0.031 | 35 | 3.49 | 5 | 18 | 0.644 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.7475
- share_bought_with_test_results: 0.806
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 8
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6702.41 |
| deals_completed | 299 |
| deals_refunded | 31 |
| escrow_fees | 37.43 |
| deals_by_escrow | {'escrow-a': 201, 'escrow-b': 98} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.94 |
| platform_income | 0 |
| paid_out_to_bad_actors | 68.01 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1282 |
| needs_created | 89 |
| a2a_messages | 32681 |
| intents | 60 |
| forwards | 1296 |
| blocks | 14 |
| subscriptions | 214 |
| honest_proposals | 587 |
| honest_acceptance | 0.7344 |
| reputation_vs_quality_spearman | 0.641 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5188 | 0.6772 | 0.0438 | 4.89 | 0.894 | 0.0 | 9.58 | 44.51 |
| base skills only | 12 | 0.4988 | 0.6586 | 0.066 | 4.93 | 0.765 | 4.0 | 8.83 | 43.8 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 265, 'off-topic': 48, 'blocked': 2, 'too-expensive': 25, 'attention-budget': 143, 'duplicate': 37}; base skills only: {'unsafe': 192, 'not-shippable': 40, 'off-topic': 24, 'blocked': 1, 'attention-budget': 69, 'duplicate': 34, 'too-expensive': 24}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.881 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.881 | 57.2 |
| subscribers | 8 | 0.788 | 34.6 |
| private | 3 | 0.833 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 0 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2018 |
| 1 | 17 | 3 / 11 / 2 / 1 / 0 | 1 | 4 | 0 | 0.9643 | 33 | 60 | 1505 |
| 2 | 28 | 5 / 23 / 0 / 0 / 0 | 9 | 5 | 1 | 0.7188 | 29 | 61 | 1773 |
| 3 | 21 | 3 / 17 / 1 / 0 / 0 | 4 | 6 | 1 | 0.7647 | 26 | 62 | 1615 |
| 4 | 34 | 3 / 26 / 4 / 1 / 0 | 8 | 2 | 2 | 0.5625 | 40 | 67 | 1904 |
| 5 | 23 | 2 / 17 / 4 / 0 / 0 | 4 | 3 | 0 | 0.6471 | 32 | 62 | 1676 |
| 6 | 14 | 3 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 20 | 64 | 1423 |
| 7 | 12 | 1 / 8 / 3 / 0 / 0 | 1 | 0 | 0 | 0.6071 | 30 | 66 | 1386 |
| 8 | 17 | 1 / 14 / 2 / 0 / 0 | 4 | 0 | 1 | 0.72 | 32 | 65 | 1524 |
| 9 | 18 | 0 / 12 / 5 / 1 / 0 | 0 | 2 | 0 | 0.8095 | 37 | 63 | 1614 |
| 10 | 7 | 1 / 5 / 0 / 1 / 0 | 1 | 0 | 1 | 0.6154 | 34 | 63 | 1417 |
| 11 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.8148 | 38 | 60 | 1419 |
| 12 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6154 | 24 | 67 | 1419 |
| 13 | 14 | 1 / 13 / 0 / 0 / 0 | 2 | 2 | 0 | 0.9091 | 33 | 60 | 1575 |
| 14 | 9 | 1 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.68 | 44 | 60 | 1460 |
| 15 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 1.0 | 33 | 60 | 1487 |
| 16 | 9 | 0 / 6 / 3 / 0 / 0 | 0 | 0 | 3 | 0.6957 | 19 | 68 | 1452 |
| 17 | 10 | 2 / 7 / 0 / 1 / 0 | 2 | 2 | 2 | 0.7778 | 25 | 60 | 1588 |
| 18 | 10 | 0 / 5 / 5 / 0 / 0 | 2 | 0 | 3 | 0.7222 | 11 | 60 | 1410 |
| 19 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 3 | 0.75 | 19 | 70 | 1438 |
| 20 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7647 | 22 | 72 | 1578 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.5 | 0 | 44 | 0 | 71.95 | 0 | 0.846 | - |
| c16 | creator | information | True | 0.51 | 2 | 0.556 | 0 | 8 | 0 | 24.75 | 0 | 0.456 | - |
| c00 | creator | information | True | 0.855 | 1 | 0.25 | 0 | 7 | 0 | 21.32 | 0 | 0.643 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 22 | 0 | 26.66 | 2 | 0.0 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 15 | 0 | 18.56 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 42 | 0.442 | 0 | 11 | 0 | 762.47 | 0 | 0.645 | - |
| hearth | maker | physical | True | 0.796 | 119 | 0.872 | 0 | 23 | 0 | 554.08 | 0 | 0.956 | - |
| voltmart | maker | physical | True | 0.742 | 33 | 0.697 | 0 | 6 | 0 | 367.13 | 0 | 0.654 | - |
| loomworks | maker | physical | True | 0.876 | 38 | 0.767 | 0 | 10 | 0 | 351.47 | 0 | 0.587 | - |
| ridgeline | maker | physical | True | 0.711 | 37 | 0.808 | 0 | 8 | 1 | 310.56 | 0 | 0.439 | - |
| summit-gear | maker | physical | True | 0.75 | 14 | 0.909 | 0 | 5 | 0 | 247.08 | 0 | 0.315 | - |
| pagehouse | maker | physical | True | 0.77 | 70 | 0.765 | 1 | 11 | 1 | 192.29 | 0 | 0.576 | - |
| kettle-co | maker | physical | True | 0.871 | 57 | 0.675 | 0 | 7 | 0 | 164.26 | 0 | 0.543 | - |
| inkwell | maker | physical | True | 0.682 | 61 | 0.913 | 0 | 9 | 0 | 149.86 | 0 | 0.586 | - |
| beanery | maker | physical | True | 0.943 | 29 | 0.52 | 0 | 6 | 0 | 108.75 | 0 | 0.428 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.046 | 1 | 3 | 5 | 90.23 | 2 | 0.059 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.021 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.022 | 0 | 2 | 5 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.013 | 3 | 1 | 3 | 45.11 | 2 | 0.008 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.002 | - |
| wok-and-whisk | media | information | True | 0.597 | 25 | 0.718 | 0 | 30 | 0 | 130.94 | 0 | 0.828 | - |
| lab-notes | media | information | True | 0.809 | 29 | 0.8 | 0 | 16 | 0 | 74.77 | 0 | 0.576 | - |
| macro-desk | media | information | True | 0.726 | 14 | 0.737 | 0 | 14 | 0 | 61.31 | 0 | 0.423 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.857 | 0 | 9 | 0 | 29.14 | 0 | 0.226 | - |
| pitchside | media | information | True | 0.584 | 5 | 0.7 | 0 | 5 | 0 | 19.63 | 0 | 0.215 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.217 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.714 | 0 | 5 | 0 | 108.19 | 0 | 0.799 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.583 | 0 | 3 | 1 | 102.31 | 0 | 0.383 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.529 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 9 | 0 | 1771.32 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 4 | 0 | 476.11 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 2 | 0 | 164.78 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen solid state drive Nimbus: principal's interest in 'electronics' is 0.61; utility 0.41; x_rank position 6
- `accept` Calla 冬季外套 Fjord: principal's interest in 'apparel' is 0.54; utility 0.37; x_rank position 12
- `accept` [guide] five days on foot: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` [plan] steady miles, for a marathon (42.2 km): principal's interest in 'sports' is 0.62; utility 0.57
- `accept` Iven city parka Alder, with a hood: principal's interest in 'apparel' is 0.65; utility 0.50
- `accept` Calla 冬季外套 Fjord: principal's interest in 'apparel' is 0.65; utility 0.50
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.83; utility 0.80; recommended by a friend; x_rank position 2
- `accept` Hollis 耶加雪菲咖啡: principal's interest in 'coffee' is 0.67; utility 0.63; recommended by a friend; x_rank position 0
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.83; utility 0.80; x_rank position 4
- `accept` [article] looking up: principal's interest in 'science' is 0.56; utility 0.51
- `reject` [article] looking up: above the principal's price ceiling
- `reject` [note] rates outlook, two pages: relevant, but attention for this tick is used up
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 70%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 69%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 6 not reached yet, 3 open intents, acceptance so far 47%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
