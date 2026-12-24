# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 550.24 |
| buyer-pull | 189 | 4885.08 |
| friend | 27 | 166.22 |
| reviewer | 5 | 93.61 |
| platform | 0 | 0 |

Sellers approached buyers 1842 times; 0.2036 of the answered proposals were let through; 70.8 proposals per deal that began with one.
Buyers went looking 1269 times (local search 1101, asked producers 86, asked friends 7, asked reviewers 46, broadcast 29 intents); 6.7 lookups per deal that began with one.
Persons' needs: 59 of 90 met (0.656), 0.814 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2672.4 |
| physical | maker -> person | 65 | 65 | 1918.57 |
| physical | maker -> reviewer | 17 | 17 | 617.16 |
| physical | reviewer -> person | 4 | 4 | 103.18 |
| information | media -> person | 57 | 57 | 226.83 |
| information | creator -> person | 55 | 55 | 117.75 |
| information | data -> media | 32 | 32 | 39.26 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 22, 'reviewer': 1, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 121.31 | 1 | 100.95 | 27 | 1 | 28.91 |
| pagehouse | maker | 18 | 290.11 | 2 | 166.35 | 74 | 2 | 80.95 |
| voltmart | maker | 3 | 196.01 | 1 | 324.45 | 42 | 1 | 47.51 |
| ridgeline | maker | 12 | 412.78 | 3 | 546.6 | 51 | 3 | 104.75 |
| loomworks | maker | 6 | 213.53 | 2 | 327.6 | 49 | 2 | 70.19 |
| hearth | maker | 8 | 218.05 | 2 | 226.5 | 74 | 2 | 81.15 |
| kettle-co | maker | 9 | 221.96 | 3 | 352.95 | 62 | 3 | 60.61 |
| inkwell | maker | 5 | 86.05 | 1 | 83.55 | 45 | 1 | 25.55 |
| circuitry | maker | 4 | 304.37 | 1 | 324.45 | 42 | 1 | 106.37 |
| summit-gear | maker | 5 | 247.19 | 1 | 219 | 16 | 1 | 82.19 |
| inference-weekly | media | 9 | 27.94 | 8 | 9.6 | 0 | 14 | - |
| macro-desk | media | 16 | 59.95 | 5 | 6.65 | 5 | 5 | - |
| lab-notes | media | 8 | 38.65 | 7 | 8.64 | 4 | 14 | - |
| pitchside | media | 14 | 55.07 | 8 | 9.48 | 10 | 13 | - |
| wok-and-whisk | media | 10 | 40.57 | 4 | 4.89 | 6 | 17 | - |
| bench-lab | reviewer | 1 | 21.3 | 7 | 275.02 | 2 | 63 | - |
| trail-tested | reviewer | 3 | 81.3 | 10 | 342.14 | 4 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 9 | 27.19 | 8 | 183.99 | 0 | 50 | - |
| c08 | creator | 38 | 63.29 | 6 | 47.59 | 0 | 50 | - |
| c16 | creator | 8 | 25.07 | 12 | 84.36 | 0 | 48 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 17
- goods_units: 255
- goods_spend: 2672.4
- datasets_bought: 32
- data_spend: 39.26
- mean_discount_off_list: 0.1534
- quotes_compared_per_order: 2.0
- production_blocked: 7
- production_blocked_makers: 1
- shortages_reported: 7
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 81
- makers_units_unsold: 177
- makers_unsold_at_cost: 4261.96
- makers_inputs_left: 153
- makers_markdowns: 292

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 275.02 | 7 | 0.037 | 41 | 1.81 | 2 | 21 | 0.495 |
| trail-tested | True | 10 | 342.14 | 10 | 0.033 | 38 | 2.38 | 3 | 18 | 0.446 |
| deal-radar | False | 0 | 0 | 0 | - | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 13
- mean_true_quality_bought: 0.7147
- share_bought_with_test_results: 0.846
- refunded_need_purchases: 52
- bought_via_reviewer_endorsement: 5
- evidence_requests: 46

## Totals

