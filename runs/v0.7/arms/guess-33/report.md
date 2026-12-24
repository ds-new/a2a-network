# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 42 | 723.64 |
| buyer-pull | 214 | 5234.22 |
| friend | 25 | 384.87 |
| reviewer | 3 | 53.81 |
| platform | 0 | 0 |

Sellers approached buyers 2034 times; 0.348 of the answered proposals were let through; 48.4 proposals per deal that began with one.
Buyers went looking 1636 times (local search 1111, asked producers 295, asked friends 135, asked reviewers 40, broadcast 55 intents); 7.6 lookups per deal that began with one.
Persons' needs: 78 of 92 met (0.848), 0.603 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2422.74 |
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> reviewer | 27 | 27 | 996.47 |
| physical | reviewer -> person | 14 | 14 | 332.32 |
| information | media -> person | 50 | 50 | 210.69 |
| information | creator -> person | 61 | 61 | 141.11 |
| information | data -> media | 42 | 42 | 50.71 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 2, 'media': 173, 'reviewer': 15, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 121.16 | 1 | 105.9 | 27 | 1 | 30.1 |
| pagehouse | maker | 7 | 108.36 | 1 | 87.15 | 19 | 1 | 26.03 |
| voltmart | maker | 6 | 401.1 | 1 | 345.6 | 41 | 1 | 119.94 |
| ridgeline | maker | 12 | 500.92 | 2 | 395.7 | 110 | 2 | 158.43 |
| loomworks | maker | 4 | 144.62 | 1 | 172.2 | 24 | 1 | 49.66 |
| hearth | maker | 18 | 411.9 | 2 | 239.85 | 105 | 2 | 111.52 |
| kettle-co | maker | 16 | 381.89 | 2 | 239.85 | 106 | 2 | 102.33 |
| inkwell | maker | 9 | 147.47 | 1 | 87.15 | 10 | 1 | 42.52 |
| circuitry | maker | 7 | 478.94 | 1 | 345.6 | 37 | 1 | 144.32 |
| summit-gear | maker | 7 | 323.14 | 1 | 223.5 | 37 | 1 | 98.34 |
| inference-weekly | media | 4 | 17.36 | 7 | 8.61 | 8 | 13 | - |
| macro-desk | media | 5 | 21.59 | 8 | 9.02 | 35 | 17 | - |
| lab-notes | media | 16 | 65.58 | 10 | 12.32 | 57 | 21 | - |
| pitchside | media | 19 | 82.16 | 9 | 11.01 | 57 | 30 | - |
| wok-and-whisk | media | 6 | 21.53 | 8 | 9.75 | 24 | 16 | - |
| bench-lab | reviewer | 7 | 172.01 | 10 | 376.72 | 0 | 67 | - |
| trail-tested | reviewer | 7 | 158.35 | 9 | 347.71 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 20 | 36.24 | 4 | 83.08 | 0 | 43 | - |
| c08 | creator | 22 | 41.18 | 8 | 242.28 | 0 | 47 | - |
| c16 | creator | 19 | 60.08 | 8 | 104.56 | 0 | 38 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 42
- data_spend: 50.71
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 19
- production_blocked_makers: 1
- shortages_reported: 19
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 93
- makers_units_unsold: 129
- makers_unsold_at_cost: 3033.24
- makers_inputs_left: 129
- makers_markdowns: 286

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.72 | 10 | 0.024 | 40 | 0 | 0 | 21 | 0.635 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 38 | 2.16 | 3 | 13 | 0.574 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 2 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.5942
- share_bought_with_test_results: 0.667
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 3
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6396.54 |
| deals_completed | 284 |
| deals_refunded | 24 |
| escrow_fees | 34.93 |
| deals_by_escrow | {'escrow-a': 228, 'escrow-b': 56} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.9 |
| platform_income | 0 |
| paid_out_to_bad_actors | 101.43 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1431 |
| needs_created | 95 |
| a2a_messages | 32343 |
| intents | 55 |
| forwards | 1409 |
| blocks | 8 |
| subscriptions | 217 |
| honest_proposals | 709 |
| honest_acceptance | 0.7757 |
| reputation_vs_quality_spearman | 0.736 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5829 | 0.6739 | 0.0395 | 4.93 | 0.976 | 0.0 | 7.83 | 31.86 |
| base skills only | 12 | 0.5371 | 0.678 | 0.0441 | 5.13 | 0.745 | 0.0 | 9.0 | 32.77 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 41, 'unsafe': 171, 'attention-budget': 173, 'too-expensive': 24, 'duplicate': 24}; base skills only: {'not-shippable': 20, 'off-topic': 35, 'unsafe': 131, 'duplicate': 20, 'attention-budget': 41, 'too-expensive': 20, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.912 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.953 | 52.5 |
| subscribers | 8 | 0.765 | 43.2 |
| private | 3 | 0.733 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1986 |
| 1 | 19 | 3 / 15 / 1 / 0 / 0 | 4 | 6 | 0 | 0.9583 | 24 | 61 | 1605 |
| 2 | 31 | 8 / 22 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7955 | 34 | 62 | 1809 |
| 3 | 25 | 3 / 21 / 1 / 0 / 0 | 9 | 6 | 1 | 0.8966 | 42 | 62 | 1756 |
| 4 | 20 | 0 / 18 / 1 / 1 / 0 | 6 | 3 | 0 | 0.7556 | 48 | 68 | 1762 |
| 5 | 16 | 3 / 11 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7931 | 43 | 60 | 1545 |
| 6 | 19 | 3 / 13 / 3 / 0 / 0 | 4 | 0 | 2 | 0.6829 | 46 | 60 | 1561 |
| 7 | 18 | 3 / 14 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6735 | 39 | 68 | 1480 |
| 8 | 17 | 2 / 11 / 4 / 0 / 0 | 3 | 0 | 1 | 0.8276 | 36 | 64 | 1486 |
| 9 | 10 | 3 / 7 / 0 / 0 / 0 | 0 | 2 | 0 | 0.7333 | 49 | 60 | 1453 |
| 10 | 22 | 2 / 16 / 3 / 1 / 0 | 4 | 0 | 3 | 0.7143 | 48 | 60 | 1608 |
| 11 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6667 | 33 | 60 | 1471 |
| 12 | 6 | 0 / 5 / 1 / 0 / 0 | 3 | 0 | 1 | 0.697 | 34 | 66 | 1375 |
| 13 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 2 | 0 | 0.6552 | 24 | 60 | 1492 |
| 14 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 0.9 | 41 | 60 | 1415 |
| 15 | 12 | 4 / 7 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9259 | 42 | 60 | 1439 |
| 16 | 8 | 0 / 8 / 0 / 0 / 0 | 2 | 0 | 2 | 0.7727 | 36 | 68 | 1443 |
| 17 | 12 | 0 / 10 / 1 / 1 / 0 | 2 | 2 | 0 | 0.8889 | 25 | 60 | 1513 |
| 18 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7647 | 20 | 60 | 1431 |
| 19 | 7 | 1 / 4 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7619 | 22 | 70 | 1330 |
| 20 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 1 | 0.9231 | 21 | 72 | 1383 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.375 | 0 | 19 | 0 | 60.08 | 0 | 0.66 | - |
| c08 | creator | information | True | 0.744 | 0 | 0.25 | 0 | 22 | 0 | 41.18 | 0 | 0.682 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.5 | 0 | 20 | 0 | 36.24 | 0 | 0.637 | - |
| tickstream | data | information | True | 0.603 | 6 | 1.0 | 0 | 21 | 0 | 25.58 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 6 | 1.0 | 0 | 21 | 0 | 24.71 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 110 | 0.75 | 0 | 12 | 0 | 500.92 | 0 | 0.892 | - |
| circuitry | maker | physical | True | 0.566 | 37 | 0.826 | 0 | 7 | 0 | 478.94 | 0 | 0.462 | - |
| hearth | maker | physical | True | 0.304 | 105 | 0.775 | 0 | 18 | 0 | 411.9 | 0 | 0.553 | - |
| voltmart | maker | physical | True | 0.743 | 41 | 0.871 | 0 | 6 | 0 | 401.1 | 0 | 0.45 | - |
| kettle-co | maker | physical | True | 0.747 | 106 | 0.938 | 0 | 16 | 0 | 381.89 | 0 | 0.816 | - |
| summit-gear | maker | physical | True | 0.598 | 37 | 0.643 | 0 | 7 | 1 | 323.14 | 0 | 0.503 | - |
| inkwell | maker | physical | True | 0.341 | 10 | 0.889 | 0 | 9 | 1 | 147.47 | 1 | 0.235 | - |
| loomworks | maker | physical | True | 0.725 | 24 | 0.6 | 0 | 4 | 0 | 144.62 | 0 | 0.353 | - |
| beanery | maker | physical | True | 0.501 | 27 | 0.522 | 0 | 6 | 0 | 121.16 | 0 | 0.328 | - |
| pagehouse | maker | physical | True | 0.83 | 19 | 0.714 | 0 | 7 | 0 | 108.36 | 2 | 0.478 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.022 | 0 | 3 | 4 | 104.8 | 2 | 0.043 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.053 | 1 | 3 | 5 | 90.23 | 2 | 0.059 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.014 | 0 | 2 | 4 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.029 | 0 | 2 | 4 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 21.51 | 0 | 0.008 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.007 | 1 | 1 | 3 | 17.69 | 2 | 0.003 | scam-risk |
| pitchside | media | information | True | 0.735 | 57 | 0.967 | 0 | 19 | 0 | 82.16 | 0 | 0.401 | - |
| lab-notes | media | information | True | 0.904 | 57 | 0.787 | 0 | 16 | 0 | 65.58 | 0 | 0.707 | - |
| macro-desk | media | information | True | 0.914 | 35 | 0.769 | 0 | 5 | 0 | 21.59 | 0 | 0.36 | - |
| wok-and-whisk | media | information | True | 0.739 | 24 | 0.789 | 0 | 6 | 0 | 21.53 | 0 | 0.398 | - |
| inference-weekly | media | information | True | 0.899 | 8 | 0.214 | 0 | 4 | 0 | 17.36 | 0 | 0.259 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.235 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.875 | 0 | 7 | 0 | 172.01 | 0 | 0.785 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.889 | 0 | 7 | 0 | 158.35 | 0 | 0.808 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.426 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [test] Aster winter jacket Fjord, size L: the same text in another offer
- `accept` [报告] 大模型现状，GPU 供应与交期: exploring 'ai', which the principal never rated (picked by x_rank)
- `reject` Pike frying pan Hearth, 20 cm: does not match what the principal likes
- `accept` Pike 耶加雪菲咖啡，胶囊装: principal's interest in 'coffee' is 0.68; utility 0.63
- `accept` Pike 耶加雪菲咖啡，胶囊装: principal's interest in 'coffee' is 0.68; utility 0.63
- `accept` Pike house blend coffee: principal's interest in 'coffee' is 0.68; utility 0.62
- `accept` Dovre trail shoe Kestrel: principal's interest in 'outdoor' is 0.80; utility 0.70; x_rank position 2
- `accept` [test] Lumen 耶加雪菲咖啡: principal's interest in 'coffee' is 0.68; utility 0.64; x_rank position 3
- `reject` [文章] 遥远之处，配 40 张照片: above the principal's price ceiling
- `accept` Elm 科幻小说《盐轨道》: principal's interest in 'books' is 0.82; utility 0.69
- `accept` Lumen breakfast coffee: principal's interest in 'coffee' is 0.73; utility 0.66
- `accept` Pike 耶加雪菲咖啡，胶囊装: principal's interest in 'coffee' is 0.73; utility 0.66
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
