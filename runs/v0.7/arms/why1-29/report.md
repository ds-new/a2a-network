# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 41 | 675.53 |
| buyer-pull | 205 | 5359.22 |
| friend | 33 | 335.52 |
| reviewer | 4 | 128.5 |
| platform | 0 | 0 |

Sellers approached buyers 1945 times; 0.3197 of the answered proposals were let through; 47.4 proposals per deal that began with one.
Buyers went looking 1928 times (local search 1217, asked producers 383, asked friends 214, asked reviewers 45, broadcast 69 intents); 9.4 lookups per deal that began with one.
Persons' needs: 72 of 101 met (0.713), 0.639 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2652.75 |
| physical | maker -> person | 73 | 73 | 2330.22 |
| physical | maker -> reviewer | 22 | 22 | 869.22 |
| physical | reviewer -> person | 8 | 8 | 169.45 |
| information | media -> person | 92 | 92 | 350.94 |
| information | creator -> person | 30 | 30 | 77.81 |
| information | data -> media | 42 | 42 | 48.38 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 132, 'reviewer': 9, 'creator': 14}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 124.26 | 1 | 102.6 | 37 | 1 | 31.86 |
| pagehouse | maker | 10 | 159.77 | 2 | 165.6 | 37 | 2 | 44.17 |
| voltmart | maker | 10 | 639.65 | 1 | 323.4 | 45 | 1 | 171.85 |
| ridgeline | maker | 12 | 470.36 | 2 | 393.6 | 58 | 2 | 140.55 |
| loomworks | maker | 6 | 207.35 | 1 | 171.3 | 44 | 1 | 60.93 |
| hearth | maker | 13 | 281.63 | 2 | 231.45 | 54 | 2 | 67.18 |
| kettle-co | maker | 14 | 339.05 | 2 | 231.45 | 85 | 2 | 112.7 |
| inkwell | maker | 3 | 47.26 | 2 | 165.6 | 17 | 2 | 13.12 |
| circuitry | maker | 4 | 252.1 | 2 | 646.8 | 32 | 2 | 64.98 |
| summit-gear | maker | 4 | 188.88 | 1 | 220.95 | 6 | 1 | 56.88 |
| inference-weekly | media | 21 | 88.99 | 11 | 11.77 | 42 | 23 | - |
| macro-desk | media | 12 | 49.06 | 4 | 5.37 | 33 | 12 | - |
| lab-notes | media | 29 | 84.59 | 10 | 11.0 | 12 | 17 | - |
| pitchside | media | 5 | 15.8 | 6 | 7.18 | 1 | 14 | - |
| wok-and-whisk | media | 25 | 99.02 | 11 | 13.06 | 40 | 20 | - |
| bench-lab | reviewer | 3 | 48.62 | 10 | 443.77 | 0 | 68 | - |
| trail-tested | reviewer | 5 | 119.9 | 8 | 289.43 | 0 | 62 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 2 | 3.44 | 7 | 122.2 | 0 | 68 | - |
| c08 | creator | 19 | 56.09 | 8 | 234.98 | 10 | 92 | - |
| c16 | creator | 9 | 16.23 | 7 | 113.61 | 1 | 63 | - |

## Supply chain (derived demand)

