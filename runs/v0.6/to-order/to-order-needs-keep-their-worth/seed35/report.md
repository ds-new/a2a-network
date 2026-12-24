# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 657.62 |
| buyer-pull | 208 | 6300.52 |
| friend | 16 | 127.11 |
| reviewer | 1 | 15.07 |
| platform | 0 | 0 |

Sellers approached buyers 1897 times; 0.3282 of the answered proposals were let through; 49.9 proposals per deal that began with one.
Buyers went looking 1819 times (local search 1173, asked producers 357, asked friends 167, asked reviewers 48, broadcast 74 intents); 8.7 lookups per deal that began with one.
Persons' needs: 95 of 109 met (0.872), 0.547 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2793.15 |
| physical | maker -> person | 81 | 81 | 2755.25 |
| physical | maker -> reviewer | 26 | 26 | 993.83 |
| physical | reviewer -> person | 6 | 6 | 168.44 |
| information | media -> person | 60 | 60 | 246.98 |
| information | creator -> person | 39 | 39 | 98.02 |
| information | data -> media | 36 | 36 | 44.65 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 140, 'reviewer': 13, 'creator': 10}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.76 | 1 | 102.75 | 2 | 1 | 11.96 |
| pagehouse | maker | 9 | 145.19 | 1 | 84.15 | 25 | 1 | 39.26 |
| voltmart | maker | 6 | 385.6 | 1 | 352.05 | 26 | 1 | 95.66 |
| ridgeline | maker | 21 | 846.31 | 3 | 578.25 | 135 | 3 | 258.22 |
| loomworks | maker | 11 | 355.12 | 1 | 175.35 | 44 | 1 | 90.11 |
| hearth | maker | 3 | 81.95 | 2 | 242.4 | 9 | 2 | 29.42 |
| kettle-co | maker | 15 | 351.44 | 2 | 242.4 | 31 | 2 | 97.86 |
| inkwell | maker | 10 | 168.22 | 1 | 84.15 | 34 | 1 | 51.18 |
| circuitry | maker | 12 | 790.33 | 2 | 704.1 | 91 | 2 | 221.04 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 5 | 1 | 20.25 |
| inference-weekly | media | 5 | 24.14 | 5 | 6.85 | 16 | 19 | - |
| macro-desk | media | 6 | 28.2 | 3 | 3.3 | 20 | 8 | - |
| lab-notes | media | 12 | 52.69 | 12 | 14.6 | 45 | 24 | - |
| pitchside | media | 12 | 34.6 | 6 | 7.38 | 12 | 13 | - |
| wok-and-whisk | media | 25 | 102.4 | 10 | 12.52 | 25 | 50 | - |
| bench-lab | reviewer | 1 | 44.96 | 11 | 458.54 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 122.5 | 7 | 263.25 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 11 | 18.19 | 5 | 96.04 | 0 | 48 | - |
| c08 | creator | 8 | 25.4 | 5 | 114.53 | 6 | 48 | - |
| c16 | creator | 20 | 52.49 | 6 | 115.94 | 4 | 66 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 15
- goods_units: 225
- goods_spend: 2793.15
- datasets_bought: 36
- data_spend: 44.65
- mean_discount_off_list: 0.1853
- quotes_compared_per_order: 2.0
- production_blocked: 21
- production_blocked_makers: 0
- shortages_reported: 21
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 90
- makers_units_unsold: 124
- makers_unsold_at_cost: 3170.26
- makers_inputs_left: 167
- makers_markdowns: 223

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 458.54 | 11 | 0.048 | 47 | 0 | 0 | 20 | 0.574 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 47 | 0.3 | 1 | 17 | 0.564 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 2 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 40
- mean_true_quality_bought: 0.5351
- share_bought_with_test_results: 0.775
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 1
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 7100.32 |
| deals_completed | 263 |
| deals_refunded | 32 |
| escrow_fees | 38.18 |
| deals_by_escrow | {'escrow-a': 223, 'escrow-b': 40} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.81 |
| platform_income | 0 |
| paid_out_to_bad_actors | 234.76 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1225 |
| needs_created | 117 |
| a2a_messages | 32974 |
| intents | 74 |
| forwards | 1251 |
| blocks | 11 |
| subscriptions | 225 |
| honest_proposals | 540 |
| honest_acceptance | 0.7474 |
| reputation_vs_quality_spearman | 0.712 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4814 | 0.6355 | 0.0774 | 4.41 | 0.88 | 8.0 | 7.42 | 32.06 |
| base skills only | 12 | 0.5107 | 0.6702 | 0.09 | 5.29 | 0.864 | 0.0 | 8.08 | 32.33 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 278, 'off-topic': 51, 'too-expensive': 28, 'duplicate': 44, 'attention-budget': 96, 'blocked': 8, 'disliked-category': 2}; base skills only: {'off-topic': 25, 'unsafe': 160, 'not-shippable': 27, 'attention-budget': 97, 'duplicate': 43, 'too-expensive': 10}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.903 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.873 | 55.6 |
| subscribers | 8 | 0.949 | 36.8 |
| private | 3 | 0.667 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 2 | 60 | 1990 |
| 1 | 20 | 3 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.9118 | 30 | 60 | 1600 |
| 2 | 26 | 2 / 23 / 1 / 0 / 0 | 7 | 6 | 2 | 1.0 | 30 | 62 | 1714 |
| 3 | 20 | 3 / 15 / 2 / 0 / 0 | 4 | 5 | 0 | 0.875 | 32 | 64 | 1645 |
| 4 | 25 | 3 / 22 / 0 / 0 / 0 | 5 | 2 | 1 | 0.8485 | 35 | 69 | 1742 |
| 5 | 20 | 2 / 15 / 3 / 0 / 0 | 6 | 3 | 1 | 0.641 | 27 | 60 | 1659 |
| 6 | 12 | 2 / 10 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7576 | 26 | 62 | 1470 |
| 7 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7667 | 15 | 66 | 1375 |
| 8 | 8 | 1 / 6 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7308 | 25 | 64 | 1414 |
| 9 | 11 | 3 / 8 / 0 / 0 / 0 | 1 | 2 | 0 | 0.7 | 26 | 63 | 1559 |
| 10 | 6 | 2 / 2 / 2 / 0 / 0 | 0 | 0 | 0 | 0.7727 | 31 | 66 | 1498 |
| 11 | 11 | 1 / 9 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8235 | 47 | 60 | 1550 |
| 12 | 10 | 2 / 7 / 1 / 0 / 0 | 0 | 0 | 3 | 0.7381 | 37 | 71 | 1579 |
| 13 | 19 | 4 / 14 / 1 / 0 / 0 | 3 | 2 | 2 | 0.8 | 32 | 60 | 1735 |
| 14 | 10 | 1 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.4688 | 19 | 60 | 1451 |
| 15 | 6 | 4 / 2 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6957 | 28 | 60 | 1406 |
| 16 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7143 | 16 | 68 | 1483 |
| 17 | 9 | 0 / 9 / 0 / 0 / 0 | 4 | 2 | 1 | 0.5833 | 20 | 60 | 1540 |
| 18 | 14 | 3 / 9 / 1 / 1 / 0 | 3 | 0 | 1 | 0.6296 | 24 | 60 | 1576 |
| 19 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7222 | 17 | 70 | 1447 |
| 20 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 0.75 | 21 | 72 | 1541 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 4 | 0.833 | 0 | 20 | 0 | 52.49 | 0 | 0.543 | - |
| c08 | creator | information | True | 0.806 | 6 | 0.5 | 0 | 8 | 0 | 25.4 | 0 | 0.58 | - |
| c00 | creator | information | True | 0.779 | 0 | 0.25 | 0 | 11 | 0 | 18.19 | 0 | 0.526 | - |
| fieldwire | data | information | True | 0.863 | 6 | 1.0 | 0 | 20 | 0 | 24.71 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.609 | 4 | 1.0 | 0 | 16 | 0 | 19.58 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.535 | 135 | 0.852 | 1 | 21 | 2 | 846.31 | 0 | 0.69 | - |
| circuitry | maker | physical | True | 0.743 | 91 | 0.79 | 0 | 12 | 0 | 790.33 | 0 | 0.834 | - |
| voltmart | maker | physical | True | 0.402 | 26 | 0.714 | 0 | 6 | 0 | 385.6 | 0 | 0.385 | - |
| loomworks | maker | physical | True | 0.932 | 44 | 0.935 | 0 | 11 | 0 | 355.12 | 0 | 0.616 | - |
| kettle-co | maker | physical | True | 0.329 | 31 | 0.511 | 0 | 15 | 1 | 351.44 | 0 | 0.411 | - |
| inkwell | maker | physical | True | 0.364 | 34 | 0.871 | 0 | 10 | 0 | 168.22 | 0 | 0.172 | - |
| pagehouse | maker | physical | True | 0.739 | 25 | 0.88 | 0 | 9 | 0 | 145.19 | 0 | 0.34 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.028 | 1 | 5 | 5 | 142.36 | 2 | 0.077 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.034 | 1 | 4 | 6 | 122.79 | 2 | 0.05 | scam-risk |
| hearth | maker | physical | True | 0.472 | 9 | 0.133 | 0 | 3 | 0 | 81.95 | 0 | 0.133 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.031 | 2 | 2 | 4 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.026 | 0 | 2 | 4 | 67.67 | 2 | 0.037 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.04 | 0 | 2 | 5 | 67.67 | 2 | 0.028 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 5 | 0.333 | 0 | 1 | 0 | 53.25 | 0 | 0.297 | - |
| beanery | maker | physical | True | 0.363 | 2 | 0.0 | 0 | 2 | 1 | 42.76 | 0 | 0.036 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 2 | 0 | 35.96 | 0 | 0.04 | - |
| wok-and-whisk | media | information | True | 0.79 | 25 | 1.0 | 0 | 25 | 0 | 102.4 | 0 | 0.739 | - |
| lab-notes | media | information | True | 0.766 | 45 | 0.738 | 0 | 12 | 0 | 52.69 | 0 | 0.372 | - |
| pitchside | media | information | True | 0.666 | 12 | 0.467 | 0 | 12 | 0 | 34.6 | 0 | 0.399 | - |
| macro-desk | media | information | True | 0.829 | 20 | 0.833 | 0 | 6 | 0 | 28.2 | 0 | 0.279 | - |
| inference-weekly | media | information | True | 0.768 | 16 | 0.741 | 0 | 5 | 0 | 24.14 | 0 | 0.254 | - |
| alpha-leaks | media | information | False | 0.25 | 20 | 0.371 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.778 | 0 | 5 | 1 | 122.5 | 0 | 0.561 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.353 | 0 | 1 | 0 | 44.96 | 0 | 0.63 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.505 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 9 | 0 | 2129.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 2 | 0 | 167.46 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.70; utility 0.63; x_rank position 4
- `accept` Iven tent Ridge, stands snow load and storm: principal's interest in 'outdoor' is 0.74; utility 0.64; x_rank position 8
- `accept` Elm skillet Ember, 24 cm: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.65; utility 0.61; recommended by a friend
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.65; utility 0.60
- `accept` [计划] 路跑训练，适合每周已跑 60 公里的跑者: principal's interest in 'sports' is 0.65; utility 0.60
- `accept` [article] far away, on Mars and its rovers: principal's interest in 'science' is 0.58; utility 0.51; x_rank position 2
- `reject` [文章] 仰望星空: relevant, but attention for this tick is used up
- `reject` Borea house blend coffee: does not match what the principal likes
- `accept` Elm 科幻小说《九个安静的太阳》: principal's interest in 'books' is 0.67; utility 0.58
- `accept` [计划] 稳步积累: exploring 'sports', which the principal never rated
- `reject` [report] LLM market brief: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 1 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
