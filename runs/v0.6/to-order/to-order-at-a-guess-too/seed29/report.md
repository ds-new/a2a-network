# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 43 | 728.19 |
| buyer-pull | 207 | 5541.53 |
| friend | 36 | 224.87 |
| reviewer | 2 | 46.15 |
| platform | 0 | 0 |

Sellers approached buyers 1954 times; 0.32 of the answered proposals were let through; 45.4 proposals per deal that began with one.
Buyers went looking 1729 times (local search 1155, asked producers 316, asked friends 150, asked reviewers 48, broadcast 60 intents); 8.4 lookups per deal that began with one.
Persons' needs: 83 of 102 met (0.814), 0.651 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2755.35 |
| physical | maker -> person | 73 | 73 | 2283.62 |
| physical | maker -> reviewer | 22 | 22 | 869.22 |
| physical | reviewer -> person | 6 | 6 | 133.01 |
| information | media -> person | 100 | 100 | 369.79 |
| information | creator -> person | 31 | 31 | 83.93 |
| information | data -> media | 39 | 39 | 45.82 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 115, 'reviewer': 9, 'creator': 15}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 123.63 | 1 | 102.6 | 37 | 1 | 35.91 |
| pagehouse | maker | 9 | 146.91 | 2 | 165.6 | 29 | 2 | 42.33 |
| voltmart | maker | 10 | 653.95 | 1 | 323.4 | 61 | 1 | 186.15 |
| ridgeline | maker | 12 | 474.22 | 2 | 393.6 | 66 | 2 | 145.39 |
| loomworks | maker | 6 | 206.22 | 1 | 171.3 | 41 | 1 | 61.88 |
| hearth | maker | 15 | 315.48 | 3 | 334.05 | 82 | 3 | 71.44 |
| kettle-co | maker | 16 | 389.56 | 2 | 231.45 | 86 | 2 | 122.77 |
| inkwell | maker | 2 | 35.81 | 2 | 165.6 | 24 | 2 | 11.61 |
| circuitry | maker | 3 | 209.25 | 2 | 646.8 | 26 | 2 | 66.19 |
| summit-gear | maker | 5 | 219.61 | 1 | 220.95 | 16 | 1 | 64.42 |
| inference-weekly | media | 26 | 105.05 | 9 | 9.63 | 16 | 19 | - |
| macro-desk | media | 12 | 47.26 | 7 | 9.41 | 48 | 13 | - |
| lab-notes | media | 31 | 89.85 | 7 | 7.79 | 9 | 14 | - |
| pitchside | media | 8 | 24.95 | 6 | 7.18 | 1 | 11 | - |
| wok-and-whisk | media | 23 | 91.66 | 10 | 11.81 | 41 | 22 | - |
| bench-lab | reviewer | 2 | 28.6 | 10 | 443.77 | 0 | 65 | - |
| trail-tested | reviewer | 4 | 103.7 | 8 | 289.43 | 0 | 62 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 40 | - |
| c00 | creator | 2 | 3.44 | 10 | 128.17 | 0 | 63 | - |
| c08 | creator | 23 | 67.12 | 7 | 194.46 | 10 | 60 | - |
| c16 | creator | 6 | 10.82 | 8 | 111.71 | 1 | 54 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 17
- goods_units: 255
- goods_spend: 2755.35
- datasets_bought: 39
- data_spend: 45.82
- mean_discount_off_list: 0.1682
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 3
- shortages_reported: 15
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 84
- makers_units_unsold: 189
- makers_unsold_at_cost: 4368.49
- makers_inputs_left: 138
- makers_markdowns: 351

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 443.77 | 10 | 0.038 | 48 | 1.97 | 2 | 18 | 0.536 |
| trail-tested | True | 8 | 289.43 | 8 | 0.041 | 42 | 0 | 0 | 17 | 0.553 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 4 | 0 | 0 | 0 | 0.107 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.5983
- share_bought_with_test_results: 0.733
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 2
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 6540.74 |
| deals_completed | 288 |
| deals_refunded | 28 |
| escrow_fees | 34.44 |
| deals_by_escrow | {'escrow-a': 248, 'escrow-b': 40} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.32 |
| platform_income | 0 |
| paid_out_to_bad_actors | 222.16 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1419 |
| needs_created | 107 |
| a2a_messages | 32400 |
| intents | 60 |
| forwards | 1316 |
| blocks | 22 |
| subscriptions | 221 |
| honest_proposals | 603 |
| honest_acceptance | 0.74 |
| reputation_vs_quality_spearman | 0.695 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5021 | 0.683 | 0.0551 | 4.61 | 0.784 | 0.0 | 8.5 | 35.08 |
| base skills only | 12 | 0.4879 | 0.6669 | 0.0669 | 5.34 | 0.843 | 0.0 | 9.0 | 19.93 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 339, 'off-topic': 50, 'duplicate': 23, 'attention-budget': 86, 'disliked-category': 2, 'blocked': 6, 'too-expensive': 7}; base skills only: {'unsafe': 179, 'not-shippable': 49, 'off-topic': 51, 'too-expensive': 13, 'blocked': 9, 'disliked-category': 5, 'attention-budget': 73, 'duplicate': 11}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.927 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.812 | 58.2 |
| subscribers | 8 | 0.833 | 38.1 |
| private | 3 | 0.75 | 26.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2013 |
| 1 | 14 | 2 / 11 / 1 / 0 / 0 | 5 | 3 | 0 | 0.8571 | 29 | 60 | 1446 |
| 2 | 22 | 3 / 19 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 24 | 60 | 1529 |
| 3 | 13 | 3 / 9 / 1 / 0 / 0 | 2 | 5 | 0 | 0.7333 | 28 | 62 | 1439 |
| 4 | 21 | 3 / 16 / 2 / 0 / 0 | 6 | 4 | 1 | 0.68 | 30 | 65 | 1611 |
| 5 | 17 | 3 / 9 / 5 / 0 / 0 | 3 | 2 | 0 | 0.5625 | 15 | 62 | 1530 |
| 6 | 14 | 3 / 9 / 2 / 0 / 0 | 2 | 0 | 1 | 0.5217 | 30 | 63 | 1501 |
| 7 | 8 | 0 / 6 / 1 / 1 / 0 | 0 | 0 | 0 | 0.5 | 23 | 67 | 1441 |
| 8 | 19 | 0 / 19 / 0 / 0 / 0 | 4 | 0 | 0 | 0.7742 | 33 | 65 | 1708 |
| 9 | 13 | 1 / 11 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7812 | 36 | 60 | 1494 |
| 10 | 16 | 3 / 9 / 4 / 0 / 0 | 3 | 0 | 1 | 0.7381 | 40 | 61 | 1571 |
| 11 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7037 | 30 | 62 | 1416 |
| 12 | 7 | 2 / 5 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8 | 29 | 61 | 1408 |
| 13 | 20 | 2 / 13 / 5 / 0 / 0 | 2 | 2 | 0 | 0.7727 | 38 | 66 | 1673 |
| 14 | 21 | 4 / 13 / 4 / 0 / 0 | 3 | 0 | 3 | 0.9091 | 45 | 62 | 1589 |
| 15 | 13 | 2 / 10 / 1 / 0 / 0 | 4 | 0 | 1 | 0.8421 | 50 | 60 | 1546 |
| 16 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6 | 23 | 70 | 1417 |
| 17 | 20 | 4 / 12 / 4 / 0 / 0 | 4 | 0 | 0 | 0.7188 | 35 | 60 | 1599 |
| 18 | 8 | 3 / 3 / 1 / 1 / 0 | 1 | 0 | 0 | 0.7391 | 32 | 62 | 1461 |
| 19 | 13 | 3 / 9 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7857 | 16 | 78 | 1528 |
| 20 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 0 | 0 | 0.8235 | 13 | 69 | 1480 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 10 | 0.667 | 0 | 23 | 0 | 67.12 | 0 | 0.738 | - |
| c16 | creator | information | True | 0.829 | 1 | 0.375 | 0 | 6 | 0 | 10.82 | 0 | 0.534 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 2 | 0 | 3.44 | 0 | 0.428 | - |
| tickstream | data | information | True | 0.854 | 4 | 1.0 | 0 | 21 | 0 | 23.92 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 5 | 1.0 | 0 | 18 | 0 | 21.51 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 61 | 0.865 | 1 | 10 | 1 | 653.95 | 0 | 0.561 | - |
| ridgeline | maker | physical | True | 0.789 | 66 | 0.76 | 0 | 12 | 1 | 474.22 | 0 | 0.631 | - |
| kettle-co | maker | physical | True | 0.406 | 86 | 0.859 | 1 | 16 | 1 | 389.56 | 0 | 0.565 | - |
| hearth | maker | physical | True | 0.857 | 82 | 0.719 | 0 | 15 | 0 | 315.48 | 5 | 0.862 | - |
| summit-gear | maker | physical | True | 0.569 | 16 | 0.565 | 0 | 5 | 0 | 219.61 | 0 | 0.32 | - |
| circuitry | maker | physical | True | 0.737 | 26 | 0.682 | 0 | 3 | 0 | 209.25 | 4 | 0.48 | - |
| loomworks | maker | physical | True | 0.834 | 41 | 0.759 | 0 | 6 | 0 | 206.22 | 0 | 0.566 | - |
| pagehouse | maker | physical | True | 0.653 | 29 | 0.793 | 0 | 9 | 0 | 146.91 | 5 | 0.589 | - |
| beanery | maker | physical | True | 0.935 | 37 | 0.923 | 0 | 6 | 0 | 123.63 | 2 | 0.709 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.028 | 1 | 4 | 6 | 112.72 | 2 | 0.065 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.059 | 4 | 3 | 9 | 108.14 | 2 | 0.028 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.006 | 3 | 2 | 2 | 87.95 | 2 | 0.01 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 24 | 0.452 | 0 | 2 | 0 | 35.81 | 5 | 0.318 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.047 | 3 | 1 | 4 | 22.56 | 2 | 0.01 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 1 | 0 | 22.49 | 0 | 0.004 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.021 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.611 | 16 | 0.556 | 0 | 26 | 0 | 105.05 | 0 | 0.474 | - |
| wok-and-whisk | media | information | True | 0.631 | 41 | 0.846 | 0 | 23 | 0 | 91.66 | 0 | 0.789 | - |
| lab-notes | media | information | True | 0.559 | 9 | 0.615 | 0 | 31 | 0 | 89.85 | 0 | 0.515 | - |
| macro-desk | media | information | True | 0.642 | 48 | 0.808 | 0 | 12 | 0 | 47.26 | 0 | 0.719 | - |
| pitchside | media | information | True | 0.888 | 1 | 0.25 | 0 | 8 | 0 | 24.95 | 0 | 0.17 | - |
| alpha-leaks | media | information | False | 0.25 | 16 | 0.278 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 4 | 0 | 103.7 | 0 | 0.764 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 2 | 0 | 28.6 | 0 | 0.878 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.482 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 3 | 0 | 965.34 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 7 | 0 | 891.63 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 5 | 0 | 628.21 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Aster dome tent Alta, for 1 person: principal's interest in 'outdoor' is 0.65; utility 0.58; x_rank position 3
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.68; utility 0.60; x_rank position 4
- `accept` [guide] a long weekend, Kyoto: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.71; utility 0.67; recommended by a friend
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.71; utility 0.66
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.71; utility 0.66
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.66; utility 0.62
- `accept` [note] central banks: principal's interest in 'markets' is 0.61; utility 0.57
- `reject` [note] central banks, 60 pages with an appendix: above the principal's price ceiling
- `accept` Pike winter jacket Fjord: principal's interest in 'apparel' is 0.75; utility 0.57
- `reject` [攻略] 五日步行，札幌: relevant, but attention for this tick is used up
- `reject` [note] central banks, 60 pages with an appendix: above the principal's price ceiling
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.62 vs limit 16.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 86%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
