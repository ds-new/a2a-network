# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 899.52 |
| buyer-pull | 187 | 5332.95 |
| friend | 29 | 257.81 |
| reviewer | 1 | 14.82 |
| platform | 0 | 0 |

Sellers approached buyers 1999 times; 0.3446 of the answered proposals were let through; 47.6 proposals per deal that began with one.
Buyers went looking 1890 times (local search 1194, asked producers 381, asked friends 205, asked reviewers 44, broadcast 66 intents); 10.1 lookups per deal that began with one.
Persons' needs: 68 of 95 met (0.716), 0.647 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2482.65 |
| physical | maker -> person | 79 | 79 | 2467.76 |
| physical | maker -> reviewer | 21 | 21 | 848.09 |
| physical | reviewer -> person | 12 | 12 | 339.36 |
| information | media -> person | 50 | 50 | 210.73 |
| information | creator -> person | 40 | 40 | 104.95 |
| information | data -> media | 42 | 42 | 51.56 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 152, 'reviewer': 21, 'creator': 19}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 194.13 | 1 | 105.15 | 54 | 1 | 59.7 |
| pagehouse | maker | 8 | 135.2 | 1 | 78.6 | 31 | 1 | 39.76 |
| voltmart | maker | 7 | 488.17 | 1 | 326.55 | 39 | 1 | 152.13 |
| ridgeline | maker | 19 | 701.81 | 3 | 552.75 | 130 | 3 | 213.97 |
| loomworks | maker | 13 | 435.78 | 2 | 332.4 | 53 | 2 | 123.71 |
| hearth | maker | 9 | 227.99 | 2 | 233.4 | 60 | 2 | 72.09 |
| kettle-co | maker | 12 | 270.92 | 2 | 233.4 | 53 | 2 | 72.21 |
| inkwell | maker | 9 | 153.44 | 1 | 78.6 | 22 | 1 | 44.54 |
| circuitry | maker | 5 | 351.27 | 1 | 326.55 | 49 | 1 | 103.77 |
| summit-gear | maker | 5 | 219.94 | 1 | 215.25 | 23 | 1 | 62.24 |
| inference-weekly | media | 5 | 27.18 | 7 | 8.61 | 8 | 15 | - |
| macro-desk | media | 14 | 52.61 | 8 | 9.97 | 14 | 14 | - |
| lab-notes | media | 6 | 23.29 | 7 | 8.44 | 28 | 14 | - |
| pitchside | media | 6 | 24.03 | 7 | 7.76 | 26 | 15 | - |
| wok-and-whisk | media | 19 | 78.51 | 13 | 16.78 | 34 | 54 | - |
| bench-lab | reviewer | 4 | 113.41 | 9 | 346.14 | 0 | 64 | - |
| trail-tested | reviewer | 8 | 223.63 | 12 | 501.95 | 0 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 17 | 47.14 | 7 | 172.82 | 1 | 29 | - |
| c08 | creator | 16 | 33.64 | 8 | 219.32 | 0 | 60 | - |
| c16 | creator | 7 | 22.22 | 10 | 107.94 | 3 | 145 | - |

## Supply chain (derived demand)

- input_orders: 57
- goods_lots: 15
- goods_units: 225
- goods_spend: 2482.65
- datasets_bought: 42
- data_spend: 51.56
- mean_discount_off_list: 0.1589
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 1
- shortages_reported: 14
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 57}
- makers_units_sold: 96
- makers_units_unsold: 140
- makers_unsold_at_cost: 3513.7
- makers_inputs_left: 145
- makers_markdowns: 262

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 346.14 | 9 | 0.03 | 44 | 0 | 0 | 19 | 0.591 |
| trail-tested | True | 12 | 501.95 | 12 | 0.039 | 44 | 0.74 | 1 | 14 | 0.543 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.673
- share_bought_with_test_results: 0.52
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 1
- evidence_requests: 44

## Totals

