# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 542.76 |
| buyer-pull | 214 | 5617.85 |
| friend | 16 | 282.27 |
| reviewer | 2 | 80.79 |
| platform | 0 | 0 |

Sellers approached buyers 1927 times; 0.307 of the answered proposals were let through; 50.7 proposals per deal that began with one.
Buyers went looking 1700 times (local search 1131, asked producers 316, asked friends 141, asked reviewers 45, broadcast 67 intents); 7.9 lookups per deal that began with one.
Persons' needs: 85 of 98 met (0.867), 0.541 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 76 | 76 | 2568.3 |
| physical | supplier -> maker | 14 | 210 | 2292.0 |
| physical | maker -> reviewer | 26 | 26 | 1018.33 |
| physical | reviewer -> person | 7 | 7 | 185.65 |
| information | media -> person | 70 | 70 | 283.26 |
| information | creator -> person | 38 | 38 | 127.2 |
| information | data -> media | 39 | 39 | 48.93 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 156, 'reviewer': 5, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 14 | 299.49 | 2 | 201.3 | 31 | 2 | 92.34 |
| pagehouse | maker | 1 | 19.86 | 1 | 89.25 | 10 | 1 | 7.76 |
| voltmart | maker | 4 | 253.75 | 1 | 330.15 | 10 | 1 | 60.74 |
| ridgeline | maker | 20 | 790.45 | 2 | 403.2 | 99 | 2 | 220.03 |
| loomworks | maker | 9 | 332.72 | 1 | 167.85 | 75 | 1 | 116.9 |
| hearth | maker | 6 | 136.88 | 2 | 229.05 | 34 | 2 | 36.56 |
| kettle-co | maker | 9 | 222.99 | 2 | 229.05 | 50 | 2 | 59.38 |
| inkwell | maker | 9 | 149.72 | 1 | 89.25 | 25 | 1 | 42.77 |
| circuitry | maker | 9 | 568.15 | 1 | 330.15 | 25 | 1 | 152.59 |
| summit-gear | maker | 10 | 440.42 | 1 | 222.75 | 35 | 1 | 113.57 |
| inference-weekly | media | 6 | 23.44 | 6 | 7.26 | 37 | 21 | - |
| macro-desk | media | 8 | 33.07 | 6 | 7.06 | 27 | 13 | - |
| lab-notes | media | 15 | 43.54 | 10 | 12.16 | 11 | 29 | - |
| pitchside | media | 7 | 24.51 | 6 | 7.95 | 9 | 14 | - |
| wok-and-whisk | media | 34 | 155.46 | 11 | 14.5 | 71 | 32 | - |
| bench-lab | reviewer | 3 | 75.98 | 10 | 361.32 | 0 | 69 | - |
| trail-tested | reviewer | 4 | 108.55 | 8 | 384.97 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 5 | 17.31 | 4 | 33.59 | 0 | 72 | - |
| c08 | creator | 19 | 61.76 | 7 | 221.33 | 12 | 72 | - |
| c16 | creator | 14 | 46.86 | 6 | 122.65 | 1 | 37 | - |

## Supply chain (derived demand)

- input_orders: 53
- goods_lots: 14
- goods_units: 210
- goods_spend: 2292.0
- datasets_bought: 39
- data_spend: 48.93
- mean_discount_off_list: 0.1637
- quotes_compared_per_order: 2.0
- production_blocked: 14
- production_blocked_makers: 0
- shortages_reported: 14
- input_needs_opened: 57
- orders_by_first_touch: {'buyer-pull': 53}
- makers_units_sold: 91
- makers_units_unsold: 129
- makers_unsold_at_cost: 3181.13
- makers_inputs_left: 146
- makers_markdowns: 245

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 361.32 | 10 | 0.032 | 45 | 2.89 | 3 | 18 | 0.547 |
| trail-tested | True | 8 | 384.97 | 8 | 0.025 | 39 | 0 | 0 | 11 | 0.504 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 2 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.5644
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 3
- evidence_requests: 45

## Totals

