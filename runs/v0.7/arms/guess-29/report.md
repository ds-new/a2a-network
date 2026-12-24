# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 31 | 689.11 |
| buyer-pull | 202 | 5700.35 |
| friend | 26 | 265.51 |
| reviewer | 2 | 43.76 |
| platform | 0 | 0 |

Sellers approached buyers 2011 times; 0.3057 of the answered proposals were let through; 64.9 proposals per deal that began with one.
Buyers went looking 1904 times (local search 1198, asked producers 384, asked friends 205, asked reviewers 45, broadcast 72 intents); 9.4 lookups per deal that began with one.
Persons' needs: 76 of 100 met (0.76), 0.632 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2824.05 |
| physical | maker -> person | 77 | 77 | 2379.91 |
| physical | maker -> reviewer | 24 | 24 | 937.23 |
| physical | reviewer -> person | 8 | 8 | 169.26 |
| information | media -> person | 74 | 74 | 278.24 |
| information | creator -> person | 27 | 27 | 69.77 |
| information | data -> media | 34 | 34 | 40.27 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 94, 'reviewer': 7, 'creator': 17}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 174.59 | 1 | 102.6 | 42 | 1 | 40.67 |
| pagehouse | maker | 9 | 148.28 | 2 | 165.6 | 42 | 2 | 43.7 |
| voltmart | maker | 9 | 568.37 | 1 | 323.4 | 77 | 1 | 144.63 |
| ridgeline | maker | 11 | 466.89 | 2 | 393.6 | 76 | 2 | 158.84 |
| loomworks | maker | 10 | 320.11 | 2 | 342.6 | 55 | 2 | 80.93 |
| hearth | maker | 11 | 242.53 | 2 | 231.45 | 79 | 2 | 58.91 |
| kettle-co | maker | 16 | 383.53 | 2 | 231.45 | 96 | 2 | 120.94 |
| inkwell | maker | 6 | 88.21 | 2 | 165.6 | 31 | 2 | 19.93 |
| circuitry | maker | 3 | 198.92 | 2 | 646.8 | 19 | 2 | 55.86 |
| summit-gear | maker | 5 | 238.83 | 1 | 220.95 | 25 | 1 | 80.37 |
| inference-weekly | media | 16 | 67.3 | 7 | 7.49 | 14 | 19 | - |
| macro-desk | media | 12 | 53.04 | 6 | 8.06 | 35 | 16 | - |
| lab-notes | media | 22 | 62.79 | 7 | 8.23 | 8 | 18 | - |
| pitchside | media | 8 | 25.27 | 6 | 7.18 | 2 | 13 | - |
| wok-and-whisk | media | 16 | 62.36 | 8 | 9.31 | 34 | 39 | - |
| bench-lab | reviewer | 3 | 56.41 | 10 | 443.77 | 0 | 69 | - |
| trail-tested | reviewer | 5 | 111.96 | 8 | 289.43 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 0 | 0 | 8 | 135.77 | 0 | 88 | - |
| c08 | creator | 16 | 47.79 | 9 | 238.29 | 10 | 69 | - |
| c16 | creator | 11 | 19.78 | 8 | 119.55 | 1 | 55 | - |

## Supply chain (derived demand)

