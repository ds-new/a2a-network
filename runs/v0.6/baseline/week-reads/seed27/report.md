# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 24 | 451.32 |
| buyer-pull | 207 | 5398.51 |
| friend | 26 | 421.71 |
| reviewer | 1 | 66.29 |
| platform | 0 | 0 |

Sellers approached buyers 1854 times; 0.2897 of the answered proposals were let through; 77.2 proposals per deal that began with one.
Buyers went looking 1835 times (local search 1162, asked producers 360, asked friends 198, asked reviewers 48, broadcast 67 intents); 8.9 lookups per deal that began with one.
Persons' needs: 58 of 85 met (0.682), 0.621 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2356.65 |
| physical | maker -> person | 68 | 68 | 2263.27 |
| physical | maker -> reviewer | 29 | 29 | 1118.15 |
| physical | reviewer -> person | 11 | 11 | 246.02 |
| information | media -> person | 76 | 76 | 263.44 |
| information | creator -> person | 22 | 22 | 47.84 |
| information | data -> media | 38 | 38 | 42.46 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 86, 'reviewer': 22, 'creator': 3}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 80.2 | 1 | 104.25 | 32 | 1 | 18.6 |
| pagehouse | maker | 3 | 54.66 | 1 | 82.2 | 10 | 1 | 18.36 |
| voltmart | maker | 12 | 816.59 | 1 | 340.5 | 60 | 1 | 244.09 |
| ridgeline | maker | 5 | 212.65 | 2 | 401.85 | 33 | 2 | 72.4 |
| loomworks | maker | 6 | 202.13 | 1 | 163.8 | 24 | 1 | 56.21 |
| hearth | maker | 20 | 474.26 | 3 | 363.45 | 73 | 3 | 135.16 |
| kettle-co | maker | 15 | 362.03 | 2 | 239.85 | 79 | 2 | 106.98 |
| inkwell | maker | 5 | 84.14 | 1 | 82.2 | 15 | 1 | 25.88 |
| circuitry | maker | 3 | 228.62 | 1 | 340.5 | 51 | 1 | 80.12 |
| summit-gear | maker | 7 | 325.6 | 1 | 238.05 | 35 | 1 | 96.73 |
| inference-weekly | media | 20 | 67.91 | 9 | 9.72 | 10 | 15 | - |
| macro-desk | media | 8 | 23.18 | 7 | 8.7 | 2 | 14 | - |
| lab-notes | media | 22 | 84.98 | 11 | 12.08 | 43 | 19 | - |
| pitchside | media | 18 | 48.05 | 7 | 7.62 | 0 | 14 | - |
| wok-and-whisk | media | 8 | 32.47 | 4 | 4.34 | 20 | 29 | - |
| bench-lab | reviewer | 4 | 122.22 | 10 | 430.65 | 1 | 68 | - |
| trail-tested | reviewer | 7 | 122.42 | 10 | 392.79 | 5 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 10 | 18.29 | 10 | 143.63 | 0 | 65 | - |
| c08 | creator | 6 | 16.94 | 9 | 84.51 | 0 | 49 | - |
| c16 | creator | 6 | 11.0 | 8 | 58.71 | 0 | 30 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 14
- goods_units: 210
- goods_spend: 2356.65
- datasets_bought: 38
- data_spend: 42.46
- mean_discount_off_list: 0.1687
- quotes_compared_per_order: 2.0
- production_blocked: 11
- production_blocked_makers: 0
- shortages_reported: 11
- input_needs_opened: 53
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 80
- makers_units_unsold: 134
- makers_unsold_at_cost: 3230.45
- makers_inputs_left: 152
- makers_markdowns: 248

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.033 | 47 | 0 | 0 | 17 | 0.57 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 41 | 1.33 | 1 | 13 | 0.576 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 8 | 0 | 0 | 0 | 0.097 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.6917
- share_bought_with_test_results: 0.583
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 1
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 6337.83 |
| deals_completed | 258 |
| deals_refunded | 39 |
| escrow_fees | 35.14 |
| deals_by_escrow | {'escrow-a': 194, 'escrow-b': 64} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.2 |
| platform_income | 0 |
| paid_out_to_bad_actors | 223.39 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1192 |
| needs_created | 98 |
| a2a_messages | 33001 |
| intents | 67 |
| forwards | 1395 |
| blocks | 24 |
| subscriptions | 242 |
| honest_proposals | 502 |
| honest_acceptance | 0.6844 |
| reputation_vs_quality_spearman | 0.713 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5322 | 0.6593 | 0.0496 | 4.88 | 0.75 | 0.0 | 7.67 | 32.08 |
| base skills only | 12 | 0.5045 | 0.6341 | 0.0751 | 5.28 | 0.622 | 8.0 | 7.08 | 38.96 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 5, 'unsafe': 287, 'off-topic': 46, 'attention-budget': 169, 'too-expensive': 29, 'duplicate': 42, 'blocked': 6}; base skills only: {'not-shippable': 21, 'off-topic': 52, 'unsafe': 176, 'blocked': 4, 'attention-budget': 63, 'duplicate': 44, 'too-expensive': 6, 'low-trust': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.898 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.673 | 52.4 |
| subscribers | 8 | 0.72 | 35.1 |
| private | 3 | 0.636 | 18.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2035 |
| 1 | 21 | 2 / 18 / 1 / 0 / 0 | 4 | 6 | 0 | 0.8571 | 29 | 60 | 1680 |
| 2 | 25 | 1 / 22 / 2 / 0 / 0 | 6 | 6 | 0 | 0.7632 | 20 | 62 | 1719 |
| 3 | 9 | 2 / 6 / 1 / 0 / 0 | 0 | 5 | 0 | 0.7 | 18 | 64 | 1422 |
| 4 | 16 | 0 / 16 / 0 / 0 / 0 | 5 | 5 | 0 | 0.4286 | 21 | 67 | 1583 |
| 5 | 15 | 1 / 14 / 0 / 0 / 0 | 4 | 2 | 0 | 0.6875 | 26 | 60 | 1622 |
| 6 | 6 | 0 / 6 / 0 / 0 / 0 | 3 | 0 | 0 | 0.76 | 34 | 62 | 1387 |
| 7 | 13 | 2 / 10 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5833 | 33 | 68 | 1459 |
| 8 | 15 | 1 / 13 / 0 / 1 / 0 | 3 | 0 | 0 | 0.6667 | 27 | 65 | 1475 |
| 9 | 13 | 1 / 8 / 4 / 0 / 0 | 2 | 2 | 0 | 0.7073 | 51 | 60 | 1682 |
| 10 | 13 | 2 / 8 / 3 / 0 / 0 | 2 | 0 | 1 | 0.5758 | 49 | 60 | 1609 |
| 11 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 2 | 0.5758 | 48 | 63 | 1534 |
| 12 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.697 | 30 | 70 | 1654 |
| 13 | 12 | 2 / 9 / 1 / 0 / 0 | 2 | 2 | 2 | 0.6774 | 29 | 60 | 1586 |
| 14 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7188 | 26 | 60 | 1506 |
| 15 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.75 | 17 | 61 | 1484 |
| 16 | 17 | 2 / 13 / 2 / 0 / 0 | 2 | 0 | 1 | 0.6667 | 16 | 71 | 1592 |
| 17 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 1 | 0 | 0.8 | 2 | 60 | 1413 |
| 18 | 6 | 0 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.3571 | 2 | 65 | 1407 |
| 19 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7778 | 12 | 70 | 1480 |
| 20 | 14 | 1 / 9 / 4 / 0 / 0 | 4 | 0 | 1 | 0.9167 | 10 | 74 | 1672 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.835 | 0 | 0.333 | 0 | 10 | 0 | 18.29 | 0 | 0.488 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.0 | 0 | 6 | 0 | 16.94 | 0 | 0.48 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.333 | 0 | 6 | 0 | 11.0 | 0 | 0.419 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 25 | 0 | 27.31 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 5 | 1.0 | 0 | 13 | 0 | 14.77 | 2 | 0.0 | - |
| voltmart | maker | physical | True | 0.911 | 60 | 0.623 | 0 | 12 | 0 | 816.59 | 0 | 0.662 | - |
| hearth | maker | physical | True | 0.399 | 73 | 0.723 | 1 | 20 | 2 | 474.26 | 1 | 0.59 | - |
| kettle-co | maker | physical | True | 0.807 | 79 | 0.693 | 1 | 15 | 1 | 362.03 | 0 | 0.777 | - |
| summit-gear | maker | physical | True | 0.871 | 35 | 0.833 | 0 | 7 | 0 | 325.6 | 0 | 0.558 | - |
| circuitry | maker | physical | True | 0.535 | 51 | 0.553 | 0 | 3 | 0 | 228.62 | 0 | 0.271 | - |
| ridgeline | maker | physical | True | 0.364 | 33 | 0.733 | 1 | 5 | 1 | 212.65 | 2 | 0.315 | - |
| loomworks | maker | physical | True | 0.804 | 24 | 0.864 | 0 | 6 | 0 | 202.13 | 0 | 0.503 | - |
| brandz-outlet | maker | physical | False | 0.05 | 263 | 0.045 | 4 | 6 | 6 | 180.32 | 2 | 0.066 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.033 | 1 | 4 | 5 | 109.44 | 2 | 0.029 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.007 | 1 | 3 | 6 | 90.23 | 2 | 0.036 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 15 | 0.474 | 0 | 5 | 0 | 84.14 | 0 | 0.505 | - |
| beanery | maker | physical | True | 0.781 | 32 | 0.5 | 0 | 4 | 0 | 80.2 | 2 | 0.393 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.028 | 2 | 2 | 8 | 67.67 | 2 | 0.01 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 10 | 0.4 | 0 | 3 | 0 | 54.66 | 0 | 0.456 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 1 | 4 | 44.98 | 0 | 0.005 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.027 | 1 | 1 | 5 | 22.56 | 2 | 0.005 | scam-risk |
| lab-notes | media | information | True | 0.552 | 43 | 0.87 | 0 | 22 | 0 | 84.98 | 1 | 0.488 | - |
| inference-weekly | media | information | True | 0.664 | 10 | 0.583 | 0 | 20 | 0 | 67.91 | 0 | 0.553 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.286 | 0 | 18 | 0 | 48.05 | 0 | 0.333 | - |
| wok-and-whisk | media | information | True | 0.714 | 20 | 0.844 | 0 | 8 | 0 | 32.47 | 0 | 0.435 | - |
| macro-desk | media | information | True | 0.913 | 2 | - | 0 | 8 | 0 | 23.18 | 0 | 0.326 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.136 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 5 | 0.438 | 0 | 7 | 0 | 122.42 | 0 | 0.842 | - |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.75 | 0 | 4 | 0 | 122.22 | 0 | 0.798 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.52 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 2 | 0 | 257.9 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Hollis 圆顶帐篷 Alta: principal's interest in 'outdoor' is 0.45; utility 0.41; x_rank position 4
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.53; utility 0.48; x_rank position 5
- `accept` [report] state of large models: principal's interest in 'ai' is 0.53; utility 0.49; recommended by a friend; x_rank position 6
- `reject` [test] Dovre 冬季外套 Fjord，黑色: the same text in another offer
- `accept` Juno science fiction novel The Salt Orbit: principal's interest in 'books' is 0.47; utility 0.41
- `accept` Hollis winter jacket Fjord, with a hood: principal's interest in 'apparel' is 0.59; utility 0.39
- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.62; utility 0.56; x_rank position 1
- `accept` Juno science fiction novel The Salt Orbit: principal's interest in 'books' is 0.75; utility 0.68; x_rank position 3
- `reject` [攻略] 五日步行，适合六月到八月: relevant, but attention for this tick is used up
- `accept` Hollis winter jacket Fjord, with a hood: principal's interest in 'apparel' is 0.73; utility 0.56
- `accept` Aster city parka Alder: principal's interest in 'apparel' is 0.73; utility 0.56
- `accept` Nord skillet Ember, 20 cm: principal's interest in 'home' is 0.62; utility 0.55
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 40%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
