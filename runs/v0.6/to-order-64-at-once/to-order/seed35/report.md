# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 37 | 494.05 |
| buyer-pull | 222 | 5882.41 |
| friend | 16 | 194.19 |
| reviewer | 1 | 61.24 |
| platform | 0 | 0 |

Sellers approached buyers 1923 times; 0.3312 of the answered proposals were let through; 52.0 proposals per deal that began with one.
Buyers went looking 1859 times (local search 1199, asked producers 365, asked friends 172, asked reviewers 45, broadcast 78 intents); 8.4 lookups per deal that began with one.
Persons' needs: 91 of 105 met (0.867), 0.484 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2705.85 |
| physical | maker -> person | 68 | 68 | 2348.69 |
| physical | maker -> reviewer | 22 | 22 | 858.29 |
| physical | reviewer -> person | 9 | 9 | 246.49 |
| information | media -> person | 64 | 64 | 276.48 |
| information | creator -> person | 51 | 51 | 137.81 |
| information | data -> media | 47 | 47 | 58.28 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 179, 'reviewer': 6, 'creator': 18}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.76 | 1 | 102.75 | 2 | 1 | 11.96 |
| pagehouse | maker | 13 | 215.16 | 2 | 170.25 | 43 | 2 | 61.75 |
| voltmart | maker | 4 | 270.63 | 1 | 352.05 | 16 | 1 | 76.16 |
| ridgeline | maker | 20 | 776.34 | 2 | 402.9 | 101 | 2 | 205.53 |
| loomworks | maker | 4 | 135.14 | 1 | 175.35 | 34 | 1 | 37.95 |
| hearth | maker | 6 | 139.03 | 2 | 242.4 | 16 | 2 | 36.45 |
| kettle-co | maker | 8 | 196.99 | 2 | 242.4 | 43 | 2 | 61.13 |
| inkwell | maker | 7 | 113.83 | 1 | 86.1 | 54 | 1 | 31.71 |
| circuitry | maker | 14 | 905.1 | 2 | 704.1 | 91 | 2 | 243.87 |
| summit-gear | maker | 2 | 101.47 | 1 | 227.55 | 4 | 1 | 38.3 |
| inference-weekly | media | 7 | 35.29 | 7 | 9.59 | 11 | 13 | - |
| macro-desk | media | 10 | 42.78 | 7 | 7.8 | 32 | 17 | - |
| lab-notes | media | 12 | 52.88 | 16 | 19.77 | 44 | 33 | - |
| pitchside | media | 11 | 34.17 | 6 | 7.38 | 12 | 14 | - |
| wok-and-whisk | media | 24 | 109.74 | 11 | 13.74 | 42 | 40 | - |
| bench-lab | reviewer | 3 | 88.15 | 11 | 459.02 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 156.88 | 7 | 263.25 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 39 | - |
| c00 | creator | 12 | 20.23 | 7 | 106.8 | 0 | 72 | - |
| c08 | creator | 15 | 53.7 | 2 | 42.85 | 9 | 61 | - |
| c16 | creator | 24 | 62.06 | 7 | 162.65 | 5 | 56 | - |

## Supply chain (derived demand)

