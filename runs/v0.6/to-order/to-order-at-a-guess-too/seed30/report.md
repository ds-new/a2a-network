# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 809.35 |
| buyer-pull | 207 | 6006.55 |
| friend | 26 | 340.86 |
| reviewer | 1 | 17.98 |
| platform | 0 | 0 |

Sellers approached buyers 2130 times; 0.3698 of the answered proposals were let through; 60.9 proposals per deal that began with one.
Buyers went looking 1656 times (local search 1109, asked producers 306, asked friends 142, asked reviewers 32, broadcast 67 intents); 8.0 lookups per deal that began with one.
Persons' needs: 77 of 88 met (0.875), 0.519 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 16 | 240 | 2809.2 |
| physical | maker -> person | 82 | 82 | 2634.83 |
| physical | maker -> reviewer | 28 | 28 | 1093.16 |
| physical | reviewer -> person | 9 | 9 | 260.58 |
| information | media -> person | 51 | 51 | 212.39 |
| information | creator -> person | 43 | 43 | 115.58 |
| information | data -> media | 40 | 40 | 49.0 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 139, 'reviewer': 16, 'creator': 21}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 140.8 | 1 | 105.15 | 63 | 1 | 34.39 |
| pagehouse | maker | 9 | 151.42 | 1 | 78.6 | 42 | 1 | 43.88 |
| voltmart | maker | 8 | 523.67 | 2 | 653.1 | 43 | 2 | 148.59 |
| ridgeline | maker | 15 | 559.19 | 3 | 552.75 | 134 | 3 | 172.87 |
| loomworks | maker | 16 | 526.99 | 2 | 332.4 | 109 | 2 | 147.93 |
| hearth | maker | 14 | 307.6 | 2 | 233.4 | 72 | 2 | 77.02 |
| kettle-co | maker | 11 | 257.18 | 2 | 233.4 | 50 | 2 | 80.45 |
| inkwell | maker | 6 | 98.51 | 1 | 78.6 | 37 | 1 | 28.63 |
| circuitry | maker | 8 | 523.89 | 1 | 326.55 | 71 | 1 | 154.04 |
| summit-gear | maker | 4 | 178.73 | 1 | 215.25 | 32 | 1 | 54.03 |
| inference-weekly | media | 6 | 29.27 | 7 | 8.61 | 17 | 9 | - |
| macro-desk | media | 6 | 22.18 | 4 | 4.76 | 9 | 11 | - |
| lab-notes | media | 6 | 32.26 | 11 | 13.61 | 14 | 19 | - |
| pitchside | media | 10 | 34.26 | 7 | 7.76 | 31 | 17 | - |
| wok-and-whisk | media | 23 | 90.04 | 11 | 14.26 | 36 | 48 | - |
| bench-lab | reviewer | 5 | 127.87 | 9 | 343.56 | 0 | 68 | - |
| trail-tested | reviewer | 4 | 130.82 | 11 | 477.56 | 2 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 17 | 51.2 | 9 | 170.12 | 4 | 26 | - |
| c08 | creator | 17 | 34.91 | 7 | 229.95 | 2 | 58 | - |
| c16 | creator | 9 | 25.84 | 8 | 108.97 | 1 | 106 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 16
- goods_units: 240
- goods_spend: 2809.2
- datasets_bought: 40
- data_spend: 49.0
- mean_discount_off_list: 0.1585
- quotes_compared_per_order: 2.0
- production_blocked: 29
- production_blocked_makers: 1
- shortages_reported: 29
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 98
- makers_units_unsold: 138
- makers_unsold_at_cost: 3458.49
- makers_inputs_left: 160
- makers_markdowns: 338

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.56 | 9 | 0.03 | 32 | 0.9 | 1 | 19 | 0.594 |
| trail-tested | True | 11 | 477.56 | 11 | 0.035 | 32 | 0 | 0 | 14 | 0.552 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 29
- mean_true_quality_bought: 0.5936
- share_bought_with_test_results: 0.621
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 1
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 7174.74 |
| deals_completed | 269 |
| deals_refunded | 34 |
| escrow_fees | 40.38 |
| deals_by_escrow | {'escrow-a': 188, 'escrow-b': 81} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.86 |
| platform_income | 0 |
| paid_out_to_bad_actors | 158.69 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1588 |
| needs_created | 93 |
| a2a_messages | 32632 |
| intents | 67 |
| forwards | 1268 |
| blocks | 20 |
| subscriptions | 228 |
| honest_proposals | 777 |
| honest_acceptance | 0.7606 |
| reputation_vs_quality_spearman | 0.589 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4717 | 0.6423 | 0.0584 | 4.89 | 0.889 | 4.0 | 7.42 | 27.43 |
| base skills only | 12 | 0.4721 | 0.6492 | 0.0539 | 5.37 | 0.865 | 0.0 | 8.0 | 31.26 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 197, 'off-topic': 45, 'blocked': 2, 'attention-budget': 160, 'too-expensive': 26, 'duplicate': 41, 'disliked-category': 1}; base skills only: {'off-topic': 29, 'unsafe': 191, 'not-shippable': 13, 'duplicate': 32, 'too-expensive': 26, 'attention-budget': 62, 'disliked-category': 2, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.894 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.875 | 71.5 |
| subscribers | 8 | 0.846 | 38.1 |
| private | 3 | 0.929 | 22.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.85 | 6 | 60 | 2027 |
| 1 | 24 | 5 / 14 / 5 / 0 / 0 | 4 | 4 | 0 | 0.8837 | 47 | 60 | 1654 |
| 2 | 22 | 2 / 20 / 0 / 0 / 0 | 9 | 6 | 2 | 0.9189 | 40 | 61 | 1762 |
| 3 | 30 | 5 / 25 / 0 / 0 / 0 | 8 | 5 | 3 | 0.8421 | 45 | 63 | 1792 |
| 4 | 20 | 1 / 19 / 0 / 0 / 0 | 3 | 4 | 1 | 0.6552 | 53 | 70 | 1670 |
| 5 | 21 | 3 / 16 / 2 / 0 / 0 | 6 | 3 | 0 | 0.7015 | 41 | 62 | 1696 |
| 6 | 18 | 1 / 13 / 4 / 0 / 0 | 3 | 0 | 1 | 0.7059 | 45 | 64 | 1637 |
| 7 | 17 | 2 / 13 / 2 / 0 / 0 | 3 | 0 | 1 | 0.5455 | 46 | 68 | 1539 |
| 8 | 9 | 3 / 6 / 0 / 0 / 0 | 1 | 0 | 2 | 0.675 | 31 | 66 | 1537 |
| 9 | 15 | 1 / 14 / 0 / 0 / 0 | 3 | 2 | 1 | 0.6061 | 35 | 63 | 1613 |
| 10 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 1 | 0.7727 | 37 | 60 | 1338 |
| 11 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7407 | 40 | 60 | 1352 |
| 12 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.9333 | 52 | 69 | 1520 |
| 13 | 13 | 1 / 11 / 1 / 0 / 0 | 1 | 2 | 1 | 0.871 | 58 | 60 | 1609 |
| 14 | 11 | 2 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8667 | 55 | 60 | 1510 |
| 15 | 5 | 0 / 3 / 2 / 0 / 0 | 0 | 0 | 2 | 0.9167 | 40 | 60 | 1398 |
| 16 | 7 | 3 / 4 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5926 | 28 | 68 | 1430 |
| 17 | 9 | 0 / 7 / 2 / 0 / 0 | 3 | 2 | 1 | 0.7083 | 26 | 60 | 1434 |
| 18 | 6 | 0 / 5 / 1 / 0 / 0 | 1 | 0 | 2 | 0.8421 | 12 | 62 | 1367 |
| 19 | 4 | 1 / 2 / 0 / 1 / 0 | 1 | 0 | 1 | 0.9444 | 18 | 73 | 1300 |
| 20 | 9 | 2 / 6 / 1 / 0 / 0 | 3 | 0 | 1 | 0.9375 | 22 | 73 | 1447 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 4 | 0.769 | 0 | 17 | 0 | 51.2 | 0 | 0.671 | - |
| c08 | creator | information | True | 0.501 | 2 | 0.6 | 0 | 17 | 0 | 34.91 | 0 | 0.688 | - |
| c16 | creator | information | True | 0.731 | 1 | 0.833 | 0 | 9 | 0 | 25.84 | 0 | 0.531 | - |
| fieldwire | data | information | True | 0.927 | 5 | 1.0 | 0 | 21 | 0 | 25.5 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 3 | 1.0 | 0 | 19 | 0 | 23.1 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.665 | 134 | 0.867 | 0 | 15 | 0 | 559.19 | 0 | 0.824 | - |
| loomworks | maker | physical | True | 0.501 | 109 | 0.9 | 1 | 16 | 1 | 526.99 | 0 | 0.686 | - |
| circuitry | maker | physical | True | 0.313 | 71 | 0.623 | 0 | 8 | 0 | 523.89 | 1 | 0.5 | - |
| voltmart | maker | physical | True | 0.796 | 43 | 0.629 | 0 | 8 | 0 | 523.67 | 1 | 0.59 | - |
| hearth | maker | physical | True | 0.458 | 72 | 0.672 | 1 | 14 | 2 | 307.6 | 0 | 0.345 | - |
| kettle-co | maker | physical | True | 0.416 | 50 | 0.63 | 0 | 11 | 0 | 257.18 | 2 | 0.458 | - |
| summit-gear | maker | physical | True | 0.616 | 32 | 0.944 | 0 | 4 | 0 | 178.73 | 0 | 0.337 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.04 | 2 | 4 | 9 | 157.63 | 2 | 0.021 | scam-risk |
| pagehouse | maker | physical | True | 0.873 | 42 | 0.848 | 0 | 9 | 0 | 151.42 | 0 | 0.447 | - |
| beanery | maker | physical | True | 0.896 | 63 | 0.656 | 0 | 7 | 0 | 140.8 | 0 | 0.52 | - |
| inkwell | maker | physical | True | 0.861 | 37 | 0.955 | 0 | 6 | 0 | 98.51 | 0 | 0.412 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 268 | 0.007 | 0 | 2 | 4 | 67.67 | 2 | 0.036 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.046 | 2 | 2 | 7 | 67.67 | 2 | 0.014 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.0 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.032 | 2 | 2 | 2 | 67.47 | 2 | 0.082 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.598 | 36 | 0.843 | 0 | 23 | 0 | 90.04 | 0 | 0.698 | - |
| pitchside | media | information | True | 0.933 | 31 | 1.0 | 0 | 10 | 0 | 34.26 | 0 | 0.615 | - |
| lab-notes | media | information | True | 0.699 | 14 | 0.375 | 0 | 6 | 0 | 32.26 | 0 | 0.312 | - |
| inference-weekly | media | information | True | 0.754 | 17 | 0.679 | 0 | 6 | 0 | 29.27 | 0 | 0.294 | - |
| macro-desk | media | information | True | 0.671 | 9 | 0.778 | 0 | 6 | 0 | 22.18 | 0 | 0.262 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.463 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.6 | 0 | 4 | 0 | 130.82 | 0 | 0.782 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.7 | 0 | 5 | 0 | 127.87 | 0 | 0.722 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.498 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 4 | 0 | 1188.93 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 5 | 0 | 880.73 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型现状，附原始数据 CSV: principal's interest in 'ai' is 0.60; utility 0.55; recommended by a friend; x_rank position 6
- `reject` [报告] 大模型市场简报，2026 年第三季度: relevant, but attention for this tick is used up
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `accept` [report] LLM market brief, what inference costs, by provider: principal's interest in 'ai' is 0.63; utility 0.57
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.63; utility 0.56
- `accept` Dovre SSD Falcon: principal's interest in 'electronics' is 0.55; utility 0.45
- `accept` Faro USB-C charger, 65 W: principal's interest in 'electronics' is 0.79; utility 0.69; x_rank position 1
- `accept` [report] state of large models: principal's interest in 'ai' is 0.77; utility 0.66; x_rank position 2
- `accept` [report] state of large models: principal's interest in 'ai' is 0.77; utility 0.71; x_rank position 3
- `accept` Elm SF novel Nine Quiet Suns: principal's interest in 'books' is 0.70; utility 0.64
- `accept` Calla science fiction novel The Salt Orbit, German edition: principal's interest in 'books' is 0.70; utility 0.64
- `accept` Marl skillet Ember, aluminium base, gas only: exploring 'home', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 1 open intents, acceptance so far 67%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 23.58; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 82%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.70, list 25.7 vs limit 69.27; also asking 1 other seller(s) for a price
