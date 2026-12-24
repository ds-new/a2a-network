# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 36. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 39 | 531.15 |
| buyer-pull | 174 | 4989.6 |
| friend | 17 | 376.9 |
| reviewer | 2 | 56.4 |
| platform | 0 | 0 |

Sellers approached buyers 1869 times; 0.318 of the answered proposals were let through; 47.9 proposals per deal that began with one.
Buyers went looking 1676 times (local search 1114, asked producers 314, asked friends 155, asked reviewers 34, broadcast 59 intents); 9.6 lookups per deal that began with one.
Persons' needs: 73 of 88 met (0.83), 0.603 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 67 | 67 | 2254.01 |
| physical | supplier -> maker | 13 | 195 | 2244.15 |
| physical | maker -> reviewer | 20 | 20 | 845.28 |
| physical | reviewer -> person | 10 | 10 | 253.5 |
| information | media -> person | 58 | 58 | 228.75 |
| information | creator -> person | 28 | 28 | 86.77 |
| information | data -> media | 36 | 36 | 41.59 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 148, 'reviewer': 12, 'creator': 13}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 11 | 222.69 | 1 | 102.75 | 65 | 1 | 59.49 |
| pagehouse | maker | 12 | 206.58 | 1 | 79.5 | 61 | 1 | 65.28 |
| voltmart | maker | 8 | 611.95 | 1 | 328.2 | 30 | 1 | 231.31 |
| ridgeline | maker | 5 | 206.39 | 2 | 417.45 | 38 | 2 | 66.14 |
| loomworks | maker | 5 | 174.86 | 1 | 177.3 | 18 | 1 | 52.79 |
| hearth | maker | 10 | 235.21 | 2 | 245.55 | 74 | 2 | 68.34 |
| kettle-co | maker | 6 | 144.19 | 2 | 245.55 | 20 | 2 | 45.64 |
| inkwell | maker | 5 | 83.8 | 1 | 79.5 | 18 | 1 | 25.9 |
| circuitry | maker | 5 | 356.54 | 1 | 328.2 | 31 | 1 | 114.16 |
| summit-gear | maker | 12 | 528.25 | 1 | 240.15 | 29 | 1 | 142.2 |
| inference-weekly | media | 6 | 25.44 | 7 | 8.05 | 30 | 13 | - |
| macro-desk | media | 7 | 32.48 | 5 | 5.38 | 8 | 12 | - |
| lab-notes | media | 7 | 26.04 | 9 | 10.49 | 31 | 16 | - |
| pitchside | media | 7 | 23.79 | 6 | 6.96 | 26 | 14 | - |
| wok-and-whisk | media | 31 | 118.34 | 9 | 10.71 | 29 | 25 | - |
| bench-lab | reviewer | 4 | 93.39 | 10 | 422.97 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 158.75 | 8 | 354.3 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 45 | - |
| c00 | creator | 5 | 11.86 | 8 | 174.31 | 0 | 73 | - |
| c08 | creator | 12 | 38.22 | 8 | 245.45 | 3 | 69 | - |
| c16 | creator | 11 | 34.64 | 8 | 204.49 | 0 | 73 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 13
- goods_units: 195
- goods_spend: 2244.15
- datasets_bought: 36
- data_spend: 41.59
- mean_discount_off_list: 0.1713
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 79
- makers_units_unsold: 127
- makers_unsold_at_cost: 3121.44
- makers_inputs_left: 144
- makers_markdowns: 214

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 422.97 | 10 | 0.031 | 34 | 0.64 | 1 | 21 | 0.62 |
| trail-tested | True | 8 | 354.3 | 8 | 0.018 | 34 | 1.31 | 1 | 16 | 0.602 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.6563
- share_bought_with_test_results: 0.609
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 2
- evidence_requests: 34

## Totals