- input_orders: 51
- goods_lots: 17
- goods_units: 255
- goods_spend: 2824.05
- datasets_bought: 34
- data_spend: 40.27
- mean_discount_off_list: 0.1678
- quotes_compared_per_order: 2.0
- production_blocked: 32
- production_blocked_makers: 3
- shortages_reported: 32
- input_needs_opened: 55
- orders_by_first_touch: {'buyer-pull': 51}
- makers_units_sold: 89
- makers_units_unsold: 182
- makers_unsold_at_cost: 4214.22
- makers_inputs_left: 140
- makers_markdowns: 415

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 443.77 | 10 | 0.038 | 45 | 2.45 | 3 | 18 | 0.551 |
| trail-tested | True | 8 | 289.43 | 8 | 0.041 | 41 | 0 | 0 | 17 | 0.531 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 2 | 0 | 0 | 0 | 0.097 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6293
- share_bought_with_test_results: 0.68
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 3
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6698.73 |
| deals_completed | 261 |
| deals_refunded | 33 |
| escrow_fees | 35.11 |
| deals_by_escrow | {'escrow-a': 222, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.65 |
| platform_income | 0 |
| paid_out_to_bad_actors | 262.85 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1533 |
| needs_created | 104 |
| a2a_messages | 32701 |
| intents | 72 |
| forwards | 1286 |
| blocks | 23 |
| subscriptions | 224 |
| honest_proposals | 661 |
| honest_acceptance | 0.73 |
| reputation_vs_quality_spearman | 0.765 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5063 | 0.6655 | 0.0582 | 4.64 | 0.708 | 0.0 | 7.67 | 33.68 |
| base skills only | 12 | 0.4992 | 0.663 | 0.0643 | 5.37 | 0.808 | 0.0 | 7.83 | 21.68 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 329, 'off-topic': 67, 'duplicate': 30, 'attention-budget': 77, 'disliked-category': 2, 'too-expensive': 5, 'blocked': 1}; base skills only: {'unsafe': 171, 'not-shippable': 62, 'off-topic': 46, 'too-expensive': 10, 'blocked': 10, 'disliked-category': 3, 'attention-budget': 81, 'duplicate': 19}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.913 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.708 | 54.0 |
| subscribers | 8 | 0.829 | 37.6 |
| private | 3 | 0.727 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2013 |
| 1 | 14 | 2 / 11 / 1 / 0 / 0 | 5 | 3 | 0 | 0.8571 | 29 | 60 | 1446 |
| 2 | 22 | 3 / 19 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 24 | 60 | 1529 |
| 3 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 5 | 0 | 0.7333 | 28 | 62 | 1439 |
| 4 | 21 | 3 / 16 / 2 / 0 / 0 | 6 | 4 | 1 | 0.7083 | 30 | 65 | 1615 |
| 5 | 20 | 6 / 9 / 5 / 0 / 0 | 3 | 2 | 0 | 0.6176 | 15 | 62 | 1580 |
| 6 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5128 | 34 | 63 | 1482 |
| 7 | 11 | 1 / 8 / 1 / 1 / 0 | 0 | 0 | 0 | 0.5667 | 26 | 67 | 1550 |
| 8 | 15 | 0 / 14 / 1 / 0 / 0 | 5 | 0 | 0 | 0.7619 | 40 | 65 | 1610 |
| 9 | 20 | 3 / 15 / 2 / 0 / 0 | 1 | 2 | 0 | 0.8235 | 49 | 60 | 1696 |
| 10 | 4 | 0 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6176 | 40 | 60 | 1437 |
| 11 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8333 | 40 | 60 | 1416 |
| 12 | 13 | 1 / 11 / 1 / 0 / 0 | 4 | 0 | 3 | 0.8571 | 47 | 66 | 1623 |
| 13 | 17 | 0 / 14 / 3 / 0 / 0 | 2 | 0 | 2 | 0.75 | 41 | 62 | 1652 |
| 14 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 3 | 0.7805 | 56 | 63 | 1610 |
| 15 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8387 | 45 | 71 | 1540 |
| 16 | 14 | 0 / 13 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8889 | 32 | 64 | 1604 |
| 17 | 12 | 1 / 8 / 3 / 0 / 0 | 1 | 2 | 2 | 0.5 | 28 | 60 | 1634 |
| 18 | 10 | 2 / 6 / 1 / 1 / 0 | 2 | 0 | 1 | 0.5789 | 22 | 60 | 1481 |
| 19 | 9 | 0 / 9 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6429 | 9 | 70 | 1367 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 2 | 0 | 3 | 0.75 | 22 | 72 | 1377 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 10 | 0.667 | 0 | 16 | 0 | 47.79 | 0 | 0.771 | - |
| c16 | creator | information | True | 0.829 | 1 | 0.375 | 0 | 11 | 0 | 19.78 | 0 | 0.573 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.424 | - |
| fieldwire | data | information | True | 0.932 | 8 | 1.0 | 0 | 18 | 0 | 21.59 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.854 | 7 | 1.0 | 0 | 16 | 0 | 18.34 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 77 | 0.846 | 0 | 9 | 1 | 568.37 | 0 | 0.503 | - |
| ridgeline | maker | physical | True | 0.789 | 76 | 0.638 | 0 | 11 | 1 | 466.89 | 0 | 0.691 | - |
| kettle-co | maker | physical | True | 0.406 | 96 | 0.691 | 0 | 16 | 2 | 383.53 | 0 | 0.509 | - |
| loomworks | maker | physical | True | 0.834 | 55 | 0.881 | 0 | 10 | 0 | 320.11 | 0 | 0.706 | - |
| hearth | maker | physical | True | 0.857 | 79 | 0.805 | 0 | 11 | 0 | 242.53 | 1 | 0.766 | - |
| summit-gear | maker | physical | True | 0.569 | 25 | 0.444 | 0 | 5 | 0 | 238.83 | 0 | 0.352 | - |
| circuitry | maker | physical | True | 0.737 | 19 | 0.667 | 0 | 3 | 0 | 198.92 | 3 | 0.47 | - |
| beanery | maker | physical | True | 0.935 | 42 | 0.957 | 0 | 9 | 0 | 174.59 | 2 | 0.712 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.053 | 0 | 4 | 7 | 148.75 | 2 | 0.051 | scam-risk |
| pagehouse | maker | physical | True | 0.653 | 42 | 0.875 | 0 | 9 | 0 | 148.28 | 5 | 0.641 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.078 | 4 | 3 | 8 | 112.78 | 2 | 0.029 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.021 | 1 | 3 | 5 | 112.65 | 2 | 0.045 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 31 | 0.611 | 0 | 6 | 0 | 88.21 | 5 | 0.362 | - |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.006 | 3 | 2 | 2 | 87.95 | 2 | 0.004 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.014 | 1 | 0 | 2 | 0 | 2 | 0.002 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| inference-weekly | media | information | True | 0.611 | 14 | 0.667 | 0 | 16 | 0 | 67.3 | 0 | 0.469 | - |
| lab-notes | media | information | True | 0.559 | 8 | 0.5 | 0 | 22 | 0 | 62.79 | 0 | 0.374 | - |
| wok-and-whisk | media | information | True | 0.631 | 34 | 0.75 | 0 | 16 | 0 | 62.36 | 0 | 0.637 | - |
| macro-desk | media | information | True | 0.642 | 35 | 0.833 | 0 | 12 | 0 | 53.04 | 0 | 0.695 | - |
| pitchside | media | information | True | 0.888 | 2 | 0.0 | 0 | 8 | 0 | 25.27 | 0 | 0.172 | - |
| alpha-leaks | media | information | False | 0.25 | 18 | 0.222 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 5 | 0 | 111.96 | 0 | 0.811 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 3 | 0 | 56.41 | 0 | 0.9 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.509 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 8 | 0 | 1062.07 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 3 | 0 | 965.34 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 4 | 0 | 526.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Opal house blend coffee: principal's interest in 'coffee' is 0.74; utility 0.65
- `accept` Elm 招牌拼配咖啡，1000 克: principal's interest in 'coffee' is 0.74; utility 0.65
- `accept` Pike trail shoe Kestrel: principal's interest in 'outdoor' is 0.62; utility 0.56
- `reject` Elm 台灯 Orbit: does not match what the principal likes
- `reject` Faro lamp Dusk, with a 1.5 m power cord: does not match what the principal likes
- `reject` Aster frying pan Hearth, for gas and electric, not for induction: does not match what the principal likes
- `reject` Aster SF novel Nine Quiet Suns: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `accept` Dovre 招牌拼配咖啡，瑞士水处理，去除 99.9% 咖啡因: principal's interest in 'coffee' is 0.53; utility 0.49
- `accept` Elm 招牌拼配咖啡，1000 克: principal's interest in 'coffee' is 0.53; utility 0.44
- `accept` [article] looking up: principal's interest in 'science' is 0.72; utility 0.67
- `accept` [文章] 仰望星空，讲黑洞: principal's interest in 'science' is 0.72; utility 0.65
- `reject` [test] Gale winter jacket Fjord: the same text in another offer
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 1 open intents, acceptance so far 87%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.62 vs limit 16.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 86%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