| metric | value |
|---|---|
| gmv | 5695.15 |
| deals_completed | 247 |
| deals_refunded | 73 |
| escrow_fees | 31.48 |
| deals_by_escrow | {'escrow-a': 175, 'escrow-b': 72} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.17 |
| platform_income | 0 |
| paid_out_to_bad_actors | 204.03 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1235 |
| needs_created | 98 |
| a2a_messages | 30792 |
| intents | 29 |
| forwards | 1122 |
| blocks | 24 |
| subscriptions | 174 |
| honest_proposals | 519 |
| honest_acceptance | 0.5937 |
| reputation_vs_quality_spearman | 0.597 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5051 | 0.6593 | 0.044 | 4.33 | 0.712 | 0.0 | 8.42 | 36.31 |
| base skills only | 12 | 0.4901 | 0.682 | 0.0694 | 4.4 | 0.579 | 0.0 | 6.67 | 29.55 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 637, 'blocked': 7, 'too-expensive': 7, 'off-topic': 43, 'attention-budget': 26, 'low-trust': 20}; base skills only: {'unsafe': 514, 'not-shippable': 18, 'blocked': 3, 'attention-budget': 19, 'duplicate': 1, 'too-expensive': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.705 | 53.2 |
| subscribers | 8 | 0.622 | 29.0 |
| private | 3 | 0.556 | 17.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2025 |
| 1 | 19 | 3 / 15 / 0 / 1 / 0 | 1 | 4 | 0 | 1.0 | 33 | 60 | 1524 |
| 2 | 26 | 5 / 20 / 1 / 0 / 0 | 8 | 5 | 0 | 1.0 | 26 | 60 | 1723 |
| 3 | 18 | 3 / 14 / 1 / 0 / 0 | 4 | 5 | 0 | 0.5312 | 28 | 62 | 1520 |
| 4 | 16 | 0 / 15 / 1 / 0 / 0 | 4 | 2 | 0 | 0.5806 | 34 | 64 | 1619 |
| 5 | 15 | 1 / 12 / 1 / 1 / 0 | 3 | 1 | 0 | 0.56 | 34 | 60 | 1584 |
| 6 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.3793 | 30 | 62 | 1428 |
| 7 | 12 | 3 / 6 / 3 / 0 / 0 | 4 | 0 | 0 | 0.5417 | 34 | 64 | 1370 |
| 8 | 9 | 2 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.55 | 31 | 63 | 1441 |
| 9 | 8 | 0 / 5 / 2 / 1 / 0 | 1 | 0 | 0 | 0.5789 | 39 | 60 | 1347 |
| 10 | 8 | 0 / 6 / 2 / 0 / 0 | 0 | 0 | 1 | 0.5 | 36 | 60 | 1281 |
| 11 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5455 | 36 | 66 | 1363 |
| 12 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 0 | 0.5714 | 20 | 62 | 1459 |
| 13 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5294 | 23 | 60 | 1331 |
| 14 | 7 | 1 / 4 / 2 / 0 / 0 | 0 | 0 | 0 | 0.6 | 20 | 60 | 1263 |
| 15 | 16 | 1 / 12 / 3 / 0 / 0 | 3 | 0 | 0 | 0.5 | 18 | 72 | 1426 |
| 16 | 12 | 1 / 10 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7273 | 20 | 63 | 1529 |
| 17 | 9 | 0 / 6 / 2 / 1 / 0 | 2 | 0 | 0 | 0.75 | 17 | 60 | 1333 |
| 18 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 0.625 | 9 | 60 | 1286 |
| 19 | 10 | 0 / 8 / 1 / 1 / 0 | 2 | 0 | 2 | 0.3333 | 12 | 75 | 1354 |
| 20 | 13 | 1 / 12 / 0 / 0 / 0 | 3 | 0 | 1 | 0.5455 | 13 | 68 | 1586 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 0 | - | 0 | 38 | 0 | 63.29 | 0 | 0.793 | - |
| c00 | creator | information | True | 0.855 | 0 | - | 0 | 9 | 0 | 27.19 | 0 | 0.65 | - |
| c16 | creator | information | True | 0.51 | 0 | - | 0 | 8 | 0 | 25.07 | 0 | 0.529 | - |
| tickstream | data | information | True | 0.791 | 3 | 1.0 | 0 | 19 | 0 | 23.01 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 3 | 1.0 | 0 | 13 | 0 | 15.93 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.711 | 51 | 0.771 | 0 | 12 | 4 | 412.78 | 5 | 0.383 | - |
| circuitry | maker | physical | True | 0.32 | 42 | 0.242 | 0 | 4 | 4 | 304.37 | 0 | 0.124 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 74 | 0.98 | 0 | 18 | 6 | 290.11 | 0 | 0.496 | - |
| summit-gear | maker | physical | True | 0.75 | 16 | 0.615 | 0 | 5 | 2 | 247.19 | 0 | 0.149 | scam-risk |
| kettle-co | maker | physical | True | 0.871 | 62 | 0.537 | 1 | 9 | 4 | 221.96 | 5 | 0.336 | scam-risk |
| hearth | maker | physical | True | 0.796 | 74 | 0.283 | 0 | 8 | 4 | 218.05 | 0 | 0.333 | scam-risk |
| loomworks | maker | physical | True | 0.876 | 49 | 0.561 | 0 | 6 | 3 | 213.53 | 1 | 0.236 | scam-risk |
| voltmart | maker | physical | True | 0.742 | 42 | 0.25 | 0 | 3 | 4 | 196.01 | 0 | 0.107 | scam-risk |
| beanery | maker | physical | True | 0.943 | 27 | 0.812 | 0 | 6 | 1 | 121.31 | 0 | 0.486 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 0 | 2 | 5 | 90.09 | 2 | 0.034 | scam-risk |
| inkwell | maker | physical | True | 0.682 | 45 | 0.952 | 0 | 5 | 2 | 86.05 | 0 | 0.262 | - |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.028 | 4 | 1 | 6 | 45.11 | 2 | 0.004 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 2 | 3 | 45.05 | 0 | 0.001 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.021 | 3 | 1 | 8 | 22.56 | 2 | 0.002 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.021 | 3 | 0 | 6 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.0 | 0 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| macro-desk | media | information | True | 0.726 | 5 | 1.0 | 0 | 16 | 0 | 59.95 | 0 | 0.503 | - |
| pitchside | media | information | True | 0.584 | 10 | 1.0 | 0 | 14 | 0 | 55.07 | 0 | 0.481 | - |
| wok-and-whisk | media | information | True | 0.597 | 6 | 0.833 | 0 | 10 | 0 | 40.57 | 0 | 0.585 | - |
| lab-notes | media | information | True | 0.809 | 4 | 1.0 | 0 | 8 | 0 | 38.65 | 0 | 0.355 | - |
| inference-weekly | media | information | True | 0.556 | 0 | - | 0 | 9 | 0 | 27.94 | 0 | 0.279 | - |
| alpha-leaks | media | information | False | 0.25 | 2 | 0.5 | 1 | 0 | 4 | 0 | 0 | 0.007 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 4 | 0.333 | 0 | 3 | 2 | 81.3 | 0 | 0.15 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.0 | 0 | 1 | 2 | 21.3 | 0 | 0.087 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 10 | 0 | 1934.3 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 642.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Gale winter jacket Fjord, size S: principal's interest in 'apparel' is 0.52; utility 0.44
- `accept` Pike city parka Alder: principal's interest in 'apparel' is 0.52; utility 0.38
- `accept` Borea city parka Alder, large hood: principal's interest in 'apparel' is 0.52; utility 0.38
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.73; utility 0.68
- `accept` Pike city parka Alder: principal's interest in 'apparel' is 0.57; utility 0.38
- `accept` Borea city parka Alder, large hood: principal's interest in 'apparel' is 0.57; utility 0.38
- `accept` [article] looking up, on Mars and its rovers: principal's interest in 'science' is 0.66; utility 0.62; x_rank position 4
- `accept` Calla 冬季外套 Fjord，立领，无帽: principal's interest in 'apparel' is 0.33; utility 0.26; x_rank position 5
- `accept` [report] state of large models, raw data as CSV included: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` Aster SF novel Nine Quiet Suns: principal's interest in 'books' is 0.76; utility 0.65
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.60; utility 0.56
- `accept` [文章] 仰望星空，讲火星与火星车: principal's interest in 'science' is 0.51; utility 0.47
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 1 open intents, acceptance so far 70%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.70, list 6.86 vs limit 18.78; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 2 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