- input_orders: 58
- goods_lots: 16
- goods_units: 240
- goods_spend: 2652.75
- datasets_bought: 42
- data_spend: 48.38
- mean_discount_off_list: 0.1676
- quotes_compared_per_order: 2.0
- production_blocked: 8
- production_blocked_makers: 2
- shortages_reported: 8
- input_needs_opened: 61
- orders_by_first_touch: {'buyer-pull': 58}
- makers_units_sold: 82
- makers_units_unsold: 175
- makers_unsold_at_cost: 4153.97
- makers_inputs_left: 139
- makers_markdowns: 318

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 443.77 | 10 | 0.038 | 45 | 1.46 | 1 | 18 | 0.572 |
| trail-tested | True | 8 | 289.43 | 8 | 0.041 | 40 | 3.81 | 3 | 17 | 0.577 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 3 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 22
- mean_true_quality_bought: 0.6165
- share_bought_with_test_results: 0.591
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 3
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6498.77 |
| deals_completed | 283 |
| deals_refunded | 30 |
| escrow_fees | 34.57 |
| deals_by_escrow | {'escrow-a': 241, 'escrow-b': 42} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 26.39 |
| platform_income | 0 |
| paid_out_to_bad_actors | 329.28 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1355 |
| needs_created | 104 |
| a2a_messages | 33068 |
| intents | 69 |
| forwards | 1330 |
| blocks | 25 |
| subscriptions | 227 |
| honest_proposals | 564 |
| honest_acceptance | 0.7629 |
| reputation_vs_quality_spearman | 0.655 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5022 | 0.6593 | 0.0503 | 4.5 | 0.696 | 0.0 | 7.67 | 38.03 |
| base skills only | 12 | 0.4822 | 0.6789 | 0.0754 | 5.31 | 0.727 | 0.0 | 9.25 | 14.35 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 307, 'off-topic': 32, 'duplicate': 26, 'attention-budget': 68, 'blocked': 7, 'too-expensive': 4, 'disliked-category': 1}; base skills only: {'unsafe': 193, 'not-shippable': 48, 'off-topic': 39, 'too-expensive': 16, 'disliked-category': 3, 'attention-budget': 93, 'duplicate': 16, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.917 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.717 | 56.6 |
| subscribers | 8 | 0.732 | 40.9 |
| private | 3 | 0.643 | 20.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2013 |
| 1 | 14 | 2 / 11 / 1 / 0 / 0 | 5 | 3 | 0 | 0.8571 | 29 | 60 | 1446 |
| 2 | 22 | 3 / 19 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 24 | 60 | 1529 |
| 3 | 12 | 3 / 8 / 1 / 0 / 0 | 2 | 5 | 0 | 0.7241 | 27 | 62 | 1408 |
| 4 | 19 | 2 / 16 / 1 / 0 / 0 | 6 | 4 | 0 | 0.7308 | 26 | 65 | 1602 |
| 5 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6207 | 17 | 62 | 1499 |
| 6 | 21 | 6 / 14 / 0 / 1 / 0 | 3 | 0 | 0 | 0.5957 | 41 | 63 | 1604 |
| 7 | 21 | 1 / 15 / 4 / 1 / 0 | 2 | 0 | 0 | 0.7826 | 39 | 64 | 1596 |
| 8 | 14 | 3 / 9 / 2 / 0 / 0 | 5 | 0 | 2 | 0.8333 | 37 | 64 | 1638 |
| 9 | 13 | 2 / 7 / 4 / 0 / 0 | 2 | 2 | 0 | 0.7083 | 38 | 60 | 1592 |
| 10 | 5 | 0 / 5 / 0 / 0 / 0 | 3 | 0 | 0 | 0.6667 | 31 | 60 | 1477 |
| 11 | 11 | 1 / 7 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7188 | 42 | 60 | 1515 |
| 12 | 14 | 4 / 9 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6818 | 44 | 66 | 1713 |
| 13 | 12 | 2 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 0.8125 | 26 | 62 | 1674 |
| 14 | 17 | 0 / 13 / 4 / 0 / 0 | 3 | 0 | 0 | 0.8276 | 17 | 66 | 1607 |
| 15 | 19 | 5 / 9 / 4 / 1 / 0 | 3 | 0 | 1 | 0.72 | 21 | 72 | 1606 |
| 16 | 11 | 0 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.8519 | 21 | 65 | 1584 |
| 17 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 2 | 0 | 0.7143 | 13 | 61 | 1463 |
| 18 | 11 | 2 / 7 / 1 / 1 / 0 | 1 | 0 | 0 | 0.85 | 23 | 67 | 1540 |
| 19 | 12 | 3 / 8 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9167 | 27 | 72 | 1475 |
| 20 | 7 | 0 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8333 | 17 | 74 | 1487 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 10 | 0.55 | 0 | 19 | 0 | 56.09 | 0 | 0.761 | - |
| c16 | creator | information | True | 0.829 | 1 | 0.375 | 0 | 9 | 0 | 16.23 | 0 | 0.524 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 2 | 0 | 3.44 | 0 | 0.448 | - |
| tickstream | data | information | True | 0.854 | 5 | 1.0 | 0 | 24 | 0 | 26.54 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 5 | 1.0 | 0 | 18 | 0 | 21.42 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 45 | 0.865 | 0 | 10 | 1 | 639.65 | 0 | 0.588 | - |
| ridgeline | maker | physical | True | 0.789 | 58 | 0.788 | 0 | 12 | 0 | 470.36 | 0 | 0.679 | - |
| kettle-co | maker | physical | True | 0.406 | 85 | 0.78 | 1 | 14 | 2 | 339.05 | 0 | 0.464 | - |
| hearth | maker | physical | True | 0.857 | 54 | 0.773 | 0 | 13 | 0 | 281.63 | 3 | 0.835 | - |
| circuitry | maker | physical | True | 0.737 | 32 | 0.692 | 0 | 4 | 0 | 252.1 | 4 | 0.497 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.034 | 1 | 7 | 6 | 229.76 | 2 | 0.087 | scam-risk |
| loomworks | maker | physical | True | 0.834 | 44 | 0.862 | 0 | 6 | 1 | 207.35 | 0 | 0.416 | - |
| summit-gear | maker | physical | True | 0.569 | 6 | 0.789 | 0 | 4 | 1 | 188.88 | 0 | 0.231 | - |
| pagehouse | maker | physical | True | 0.653 | 37 | 0.825 | 0 | 10 | 0 | 159.77 | 5 | 0.656 | - |
| beanery | maker | physical | True | 0.935 | 37 | 0.929 | 0 | 6 | 0 | 124.26 | 2 | 0.695 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 249 | 0.055 | 1 | 3 | 6 | 95.6 | 2 | 0.052 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.006 | 3 | 2 | 3 | 87.95 | 2 | 0.017 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 17 | 0.259 | 0 | 3 | 0 | 47.26 | 5 | 0.298 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.042 | 3 | 1 | 2 | 44.98 | 2 | 0.01 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 253 | 0.014 | 1 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 66 | 0.016 | 0 | 0 | 3 | 0 | 0 | 0.003 | - |
| wok-and-whisk | media | information | True | 0.631 | 40 | 0.852 | 0 | 25 | 0 | 99.02 | 0 | 0.704 | - |
| inference-weekly | media | information | True | 0.611 | 42 | 0.886 | 0 | 21 | 0 | 88.99 | 0 | 0.564 | - |
| lab-notes | media | information | True | 0.559 | 12 | 0.667 | 0 | 29 | 0 | 84.59 | 0 | 0.543 | - |
| macro-desk | media | information | True | 0.642 | 33 | 0.778 | 0 | 12 | 0 | 49.06 | 0 | 0.846 | - |
| pitchside | media | information | True | 0.888 | 1 | 0.0 | 0 | 5 | 0 | 15.8 | 0 | 0.196 | - |
| alpha-leaks | media | information | False | 0.25 | 36 | 0.173 | 2 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.571 | 0 | 5 | 0 | 119.9 | 0 | 0.82 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 3 | 0 | 48.62 | 0 | 0.866 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.491 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 3 | 0 | 965.34 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 7 | 0 | 891.63 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 4 | 0 | 526.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook, the US Federal Reserve: principal's interest in 'markets' is 0.72; utility 0.66
- `accept` Elm 招牌拼配咖啡，1000 克: principal's interest in 'coffee' is 0.74; utility 0.64
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.71; utility 0.62
- `accept` Lumen winter jacket Fjord: principal's interest in 'apparel' is 0.78; utility 0.67
- `accept` [recipe] festive cake, butter cream and six eggs: principal's interest in 'cooking' is 0.69; utility 0.64
- `reject` [article] far away, told for children: relevant, but attention for this tick is used up
- `accept` Marl 招牌拼配咖啡: principal's interest in 'coffee' is 0.58; utility 0.53; x_rank position 2
- `accept` Elm breakfast coffee: principal's interest in 'coffee' is 0.58; utility 0.47; x_rank position 5
- `accept` [文章] 遥远之处: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` Iven winter jacket Fjord, size S: principal's interest in 'apparel' is 0.82; utility 0.62
- `accept` Gale city parka Alder, black: principal's interest in 'apparel' is 0.82; utility 0.62
- `reject` Faro SF novel Nine Quiet Suns: relevant, but attention for this tick is used up
- `produce` coffee: 7 agents interested in coffee, 7 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.62 vs limit 16.09; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 86%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