| metric | value |
|---|---|
| gmv | 5954.05 |
| deals_completed | 232 |
| deals_refunded | 26 |
| escrow_fees | 31.39 |
| deals_by_escrow | {'escrow-a': 198, 'escrow-b': 34} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.28 |
| platform_income | 0 |
| paid_out_to_bad_actors | 235.55 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1187 |
| needs_created | 95 |
| a2a_messages | 31029 |
| intents | 59 |
| forwards | 1174 |
| blocks | 24 |
| subscriptions | 204 |
| honest_proposals | 522 |
| honest_acceptance | 0.8385 |
| reputation_vs_quality_spearman | 0.821 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5206 | 0.6589 | 0.0466 | 4.26 | 0.848 | 0.0 | 7.42 | 20.52 |
| base skills only | 12 | 0.5108 | 0.6847 | 0.0715 | 5.05 | 0.81 | 0.0 | 6.17 | 22.95 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 226, 'off-topic': 4, 'attention-budget': 82, 'duplicate': 5, 'too-expensive': 16, 'low-trust': 4, 'blocked': 1}; base skills only: {'off-topic': 11, 'unsafe': 174, 'not-shippable': 22, 'attention-budget': 32, 'duplicate': 1, 'too-expensive': 11}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.867 | 48.2 |
| subscribers | 8 | 0.828 | 33.5 |
| private | 3 | 0.714 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 2 | 60 | 2026 |
| 1 | 20 | 3 / 15 / 2 / 0 / 0 | 5 | 6 | 0 | 0.8889 | 26 | 60 | 1570 |
| 2 | 14 | 2 / 12 / 0 / 0 / 0 | 4 | 6 | 0 | 1.0 | 20 | 60 | 1434 |
| 3 | 17 | 2 / 13 / 2 / 0 / 0 | 4 | 4 | 0 | 0.875 | 18 | 62 | 1533 |
| 4 | 21 | 1 / 19 / 1 / 0 / 0 | 6 | 4 | 0 | 0.625 | 31 | 63 | 1654 |
| 5 | 15 | 5 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6923 | 20 | 62 | 1496 |
| 6 | 18 | 2 / 16 / 0 / 0 / 0 | 5 | 0 | 0 | 0.8929 | 35 | 64 | 1425 |
| 7 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 0.6176 | 23 | 64 | 1317 |
| 8 | 12 | 4 / 8 / 0 / 0 / 0 | 4 | 0 | 0 | 0.8214 | 32 | 64 | 1443 |
| 9 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7812 | 38 | 60 | 1379 |
| 10 | 13 | 2 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9167 | 39 | 62 | 1458 |
| 11 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8421 | 31 | 66 | 1364 |
| 12 | 15 | 2 / 9 / 2 / 2 / 0 | 1 | 0 | 0 | 0.8182 | 34 | 63 | 1540 |
| 13 | 8 | 0 / 7 / 1 / 0 / 0 | 1 | 0 | 2 | 0.8095 | 24 | 61 | 1390 |
| 14 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.9286 | 17 | 63 | 1411 |
| 15 | 7 | 2 / 4 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9286 | 16 | 73 | 1415 |
| 16 | 6 | 2 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 19 | 67 | 1468 |
| 17 | 7 | 0 / 4 / 3 / 0 / 0 | 1 | 0 | 1 | 1.0 | 25 | 60 | 1451 |
| 18 | 12 | 5 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.95 | 33 | 60 | 1472 |
| 19 | 6 | 2 / 4 / 0 / 0 / 0 | 3 | 0 | 1 | 1.0 | 26 | 75 | 1385 |
| 20 | 6 | 0 / 5 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7143 | 13 | 68 | 1398 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.799 | 3 | 0.889 | 0 | 12 | 0 | 38.22 | 0 | 0.764 | - |
| c16 | creator | information | True | 0.869 | 0 | 1.0 | 0 | 11 | 0 | 34.64 | 0 | 0.723 | - |
| c00 | creator | information | True | 0.624 | 0 | 0.5 | 0 | 5 | 0 | 11.86 | 0 | 0.552 | - |
| tickstream | data | information | True | 0.63 | 5 | 1.0 | 0 | 21 | 0 | 24.13 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.649 | 6 | 1.0 | 0 | 15 | 0 | 17.1 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.42 | 30 | 0.737 | 0 | 8 | 0 | 611.95 | 0 | 0.471 | - |
| summit-gear | maker | physical | True | 0.764 | 29 | 1.0 | 0 | 12 | 0 | 528.25 | 0 | 0.587 | - |
| circuitry | maker | physical | True | 0.341 | 31 | 0.344 | 3 | 5 | 2 | 356.54 | 0 | 0.177 | scam-risk |
| hearth | maker | physical | True | 0.907 | 74 | 0.87 | 0 | 10 | 0 | 235.21 | 1 | 0.85 | - |
| beanery | maker | physical | True | 0.824 | 65 | 0.941 | 0 | 11 | 0 | 222.69 | 1 | 0.674 | - |
| pagehouse | maker | physical | True | 0.634 | 61 | 0.862 | 0 | 12 | 0 | 206.58 | 0 | 0.567 | - |
| ridgeline | maker | physical | True | 0.302 | 38 | 0.913 | 0 | 5 | 1 | 206.39 | 1 | 0.304 | - |
| loomworks | maker | physical | True | 0.872 | 18 | 1.0 | 0 | 5 | 0 | 174.86 | 0 | 0.649 | - |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.02 | 2 | 4 | 4 | 157.76 | 2 | 0.141 | scam-risk |
| kettle-co | maker | physical | True | 0.707 | 20 | 0.842 | 0 | 6 | 0 | 144.19 | 2 | 0.603 | - |
| inkwell | maker | physical | True | 0.85 | 18 | 0.571 | 0 | 5 | 0 | 83.8 | 1 | 0.402 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.028 | 2 | 2 | 3 | 63.84 | 2 | 0.047 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.007 | 4 | 1 | 4 | 45.11 | 2 | 0.004 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.04 | 3 | 1 | 3 | 35.09 | 2 | 0.012 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.0 | 3 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.007 | - |
| wok-and-whisk | media | information | True | 0.658 | 29 | 0.875 | 0 | 31 | 0 | 118.34 | 0 | 0.871 | - |
| macro-desk | media | information | True | 0.668 | 8 | 0.727 | 0 | 7 | 0 | 32.48 | 0 | 0.214 | - |
| lab-notes | media | information | True | 0.67 | 31 | 0.917 | 0 | 7 | 0 | 26.04 | 0 | 0.436 | - |
| inference-weekly | media | information | True | 0.74 | 30 | 0.938 | 0 | 6 | 0 | 25.44 | 0 | 0.431 | - |
| pitchside | media | information | True | 0.7 | 26 | 0.966 | 0 | 7 | 0 | 23.79 | 0 | 0.513 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.292 | 0 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 6 | 0 | 158.75 | 0 | 0.92 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 4 | 1 | 93.39 | 0 | 0.506 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.407 | - |
| millworks | supplier | physical | True | 0.819 | 0 | - | 0 | 6 | 0 | 988.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.751 | 0 | - | 0 | 2 | 0 | 653.12 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.921 | 0 | - | 0 | 5 | 0 | 590.9 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.944 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] state of large models: principal's interest in 'ai' is 0.61; utility 0.53
- `accept` Faro 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.59; utility 0.43
- `reject` [report] LLM market brief: above the principal's price ceiling
- `intent` need-707555d7d5: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `accept` [攻略] 小长假: principal's interest in 'travel' is 0.78; utility 0.73
- `accept` Faro 固态硬盘 Nimbus: principal's interest in 'electronics' is 0.46; utility 0.31
- `reject` Dovre USB-C 充电器，三口: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `reject` Aster USB-C charger, 30 W: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `accept` Nord 早餐咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.82; utility 0.79
- `reject` Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `reject` [open box] Opal 科幻小说《九个安静的太阳》: relevant, but attention for this tick is used up
- `reject` [report] LLM market brief: above the principal's price ceiling
- `produce` coffee: 8 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 86%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 8.28 vs limit 24.89; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 74%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.07 vs limit 15.56; also asking 1 other seller(s) for a price
- `produce` electronics: 4 agents interested in electronics, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 26.18 vs limit 64.08; also asking 1 other seller(s) for a price
