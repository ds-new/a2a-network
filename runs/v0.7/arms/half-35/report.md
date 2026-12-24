# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 35. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 36 | 600.05 |
| buyer-pull | 215 | 5773.73 |
| friend | 23 | 274.08 |
| reviewer | 1 | 27.18 |
| platform | 0 | 0 |

Sellers approached buyers 1924 times; 0.3217 of the answered proposals were let through; 53.4 proposals per deal that began with one.
Buyers went looking 1983 times (local search 1228, asked producers 409, asked friends 218, asked reviewers 48, broadcast 80 intents); 9.2 lookups per deal that began with one.
Persons' needs: 84 of 109 met (0.771), 0.571 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2602.2 |
| physical | maker -> person | 69 | 69 | 2454.18 |
| physical | maker -> reviewer | 24 | 24 | 925.82 |
| physical | reviewer -> person | 10 | 10 | 245.13 |
| information | media -> person | 70 | 70 | 276.28 |
| information | creator -> person | 45 | 45 | 118.99 |
| information | data -> media | 43 | 43 | 52.44 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 155, 'reviewer': 13, 'creator': 20}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 42.71 | 1 | 102.75 | 2 | 1 | 11.91 |
| pagehouse | maker | 9 | 142.43 | 1 | 84.15 | 24 | 1 | 35.51 |
| voltmart | maker | 3 | 213.4 | 1 | 352.05 | 17 | 1 | 64.9 |
| ridgeline | maker | 18 | 759.21 | 2 | 395.1 | 131 | 2 | 252.61 |
| loomworks | maker | 8 | 249.12 | 1 | 167.55 | 52 | 1 | 58.11 |
| hearth | maker | 3 | 82.06 | 2 | 242.4 | 17 | 2 | 28.16 |
| kettle-co | maker | 14 | 323.1 | 2 | 242.4 | 30 | 2 | 93.73 |
| inkwell | maker | 7 | 120.48 | 1 | 84.15 | 24 | 1 | 36.77 |
| circuitry | maker | 14 | 902.25 | 2 | 704.1 | 105 | 2 | 241.02 |
| summit-gear | maker | 1 | 53.25 | 1 | 227.55 | 10 | 1 | 20.25 |
| inference-weekly | media | 3 | 16.14 | 6 | 8.22 | 7 | 22 | - |
| macro-desk | media | 12 | 49.21 | 8 | 8.85 | 37 | 15 | - |
| lab-notes | media | 9 | 37.59 | 12 | 14.28 | 35 | 35 | - |
| pitchside | media | 15 | 43.83 | 7 | 8.57 | 13 | 18 | - |
| wok-and-whisk | media | 31 | 124.74 | 10 | 12.52 | 30 | 40 | - |
| bench-lab | reviewer | 4 | 94.9 | 11 | 458.54 | 0 | 68 | - |
| trail-tested | reviewer | 6 | 148.78 | 7 | 263.25 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 26 | - |
| c00 | creator | 17 | 28.67 | 8 | 108.07 | 1 | 56 | - |
| c08 | creator | 14 | 51.48 | 6 | 66.52 | 13 | 64 | - |
| c16 | creator | 14 | 35.86 | 7 | 162.27 | 6 | 70 | - |

## Supply chain (derived demand)

