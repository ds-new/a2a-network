# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 39 | 865.17 |
| buyer-pull | 199 | 5187.99 |
| friend | 27 | 292.48 |
| reviewer | 4 | 121.1 |
| platform | 0 | 0 |

Sellers approached buyers 1897 times; 0.3029 of the answered proposals were let through; 48.6 proposals per deal that began with one.
Buyers went looking 1525 times (local search 1092, asked producers 252, asked friends 88, asked reviewers 40, broadcast 53 intents); 7.7 lookups per deal that began with one.
Persons' needs: 73 of 82 met (0.89), 0.589 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 84 | 84 | 2729.44 |
| physical | supplier -> maker | 14 | 210 | 2260.5 |
| physical | maker -> reviewer | 22 | 22 | 827.64 |
| physical | reviewer -> person | 10 | 10 | 251.21 |
| information | media -> person | 68 | 68 | 280.89 |
| information | creator -> person | 37 | 37 | 75.29 |
| information | data -> media | 34 | 34 | 41.77 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 78, 'reviewer': 11, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 81.68 | 1 | 100.95 | 37 | 1 | 21.75 |
| pagehouse | maker | 13 | 228.86 | 1 | 82.8 | 52 | 1 | 78.04 |
| voltmart | maker | 6 | 373.66 | 1 | 324.45 | 36 | 1 | 92.77 |
| ridgeline | maker | 7 | 246.81 | 2 | 382.8 | 34 | 2 | 73.05 |
| loomworks | maker | 7 | 241.11 | 1 | 163.8 | 21 | 1 | 80.76 |
| hearth | maker | 22 | 532.09 | 3 | 352.5 | 113 | 3 | 161.34 |
| kettle-co | maker | 8 | 190.2 | 2 | 226.95 | 66 | 2 | 49.85 |
| inkwell | maker | 9 | 144.56 | 1 | 82.8 | 60 | 1 | 38.9 |
| circuitry | maker | 11 | 707.45 | 1 | 324.45 | 50 | 1 | 195.17 |
| summit-gear | maker | 10 | 477.33 | 1 | 219 | 11 | 1 | 160.93 |
| inference-weekly | media | 12 | 38.76 | 8 | 9.6 | 1 | 14 | - |
| macro-desk | media | 22 | 87.48 | 8 | 10.64 | 15 | 15 | - |
| lab-notes | media | 10 | 46.56 | 8 | 9.7 | 23 | 23 | - |
| pitchside | media | 10 | 36.95 | 4 | 4.72 | 4 | 9 | - |
| wok-and-whisk | media | 14 | 62.02 | 6 | 7.11 | 18 | 36 | - |
| bench-lab | reviewer | 4 | 94.83 | 7 | 275.02 | 0 | 63 | - |
| trail-tested | reviewer | 6 | 154.86 | 11 | 416.6 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 40 | - |
| c00 | creator | 7 | 21.01 | 7 | 122.44 | 0 | 85 | - |
| c08 | creator | 28 | 46.42 | 7 | 137.7 | 1 | 72 | - |
| c16 | creator | 2 | 6.42 | 10 | 89.9 | 1 | 53 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 14
- goods_units: 210
- goods_spend: 2260.5
- datasets_bought: 34
- data_spend: 41.77
- mean_discount_off_list: 0.1532
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 0
- shortages_reported: 22
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 97
- makers_units_unsold: 126
- makers_unsold_at_cost: 3036.73
- makers_inputs_left: 143
- makers_markdowns: 257

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 275.02 | 7 | 0.037 | 36 | 0.71 | 1 | 21 | 0.648 |
| trail-tested | True | 11 | 416.6 | 11 | 0.031 | 39 | 1.95 | 3 | 18 | 0.67 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 4 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.7197
- share_bought_with_test_results: 0.697
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 4
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6466.74 |
| deals_completed | 269 |
| deals_refunded | 28 |
| escrow_fees | 36.4 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 87} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.37 |
| platform_income | 0 |
| paid_out_to_bad_actors | 173.02 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1251 |
| needs_created | 91 |
| a2a_messages | 32198 |
| intents | 53 |
| forwards | 1365 |
| blocks | 16 |
| subscriptions | 211 |
| honest_proposals | 554 |
| honest_acceptance | 0.7124 |
| reputation_vs_quality_spearman | 0.703 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5094 | 0.6507 | 0.0393 | 5.04 | 0.917 | 0.0 | 8.92 | 41.42 |
| base skills only | 12 | 0.5053 | 0.6718 | 0.0593 | 4.88 | 0.853 | 0.0 | 7.67 | 44.72 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 195, 'off-topic': 42, 'blocked': 7, 'attention-budget': 143, 'too-expensive': 26, 'duplicate': 17}; base skills only: {'unsafe': 208, 'not-shippable': 33, 'off-topic': 23, 'attention-budget': 62, 'too-expensive': 16, 'duplicate': 21}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.93 | 54.4 |
| subscribers | 8 | 0.853 | 33.8 |
| private | 3 | 0.8 | 16.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2000 |
| 1 | 16 | 3 / 11 / 1 / 1 / 0 | 1 | 4 | 0 | 0.9615 | 33 | 61 | 1482 |
| 2 | 28 | 8 / 19 / 1 / 0 / 0 | 8 | 5 | 0 | 0.8125 | 27 | 60 | 1792 |
| 3 | 21 | 1 / 20 / 0 / 0 / 0 | 5 | 6 | 2 | 0.6571 | 41 | 62 | 1652 |
| 4 | 30 | 2 / 24 / 2 / 2 / 0 | 5 | 2 | 2 | 0.4894 | 32 | 67 | 1753 |
| 5 | 25 | 3 / 19 / 3 / 0 / 0 | 6 | 3 | 0 | 0.6667 | 30 | 62 | 1725 |
| 6 | 8 | 2 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5833 | 17 | 66 | 1409 |
| 7 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5714 | 38 | 66 | 1408 |
| 8 | 17 | 4 / 10 / 3 / 0 / 0 | 2 | 0 | 1 | 0.6765 | 27 | 66 | 1560 |
| 9 | 7 | 0 / 5 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8095 | 27 | 63 | 1377 |
| 10 | 16 | 4 / 8 / 4 / 0 / 0 | 1 | 0 | 1 | 0.8182 | 47 | 61 | 1520 |
| 11 | 10 | 3 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6842 | 29 | 62 | 1344 |
| 12 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.4643 | 28 | 61 | 1434 |
| 13 | 13 | 0 / 11 / 1 / 1 / 0 | 2 | 2 | 2 | 0.6471 | 22 | 60 | 1523 |
| 14 | 6 | 2 / 3 / 1 / 0 / 0 | 2 | 0 | 2 | 0.8095 | 35 | 60 | 1445 |
| 15 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9048 | 23 | 60 | 1496 |
| 16 | 9 | 0 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 13 | 68 | 1429 |
| 17 | 8 | 1 / 4 / 3 / 0 / 0 | 0 | 0 | 1 | 0.8889 | 21 | 60 | 1398 |
| 18 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.75 | 18 | 62 | 1362 |
| 19 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8 | 24 | 75 | 1539 |
| 20 | 11 | 0 / 11 / 0 / 0 / 0 | 3 | 0 | 4 | 0.7647 | 16 | 71 | 1550 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.583 | 0 | 28 | 0 | 46.42 | 0 | 0.827 | - |
| c00 | creator | information | True | 0.855 | 0 | 0.4 | 0 | 7 | 0 | 21.01 | 0 | 0.555 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.636 | 0 | 2 | 0 | 6.42 | 0 | 0.364 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 17 | 0 | 20.79 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 7 | 1.0 | 0 | 17 | 0 | 20.64 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 50 | 0.614 | 0 | 11 | 1 | 707.45 | 0 | 0.604 | - |
| hearth | maker | physical | True | 0.796 | 113 | 0.821 | 0 | 22 | 0 | 532.09 | 0 | 0.928 | - |
| summit-gear | maker | physical | True | 0.75 | 11 | 0.8 | 0 | 10 | 0 | 477.33 | 0 | 0.313 | - |
| voltmart | maker | physical | True | 0.742 | 36 | 0.639 | 0 | 6 | 1 | 373.66 | 0 | 0.52 | - |
| ridgeline | maker | physical | True | 0.711 | 34 | 0.433 | 1 | 7 | 2 | 246.81 | 0 | 0.306 | - |
| loomworks | maker | physical | True | 0.876 | 21 | 0.619 | 0 | 7 | 0 | 241.11 | 0 | 0.567 | - |
| pagehouse | maker | physical | True | 0.77 | 52 | 0.868 | 0 | 13 | 0 | 228.86 | 0 | 0.686 | - |
| kettle-co | maker | physical | True | 0.871 | 66 | 0.75 | 0 | 8 | 0 | 190.2 | 0 | 0.656 | - |
| inkwell | maker | physical | True | 0.682 | 60 | 0.95 | 0 | 9 | 0 | 144.56 | 0 | 0.5 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.027 | 1 | 3 | 6 | 104.37 | 2 | 0.06 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.04 | 4 | 2 | 4 | 90.09 | 2 | 0.022 | scam-risk |
| beanery | maker | physical | True | 0.943 | 37 | 0.679 | 0 | 4 | 0 | 81.68 | 0 | 0.373 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.015 | 2 | 1 | 2 | 22.56 | 2 | 0.012 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 1 | 1 | 2 | 22.56 | 2 | 0.013 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.004 | - |
| macro-desk | media | information | True | 0.726 | 15 | 0.783 | 0 | 22 | 0 | 87.48 | 0 | 0.635 | - |
| wok-and-whisk | media | information | True | 0.597 | 18 | 0.75 | 0 | 14 | 0 | 62.02 | 0 | 0.545 | - |
| lab-notes | media | information | True | 0.809 | 23 | 0.75 | 0 | 10 | 0 | 46.56 | 0 | 0.483 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.5 | 0 | 12 | 0 | 38.76 | 0 | 0.194 | - |
| pitchside | media | information | True | 0.584 | 4 | 0.417 | 0 | 10 | 0 | 36.95 | 0 | 0.44 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.176 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.538 | 0 | 6 | 1 | 154.86 | 0 | 0.604 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.4 | 0 | 4 | 0 | 94.83 | 0 | 0.74 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.483 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1608.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 4 | 0 | 476.11 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 2 | 0 | 164.78 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [菜谱] 节日蛋糕，不含坚果: principal's interest in 'cooking' is 0.40; utility 0.37; x_rank position 4
- `accept` Juno science fiction novel The Salt Orbit: principal's interest in 'books' is 0.31; utility 0.27; x_rank position 3
- `accept` Gale office keyboard: principal's interest in 'electronics' is 0.53; utility 0.39; x_rank position 5
- `accept` [plan] steady miles, beginner: principal's interest in 'sports' is 0.72; utility 0.67
- `accept` Faro city parka Alder: principal's interest in 'apparel' is 0.77; utility 0.59
- `accept` Dovre winter jacket Fjord, stand-up collar, no hood: principal's interest in 'apparel' is 0.77; utility 0.59
- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.77; utility 0.67; x_rank position 2
- `accept` Marl breakfast coffee: principal's interest in 'coffee' is 0.48; utility 0.46; recommended by a friend; x_rank position 0
- `accept` [菜谱] 节日蛋糕，不含坚果: principal's interest in 'cooking' is 0.77; utility 0.72; x_rank position 3
- `accept` Kite 早餐咖啡，脱咖啡因: principal's interest in 'coffee' is 0.56; utility 0.45
- `accept` Borea USB-C travel charger, three ports: principal's interest in 'electronics' is 0.33; utility 0.26; recommended by a friend
- `reject` [简报] 央行动向: above the principal's price ceiling
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 8 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 88%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 41%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
