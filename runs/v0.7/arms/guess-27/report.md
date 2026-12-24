# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 22 | 403.74 |
| buyer-pull | 204 | 5535.81 |
| friend | 23 | 147.94 |
| reviewer | 1 | 24.87 |
| platform | 0 | 0 |

Sellers approached buyers 1946 times; 0.2714 of the answered proposals were let through; 88.5 proposals per deal that began with one.
Buyers went looking 1570 times (local search 1081, asked producers 273, asked friends 116, asked reviewers 44, broadcast 56 intents); 7.7 lookups per deal that began with one.
Persons' needs: 70 of 80 met (0.875), 0.586 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 70 | 70 | 2274.8 |
| physical | supplier -> maker | 13 | 195 | 2227.05 |
| physical | maker -> reviewer | 24 | 24 | 959.46 |
| physical | reviewer -> person | 12 | 12 | 292.19 |
| information | media -> person | 76 | 76 | 275.2 |
| information | creator -> person | 19 | 19 | 43.37 |
| information | data -> media | 36 | 36 | 40.29 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 86, 'reviewer': 11, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 80.72 | 1 | 104.25 | 40 | 1 | 19.12 |
| pagehouse | maker | 5 | 88.67 | 1 | 82.2 | 13 | 1 | 29.29 |
| voltmart | maker | 7 | 507.56 | 1 | 340.5 | 79 | 1 | 169.66 |
| ridgeline | maker | 5 | 196.62 | 2 | 401.85 | 28 | 2 | 67.2 |
| loomworks | maker | 6 | 220.24 | 1 | 163.8 | 31 | 1 | 76.9 |
| hearth | maker | 20 | 478.55 | 2 | 233.85 | 98 | 2 | 143.02 |
| kettle-co | maker | 19 | 463.44 | 2 | 239.85 | 113 | 2 | 141.06 |
| inkwell | maker | 5 | 85.08 | 1 | 82.2 | 20 | 1 | 24.58 |
| circuitry | maker | 7 | 518.1 | 1 | 340.5 | 70 | 1 | 184.5 |
| summit-gear | maker | 7 | 314.24 | 1 | 238.05 | 32 | 1 | 83.24 |
| inference-weekly | media | 13 | 47.01 | 6 | 6.48 | 12 | 15 | - |
| macro-desk | media | 14 | 40.29 | 7 | 8.78 | 0 | 13 | - |
| lab-notes | media | 24 | 101.26 | 10 | 11.0 | 30 | 32 | - |
| pitchside | media | 16 | 42.15 | 7 | 7.62 | 0 | 12 | - |
| wok-and-whisk | media | 9 | 39.55 | 6 | 6.41 | 25 | 21 | - |
| bench-lab | reviewer | 4 | 111.88 | 10 | 430.65 | 0 | 64 | - |
| trail-tested | reviewer | 8 | 178.56 | 10 | 392.79 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 40 | - |
| c00 | creator | 2 | 3.73 | 12 | 139.32 | 0 | 42 | - |
| c08 | creator | 7 | 19.86 | 5 | 49.0 | 0 | 64 | - |
| c16 | creator | 10 | 18.57 | 7 | 57.34 | 0 | 35 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 13
- goods_units: 195
- goods_spend: 2227.05
- datasets_bought: 36
- data_spend: 40.29
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 0
- shortages_reported: 14
- input_needs_opened: 51
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 85
- makers_units_unsold: 117
- makers_unsold_at_cost: 2852.03
- makers_inputs_left: 149
- makers_markdowns: 263

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 41 | 0.75 | 1 | 17 | 0.55 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 40 | 0 | 0 | 13 | 0.525 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 7 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.6704
- share_bought_with_test_results: 0.581
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 1
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 6112.36 |
| deals_completed | 250 |
| deals_refunded | 24 |
| escrow_fees | 33.75 |
| deals_by_escrow | {'escrow-a': 188, 'escrow-b': 62} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 7.38 |
| platform_income | 0 |
| paid_out_to_bad_actors | 124.74 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1316 |
| needs_created | 94 |
| a2a_messages | 31641 |
| intents | 56 |
| forwards | 1329 |
| blocks | 18 |
| subscriptions | 225 |
| honest_proposals | 602 |
| honest_acceptance | 0.7477 |
| reputation_vs_quality_spearman | 0.572 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5454 | 0.6826 | 0.0291 | 4.9 | 0.902 | 0.0 | 7.0 | 38.22 |
| base skills only | 12 | 0.5133 | 0.6315 | 0.0508 | 5.38 | 0.846 | 0.0 | 7.75 | 32.9 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 266, 'off-topic': 48, 'too-expensive': 15, 'attention-budget': 102, 'duplicate': 21, 'blocked': 2}; base skills only: {'unsafe': 169, 'off-topic': 40, 'not-shippable': 19, 'too-expensive': 9, 'attention-budget': 34, 'duplicate': 21, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.894 | 46.7 |
| subscribers | 8 | 0.87 | 30.0 |
| private | 3 | 0.8 | 22.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2009 |
| 1 | 18 | 1 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.88 | 28 | 60 | 1540 |
| 2 | 27 | 1 / 25 / 1 / 0 / 0 | 9 | 6 | 1 | 0.7561 | 25 | 62 | 1730 |
| 3 | 22 | 2 / 15 / 5 / 0 / 0 | 2 | 5 | 1 | 0.5385 | 19 | 63 | 1538 |
| 4 | 12 | 0 / 12 / 0 / 0 / 0 | 2 | 5 | 0 | 0.6296 | 17 | 67 | 1483 |
| 5 | 16 | 2 / 14 / 0 / 0 / 0 | 6 | 2 | 0 | 0.64 | 26 | 60 | 1555 |
| 6 | 16 | 3 / 12 / 1 / 0 / 0 | 3 | 0 | 0 | 0.8696 | 35 | 62 | 1492 |
| 7 | 4 | 0 / 2 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8 | 33 | 70 | 1345 |
| 8 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 2 | 0.7083 | 25 | 68 | 1481 |
| 9 | 13 | 0 / 11 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6111 | 29 | 60 | 1378 |
| 10 | 9 | 2 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7 | 44 | 67 | 1481 |
| 11 | 16 | 1 / 13 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5238 | 30 | 62 | 1504 |
| 12 | 11 | 2 / 7 / 2 / 0 / 0 | 1 | 0 | 0 | 0.875 | 37 | 63 | 1472 |
| 13 | 14 | 0 / 13 / 1 / 0 / 0 | 1 | 2 | 1 | 0.7308 | 45 | 60 | 1588 |
| 14 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9545 | 45 | 60 | 1384 |
| 15 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.9091 | 31 | 60 | 1347 |
| 16 | 9 | 1 / 8 / 0 / 0 / 0 | 3 | 0 | 3 | 0.5385 | 25 | 72 | 1431 |
| 17 | 8 | 1 / 7 / 0 / 0 / 0 | 3 | 0 | 0 | 0.7273 | 26 | 60 | 1348 |
| 18 | 10 | 0 / 6 / 3 / 1 / 0 | 2 | 0 | 1 | 0.6364 | 26 | 62 | 1413 |
| 19 | 13 | 1 / 10 / 2 / 0 / 0 | 3 | 0 | 2 | 0.9091 | 30 | 75 | 1556 |
| 20 | 5 | 2 / 3 / 0 / 0 / 0 | 0 | 0 | 1 | 0.8333 | 24 | 66 | 1566 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.4 | 0 | 7 | 0 | 19.86 | 0 | 0.446 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.333 | 0 | 10 | 0 | 18.57 | 0 | 0.454 | - |
| c00 | creator | information | True | 0.835 | 0 | 1.0 | 0 | 2 | 0 | 3.73 | 0 | 0.451 | - |
| tickstream | data | information | True | 0.718 | 5 | 1.0 | 0 | 22 | 0 | 24.32 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 6 | 1.0 | 0 | 14 | 0 | 15.61 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.535 | 70 | 0.533 | 0 | 7 | 0 | 518.1 | 0 | 0.436 | - |
| voltmart | maker | physical | True | 0.911 | 79 | 0.769 | 0 | 7 | 0 | 507.56 | 0 | 0.596 | - |
| hearth | maker | physical | True | 0.399 | 98 | 0.77 | 1 | 20 | 1 | 478.55 | 1 | 0.696 | - |
| kettle-co | maker | physical | True | 0.807 | 113 | 0.816 | 0 | 19 | 0 | 463.44 | 0 | 0.953 | - |
| summit-gear | maker | physical | True | 0.871 | 32 | 0.821 | 0 | 7 | 0 | 314.24 | 0 | 0.66 | - |
| loomworks | maker | physical | True | 0.804 | 31 | 0.88 | 0 | 6 | 0 | 220.24 | 0 | 0.524 | - |
| ridgeline | maker | physical | True | 0.364 | 28 | 0.704 | 0 | 5 | 0 | 196.62 | 1 | 0.506 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.024 | 0 | 3 | 5 | 90.23 | 2 | 0.037 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 13 | 0.818 | 0 | 5 | 0 | 88.67 | 0 | 0.427 | - |
| inkwell | maker | physical | True | 0.948 | 20 | 0.692 | 0 | 5 | 0 | 85.08 | 0 | 0.504 | - |
| beanery | maker | physical | True | 0.781 | 40 | 0.696 | 0 | 4 | 0 | 80.72 | 1 | 0.478 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.041 | 1 | 2 | 6 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.021 | 1 | 2 | 4 | 56.35 | 2 | 0.012 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.0 | 3 | 1 | 2 | 22.56 | 2 | 0.007 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 22.49 | 0 | 0.005 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.007 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.552 | 30 | 0.837 | 0 | 24 | 0 | 101.26 | 0 | 0.533 | - |
| inference-weekly | media | information | True | 0.664 | 12 | 0.875 | 0 | 13 | 0 | 47.01 | 0 | 0.49 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 16 | 0 | 42.15 | 0 | 0.293 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 14 | 0 | 40.29 | 0 | 0.477 | - |
| wok-and-whisk | media | information | True | 0.714 | 25 | 0.825 | 0 | 9 | 0 | 39.55 | 0 | 0.478 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.2 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.375 | 0 | 8 | 0 | 178.56 | 0 | 0.899 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 4 | 0 | 111.88 | 0 | 0.852 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.418 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Opal 耶加雪菲咖啡，250 克装: exploring 'coffee', which the principal never rated (picked by x_rank)
- `reject` [report] state of large models, first quarter of 2026: relevant, but attention for this tick is used up
- `reject` [report] LLM market brief, text only, no data files: above the principal's price ceiling
- `accept` Aster SF novel Nine Quiet Suns: principal's interest in 'books' is 0.59; utility 0.53
- `accept` Marl 科幻小说《九个安静的太阳》，中文版: principal's interest in 'books' is 0.59; utility 0.53
- `accept` Lumen skillet Ember, Teflon coating: exploring 'home', which the principal never rated
- `accept` [攻略] 小长假，酒吧与夜生活: principal's interest in 'travel' is 0.83; utility 0.72; recommended by a friend; x_rank position 4
- `accept` Iven winter jacket Fjord, with a hood: exploring 'apparel', which the principal never rated (picked by x_rank)
- `reject` [guide] five days on foot, Sapporo: relevant, but attention for this tick is used up
- `reject` [report] LLM market brief, serving cost per million tokens: does not match what the principal likes
- `reject` [recipe] festive cake, with ground hazelnuts: above the principal's price ceiling
- `reject` [article] looking up, text only: above the principal's price ceiling
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 70%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
