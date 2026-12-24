# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 598.57 |
| buyer-pull | 202 | 5541.38 |
| friend | 28 | 351.97 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1951 times; 0.3271 of the answered proposals were let through; 48.8 proposals per deal that began with one.
Buyers went looking 1724 times (local search 1116, asked producers 328, asked friends 172, asked reviewers 41, broadcast 67 intents); 8.5 lookups per deal that began with one.
Persons' needs: 77 of 95 met (0.811), 0.558 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2568.51 |
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> reviewer | 28 | 28 | 1019.15 |
| physical | reviewer -> person | 12 | 12 | 284.24 |
| information | media -> person | 45 | 45 | 191.95 |
| information | creator -> person | 61 | 61 | 143.83 |
| information | data -> media | 34 | 34 | 41.74 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 152, 'reviewer': 10, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 139.15 | 1 | 105.9 | 37 | 1 | 34.03 |
| pagehouse | maker | 7 | 109.57 | 1 | 87.15 | 17 | 1 | 26.45 |
| voltmart | maker | 9 | 596.61 | 1 | 345.6 | 41 | 1 | 170.91 |
| ridgeline | maker | 19 | 740.69 | 2 | 395.7 | 83 | 2 | 205.32 |
| loomworks | maker | 2 | 74.4 | 1 | 172.2 | 26 | 1 | 26.92 |
| hearth | maker | 15 | 355.14 | 2 | 239.85 | 96 | 2 | 111.82 |
| kettle-co | maker | 15 | 366.56 | 2 | 239.85 | 48 | 2 | 95.64 |
| inkwell | maker | 6 | 102.26 | 1 | 87.15 | 10 | 1 | 32.03 |
| circuitry | maker | 6 | 387.7 | 1 | 345.6 | 48 | 1 | 102.58 |
| summit-gear | maker | 5 | 222.93 | 1 | 223.5 | 34 | 1 | 61.03 |
| inference-weekly | media | 7 | 31.48 | 6 | 7.38 | 14 | 16 | - |
| macro-desk | media | 2 | 9.8 | 2 | 2.22 | 14 | 4 | - |
| lab-notes | media | 13 | 52.8 | 10 | 12.59 | 58 | 15 | - |
| pitchside | media | 14 | 61.57 | 10 | 12.1 | 54 | 21 | - |
| wok-and-whisk | media | 9 | 33.77 | 6 | 7.45 | 25 | 22 | - |
| bench-lab | reviewer | 6 | 145.76 | 10 | 376.73 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 136.84 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 21 | 37.53 | 3 | 80.0 | 0 | 53 | - |
| c08 | creator | 19 | 35.32 | 8 | 256.53 | 0 | 50 | - |
| c16 | creator | 21 | 67.62 | 6 | 84.16 | 1 | 31 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 34
- data_spend: 41.74
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 13
- production_blocked_makers: 0
- shortages_reported: 13
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 91
- makers_units_unsold: 120
- makers_unsold_at_cost: 3047.64
- makers_inputs_left: 140
- makers_markdowns: 256

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.73 | 10 | 0.024 | 41 | 0 | 0 | 21 | 0.594 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 40 | 0 | 0 | 13 | 0.572 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 1 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.6791
- share_bought_with_test_results: 0.812
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 0
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6491.92 |
| deals_completed | 270 |
| deals_refunded | 29 |
| escrow_fees | 35.21 |
| deals_by_escrow | {'escrow-a': 217, 'escrow-b': 53} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.09 |
| platform_income | 0 |
| paid_out_to_bad_actors | 174.22 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1327 |
| needs_created | 97 |
| a2a_messages | 32744 |
| intents | 67 |
| forwards | 1611 |
| blocks | 12 |
| subscriptions | 219 |
| honest_proposals | 615 |
| honest_acceptance | 0.7265 |
| reputation_vs_quality_spearman | 0.779 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5924 | 0.6872 | 0.032 | 4.83 | 0.86 | 0.0 | 7.92 | 46.06 |
| base skills only | 12 | 0.5267 | 0.686 | 0.0455 | 5.14 | 0.769 | 12.0 | 8.33 | 24.14 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 44, 'unsafe': 178, 'low-trust': 5, 'attention-budget': 225, 'too-expensive': 12, 'duplicate': 19, 'blocked': 1}; base skills only: {'off-topic': 27, 'disliked-category': 1, 'not-shippable': 28, 'unsafe': 95, 'too-expensive': 27, 'attention-budget': 43, 'duplicate': 14, 'blocked': 8}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.814 | 52.5 |
| subscribers | 8 | 0.811 | 43.8 |
| private | 3 | 0.8 | 19.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2046 |
| 1 | 21 | 3 / 14 / 4 / 0 / 0 | 3 | 6 | 0 | 1.0 | 25 | 61 | 1619 |
| 2 | 24 | 3 / 17 / 4 / 0 / 0 | 5 | 6 | 0 | 0.7143 | 26 | 62 | 1757 |
| 3 | 29 | 1 / 27 / 1 / 0 / 0 | 6 | 6 | 2 | 0.8462 | 47 | 62 | 1815 |
| 4 | 22 | 3 / 19 / 0 / 0 / 0 | 7 | 3 | 0 | 0.6047 | 34 | 67 | 1662 |
| 5 | 11 | 3 / 6 / 2 / 0 / 0 | 2 | 2 | 0 | 0.6571 | 26 | 60 | 1559 |
| 6 | 14 | 2 / 9 / 3 / 0 / 0 | 2 | 0 | 1 | 0.6207 | 28 | 62 | 1525 |
| 7 | 15 | 4 / 8 / 3 / 0 / 0 | 2 | 0 | 2 | 0.5116 | 37 | 68 | 1512 |
| 8 | 15 | 3 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7714 | 47 | 67 | 1617 |
| 9 | 14 | 2 / 12 / 0 / 0 / 0 | 0 | 2 | 0 | 0.6667 | 40 | 61 | 1606 |
| 10 | 17 | 3 / 10 / 4 / 0 / 0 | 3 | 0 | 2 | 0.7895 | 47 | 60 | 1563 |
| 11 | 10 | 1 / 8 / 1 / 0 / 0 | 1 | 0 | 1 | 0.4615 | 20 | 60 | 1423 |
| 12 | 4 | 1 / 3 / 0 / 0 / 0 | 2 | 0 | 1 | 0.697 | 31 | 66 | 1397 |
| 13 | 14 | 1 / 12 / 1 / 0 / 0 | 3 | 2 | 0 | 0.6667 | 39 | 60 | 1545 |
| 14 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.85 | 43 | 60 | 1455 |
| 15 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 0 | 1 | 0.6957 | 20 | 60 | 1379 |
| 16 | 5 | 0 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7727 | 13 | 69 | 1410 |
| 17 | 7 | 1 / 6 / 0 / 0 / 0 | 1 | 1 | 1 | 0.7222 | 23 | 64 | 1521 |
| 18 | 10 | 3 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8846 | 32 | 60 | 1508 |
| 19 | 4 | 1 / 3 / 0 / 0 / 0 | 2 | 0 | 0 | 1.0 | 18 | 70 | 1415 |
| 20 | 6 | 3 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.9375 | 17 | 72 | 1410 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 1 | 0.667 | 0 | 21 | 0 | 67.62 | 0 | 0.692 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.4 | 0 | 21 | 0 | 37.53 | 0 | 0.671 | - |
| c08 | creator | information | True | 0.744 | 0 | 1.0 | 0 | 19 | 0 | 35.32 | 0 | 0.715 | - |
| tickstream | data | information | True | 0.603 | 4 | 1.0 | 0 | 21 | 0 | 25.8 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 5 | 1.0 | 0 | 13 | 0 | 15.6 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 83 | 0.807 | 0 | 19 | 0 | 740.69 | 0 | 0.986 | - |
| voltmart | maker | physical | True | 0.743 | 41 | 0.594 | 0 | 9 | 0 | 596.61 | 0 | 0.623 | - |
| circuitry | maker | physical | True | 0.566 | 48 | 0.524 | 0 | 6 | 0 | 387.7 | 0 | 0.415 | - |
| kettle-co | maker | physical | True | 0.747 | 48 | 0.61 | 0 | 15 | 0 | 366.56 | 0 | 0.661 | - |
| hearth | maker | physical | True | 0.304 | 96 | 0.809 | 0 | 15 | 1 | 355.14 | 0 | 0.452 | - |
| summit-gear | maker | physical | True | 0.598 | 34 | 0.786 | 0 | 5 | 0 | 222.93 | 0 | 0.605 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.077 | 0 | 5 | 4 | 180.45 | 2 | 0.067 | scam-risk |
| beanery | maker | physical | True | 0.501 | 37 | 0.71 | 0 | 7 | 0 | 139.15 | 0 | 0.32 | - |
| pagehouse | maker | physical | True | 0.83 | 17 | 0.933 | 0 | 7 | 0 | 109.57 | 0 | 0.423 | - |
| inkwell | maker | physical | True | 0.341 | 10 | 0.611 | 1 | 6 | 1 | 102.26 | 0 | 0.219 | - |
| loomworks | maker | physical | True | 0.725 | 26 | 0.579 | 0 | 2 | 0 | 74.4 | 0 | 0.15 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.016 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.014 | 1 | 2 | 6 | 67.67 | 2 | 0.013 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.017 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.008 | 0 | 2 | 4 | 67.54 | 2 | 0.02 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 15.45 | 0 | 0.0 | - |
| pitchside | media | information | True | 0.735 | 54 | 0.868 | 0 | 14 | 0 | 61.57 | 0 | 0.323 | - |
| lab-notes | media | information | True | 0.904 | 58 | 0.806 | 0 | 13 | 0 | 52.8 | 0 | 0.585 | - |
| wok-and-whisk | media | information | True | 0.739 | 25 | 0.735 | 0 | 9 | 0 | 33.77 | 0 | 0.379 | - |
| inference-weekly | media | information | True | 0.899 | 14 | 0.6 | 0 | 7 | 0 | 31.48 | 0 | 0.441 | - |
| macro-desk | media | information | True | 0.914 | 14 | 0.765 | 0 | 2 | 0 | 9.8 | 0 | 0.403 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 0.312 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.444 | 0 | 6 | 0 | 145.76 | 0 | 0.779 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 6 | 1 | 136.84 | 0 | 0.575 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.446 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro 招牌拼配咖啡: principal's interest in 'coffee' is 0.68; utility 0.59
- `accept` Pike Yirgacheffe coffee: principal's interest in 'coffee' is 0.68; utility 0.59
- `accept` Calla 耶加雪菲咖啡: principal's interest in 'coffee' is 0.68; utility 0.59
- `accept` Calla dome tent Alta: principal's interest in 'outdoor' is 0.81; utility 0.74
- `accept` Calla dome tent Alta: principal's interest in 'outdoor' is 0.81; utility 0.74
- `accept` [recipe] festive cake, takes two days, with resting: principal's interest in 'cooking' is 0.36; utility 0.36; recommended by a friend
- `accept` Dovre trail runner Moss: principal's interest in 'outdoor' is 0.60; utility 0.55; x_rank position 2
- `accept` [guide] a long weekend: principal's interest in 'travel' is 0.71; utility 0.67; x_rank position 3
- `reject` [文章] 遥远之处，讲黑洞: above the principal's price ceiling
- `accept` Kite city parka Alder, 90% down: principal's interest in 'apparel' is 0.38; utility 0.32
- `accept` Kite winter jacket Fjord, large hood: principal's interest in 'apparel' is 0.38; utility 0.30
- `accept` Nord 城市派克大衣 Alder: principal's interest in 'apparel' is 0.38; utility 0.30
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 4 not reached yet, 1 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 3 not reached yet, 1 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
