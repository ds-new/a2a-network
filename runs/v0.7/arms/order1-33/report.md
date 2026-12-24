# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 432.91 |
| buyer-pull | 195 | 5308.35 |
| friend | 34 | 456.72 |
| reviewer | 2 | 46.09 |
| platform | 0 | 0 |

Sellers approached buyers 2002 times; 0.3176 of the answered proposals were let through; 69.0 proposals per deal that began with one.
Buyers went looking 1733 times (local search 1128, asked producers 325, asked friends 178, asked reviewers 39, broadcast 63 intents); 8.9 lookups per deal that began with one.
Persons' needs: 71 of 89 met (0.798), 0.507 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2361.6 |
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> reviewer | 28 | 28 | 1019.15 |
| physical | reviewer -> person | 12 | 12 | 259.33 |
| information | media -> person | 45 | 45 | 193.57 |
| information | creator -> person | 52 | 52 | 122.92 |
| information | data -> media | 37 | 37 | 45.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 149, 'reviewer': 12, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 10 | 215.86 | 1 | 105.9 | 21 | 1 | 63.2 |
| pagehouse | maker | 4 | 62.16 | 1 | 87.15 | 29 | 1 | 13.76 |
| voltmart | maker | 8 | 560.28 | 1 | 345.6 | 34 | 1 | 176.16 |
| ridgeline | maker | 15 | 612.32 | 2 | 395.7 | 80 | 2 | 185.31 |
| loomworks | maker | 3 | 99.16 | 1 | 172.2 | 25 | 1 | 28.95 |
| hearth | maker | 18 | 431.01 | 2 | 239.85 | 116 | 2 | 121.36 |
| kettle-co | maker | 11 | 282.46 | 2 | 239.85 | 95 | 2 | 86.97 |
| inkwell | maker | 8 | 130.37 | 1 | 87.15 | 17 | 1 | 35.94 |
| circuitry | maker | 4 | 247.21 | 1 | 345.6 | 40 | 1 | 53.17 |
| summit-gear | maker | 7 | 307.24 | 1 | 223.5 | 35 | 1 | 85.54 |
| inference-weekly | media | 9 | 41.53 | 7 | 8.61 | 7 | 19 | - |
| macro-desk | media | 2 | 9.31 | 5 | 5.62 | 21 | 12 | - |
| lab-notes | media | 13 | 55.2 | 9 | 11.09 | 54 | 18 | - |
| pitchside | media | 11 | 47.66 | 8 | 9.82 | 45 | 20 | - |
| wok-and-whisk | media | 10 | 36.22 | 8 | 9.86 | 32 | 16 | - |
| bench-lab | reviewer | 6 | 120.09 | 10 | 376.73 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 137.43 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 15 | 27.27 | 6 | 82.94 | 0 | 50 | - |
| c08 | creator | 19 | 34.54 | 6 | 241.32 | 1 | 67 | - |
| c16 | creator | 18 | 57.15 | 6 | 83.06 | 0 | 40 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 37
- data_spend: 45.0
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 0
- shortages_reported: 25
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 50}
- makers_units_sold: 88
- makers_units_unsold: 128
- makers_unsold_at_cost: 3157.04
- makers_inputs_left: 135
- makers_markdowns: 268

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.73 | 10 | 0.024 | 39 | 0.62 | 1 | 21 | 0.611 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 37 | 0.45 | 1 | 13 | 0.567 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 2 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.5938
- share_bought_with_test_results: 0.708
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 2
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6244.07 |
| deals_completed | 260 |
| deals_refunded | 28 |
| escrow_fees | 34.25 |
| deals_by_escrow | {'escrow-a': 201, 'escrow-b': 59} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.29 |
| platform_income | 0 |
| paid_out_to_bad_actors | 108.46 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1384 |
| needs_created | 92 |
| a2a_messages | 32268 |
| intents | 63 |
| forwards | 1487 |
| blocks | 12 |
| subscriptions | 220 |
| honest_proposals | 662 |
| honest_acceptance | 0.7588 |
| reputation_vs_quality_spearman | 0.775 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.589 | 0.6857 | 0.0342 | 4.87 | 0.85 | 0.0 | 7.17 | 41.62 |
| base skills only | 12 | 0.5317 | 0.6579 | 0.0448 | 4.96 | 0.755 | 8.0 | 8.0 | 22.44 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 32, 'unsafe': 179, 'attention-budget': 180, 'too-expensive': 21, 'duplicate': 31, 'blocked': 5}; base skills only: {'off-topic': 24, 'not-shippable': 28, 'unsafe': 104, 'attention-budget': 36, 'duplicate': 19, 'too-expensive': 8, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.899 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.78 | 50.8 |
| subscribers | 8 | 0.8 | 34.8 |
| private | 3 | 0.846 | 19.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1973 |
| 1 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 6 | 0 | 1.0 | 24 | 61 | 1531 |
| 2 | 26 | 4 / 21 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7632 | 33 | 62 | 1730 |
| 3 | 27 | 3 / 23 / 1 / 0 / 0 | 9 | 6 | 1 | 0.8966 | 37 | 62 | 1774 |
| 4 | 24 | 3 / 20 / 1 / 0 / 0 | 5 | 3 | 1 | 0.7179 | 38 | 68 | 1752 |
| 5 | 16 | 1 / 13 / 2 / 0 / 0 | 2 | 2 | 0 | 0.4167 | 22 | 60 | 1664 |
| 6 | 13 | 2 / 8 / 3 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 30 | 60 | 1462 |
| 7 | 13 | 0 / 10 / 3 / 0 / 0 | 1 | 0 | 0 | 0.6905 | 36 | 68 | 1435 |
| 8 | 12 | 1 / 4 / 7 / 0 / 0 | 3 | 0 | 0 | 0.8077 | 43 | 64 | 1482 |
| 9 | 17 | 3 / 11 / 3 / 0 / 0 | 0 | 2 | 1 | 0.625 | 39 | 60 | 1542 |
| 10 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 3 | 0.8235 | 49 | 60 | 1421 |
| 11 | 10 | 1 / 6 / 3 / 0 / 0 | 0 | 0 | 2 | 0.6 | 26 | 60 | 1367 |
| 12 | 5 | 2 / 2 / 0 / 1 / 0 | 2 | 0 | 2 | 0.7273 | 37 | 66 | 1439 |
| 13 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 2 | 2 | 0.7778 | 39 | 60 | 1450 |
| 14 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 0 | 3 | 0.7143 | 30 | 60 | 1462 |
| 15 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7059 | 24 | 60 | 1368 |
| 16 | 13 | 0 / 11 / 1 / 1 / 0 | 3 | 0 | 2 | 0.8571 | 31 | 70 | 1567 |
| 17 | 12 | 1 / 10 / 1 / 0 / 0 | 0 | 1 | 2 | 0.8667 | 34 | 63 | 1599 |
| 18 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.84 | 36 | 60 | 1440 |
| 19 | 4 | 1 / 2 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8 | 22 | 70 | 1342 |
| 20 | 8 | 1 / 4 / 3 / 0 / 0 | 2 | 0 | 0 | 0.8421 | 30 | 72 | 1468 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.625 | 0 | 18 | 0 | 57.15 | 0 | 0.663 | - |
| c08 | creator | information | True | 0.744 | 1 | 0.75 | 0 | 19 | 0 | 34.54 | 0 | 0.625 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.444 | 0 | 15 | 0 | 27.27 | 0 | 0.584 | - |
| fieldwire | data | information | True | 0.928 | 5 | 1.0 | 0 | 19 | 0 | 22.62 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.603 | 5 | 1.0 | 0 | 18 | 0 | 22.01 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 80 | 0.725 | 0 | 15 | 0 | 612.32 | 0 | 0.957 | - |
| voltmart | maker | physical | True | 0.743 | 34 | 0.667 | 1 | 8 | 1 | 560.28 | 0 | 0.394 | - |
| hearth | maker | physical | True | 0.304 | 116 | 0.852 | 1 | 18 | 2 | 431.01 | 0 | 0.428 | - |
| summit-gear | maker | physical | True | 0.598 | 35 | 0.778 | 0 | 7 | 0 | 307.24 | 0 | 0.481 | - |
| kettle-co | maker | physical | True | 0.747 | 95 | 0.691 | 0 | 11 | 0 | 282.46 | 0 | 0.615 | - |
| circuitry | maker | physical | True | 0.566 | 40 | 0.65 | 0 | 4 | 0 | 247.21 | 0 | 0.325 | - |
| beanery | maker | physical | True | 0.501 | 21 | 0.696 | 0 | 10 | 0 | 215.86 | 0 | 0.322 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.02 | 0 | 4 | 5 | 130.47 | 2 | 0.031 | scam-risk |
| inkwell | maker | physical | True | 0.341 | 17 | 1.0 | 0 | 8 | 0 | 130.37 | 0 | 0.331 | - |
| loomworks | maker | physical | True | 0.725 | 25 | 0.444 | 0 | 3 | 0 | 99.16 | 0 | 0.303 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.059 | 1 | 3 | 4 | 90.23 | 2 | 0.06 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.054 | 0 | 3 | 4 | 90.23 | 2 | 0.036 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.021 | 1 | 2 | 5 | 67.67 | 2 | 0.017 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 29 | 0.933 | 0 | 4 | 0 | 62.16 | 0 | 0.414 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.008 | 1 | 1 | 5 | 22.56 | 2 | 0.007 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.003 | - |
| lab-notes | media | information | True | 0.904 | 54 | 0.8 | 0 | 13 | 0 | 55.2 | 0 | 0.56 | - |
| pitchside | media | information | True | 0.735 | 45 | 0.959 | 0 | 11 | 0 | 47.66 | 0 | 0.249 | - |
| inference-weekly | media | information | True | 0.899 | 7 | 0.636 | 0 | 9 | 0 | 41.53 | 0 | 0.378 | - |
| wok-and-whisk | media | information | True | 0.739 | 32 | 0.767 | 0 | 10 | 0 | 36.22 | 0 | 0.46 | - |
| macro-desk | media | information | True | 0.914 | 21 | 0.524 | 0 | 2 | 0 | 9.31 | 0 | 0.337 | - |
| alpha-leaks | media | information | False | 0.25 | 14 | 0.28 | 0 | 0 | 1 | 0 | 1 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.636 | 0 | 6 | 0 | 137.43 | 0 | 0.792 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 6 | 0 | 120.09 | 0 | 0.765 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.44 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Lumen dome tent Alta, 2.6 kg: principal's interest in 'outdoor' is 0.54; utility 0.51
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.81; utility 0.36; recommended by a friend
- `accept` Hollis dome tent Alta, 2.6 kg: principal's interest in 'outdoor' is 0.54; utility 0.24; recommended by a friend
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.80; utility 0.75
- `accept` [菜谱] 节日蛋糕: exploring 'cooking', which the principal never rated
- `reject` Nord lamp Dusk, with a 1.5 m power cord: relevant, but attention for this tick is used up
- `accept` [article] far away, for readers with a physics degree: principal's interest in 'science' is 0.90; utility 0.81; x_rank position 3
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.66; utility 0.63; recommended by a friend; x_rank position 1
- `reject` Juno table lamp Orbit: relevant, but attention for this tick is used up
- `reject` Juno table lamp Orbit: relevant, but attention for this tick is used up
- `reject` Nord lamp Dusk, with a 1.5 m power cord: relevant, but attention for this tick is used up
- `reject` Elm table lamp Orbit, dimmable: relevant, but attention for this tick is used up
- `produce` coffee: 6 agents interested in coffee, 5 not reached yet, 0 open intents, acceptance so far 59%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 83%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
