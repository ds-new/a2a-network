# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 53 | 910.94 |
| buyer-pull | 188 | 5574.27 |
| friend | 17 | 275.62 |
| reviewer | 2 | 45.82 |
| platform | 0 | 0 |

Sellers approached buyers 1964 times; 0.334 of the answered proposals were let through; 37.1 proposals per deal that began with one.
Buyers went looking 1701 times (local search 1123, asked producers 320, asked friends 154, asked reviewers 45, broadcast 59 intents); 9.0 lookups per deal that began with one.
Persons' needs: 81 of 99 met (0.818), 0.543 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 79 | 79 | 2734.41 |
| physical | supplier -> maker | 15 | 225 | 2658.45 |
| physical | maker -> reviewer | 24 | 24 | 924.78 |
| physical | reviewer -> person | 6 | 6 | 98.73 |
| information | media -> person | 73 | 73 | 280.81 |
| information | creator -> person | 28 | 28 | 68.51 |
| information | data -> media | 35 | 35 | 40.96 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 120, 'reviewer': 6, 'creator': 13}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 97.02 | 1 | 102.6 | 41 | 1 | 21.58 |
| pagehouse | maker | 7 | 117.05 | 1 | 82.8 | 20 | 1 | 35.59 |
| voltmart | maker | 17 | 1078.11 | 2 | 646.8 | 89 | 2 | 291.01 |
| ridgeline | maker | 13 | 521.57 | 2 | 393.6 | 63 | 2 | 158.76 |
| loomworks | maker | 11 | 352.33 | 2 | 342.6 | 69 | 2 | 98.8 |
| hearth | maker | 11 | 237.77 | 2 | 231.45 | 76 | 2 | 61.12 |
| kettle-co | maker | 16 | 368.8 | 2 | 231.45 | 77 | 2 | 109.36 |
| inkwell | maker | 4 | 69.35 | 1 | 82.8 | 12 | 1 | 22.03 |
| circuitry | maker | 2 | 145.86 | 1 | 323.4 | 12 | 1 | 46.86 |
| summit-gear | maker | 5 | 220.03 | 1 | 220.95 | 29 | 1 | 58.3 |
| inference-weekly | media | 14 | 60.6 | 8 | 8.56 | 28 | 14 | - |
| macro-desk | media | 20 | 80.6 | 6 | 8.06 | 42 | 15 | - |
| lab-notes | media | 11 | 33.71 | 5 | 5.35 | 6 | 5 | - |
| pitchside | media | 5 | 15.8 | 6 | 7.18 | 0 | 13 | - |
| wok-and-whisk | media | 23 | 86.42 | 10 | 11.81 | 38 | 24 | - |
| bench-lab | reviewer | 2 | 30.27 | 9 | 390.42 | 0 | 67 | - |
| trail-tested | reviewer | 4 | 67.91 | 9 | 330.33 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 2 | 3.44 | 8 | 130.49 | 0 | 62 | - |
| c08 | creator | 14 | 41.56 | 8 | 218.36 | 8 | 76 | - |
| c16 | creator | 12 | 22.21 | 6 | 89.77 | 1 | 31 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 15
- goods_units: 225
- goods_spend: 2658.45
- datasets_bought: 35
- data_spend: 40.96
- mean_discount_off_list: 0.1681
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 51
- orders_by_first_touch: {'buyer-pull': 50}
- makers_units_sold: 91
- makers_units_unsold: 140
- makers_unsold_at_cost: 3521.64
- makers_inputs_left: 150
- makers_markdowns: 286

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 390.42 | 9 | 0.034 | 45 | 1.1 | 2 | 18 | 0.575 |
| trail-tested | True | 9 | 330.33 | 9 | 0.045 | 41 | 0 | 0 | 17 | 0.584 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.6149
- share_bought_with_test_results: 0.828
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 2
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6806.65 |
| deals_completed | 260 |
| deals_refunded | 29 |
| escrow_fees | 36.03 |
| deals_by_escrow | {'escrow-a': 225, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.89 |
| platform_income | 0 |
| paid_out_to_bad_actors | 223.66 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1369 |
| needs_created | 104 |
| a2a_messages | 31910 |
| intents | 59 |
| forwards | 1389 |
| blocks | 17 |
| subscriptions | 233 |
| honest_proposals | 618 |
| honest_acceptance | 0.7911 |
| reputation_vs_quality_spearman | 0.654 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5084 | 0.6872 | 0.0453 | 4.64 | 0.783 | 0.0 | 7.33 | 27.59 |
| base skills only | 12 | 0.4724 | 0.6808 | 0.0767 | 5.33 | 0.849 | 0.0 | 8.17 | 21.21 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 51, 'unsafe': 300, 'duplicate': 28, 'too-expensive': 7, 'attention-budget': 70, 'blocked': 3}; base skills only: {'unsafe': 197, 'duplicate': 25, 'off-topic': 45, 'not-shippable': 20, 'disliked-category': 5, 'attention-budget': 50, 'too-expensive': 20, 'low-trust': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.778 | 56.5 |
| subscribers | 8 | 0.878 | 41.8 |
| private | 3 | 0.769 | 22.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 1988 |
| 1 | 11 | 4 / 7 / 0 / 0 / 0 | 3 | 3 | 0 | 0.8649 | 28 | 60 | 1439 |
| 2 | 20 | 3 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 1.0 | 21 | 60 | 1491 |
| 3 | 29 | 8 / 18 / 3 / 0 / 0 | 6 | 5 | 0 | 0.8611 | 40 | 62 | 1676 |
| 4 | 15 | 2 / 13 / 0 / 0 / 0 | 4 | 3 | 1 | 0.8065 | 38 | 65 | 1525 |
| 5 | 18 | 2 / 13 / 3 / 0 / 0 | 4 | 3 | 0 | 0.5862 | 15 | 60 | 1654 |
| 6 | 12 | 5 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6 | 21 | 62 | 1439 |
| 7 | 11 | 1 / 8 / 1 / 1 / 0 | 1 | 0 | 0 | 0.6279 | 45 | 66 | 1485 |
| 8 | 10 | 2 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9333 | 45 | 64 | 1453 |
| 9 | 14 | 2 / 11 / 1 / 0 / 0 | 2 | 2 | 0 | 0.84 | 51 | 61 | 1586 |
| 10 | 12 | 2 / 10 / 0 / 0 / 0 | 2 | 0 | 0 | 0.619 | 34 | 62 | 1440 |
| 11 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7647 | 27 | 60 | 1413 |
| 12 | 9 | 3 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8421 | 32 | 61 | 1494 |
| 13 | 14 | 3 / 11 / 0 / 0 / 0 | 3 | 0 | 1 | 0.913 | 31 | 60 | 1496 |
| 14 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8095 | 40 | 61 | 1423 |
| 15 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.84 | 27 | 71 | 1451 |
| 16 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9091 | 18 | 63 | 1473 |
| 17 | 14 | 2 / 12 / 0 / 0 / 0 | 3 | 2 | 0 | 0.8485 | 32 | 62 | 1604 |
| 18 | 13 | 2 / 10 / 0 / 1 / 0 | 3 | 0 | 2 | 0.7692 | 27 | 63 | 1531 |
| 19 | 8 | 2 / 4 / 2 / 0 / 0 | 2 | 0 | 1 | 0.9412 | 18 | 68 | 1394 |
| 20 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7333 | 24 | 73 | 1455 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 8 | 0.625 | 0 | 14 | 0 | 41.56 | 0 | 0.586 | - |
| c16 | creator | information | True | 0.829 | 1 | 0.375 | 0 | 12 | 0 | 22.21 | 0 | 0.524 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 2 | 0 | 3.44 | 0 | 0.398 | - |
| fieldwire | data | information | True | 0.932 | 4 | 1.0 | 0 | 18 | 0 | 21.51 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.854 | 3 | 1.0 | 0 | 17 | 0 | 19.1 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 89 | 0.972 | 0 | 17 | 0 | 1078.11 | 0 | 0.708 | - |
| ridgeline | maker | physical | True | 0.789 | 63 | 0.714 | 0 | 13 | 0 | 521.57 | 0 | 0.719 | - |
| kettle-co | maker | physical | True | 0.406 | 77 | 0.711 | 0 | 16 | 0 | 368.8 | 0 | 0.637 | - |
| loomworks | maker | physical | True | 0.834 | 69 | 0.975 | 0 | 11 | 0 | 352.33 | 0 | 0.648 | - |
| hearth | maker | physical | True | 0.857 | 76 | 0.896 | 0 | 11 | 0 | 237.77 | 0 | 0.839 | - |
| summit-gear | maker | physical | True | 0.569 | 29 | 0.581 | 0 | 5 | 0 | 220.03 | 0 | 0.239 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.039 | 2 | 4 | 8 | 157.89 | 2 | 0.024 | scam-risk |
| circuitry | maker | physical | True | 0.737 | 12 | 1.0 | 0 | 2 | 0 | 145.86 | 0 | 0.378 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.066 | 0 | 4 | 5 | 132.31 | 1 | 0.067 | scam-risk |
| pagehouse | maker | physical | True | 0.653 | 20 | 0.8 | 0 | 7 | 0 | 117.05 | 0 | 0.531 | - |
| beanery | maker | physical | True | 0.935 | 41 | 0.75 | 0 | 5 | 0 | 97.02 | 0 | 0.593 | - |
| inkwell | maker | physical | True | 0.509 | 12 | 0.688 | 0 | 4 | 0 | 69.35 | 0 | 0.309 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.024 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 4 | 1 | 4 | 45.11 | 2 | 0.002 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.021 | 0 | 1 | 2 | 22.56 | 2 | 0.016 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.008 | - |
| wok-and-whisk | media | information | True | 0.631 | 38 | 0.872 | 0 | 23 | 0 | 86.42 | 0 | 0.735 | - |
| macro-desk | media | information | True | 0.642 | 42 | 0.886 | 0 | 20 | 0 | 80.6 | 0 | 0.752 | - |
| inference-weekly | media | information | True | 0.611 | 28 | 0.8 | 0 | 14 | 0 | 60.6 | 0 | 0.505 | - |
| lab-notes | media | information | True | 0.559 | 6 | 0.8 | 0 | 11 | 0 | 33.71 | 0 | 0.34 | - |
| pitchside | media | information | True | 0.888 | 0 | 0.0 | 0 | 5 | 0 | 15.8 | 0 | 0.118 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.111 | 2 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.3 | 0 | 4 | 0 | 67.91 | 0 | 0.721 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 2 | 0 | 30.27 | 0 | 0.817 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.452 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 3 | 0 | 965.34 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 6 | 0 | 897.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 4 | 0 | 526.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl trail runner Moss, EU 42: principal's interest in 'outdoor' is 0.66; utility 0.60; x_rank position 4
- `accept` [简报] 央行动向，两页: principal's interest in 'markets' is 0.73; utility 0.67; x_rank position 6
- `accept` Marl USB-C travel charger: exploring 'electronics', which the principal never rated (picked by x_rank)
- `accept` Nord 科幻小说《九个安静的太阳》: principal's interest in 'books' is 0.77; utility 0.70
- `accept` Borea SF novel Nine Quiet Suns: principal's interest in 'books' is 0.77; utility 0.70
- `reject` [recipe] layer cake, butter cream and six eggs: relevant, but attention for this tick is used up
- `accept` [简报] 央行动向，两页: principal's interest in 'markets' is 0.70; utility 0.64
- `accept` Opal breakfast coffee, whole beans: principal's interest in 'coffee' is 0.54; utility 0.48
- `accept` Opal breakfast coffee, whole beans: principal's interest in 'coffee' is 0.54; utility 0.48
- `accept` [test] Pike 煎锅 Ember: exploring 'home', which the principal never rated
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` [报告] 大模型现状: relevant, but attention for this tick is used up
- `produce` coffee: 8 agents interested in coffee, 3 not reached yet, 2 open intents, acceptance so far 61%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 6 not reached yet, 4 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 25.4 vs limit 68.65; also asking 1 other seller(s) for a price