| metric | value |
|---|---|
| gmv | 6505.1 |
| deals_completed | 259 |
| deals_refunded | 21 |
| escrow_fees | 36.65 |
| deals_by_escrow | {'escrow-a': 179, 'escrow-b': 80} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.34 |
| platform_income | 0 |
| paid_out_to_bad_actors | 111.3 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1350 |
| needs_created | 104 |
| a2a_messages | 32673 |
| intents | 66 |
| forwards | 1243 |
| blocks | 22 |
| subscriptions | 227 |
| honest_proposals | 638 |
| honest_acceptance | 0.7481 |
| reputation_vs_quality_spearman | 0.648 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4809 | 0.6311 | 0.0497 | 4.87 | 0.558 | 0.0 | 7.25 | 27.82 |
| base skills only | 12 | 0.4792 | 0.6377 | 0.0453 | 5.35 | 0.846 | 0.0 | 7.83 | 38.69 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 88, 'unsafe': 202, 'blocked': 12, 'attention-budget': 98, 'too-expensive': 11, 'duplicate': 9}; base skills only: {'off-topic': 29, 'unsafe': 165, 'duplicate': 13, 'not-shippable': 21, 'attention-budget': 50, 'too-expensive': 32}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.63 | 61.4 |
| subscribers | 8 | 0.857 | 37.1 |
| private | 3 | 0.769 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8696 | 6 | 60 | 2054 |
| 1 | 25 | 10 / 15 / 0 / 0 / 0 | 4 | 4 | 0 | 0.8936 | 47 | 60 | 1673 |
| 2 | 26 | 5 / 19 / 2 / 0 / 0 | 9 | 6 | 0 | 0.8974 | 40 | 61 | 1835 |
| 3 | 21 | 2 / 16 / 3 / 0 / 0 | 5 | 5 | 0 | 0.7273 | 32 | 64 | 1680 |
| 4 | 18 | 1 / 15 / 2 / 0 / 0 | 6 | 3 | 0 | 0.7209 | 24 | 71 | 1653 |
| 5 | 17 | 3 / 14 / 0 / 0 / 0 | 2 | 1 | 0 | 0.6406 | 35 | 62 | 1768 |
| 6 | 16 | 0 / 11 / 5 / 0 / 0 | 3 | 0 | 0 | 0.7273 | 30 | 62 | 1538 |
| 7 | 18 | 1 / 14 / 3 / 0 / 0 | 4 | 2 | 0 | 0.5714 | 31 | 66 | 1538 |
| 8 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5938 | 33 | 66 | 1540 |
| 9 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8 | 41 | 60 | 1398 |
| 10 | 16 | 4 / 9 / 3 / 0 / 0 | 2 | 0 | 1 | 0.9615 | 42 | 60 | 1473 |
| 11 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7391 | 49 | 69 | 1392 |
| 12 | 15 | 2 / 10 / 3 / 0 / 0 | 2 | 0 | 0 | 0.8824 | 55 | 66 | 1611 |
| 13 | 6 | 2 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7667 | 31 | 60 | 1396 |
| 14 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.8 | 30 | 60 | 1415 |
| 15 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6842 | 17 | 72 | 1427 |
| 16 | 2 | 0 / 2 / 0 / 0 / 0 | 2 | 0 | 2 | 0.5 | 14 | 63 | 1393 |
| 17 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 0 | 0.7143 | 31 | 60 | 1385 |
| 18 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7 | 21 | 60 | 1396 |
| 19 | 11 | 2 / 5 / 3 / 1 / 0 | 1 | 0 | 2 | 0.7 | 18 | 80 | 1555 |
| 20 | 7 | 2 / 4 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8462 | 11 | 65 | 1553 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 1 | 0.5 | 0 | 17 | 0 | 47.14 | 0 | 0.64 | - |
| c08 | creator | information | True | 0.501 | 0 | 0.417 | 0 | 16 | 0 | 33.64 | 0 | 0.708 | - |
| c16 | creator | information | True | 0.731 | 3 | 0.889 | 0 | 7 | 0 | 22.22 | 0 | 0.496 | - |
| fieldwire | data | information | True | 0.927 | 6 | 1.0 | 0 | 25 | 0 | 30.26 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 17 | 0 | 20.88 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.665 | 130 | 0.919 | 0 | 19 | 1 | 701.81 | 0 | 0.762 | - |
| voltmart | maker | physical | True | 0.796 | 39 | 0.806 | 0 | 7 | 0 | 488.17 | 1 | 0.562 | - |
| loomworks | maker | physical | True | 0.501 | 53 | 0.778 | 1 | 13 | 1 | 435.78 | 0 | 0.6 | - |
| circuitry | maker | physical | True | 0.313 | 49 | 0.64 | 0 | 5 | 1 | 351.27 | 1 | 0.291 | - |
| kettle-co | maker | physical | True | 0.416 | 53 | 0.765 | 0 | 12 | 0 | 270.92 | 2 | 0.478 | - |
| hearth | maker | physical | True | 0.458 | 60 | 0.538 | 0 | 9 | 1 | 227.99 | 0 | 0.367 | - |
| summit-gear | maker | physical | True | 0.616 | 23 | 1.0 | 0 | 5 | 0 | 219.94 | 0 | 0.429 | - |
| beanery | maker | physical | True | 0.896 | 54 | 0.743 | 0 | 9 | 0 | 194.13 | 0 | 0.506 | - |
| inkwell | maker | physical | True | 0.861 | 22 | 0.692 | 0 | 9 | 0 | 153.44 | 0 | 0.481 | - |
| pagehouse | maker | physical | True | 0.873 | 31 | 0.75 | 0 | 8 | 0 | 135.2 | 0 | 0.463 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.018 | 3 | 2 | 2 | 67.47 | 2 | 0.072 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 251 | 0.007 | 2 | 1 | 3 | 21.48 | 2 | 0.01 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.034 | 2 | 1 | 2 | 21.47 | 2 | 0.007 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 267 | 0.0 | 2 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.007 | 2 | 0 | 3 | 0 | 1 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.003 | - |
| wok-and-whisk | media | information | True | 0.598 | 34 | 0.854 | 0 | 19 | 0 | 78.51 | 0 | 0.557 | - |
| macro-desk | media | information | True | 0.671 | 14 | 0.88 | 0 | 14 | 0 | 52.61 | 0 | 0.425 | - |
| inference-weekly | media | information | True | 0.754 | 8 | 0.45 | 0 | 5 | 0 | 27.18 | 0 | 0.282 | - |
| pitchside | media | information | True | 0.933 | 26 | 1.0 | 0 | 6 | 0 | 24.03 | 0 | 0.473 | - |
| lab-notes | media | information | True | 0.699 | 28 | 0.778 | 0 | 6 | 0 | 23.29 | 0 | 0.428 | - |
| alpha-leaks | media | information | False | 0.25 | 14 | 0.526 | 1 | 0 | 1 | 0 | 0 | 0.001 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.517 | 0 | 8 | 0 | 223.63 | 0 | 0.872 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 4 | 0 | 113.41 | 0 | 0.706 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 5 | 0 | 880.73 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 864.01 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Kite 城市派克大衣 Alder: principal's interest in 'apparel' is 0.84; utility 0.61; x_rank position 6
- `accept` Calla city parka Alder: principal's interest in 'apparel' is 0.84; utility 0.78; x_rank position 10
- `reject` [test] Elm SF novel Nine Quiet Suns: the same text in another offer
- `accept` Nord USB-C 旅行充电器: principal's interest in 'electronics' is 0.52; utility 0.40
- `accept` [攻略] 五日步行，大阪（不含京都）: exploring 'travel', which the principal never rated
- `reject` [report] LLM market brief: above the principal's price ceiling
- `accept` [report] state of large models, raw data as CSV included: principal's interest in 'ai' is 0.86; utility 0.79; x_rank position 1
- `accept` Faro city parka Alder, with a hood: principal's interest in 'apparel' is 0.61; utility 0.56; recommended by a friend; x_rank position 2
- `accept` Kite city parka Alder, synthetic filling: principal's interest in 'apparel' is 0.61; utility 0.58; recommended by a friend; x_rank position 3
- `accept` Faro city parka Alder, with a hood: principal's interest in 'apparel' is 0.67; utility 0.61; recommended by a friend
- `accept` Marl city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.67; utility 0.58
- `accept` Calla city parka Alder: principal's interest in 'apparel' is 0.67; utility 0.58
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 1 open intents, acceptance so far 78%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 74%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.61, list 6.11 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 10 agents interested in electronics, 6 not reached yet, 6 open intents, acceptance so far 77%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