| metric | value |
|---|---|
| gmv | 6523.67 |
| deals_completed | 270 |
| deals_refunded | 34 |
| escrow_fees | 37.32 |
| deals_by_escrow | {'escrow-a': 185, 'escrow-b': 85} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.12 |
| platform_income | 0 |
| paid_out_to_bad_actors | 66.94 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1273 |
| needs_created | 105 |
| a2a_messages | 32087 |
| intents | 67 |
| forwards | 1150 |
| blocks | 17 |
| subscriptions | 201 |
| honest_proposals | 577 |
| honest_acceptance | 0.7562 |
| reputation_vs_quality_spearman | 0.643 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4539 | 0.6831 | 0.0387 | 4.51 | 0.868 | 0.0 | 7.17 | 18.7 |
| base skills only | 12 | 0.4471 | 0.6453 | 0.0328 | 5.08 | 0.867 | 0.0 | 8.75 | 28.5 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 185, 'duplicate': 46, 'too-expensive': 24, 'attention-budget': 81, 'off-topic': 35, 'blocked': 2}; base skills only: {'off-topic': 63, 'not-shippable': 36, 'unsafe': 103, 'blocked': 7, 'duplicate': 27, 'attention-budget': 40, 'too-expensive': 23, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.91 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.833 | 53.8 |
| subscribers | 8 | 0.875 | 36.0 |
| private | 3 | 1.0 | 18.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 2 | 0 | 0.5714 | 2 | 60 | 2057 |
| 1 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 4 | 0 | 1.0 | 20 | 60 | 1421 |
| 2 | 26 | 2 / 22 / 2 / 0 / 0 | 7 | 6 | 0 | 1.0 | 21 | 61 | 1703 |
| 3 | 19 | 2 / 15 / 2 / 0 / 0 | 3 | 5 | 0 | 0.6818 | 20 | 62 | 1640 |
| 4 | 24 | 3 / 19 / 2 / 0 / 0 | 7 | 3 | 1 | 0.6667 | 42 | 67 | 1723 |
| 5 | 19 | 3 / 15 / 1 / 0 / 0 | 3 | 2 | 0 | 0.617 | 25 | 60 | 1573 |
| 6 | 13 | 2 / 10 / 1 / 0 / 0 | 4 | 0 | 0 | 0.5625 | 35 | 62 | 1445 |
| 7 | 12 | 2 / 10 / 0 / 0 / 0 | 3 | 0 | 0 | 0.525 | 28 | 64 | 1415 |
| 8 | 17 | 5 / 11 / 1 / 0 / 0 | 2 | 0 | 2 | 0.7097 | 24 | 63 | 1565 |
| 9 | 16 | 1 / 14 / 1 / 0 / 0 | 1 | 2 | 1 | 0.7059 | 22 | 61 | 1525 |
| 10 | 11 | 2 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7576 | 41 | 62 | 1430 |
| 11 | 7 | 4 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6857 | 33 | 61 | 1423 |
| 12 | 11 | 0 / 11 / 0 / 0 / 0 | 1 | 0 | 2 | 0.96 | 37 | 70 | 1645 |
| 13 | 13 | 2 / 8 / 2 / 1 / 0 | 2 | 0 | 3 | 0.8529 | 39 | 60 | 1484 |
| 14 | 8 | 0 / 8 / 0 / 0 / 0 | 4 | 0 | 1 | 0.7879 | 35 | 64 | 1479 |
| 15 | 4 | 2 / 1 / 1 / 0 / 0 | 1 | 0 | 0 | 0.75 | 11 | 72 | 1286 |
| 16 | 16 | 3 / 13 / 0 / 0 / 0 | 3 | 0 | 1 | 0.8846 | 32 | 64 | 1513 |
| 17 | 15 | 1 / 14 / 0 / 0 / 0 | 2 | 2 | 0 | 1.0 | 28 | 60 | 1506 |
| 18 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 0 | 1 | 0.9444 | 35 | 60 | 1462 |
| 19 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9565 | 29 | 70 | 1404 |
| 20 | 1 | 0 / 0 / 0 / 1 / 0 | 0 | 0 | 0 | 0.9091 | 18 | 72 | 1388 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 12 | 0.6 | 0 | 19 | 0 | 61.76 | 0 | 0.759 | - |
| c16 | creator | information | True | 0.636 | 1 | 0.0 | 0 | 14 | 0 | 46.86 | 0 | 0.568 | - |
| c00 | creator | information | True | 0.562 | 0 | 0.0 | 0 | 5 | 0 | 17.31 | 0 | 0.331 | - |
| fieldwire | data | information | True | 0.86 | 7 | 1.0 | 0 | 20 | 0 | 25.41 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.743 | 8 | 1.0 | 0 | 19 | 0 | 23.13 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 99 | 0.803 | 2 | 20 | 3 | 790.45 | 0 | 0.735 | - |
| circuitry | maker | physical | True | 0.6 | 25 | 0.75 | 0 | 9 | 0 | 568.15 | 0 | 0.555 | - |
| summit-gear | maker | physical | True | 0.402 | 35 | 0.743 | 0 | 10 | 1 | 440.42 | 0 | 0.352 | - |
| loomworks | maker | physical | True | 0.461 | 75 | 0.787 | 1 | 9 | 1 | 332.72 | 0 | 0.609 | - |
| beanery | maker | physical | True | 0.34 | 31 | 0.839 | 0 | 14 | 1 | 299.49 | 0 | 0.596 | - |
| voltmart | maker | physical | True | 0.49 | 10 | 1.0 | 0 | 4 | 0 | 253.75 | 0 | 0.366 | - |
| kettle-co | maker | physical | True | 0.815 | 50 | 0.722 | 0 | 9 | 0 | 222.99 | 0 | 0.678 | - |
| inkwell | maker | physical | True | 0.89 | 25 | 0.933 | 0 | 9 | 0 | 149.72 | 0 | 0.587 | - |
| hearth | maker | physical | True | 0.828 | 34 | 0.667 | 0 | 6 | 0 | 136.88 | 0 | 0.659 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.014 | 1 | 3 | 5 | 90.16 | 2 | 0.051 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.0 | 3 | 2 | 6 | 67.67 | 2 | 0.021 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.007 | 0 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.007 | 1 | 2 | 5 | 67.67 | 2 | 0.02 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.021 | 1 | 2 | 3 | 44.05 | 2 | 0.023 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 10 | 1.0 | 0 | 1 | 0 | 19.86 | 0 | 0.149 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | - |
| wok-and-whisk | media | information | True | 0.614 | 71 | 0.92 | 0 | 34 | 0 | 155.46 | 0 | 0.837 | - |
| lab-notes | media | information | True | 0.687 | 11 | 0.5 | 0 | 15 | 0 | 43.54 | 0 | 0.458 | - |
| macro-desk | media | information | True | 0.714 | 27 | 0.611 | 0 | 8 | 0 | 33.07 | 0 | 0.413 | - |
| pitchside | media | information | True | 0.551 | 9 | 1.0 | 0 | 7 | 0 | 24.51 | 0 | 0.25 | - |
| inference-weekly | media | information | True | 0.576 | 37 | 0.848 | 0 | 6 | 0 | 23.44 | 0 | 0.304 | - |
| alpha-leaks | media | information | False | 0.25 | 15 | 0.2 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 0 | 108.55 | 0 | 0.815 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.364 | 0 | 3 | 0 | 75.98 | 0 | 0.864 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.564 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 4 | 0 | 912.52 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 5 | 0 | 800.43 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 5 | 0 | 567.61 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [article] far away: principal's interest in 'science' is 0.84; utility 0.74; recommended by a friend
- `accept` [简报] 利率展望，中国人民银行: principal's interest in 'markets' is 0.49; utility 0.43
- `accept` Iven SF novel Nine Quiet Suns: principal's interest in 'books' is 0.33; utility 0.30
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.75; utility 0.70
- `accept` Dovre trail shoe Kestrel: principal's interest in 'outdoor' is 0.59; utility 0.52
- `accept` Lumen 帐篷 Ridge，三季帐: principal's interest in 'outdoor' is 0.59; utility 0.52
- `accept` [简报] 央行动向，两页: exploring 'markets', which the principal never rated (picked by x_rank)
- `reject` [recipe] festive cake: above the principal's price ceiling
- `reject` [报告] 大模型市场简报: above the principal's price ceiling
- `accept` Dovre city parka Alder, bright red: principal's interest in 'apparel' is 0.76; utility 0.58
- `accept` Nord 冬季外套 Fjord，带帽子: principal's interest in 'apparel' is 0.76; utility 0.58
- `accept` Nord skillet Ember, Teflon coating: principal's interest in 'home' is 0.64; utility 0.58
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.73, list 7.99 vs limit 27.96; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.32 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
