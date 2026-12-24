# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 648.42 |
| buyer-pull | 198 | 6132.36 |
| friend | 26 | 391.83 |
| reviewer | 1 | 18.68 |
| platform | 0 | 0 |

Sellers approached buyers 1852 times; 0.2896 of the answered proposals were let through; 48.7 proposals per deal that began with one.
Buyers went looking 1796 times (local search 1156, asked producers 350, asked friends 184, asked reviewers 41, broadcast 65 intents); 9.1 lookups per deal that began with one.
Persons' needs: 71 of 96 met (0.74), 0.648 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 19 | 285 | 2991.6 |
| physical | maker -> person | 83 | 83 | 2598.9 |
| physical | maker -> reviewer | 25 | 25 | 996.62 |
| physical | reviewer -> person | 7 | 7 | 216.7 |
| information | media -> person | 67 | 67 | 256.49 |
| information | creator -> person | 25 | 25 | 84.83 |
| information | data -> media | 37 | 37 | 46.15 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 126, 'reviewer': 10, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 310.96 | 2 | 201.3 | 30 | 2 | 91.79 |
| pagehouse | maker | 2 | 36.23 | 1 | 87.6 | 5 | 1 | 12.03 |
| voltmart | maker | 3 | 194.23 | 1 | 353.85 | 8 | 1 | 49.14 |
| ridgeline | maker | 21 | 807.0 | 3 | 564.3 | 72 | 3 | 222.72 |
| loomworks | maker | 9 | 328.75 | 1 | 167.85 | 62 | 1 | 115.24 |
| hearth | maker | 9 | 188.08 | 4 | 471.15 | 61 | 4 | 44.14 |
| kettle-co | maker | 13 | 318.99 | 4 | 475.5 | 53 | 4 | 88.29 |
| inkwell | maker | 9 | 148.32 | 1 | 87.6 | 27 | 1 | 41.7 |
| circuitry | maker | 5 | 343.07 | 1 | 353.85 | 14 | 1 | 102.39 |
| summit-gear | maker | 12 | 545.5 | 1 | 228.6 | 35 | 1 | 166.06 |
| inference-weekly | media | 5 | 19.55 | 7 | 8.47 | 27 | 12 | - |
| macro-desk | media | 1 | 2.88 | 6 | 7.06 | 23 | 13 | - |
| lab-notes | media | 27 | 81.92 | 9 | 10.95 | 10 | 22 | - |
| pitchside | media | 5 | 17.67 | 5 | 6.59 | 8 | 20 | - |
| wok-and-whisk | media | 29 | 130.25 | 10 | 13.08 | 57 | 36 | - |
| bench-lab | reviewer | 3 | 93.19 | 10 | 362.53 | 0 | 65 | - |
| trail-tested | reviewer | 4 | 122.34 | 8 | 384.72 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 7 | 249.37 | 0 | 24 | - |
| c00 | creator | 3 | 10.39 | 7 | 58.18 | 0 | 70 | - |
| c08 | creator | 11 | 36.32 | 9 | 269.05 | 7 | 77 | - |
| c16 | creator | 11 | 35.8 | 7 | 132.41 | 0 | 48 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 19
- goods_units: 285
- goods_spend: 2991.6
- datasets_bought: 37
- data_spend: 46.15
- mean_discount_off_list: 0.1773
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 4
- shortages_reported: 17
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 98
- makers_units_unsold: 191
- makers_unsold_at_cost: 4218.07
- makers_inputs_left: 152
- makers_markdowns: 317

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 362.53 | 10 | 0.038 | 41 | 0.56 | 1 | 18 | 0.598 |
| trail-tested | True | 8 | 384.72 | 8 | 0.025 | 36 | 0.46 | 1 | 11 | 0.537 |
| deal-radar | False | 7 | 249.37 | 7 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.5237
- share_bought_with_test_results: 0.652
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 2
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 7191.29 |
| deals_completed | 263 |
| deals_refunded | 30 |
| escrow_fees | 40.42 |
| deals_by_escrow | {'escrow-a': 185, 'escrow-b': 78} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 18.65 |
| platform_income | 0 |
| paid_out_to_bad_actors | 90.68 |
| passed_between_bad_actors | 248.12 |
| money_conserved | True |
| offers_published | 1275 |
| needs_created | 104 |
| a2a_messages | 32163 |
| intents | 65 |
| forwards | 1030 |
| blocks | 15 |
| subscriptions | 198 |
| honest_proposals | 512 |
| honest_acceptance | 0.6995 |
| reputation_vs_quality_spearman | 0.628 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4491 | 0.6332 | 0.0461 | 4.39 | 0.815 | 0.0 | 7.5 | 20.37 |
| base skills only | 12 | 0.4541 | 0.6491 | 0.0432 | 4.96 | 0.643 | 0.0 | 7.67 | 18.94 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 242, 'attention-budget': 88, 'duplicate': 35, 'off-topic': 89, 'blocked': 9, 'too-expensive': 11}; base skills only: {'off-topic': 75, 'not-shippable': 60, 'unsafe': 133, 'attention-budget': 55, 'duplicate': 20, 'too-expensive': 14, 'disliked-category': 1, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.784 | 49.7 |
| subscribers | 8 | 0.714 | 35.9 |
| private | 3 | 0.6 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 1 | 0 | 0.6364 | 2 | 60 | 2068 |
| 1 | 17 | 0 / 15 / 2 / 0 / 0 | 5 | 4 | 0 | 0.8667 | 20 | 60 | 1510 |
| 2 | 21 | 3 / 18 / 0 / 0 / 0 | 8 | 6 | 0 | 1.0 | 26 | 61 | 1648 |
| 3 | 18 | 0 / 15 / 3 / 0 / 0 | 0 | 5 | 0 | 0.5926 | 16 | 62 | 1507 |
| 4 | 18 | 2 / 15 / 1 / 0 / 0 | 6 | 3 | 1 | 0.7143 | 32 | 67 | 1548 |
| 5 | 12 | 3 / 9 / 0 / 0 / 0 | 2 | 2 | 0 | 0.4444 | 20 | 60 | 1546 |
| 6 | 11 | 2 / 7 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6286 | 24 | 62 | 1415 |
| 7 | 15 | 4 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7857 | 27 | 64 | 1449 |
| 8 | 15 | 2 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7241 | 29 | 63 | 1572 |
| 9 | 14 | 2 / 9 / 3 / 0 / 0 | 3 | 0 | 0 | 0.9333 | 49 | 60 | 1500 |
| 10 | 15 | 1 / 12 / 2 / 0 / 0 | 1 | 0 | 0 | 0.9 | 43 | 60 | 1476 |
| 11 | 9 | 1 / 7 / 1 / 0 / 0 | 0 | 0 | 0 | 0.5588 | 29 | 63 | 1425 |
| 12 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6452 | 32 | 64 | 1431 |
| 13 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 2 | 2 | 0.5 | 23 | 60 | 1548 |
| 14 | 10 | 2 / 6 / 1 / 1 / 0 | 3 | 0 | 2 | 0.5143 | 26 | 60 | 1498 |
| 15 | 9 | 2 / 5 / 2 / 0 / 0 | 3 | 0 | 3 | 0.9524 | 20 | 60 | 1469 |
| 16 | 9 | 4 / 4 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9167 | 24 | 68 | 1512 |
| 17 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 2 | 2 | 0.7647 | 16 | 61 | 1578 |
| 18 | 9 | 1 / 8 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7143 | 18 | 64 | 1502 |
| 19 | 10 | 2 / 8 / 0 / 0 / 0 | 4 | 0 | 2 | 0.7143 | 18 | 70 | 1405 |
| 20 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.8667 | 18 | 68 | 1556 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 7 | 0.429 | 0 | 11 | 0 | 36.32 | 0 | 0.692 | - |
| c16 | creator | information | True | 0.636 | 0 | 0.0 | 0 | 11 | 0 | 35.8 | 0 | 0.529 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.0 | 0 | 3 | 0 | 10.39 | 0 | 0.346 | - |
| fieldwire | data | information | True | 0.86 | 7 | 1.0 | 0 | 19 | 0 | 24.0 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.743 | 6 | 1.0 | 0 | 18 | 0 | 21.78 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 72 | 0.735 | 1 | 21 | 1 | 807.0 | 0 | 0.875 | - |
| summit-gear | maker | physical | True | 0.402 | 35 | 0.824 | 2 | 12 | 3 | 545.5 | 0 | 0.39 | - |
| circuitry | maker | physical | True | 0.6 | 14 | 1.0 | 0 | 5 | 0 | 343.07 | 0 | 0.472 | - |
| loomworks | maker | physical | True | 0.461 | 62 | 0.714 | 0 | 9 | 0 | 328.75 | 0 | 0.684 | - |
| kettle-co | maker | physical | True | 0.815 | 53 | 0.633 | 0 | 13 | 0 | 318.99 | 7 | 0.819 | - |
| beanery | maker | physical | True | 0.34 | 30 | 0.75 | 1 | 15 | 1 | 310.96 | 1 | 0.512 | - |
| voltmart | maker | physical | True | 0.49 | 8 | 0.857 | 0 | 3 | 0 | 194.23 | 1 | 0.35 | - |
| hearth | maker | physical | True | 0.828 | 61 | 0.762 | 0 | 9 | 0 | 188.08 | 9 | 0.69 | - |
| inkwell | maker | physical | True | 0.89 | 27 | 0.85 | 0 | 9 | 0 | 148.32 | 1 | 0.614 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.035 | 0 | 3 | 5 | 112.78 | 2 | 0.04 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.014 | 3 | 2 | 4 | 67.67 | 2 | 0.018 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.0 | 0 | 2 | 4 | 67.67 | 2 | 0.031 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.018 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 5 | 0.5 | 0 | 2 | 0 | 36.23 | 2 | 0.205 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.007 | 2 | 1 | 3 | 22.56 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.016 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.614 | 57 | 0.877 | 0 | 29 | 0 | 130.25 | 0 | 0.72 | - |
| lab-notes | media | information | True | 0.687 | 10 | 0.636 | 0 | 27 | 0 | 81.92 | 0 | 0.489 | - |
| inference-weekly | media | information | True | 0.576 | 27 | 0.812 | 0 | 5 | 0 | 19.55 | 0 | 0.215 | - |
| pitchside | media | information | True | 0.551 | 8 | 1.0 | 0 | 5 | 0 | 17.67 | 0 | 0.3 | - |
| macro-desk | media | information | True | 0.714 | 23 | 0.354 | 0 | 1 | 0 | 2.88 | 0 | 0.14 | - |
| alpha-leaks | media | information | False | 0.25 | 23 | 0.096 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 1 | 122.34 | 0 | 0.581 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.533 | 0 | 3 | 0 | 93.19 | 0 | 0.827 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.451 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 10 | 0 | 1960.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 9 | 0 | 1016.09 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [test] Kite winter jacket Fjord: principal's interest in 'apparel' is 0.35; utility 0.29; x_rank position 4
- `reject` [test] Kite winter jacket Fjord: the same text in another offer
- `accept` Calla 城市派克大衣 Alder，L 码: principal's interest in 'apparel' is 0.35; utility 0.26; x_rank position 6
- `accept` Pike tent Ridge, 2.6 kg: principal's interest in 'outdoor' is 0.61; utility 0.55
- `accept` Aster 越野跑鞋 Kestrel，女款: principal's interest in 'outdoor' is 0.61; utility 0.51
- `accept` Pike tent Ridge, 3 season: principal's interest in 'outdoor' is 0.61; utility 0.51
- `accept` Marl tent Ridge: principal's interest in 'outdoor' is 0.79; utility 0.73; x_rank position 3
- `accept` Pike tent Ridge, 3 season: principal's interest in 'outdoor' is 0.79; utility 0.67; x_rank position 2
- `reject` [test] Gale table lamp Orbit, 6500 K: the same text in another offer
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.62; utility 0.58; recommended by a friend
- `accept` [report] LLM market brief, third quarter of 2026: principal's interest in 'ai' is 0.62; utility 0.57; recommended by a friend
- `reject` Aster 越野跑鞋 Kestrel，女款: relevant, but attention for this tick is used up
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 33.56; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 2 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
