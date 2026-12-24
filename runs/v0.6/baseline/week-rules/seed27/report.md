# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 22 | 442.32 |
| buyer-pull | 207 | 5034.9 |
| friend | 20 | 122.09 |
| reviewer | 2 | 62.91 |
| platform | 0 | 0 |

Sellers approached buyers 1804 times; 0.1951 of the answered proposals were let through; 82.0 proposals per deal that began with one.
Buyers went looking 1347 times (local search 1077, asked producers 143, asked friends 40, asked reviewers 48, broadcast 39 intents); 6.5 lookups per deal that began with one.
Persons' needs: 61 of 83 met (0.735), 0.689 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2227.05 |
| physical | maker -> person | 72 | 72 | 2185.61 |
| physical | maker -> reviewer | 19 | 19 | 731.27 |
| physical | reviewer -> person | 7 | 7 | 148.86 |
| information | media -> person | 69 | 69 | 247.4 |
| information | creator -> person | 40 | 40 | 87.5 |
| information | data -> media | 31 | 31 | 34.53 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 35, 'reviewer': 1, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 87.44 | 1 | 104.25 | 47 | 1 | 25.84 |
| pagehouse | maker | 9 | 150.91 | 1 | 82.2 | 16 | 1 | 46.49 |
| voltmart | maker | 1 | 81.79 | 1 | 340.5 | 31 | 1 | 32.29 |
| ridgeline | maker | 9 | 347.63 | 2 | 401.85 | 37 | 2 | 121.79 |
| loomworks | maker | 1 | 40.59 | 1 | 163.8 | 25 | 1 | 15.84 |
| hearth | maker | 16 | 386.36 | 2 | 233.85 | 65 | 2 | 114.33 |
| kettle-co | maker | 22 | 532.05 | 2 | 239.85 | 93 | 2 | 162.02 |
| inkwell | maker | 4 | 70.32 | 1 | 82.2 | 17 | 1 | 21.92 |
| circuitry | maker | 6 | 428.06 | 1 | 340.5 | 52 | 1 | 131.06 |
| summit-gear | maker | 11 | 482.42 | 1 | 238.05 | 24 | 1 | 125.81 |
| inference-weekly | media | 15 | 54.5 | 6 | 6.48 | 7 | 18 | - |
| macro-desk | media | 9 | 25.78 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 17 | 69.17 | 7 | 7.68 | 31 | 20 | - |
| pitchside | media | 15 | 39.71 | 7 | 7.62 | 0 | 14 | - |
| wok-and-whisk | media | 13 | 54.72 | 5 | 5.35 | 12 | 23 | - |
| bench-lab | reviewer | 3 | 83.67 | 10 | 419.23 | 9 | 64 | - |
| trail-tested | reviewer | 4 | 64.19 | 9 | 312.04 | 5 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 4 | 7.46 | 7 | 143.56 | 0 | 26 | - |
| c08 | creator | 11 | 31.54 | 8 | 66.27 | 0 | 34 | - |
| c16 | creator | 25 | 47.17 | 9 | 60.0 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 13
- goods_units: 195
- goods_spend: 2227.05
- datasets_bought: 31
- data_spend: 34.53
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 0
- shortages_reported: 14
- input_needs_opened: 45
- orders_by_first_touch: {'buyer-pull': 44}
- makers_units_sold: 85
- makers_units_unsold: 121
- makers_unsold_at_cost: 2841.02
- makers_inputs_left: 145
- makers_markdowns: 218

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 419.23 | 10 | 0.037 | 47 | 0 | 0 | 17 | 0.463 |
| trail-tested | True | 9 | 312.04 | 9 | 0.036 | 42 | 1.51 | 2 | 13 | 0.474 |
| deal-radar | False | 0 | 0 | 0 | - | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.5918
- share_bought_with_test_results: 0.542
- refunded_need_purchases: 62
- bought_via_reviewer_endorsement: 2
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 5662.22 |
| deals_completed | 251 |
| deals_refunded | 74 |
| escrow_fees | 31.26 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 69} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 7.18 |
| platform_income | 0 |
| paid_out_to_bad_actors | 289.8 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1099 |
| needs_created | 95 |
| a2a_messages | 31223 |
| intents | 39 |
| forwards | 1283 |
| blocks | 18 |
| subscriptions | 199 |
| honest_proposals | 478 |
| honest_acceptance | 0.6646 |
| reputation_vs_quality_spearman | 0.556 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5266 | 0.6686 | 0.0403 | 4.73 | 0.775 | 0.0 | 7.17 | 31.1 |
| base skills only | 12 | 0.4958 | 0.644 | 0.0768 | 4.55 | 0.698 | 0.0 | 8.5 | 23.64 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 435, 'off-topic': 43, 'attention-budget': 45, 'too-expensive': 8, 'low-trust': 1, 'blocked': 2}; base skills only: {'unsafe': 447, 'not-shippable': 5, 'attention-budget': 12, 'duplicate': 3, 'off-topic': 6, 'low-trust': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.755 | 46.5 |
| subscribers | 8 | 0.682 | 36.4 |
| private | 3 | 0.75 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2036 |
| 1 | 20 | 3 / 15 / 2 / 0 / 0 | 1 | 4 | 0 | 1.0 | 25 | 60 | 1554 |
| 2 | 21 | 1 / 20 / 0 / 0 / 0 | 7 | 6 | 0 | 1.0 | 19 | 60 | 1645 |
| 3 | 23 | 2 / 19 / 2 / 0 / 0 | 5 | 5 | 0 | 0.8 | 19 | 63 | 1691 |
| 4 | 13 | 1 / 10 / 2 / 0 / 0 | 0 | 4 | 0 | 0.3478 | 16 | 65 | 1531 |
| 5 | 13 | 1 / 11 / 1 / 0 / 0 | 5 | 0 | 0 | 0.7083 | 29 | 60 | 1477 |
| 6 | 11 | 0 / 9 / 2 / 0 / 0 | 3 | 0 | 0 | 0.4167 | 20 | 62 | 1330 |
| 7 | 10 | 1 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.64 | 36 | 64 | 1357 |
| 8 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.3889 | 30 | 63 | 1443 |
| 9 | 17 | 2 / 11 / 4 / 0 / 0 | 2 | 0 | 0 | 0.7826 | 32 | 60 | 1510 |
| 10 | 16 | 2 / 12 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7619 | 35 | 60 | 1419 |
| 11 | 13 | 0 / 12 / 0 / 1 / 0 | 3 | 0 | 1 | 0.6538 | 36 | 66 | 1482 |
| 12 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6842 | 28 | 62 | 1521 |
| 13 | 14 | 1 / 10 / 3 / 0 / 0 | 1 | 0 | 3 | 0.5625 | 28 | 60 | 1514 |
| 14 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 3 | 0.5333 | 24 | 60 | 1400 |
| 15 | 3 | 1 / 2 / 0 / 0 / 0 | 1 | 0 | 2 | 0.6364 | 24 | 72 | 1360 |
| 16 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 3 | 0.8333 | 8 | 63 | 1371 |
| 17 | 15 | 0 / 14 / 1 / 0 / 0 | 3 | 0 | 2 | 1.0 | 1 | 60 | 1330 |
| 18 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7857 | 23 | 60 | 1380 |
| 19 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5882 | 22 | 75 | 1327 |
| 20 | 10 | 1 / 8 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8571 | 21 | 63 | 1545 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 25 | 0 | 47.17 | 0 | 0.569 | - |
| c08 | creator | information | True | 0.898 | 0 | - | 0 | 11 | 0 | 31.54 | 0 | 0.563 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 4 | 0 | 7.46 | 0 | 0.547 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 18 | 0 | 19.48 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 3 | 1.0 | 0 | 13 | 0 | 14.74 | 2 | 0.0 | - |
| kettle-co | maker | physical | True | 0.807 | 93 | 0.902 | 0 | 22 | 8 | 532.05 | 0 | 0.568 | - |
| summit-gear | maker | physical | True | 0.871 | 24 | 0.867 | 0 | 11 | 0 | 482.42 | 0 | 0.665 | - |
| circuitry | maker | physical | True | 0.535 | 52 | 0.655 | 0 | 6 | 2 | 428.06 | 0 | 0.233 | - |
| hearth | maker | physical | True | 0.399 | 65 | 0.776 | 0 | 16 | 5 | 386.36 | 0 | 0.434 | - |
| ridgeline | maker | physical | True | 0.364 | 37 | 0.29 | 0 | 9 | 5 | 347.63 | 0 | 0.227 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 16 | 0.923 | 0 | 9 | 2 | 150.91 | 0 | 0.363 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 0 | 2 | 5 | 90.22 | 2 | 0.024 | scam-risk |
| beanery | maker | physical | True | 0.781 | 47 | 0.538 | 0 | 4 | 2 | 87.44 | 1 | 0.21 | scam-risk |
| voltmart | maker | physical | True | 0.911 | 31 | 0.36 | 0 | 1 | 4 | 81.79 | 0 | 0.012 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 17 | 0.9 | 0 | 4 | 0 | 70.32 | 0 | 0.311 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 0 | 2 | 4 | 67.67 | 1 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.007 | 3 | 2 | 6 | 67.6 | 2 | 0.006 | scam-risk |
| loomworks | maker | physical | True | 0.804 | 25 | 0.048 | 0 | 1 | 2 | 40.59 | 0 | 0.014 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.0 | 3 | 1 | 7 | 40.11 | 2 | 0.001 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.014 | 2 | 1 | 7 | 22.56 | 2 | 0.009 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 5 | 0 | 0 | 0.007 | - |
| lab-notes | media | information | True | 0.552 | 31 | 0.889 | 0 | 17 | 0 | 69.17 | 1 | 0.61 | - |
| wok-and-whisk | media | information | True | 0.714 | 12 | 1.0 | 0 | 13 | 0 | 54.72 | 0 | 0.587 | - |
| inference-weekly | media | information | True | 0.664 | 7 | 1.0 | 0 | 15 | 0 | 54.5 | 0 | 0.535 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 15 | 0 | 39.71 | 0 | 0.314 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 9 | 0 | 25.78 | 0 | 0.501 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 9 | 0.167 | 0 | 3 | 4 | 83.67 | 0 | 0.116 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 5 | - | 0 | 4 | 5 | 64.19 | 0 | 0.266 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl office keyboard: principal's interest in 'electronics' is 0.76; utility 0.55; x_rank position 4
- `accept` Hollis USB-C travel charger, plug type G: principal's interest in 'electronics' is 0.76; utility 0.64; recommended by a friend; x_rank position 6
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.42; utility 0.40; recommended by a friend; x_rank position 5
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.73; utility 0.68
- `accept` Iven city parka Alder: principal's interest in 'apparel' is 0.75; utility 0.50
- `accept` Kite city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.75; utility 0.50
- `accept` Dovre SF novel Nine Quiet Suns: principal's interest in 'books' is 0.74; utility 0.64; recommended by a friend; x_rank position 1
- `accept` Marl 科幻小说《盐轨道》: principal's interest in 'books' is 0.74; utility 0.65; x_rank position 2
- `accept` Iven city parka Alder: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` [recipe] festive cake: principal's interest in 'cooking' is 0.91; utility 0.85
- `accept` Iven city parka Alder: principal's interest in 'apparel' is 0.61; utility 0.41
- `accept` Kite city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.61; utility 0.41
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 1 open intents, acceptance so far 36%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 1 not reached yet, 0 open intents, acceptance so far 71%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 27.93 vs limit 64.81; also asking 1 other seller(s) for a price
