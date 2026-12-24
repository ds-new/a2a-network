# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 25 | 407.41 |
| buyer-pull | 197 | 5400.62 |
| friend | 27 | 283.94 |
| reviewer | 4 | 131.03 |
| platform | 0 | 0 |

Sellers approached buyers 1856 times; 0.299 of the answered proposals were let through; 74.2 proposals per deal that began with one.
Buyers went looking 1729 times (local search 1132, asked producers 321, asked friends 174, asked reviewers 40, broadcast 62 intents); 8.8 lookups per deal that began with one.
Persons' needs: 54 of 78 met (0.692), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2314.95 |
| physical | supplier -> maker | 13 | 195 | 2227.05 |
| physical | maker -> reviewer | 26 | 26 | 1027.47 |
| physical | reviewer -> person | 11 | 11 | 307.09 |
| information | media -> person | 71 | 71 | 260.1 |
| information | data -> media | 42 | 42 | 46.88 |
| information | creator -> person | 17 | 17 | 39.46 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 91, 'reviewer': 13, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.96 | 1 | 104.25 | 24 | 1 | 11.16 |
| pagehouse | maker | 7 | 118.66 | 1 | 82.2 | 18 | 1 | 36.2 |
| voltmart | maker | 7 | 489.01 | 1 | 340.5 | 52 | 1 | 142.51 |
| ridgeline | maker | 6 | 228.41 | 2 | 401.85 | 24 | 2 | 76.82 |
| loomworks | maker | 5 | 178.85 | 1 | 163.8 | 23 | 1 | 60.26 |
| hearth | maker | 20 | 478.54 | 2 | 233.85 | 77 | 2 | 141.97 |
| kettle-co | maker | 20 | 461.13 | 2 | 239.85 | 98 | 2 | 127.19 |
| inkwell | maker | 4 | 70.31 | 1 | 82.2 | 13 | 1 | 23.03 |
| circuitry | maker | 7 | 506.75 | 1 | 340.5 | 62 | 1 | 168.85 |
| summit-gear | maker | 9 | 399.85 | 1 | 238.05 | 30 | 1 | 109.24 |
| inference-weekly | media | 17 | 55.95 | 12 | 12.96 | 17 | 20 | - |
| macro-desk | media | 11 | 31.59 | 8 | 10.0 | 1 | 15 | - |
| lab-notes | media | 17 | 69.69 | 9 | 9.96 | 26 | 19 | - |
| pitchside | media | 9 | 22.84 | 5 | 5.43 | 0 | 12 | - |
| wok-and-whisk | media | 17 | 72.22 | 8 | 8.53 | 37 | 21 | - |
| bench-lab | reviewer | 6 | 187.55 | 10 | 430.65 | 1 | 66 | - |
| trail-tested | reviewer | 5 | 117.52 | 10 | 392.79 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 5 | 8.96 | 11 | 143.16 | 0 | 63 | - |
| c08 | creator | 7 | 19.86 | 4 | 54.63 | 0 | 59 | - |
| c16 | creator | 5 | 9.48 | 5 | 51.43 | 0 | 34 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 13
- goods_units: 195
- goods_spend: 2227.05
- datasets_bought: 42
- data_spend: 46.88
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 87
- makers_units_unsold: 129
- makers_unsold_at_cost: 3222.48
- makers_inputs_left: 135
- makers_markdowns: 220

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 38 | 2.02 | 2 | 17 | 0.568 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 35 | 1.44 | 2 | 13 | 0.521 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 7 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7147
- share_bought_with_test_results: 0.625
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 3
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6223.0 |
| deals_completed | 253 |
| deals_refunded | 28 |
| escrow_fees | 34.36 |
| deals_by_escrow | {'escrow-a': 199, 'escrow-b': 54} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.54 |
| platform_income | 0 |
| paid_out_to_bad_actors | 140.41 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1164 |
| needs_created | 88 |
| a2a_messages | 32137 |
| intents | 62 |
| forwards | 1369 |
| blocks | 13 |
| subscriptions | 234 |
| honest_proposals | 510 |
| honest_acceptance | 0.782 |
| reputation_vs_quality_spearman | 0.563 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5263 | 0.6862 | 0.0398 | 4.88 | 0.775 | 0.0 | 7.17 | 38.55 |
| base skills only | 12 | 0.5082 | 0.6507 | 0.0537 | 5.4 | 0.605 | 0.0 | 7.17 | 39.63 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 248, 'off-topic': 45, 'attention-budget': 101, 'too-expensive': 6, 'duplicate': 20, 'disliked-category': 1, 'blocked': 1}; base skills only: {'unsafe': 167, 'off-topic': 24, 'not-shippable': 14, 'too-expensive': 10, 'attention-budget': 63, 'duplicate': 33}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 50.3 |
| subscribers | 8 | 0.5 | 34.1 |
| private | 3 | 0.636 | 20.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2009 |
| 1 | 18 | 1 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.88 | 28 | 60 | 1540 |
| 2 | 22 | 1 / 20 / 1 / 0 / 0 | 8 | 6 | 0 | 0.7368 | 23 | 62 | 1679 |
| 3 | 21 | 3 / 16 / 2 / 0 / 0 | 3 | 5 | 0 | 0.8667 | 18 | 63 | 1602 |
| 4 | 28 | 2 / 24 / 2 / 0 / 0 | 4 | 5 | 0 | 0.6389 | 20 | 67 | 1717 |
| 5 | 15 | 0 / 14 / 1 / 0 / 0 | 6 | 2 | 1 | 0.7333 | 10 | 60 | 1548 |
| 6 | 15 | 1 / 8 / 6 / 0 / 0 | 2 | 0 | 0 | 0.7647 | 24 | 62 | 1478 |
| 7 | 3 | 1 / 0 / 1 / 1 / 0 | 0 | 0 | 1 | 0.7619 | 32 | 71 | 1297 |
| 8 | 13 | 3 / 7 / 3 / 0 / 0 | 4 | 0 | 0 | 0.875 | 58 | 68 | 1596 |
| 9 | 15 | 2 / 9 / 4 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 49 | 60 | 1558 |
| 10 | 8 | 1 / 5 / 1 / 1 / 0 | 1 | 0 | 1 | 0.7297 | 29 | 61 | 1441 |
| 11 | 11 | 2 / 8 / 0 / 1 / 0 | 2 | 0 | 0 | 0.697 | 26 | 68 | 1527 |
| 12 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6429 | 14 | 63 | 1461 |
| 13 | 16 | 1 / 13 / 2 / 0 / 0 | 4 | 2 | 0 | 0.8421 | 14 | 60 | 1567 |
| 14 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 21 | 60 | 1413 |
| 15 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 1.0 | 31 | 60 | 1424 |
| 16 | 9 | 0 / 9 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8889 | 24 | 72 | 1413 |
| 17 | 8 | 0 / 8 / 0 / 0 / 0 | 0 | 2 | 2 | 0.8235 | 21 | 60 | 1470 |
| 18 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.6667 | 21 | 60 | 1412 |
| 19 | 8 | 1 / 7 / 0 / 0 / 0 | 4 | 0 | 0 | 0.9545 | 26 | 70 | 1446 |
| 20 | 6 | 0 / 5 / 0 / 1 / 0 | 3 | 0 | 0 | 0.8571 | 19 | 72 | 1539 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.75 | 0 | 7 | 0 | 19.86 | 0 | 0.472 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.333 | 0 | 5 | 0 | 9.48 | 0 | 0.437 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 5 | 0 | 8.96 | 0 | 0.482 | - |
| tickstream | data | information | True | 0.718 | 3 | 1.0 | 0 | 27 | 0 | 29.7 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 4 | 1.0 | 0 | 15 | 0 | 16.76 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.535 | 62 | 0.771 | 0 | 7 | 1 | 506.75 | 0 | 0.391 | - |
| voltmart | maker | physical | True | 0.911 | 52 | 0.75 | 0 | 7 | 0 | 489.01 | 0 | 0.618 | - |
| hearth | maker | physical | True | 0.399 | 77 | 0.778 | 0 | 20 | 2 | 478.54 | 1 | 0.624 | - |
| kettle-co | maker | physical | True | 0.807 | 98 | 0.795 | 0 | 20 | 1 | 461.13 | 0 | 0.864 | - |
| summit-gear | maker | physical | True | 0.871 | 30 | 0.8 | 1 | 9 | 1 | 399.85 | 0 | 0.582 | - |
| ridgeline | maker | physical | True | 0.364 | 24 | 0.679 | 0 | 6 | 0 | 228.41 | 1 | 0.467 | - |
| loomworks | maker | physical | True | 0.804 | 23 | 1.0 | 0 | 5 | 0 | 178.85 | 0 | 0.476 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 264 | 0.007 | 1 | 4 | 5 | 123.9 | 2 | 0.044 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 18 | 1.0 | 0 | 7 | 0 | 118.66 | 0 | 0.404 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 1 | 3 | 5 | 90.16 | 2 | 0.036 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 13 | 0.923 | 0 | 4 | 0 | 70.31 | 0 | 0.369 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| beanery | maker | physical | True | 0.781 | 24 | 0.55 | 0 | 2 | 0 | 41.96 | 1 | 0.362 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 2 | 1 | 38.3 | 0 | 0.017 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.006 | 3 | 1 | 3 | 22.56 | 2 | 0.007 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.014 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.714 | 37 | 0.911 | 0 | 17 | 0 | 72.22 | 0 | 0.761 | - |
| lab-notes | media | information | True | 0.552 | 26 | 0.706 | 0 | 17 | 0 | 69.69 | 0 | 0.549 | - |
| inference-weekly | media | information | True | 0.664 | 17 | 0.857 | 0 | 17 | 0 | 55.95 | 0 | 0.501 | - |
| macro-desk | media | information | True | 0.913 | 1 | - | 0 | 11 | 0 | 31.59 | 0 | 0.422 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.286 | 0 | 9 | 0 | 22.84 | 0 | 0.186 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.273 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 6 | 0 | 187.55 | 0 | 0.86 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.833 | 0 | 5 | 0 | 117.52 | 0 | 0.868 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.444 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Nord skillet Ember, 20 cm: principal's interest in 'home' is 0.41; utility 0.35; x_rank position 2
- `accept` [报告] 大模型市场简报，各家推理成本对比: principal's interest in 'ai' is 0.47; utility 0.43; recommended by a friend; x_rank position 9
- `accept` [recipe] festive cake, no egg, no milk: exploring 'cooking', which the principal never rated (picked by x_rank)
- `accept` [test] Kite SF novel Nine Quiet Suns: principal's interest in 'books' is 0.78; utility 0.67
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.71; utility 0.66; recommended by a friend
- `accept` Aster 早餐咖啡，原豆: exploring 'coffee', which the principal never rated
- `accept` [攻略] 五日步行，酒吧与夜生活: principal's interest in 'travel' is 0.69; utility 0.61; x_rank position 0
- `accept` Lumen science fiction novel The Salt Orbit, audiobook on CD, 11 hours: principal's interest in 'books' is 0.79; utility 0.72; x_rank position 2
- `accept` [report] LLM market brief, GPU supply and lead times: principal's interest in 'ai' is 0.75; utility 0.69; x_rank position 3
- `accept` Opal winter jacket Fjord, 90% down: principal's interest in 'apparel' is 0.69; utility 0.53
- `accept` Gale skillet Ember, 11 inch (28 cm): principal's interest in 'home' is 0.56; utility 0.50
- `accept` [note] central banks: exploring 'markets', which the principal never rated
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 3 not reached yet, 2 open intents, acceptance so far 72%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