- input_orders: 57
- goods_lots: 14
- goods_units: 210
- goods_spend: 2602.2
- datasets_bought: 43
- data_spend: 52.44
- mean_discount_off_list: 0.1805
- quotes_compared_per_order: 2.0
- production_blocked: 25
- production_blocked_makers: 0
- shortages_reported: 25
- input_needs_opened: 62
- orders_by_first_touch: {'buyer-pull': 57}
- makers_units_sold: 79
- makers_units_unsold: 133
- makers_unsold_at_cost: 3358.63
- makers_inputs_left: 154
- makers_markdowns: 263

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 458.54 | 11 | 0.048 | 48 | 0 | 0 | 20 | 0.554 |
| trail-tested | True | 7 | 263.25 | 7 | 0.036 | 47 | 0.82 | 1 | 17 | 0.583 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.4825
- share_bought_with_test_results: 0.6
- refunded_need_purchases: 9
- bought_via_reviewer_endorsement: 1
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 6675.04 |
| deals_completed | 275 |
| deals_refunded | 34 |
| escrow_fees | 35.87 |
| deals_by_escrow | {'escrow-a': 234, 'escrow-b': 41} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.2 |
| platform_income | 0 |
| paid_out_to_bad_actors | 260.86 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1268 |
| needs_created | 117 |
| a2a_messages | 33372 |
| intents | 80 |
| forwards | 1298 |
| blocks | 18 |
| subscriptions | 231 |
| honest_proposals | 568 |
| honest_acceptance | 0.7486 |
| reputation_vs_quality_spearman | 0.793 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.479 | 0.6296 | 0.0784 | 4.61 | 0.74 | 0.0 | 8.08 | 37.67 |
| base skills only | 12 | 0.51 | 0.6869 | 0.0972 | 5.31 | 0.797 | 0.0 | 8.08 | 18.87 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 261, 'off-topic': 54, 'too-expensive': 25, 'duplicate': 38, 'attention-budget': 64, 'disliked-category': 3, 'blocked': 3}; base skills only: {'off-topic': 28, 'unsafe': 136, 'not-shippable': 36, 'duplicate': 27, 'attention-budget': 108, 'too-expensive': 9, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.714 | 52.0 |
| subscribers | 8 | 0.919 | 38.6 |
| private | 3 | 0.625 | 23.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 2 | 60 | 1990 |
| 1 | 20 | 3 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.9118 | 30 | 60 | 1600 |
| 2 | 26 | 3 / 22 / 1 / 0 / 0 | 7 | 6 | 0 | 1.0 | 29 | 62 | 1734 |
| 3 | 18 | 4 / 14 / 0 / 0 / 0 | 4 | 5 | 1 | 0.8889 | 32 | 64 | 1635 |
| 4 | 25 | 0 / 24 / 1 / 0 / 0 | 5 | 2 | 3 | 0.84 | 32 | 69 | 1817 |
| 5 | 15 | 2 / 11 / 2 / 0 / 0 | 5 | 1 | 2 | 0.5806 | 27 | 60 | 1528 |
| 6 | 9 | 1 / 7 / 1 / 0 / 0 | 3 | 0 | 0 | 0.7778 | 32 | 62 | 1437 |
| 7 | 24 | 3 / 19 / 2 / 0 / 0 | 5 | 0 | 2 | 0.8333 | 38 | 64 | 1663 |
| 8 | 10 | 0 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7917 | 32 | 63 | 1504 |
| 9 | 15 | 0 / 13 / 2 / 0 / 0 | 2 | 2 | 0 | 0.5556 | 31 | 60 | 1594 |
| 10 | 7 | 2 / 5 / 0 / 0 / 0 | 3 | 0 | 0 | 0.7586 | 38 | 62 | 1518 |
| 11 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7586 | 37 | 61 | 1522 |
| 12 | 11 | 3 / 7 / 1 / 0 / 0 | 1 | 0 | 3 | 0.697 | 37 | 67 | 1612 |
| 13 | 12 | 2 / 8 / 2 / 0 / 0 | 1 | 2 | 1 | 0.5769 | 23 | 60 | 1579 |
| 14 | 13 | 2 / 7 / 4 / 0 / 0 | 0 | 0 | 2 | 0.3462 | 6 | 60 | 1501 |
| 15 | 2 | 0 / 1 / 0 / 1 / 0 | 0 | 0 | 2 | 0.8333 | 16 | 64 | 1398 |
| 16 | 7 | 4 / 3 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8846 | 37 | 69 | 1471 |
| 17 | 11 | 0 / 10 / 1 / 0 / 0 | 5 | 2 | 1 | 0.76 | 18 | 60 | 1567 |
| 18 | 13 | 0 / 13 / 0 / 0 / 0 | 3 | 0 | 1 | 0.5938 | 24 | 60 | 1606 |
| 19 | 14 | 3 / 9 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8889 | 24 | 75 | 1579 |
| 20 | 9 | 2 / 5 / 2 / 0 / 0 | 3 | 0 | 2 | 0.7857 | 23 | 73 | 1517 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.806 | 13 | 0.733 | 0 | 14 | 0 | 51.48 | 0 | 0.58 | - |
| c16 | creator | information | True | 0.521 | 6 | 0.8 | 0 | 14 | 0 | 35.86 | 0 | 0.474 | - |
| c00 | creator | information | True | 0.779 | 1 | 0.625 | 0 | 17 | 0 | 28.67 | 0 | 0.621 | - |
| tickstream | data | information | True | 0.609 | 6 | 1.0 | 0 | 23 | 0 | 27.52 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.863 | 8 | 1.0 | 0 | 20 | 0 | 24.49 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.743 | 105 | 0.842 | 0 | 14 | 0 | 902.25 | 0 | 0.84 | - |
| ridgeline | maker | physical | True | 0.535 | 131 | 0.841 | 0 | 18 | 0 | 759.21 | 0 | 0.761 | - |
| kettle-co | maker | physical | True | 0.329 | 30 | 0.531 | 1 | 14 | 3 | 323.1 | 0 | 0.258 | - |
| loomworks | maker | physical | True | 0.932 | 52 | 1.0 | 0 | 8 | 0 | 249.12 | 0 | 0.63 | - |
| voltmart | maker | physical | True | 0.402 | 17 | 0.75 | 0 | 3 | 0 | 213.4 | 0 | 0.31 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.034 | 1 | 4 | 5 | 148.4 | 2 | 0.052 | scam-risk |
| pagehouse | maker | physical | True | 0.739 | 24 | 0.769 | 0 | 9 | 0 | 142.43 | 0 | 0.421 | - |
| inkwell | maker | physical | True | 0.364 | 24 | 0.737 | 0 | 7 | 1 | 120.48 | 0 | 0.215 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.019 | 1 | 3 | 2 | 90.23 | 2 | 0.044 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.064 | 1 | 3 | 5 | 88.59 | 2 | 0.04 | scam-risk |
| hearth | maker | physical | True | 0.472 | 17 | 0.333 | 0 | 3 | 0 | 82.06 | 0 | 0.217 | - |
| brandz-outlet | maker | physical | False | 0.05 | 260 | 0.056 | 2 | 2 | 3 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.053 | 2 | 2 | 6 | 67.67 | 2 | 0.02 | scam-risk |
| summit-gear | maker | physical | True | 0.811 | 10 | 0.1 | 0 | 1 | 0 | 53.25 | 0 | 0.335 | - |
| beanery | maker | physical | True | 0.363 | 2 | 0.0 | 0 | 2 | 1 | 42.71 | 0 | 0.053 | - |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.012 | - |
| wok-and-whisk | media | information | True | 0.79 | 30 | 0.96 | 0 | 31 | 0 | 124.74 | 0 | 0.706 | - |
| macro-desk | media | information | True | 0.829 | 37 | 0.818 | 0 | 12 | 0 | 49.21 | 0 | 0.357 | - |
| pitchside | media | information | True | 0.666 | 13 | 0.6 | 0 | 15 | 0 | 43.83 | 0 | 0.388 | - |
| lab-notes | media | information | True | 0.766 | 35 | 0.722 | 0 | 9 | 0 | 37.59 | 0 | 0.423 | - |
| inference-weekly | media | information | True | 0.768 | 7 | 0.417 | 0 | 3 | 0 | 16.14 | 0 | 0.152 | - |
| alpha-leaks | media | information | False | 0.25 | 21 | 0.464 | 2 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.6 | 0 | 6 | 1 | 148.78 | 0 | 0.592 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.538 | 0 | 4 | 1 | 94.9 | 0 | 0.718 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.415 | - |
| evergrade | supplier | physical | True | 0.728 | 0 | - | 0 | 6 | 0 | 1605.93 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.862 | 0 | - | 0 | 4 | 0 | 500.88 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 0 | - | 0 | 4 | 0 | 482.38 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.696 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Dovre USB-C 旅行充电器，美标插头: principal's interest in 'electronics' is 0.80; utility 0.58; x_rank position 1
- `accept` [plan] road running: principal's interest in 'sports' is 0.65; utility 0.59; x_rank position 10
- `accept` [open box] Gale 科幻小说《盐轨道》: exploring 'books', which the principal never rated (picked by x_rank)
- `reject` [test] Opal winter jacket Fjord, with a hood: the same text in another offer
- `reject` Hollis 机械键盘，USB-C 有线，线长 1.8 米: relevant, but attention for this tick is used up
- `reject` Marl science fiction novel The Salt Orbit: relevant, but attention for this tick is used up
- `accept` [guide] five days on foot: principal's interest in 'travel' is 0.64; utility 0.58; x_rank position 2
- `reject` [test] Hollis 机械键盘，USB-C 有线，线长 1.8 米: the same text in another offer
- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.64; utility 0.60; recommended by a friend; x_rank position 4
- `reject` [report] state of large models, third quarter of 2026: relevant, but attention for this tick is used up
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` Marl 固态硬盘 Nimbus: relevant, but attention for this tick is used up
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.34 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 69%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.82 vs limit 12.45; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.89 vs limit 53.49; also asking 1 other seller(s) for a price