- input_orders: 62
- goods_lots: 15
- goods_units: 225
- goods_spend: 2705.85
- datasets_bought: 47
- data_spend: 58.28
- mean_discount_off_list: 0.186
- quotes_compared_per_order: 2.0
- production_blocked: 24
- production_blocked_makers: 0
- shortages_reported: 24
- input_needs_opened: 65
- orders_by_first_touch: {'buyer-pull': 62}
- makers_units_sold: 80
- makers_units_unsold: 133
- makers_unsold_at_cost: 3191.6
- makers_inputs_left: 168
- makers_markdowns: 286

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 459.02 | 11 | 0.048 | 43 | 0 | 0 | 20 | 0.577 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 44 | 3.06 | 1 | 17 | 0.576 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.5746
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 9
- bought_via_reviewer_endorsement: 1
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6631.89 |
| deals_completed | 276 |
| deals_refunded | 34 |
| escrow_fees | 35.69 |
| deals_by_escrow | {'escrow-a': 232, 'escrow-b': 44} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 6.91 |
| platform_income | 0 |
| paid_out_to_bad_actors | 153.68 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1307 |
| needs_created | 114 |
| a2a_messages | 33101 |
| intents | 78 |
| forwards | 1367 |
| blocks | 21 |
| subscriptions | 210 |
| honest_proposals | 568 |
| honest_acceptance | 0.7346 |
| reputation_vs_quality_spearman | 0.801 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4805 | 0.6227 | 0.0603 | 4.61 | 0.848 | 16.0 | 7.25 | 35.45 |
| base skills only | 12 | 0.4988 | 0.6686 | 0.0768 | 5.38 | 0.881 | 0.0 | 8.75 | 37.65 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 353, 'off-topic': 46, 'duplicate': 17, 'too-expensive': 23, 'attention-budget': 74, 'low-trust': 6}; base skills only: {'off-topic': 29, 'unsafe': 179, 'not-shippable': 24, 'too-expensive': 18, 'attention-budget': 85, 'blocked': 9, 'duplicate': 16}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.917 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.84 | 54.2 |
| subscribers | 8 | 0.974 | 36.9 |
| private | 3 | 0.688 | 23.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 0.75 | 2 | 60 | 2051 |
| 1 | 22 | 5 / 16 / 1 / 0 / 0 | 4 | 4 | 0 | 0.9211 | 31 | 60 | 1658 |
| 2 | 29 | 6 / 22 / 1 / 0 / 0 | 6 | 6 | 2 | 1.0 | 26 | 62 | 1761 |
| 3 | 24 | 1 / 20 / 3 / 0 / 0 | 6 | 5 | 1 | 0.9062 | 38 | 64 | 1811 |
| 4 | 26 | 2 / 24 / 0 / 0 / 0 | 5 | 2 | 1 | 0.8378 | 34 | 69 | 1720 |
| 5 | 16 | 2 / 14 / 0 / 0 / 0 | 5 | 3 | 0 | 0.7429 | 34 | 60 | 1642 |
| 6 | 16 | 1 / 13 / 2 / 0 / 0 | 5 | 0 | 1 | 0.5172 | 25 | 64 | 1566 |
| 7 | 9 | 0 / 8 / 1 / 0 / 0 | 1 | 0 | 2 | 0.7931 | 18 | 66 | 1459 |
| 8 | 16 | 2 / 13 / 1 / 0 / 0 | 4 | 0 | 1 | 0.6552 | 32 | 65 | 1596 |
| 9 | 8 | 1 / 5 / 2 / 0 / 0 | 1 | 0 | 1 | 0.6818 | 29 | 60 | 1432 |
| 10 | 6 | 2 / 4 / 0 / 0 / 0 | 1 | 0 | 2 | 0.9583 | 35 | 64 | 1440 |
| 11 | 9 | 2 / 5 / 1 / 1 / 0 | 2 | 0 | 3 | 0.7222 | 37 | 65 | 1421 |
| 12 | 15 | 4 / 11 / 0 / 0 / 0 | 5 | 0 | 2 | 0.6087 | 54 | 63 | 1658 |
| 13 | 16 | 3 / 13 / 0 / 0 / 0 | 4 | 0 | 1 | 0.6667 | 39 | 60 | 1551 |
| 14 | 8 | 3 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5 | 16 | 61 | 1387 |
| 15 | 6 | 2 / 4 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8182 | 20 | 71 | 1428 |
| 16 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 0 | 0.85 | 27 | 64 | 1515 |
| 17 | 10 | 0 / 9 / 1 / 0 / 0 | 4 | 2 | 1 | 0.6667 | 25 | 64 | 1601 |
| 18 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.5676 | 27 | 60 | 1492 |
| 19 | 8 | 0 / 8 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 10 | 70 | 1415 |
| 20 | 10 | 0 / 9 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8182 | 9 | 72 | 1497 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.521 | 5 | 0.857 | 0 | 24 | 0 | 62.06 | 0 | 0.613 | - |
| c08 | creator | information | True | 0.806 | 9 | 0.769 | 0 | 15 | 0 | 53.7 | 0 | 0.548 | - |
| c00 | creator | information | True | 0.779 | 0 | 0.4 | 0 | 12 | 0 | 20.23 | 0 | 0.55 | - |
| tickstream | data | information | True | 0.609 | 4 | 1.0 | 0 | 24 | 0 | 29.51 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 5 | 1.0 | 0 | 23 | 0 | 28.3 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 91 | 0.851 | 0 | 14 | 0 | 905.1 | 0 | 0.85 | - |
| ridgeline | maker | physical | True | 0.535 | 101 | 0.739 | 1 | 20 | 2 | 776.34 | 0 | 0.657 | - |
| voltmart | maker | physical | True | 0.402 | 16 | 0.8 | 1 | 4 | 1 | 270.63 | 0 | 0.207 | - |
| pagehouse | maker | physical | True | 0.739 | 43 | 0.875 | 0 | 13 | 1 | 215.16 | 0 | 0.475 | - |
| kettle-co | maker | physical | True | 0.329 | 43 | 0.344 | 1 | 8 | 4 | 196.99 | 0 | 0.181 | scam-risk |
| hearth | maker | physical | True | 0.472 | 16 | 0.722 | 0 | 6 | 1 | 139.03 | 0 | 0.179 | - |
| loomworks | maker | physical | True | 0.932 | 34 | 0.857 | 0 | 4 | 0 | 135.14 | 0 | 0.4 | - |
| inkwell | maker | physical | True | 0.364 | 54 | 0.853 | 0 | 7 | 0 | 113.83 | 0 | 0.309 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.013 | 1 | 4 | 6 | 112.72 | 2 | 0.049 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.014 | 0 | 3 | 4 | 111.42 | 2 | 0.061 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 4 | 0.25 | 0 | 2 | 0 | 101.47 | 0 | 0.377 | - |
| beanery | maker | physical | True | 0.363 | 2 | 0.0 | 0 | 2 | 0 | 42.76 | 0 | 0.118 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.019 | 5 | 1 | 8 | 22.56 | 2 | 0.008 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 256 | 0.027 | 2 | 1 | 3 | 22.56 | 2 | 0.009 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 17.57 | 0 | 0.001 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.0 | 2 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.79 | 42 | 0.983 | 0 | 24 | 0 | 109.74 | 0 | 0.683 | - |
| lab-notes | media | information | True | 0.766 | 44 | 0.65 | 0 | 12 | 0 | 52.88 | 0 | 0.342 | - |
| macro-desk | media | information | True | 0.829 | 32 | 0.865 | 0 | 10 | 0 | 42.78 | 0 | 0.381 | - |
| inference-weekly | media | information | True | 0.768 | 11 | 0.727 | 0 | 7 | 0 | 35.29 | 0 | 0.284 | - |
| pitchside | media | information | True | 0.666 | 12 | 0.733 | 0 | 11 | 0 | 34.17 | 0 | 0.344 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.632 | 0 | 0 | 1 | 0 | 0 | 0.007 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 6 | 0 | 156.88 | 0 | 0.788 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.0 | 0 | 3 | 1 | 88.15 | 0 | 0.312 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.407 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 8 | 0 | 1954.87 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 6 | 0 | 653.72 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 1 | 0 | 83.73 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Opal tent Ridge, for 4 persons: principal's interest in 'outdoor' is 0.75; utility 0.67
- `accept` [plan] road running: principal's interest in 'sports' is 0.68; utility 0.60
- `accept` Calla USB-C charger, plug type G: principal's interest in 'electronics' is 0.79; utility 0.57
- `accept` [plan] steady miles, advanced, not for beginners: principal's interest in 'sports' is 0.70; utility 0.66; recommended by a friend
- `accept` [计划] 路跑训练，16 周: principal's interest in 'sports' is 0.70; utility 0.66; recommended by a friend
- `accept` [计划] 路跑训练，入门级: principal's interest in 'sports' is 0.70; utility 0.66; recommended by a friend
- `reject` [攻略] 小长假: relevant, but attention for this tick is used up
- `reject` Dovre 固态硬盘 Falcon: relevant, but attention for this tick is used up
- `reject` Kite 科幻小说《盐轨道》，六部曲之一: relevant, but attention for this tick is used up
- `accept` Borea city parka Alder: principal's interest in 'apparel' is 0.73; utility 0.64
- `accept` Aster winter jacket Fjord, black: principal's interest in 'apparel' is 0.73; utility 0.64
- `accept` Kite 城市派克大衣 Alder，带帽子: principal's interest in 'apparel' is 0.73; utility 0.56
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.67, list 7.06 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
