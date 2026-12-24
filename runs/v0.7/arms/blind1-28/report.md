# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 35 | 813.42 |
| buyer-pull | 197 | 5154.1 |
| friend | 23 | 203.47 |
| reviewer | 2 | 45.58 |
| platform | 0 | 0 |

Sellers approached buyers 1807 times; 0.233 of the answered proposals were let through; 51.6 proposals per deal that began with one.
Buyers went looking 1159 times (local search 1006, asked producers 81, asked friends 8, asked reviewers 35, broadcast 29 intents); 5.9 lookups per deal that began with one.
Persons' needs: 63 of 80 met (0.787), 0.667 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2423.85 |
| physical | maker -> person | 79 | 79 | 2421.67 |
| physical | maker -> reviewer | 22 | 22 | 824.41 |
| physical | reviewer -> person | 9 | 9 | 212.18 |
| information | media -> person | 47 | 47 | 184.47 |
| information | creator -> person | 52 | 52 | 109.98 |
| information | data -> media | 33 | 33 | 40.01 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 23, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.27 | 1 | 100.95 | 26 | 1 | 10.47 |
| pagehouse | maker | 13 | 227.84 | 1 | 82.8 | 55 | 1 | 74.86 |
| voltmart | maker | 3 | 189.7 | 1 | 324.45 | 36 | 1 | 46.57 |
| ridgeline | maker | 6 | 242.12 | 2 | 382.8 | 48 | 2 | 60.62 |
| loomworks | maker | 11 | 361.7 | 2 | 327.6 | 27 | 2 | 99.77 |
| hearth | maker | 17 | 403.03 | 2 | 226.5 | 81 | 2 | 119.73 |
| kettle-co | maker | 16 | 373.53 | 3 | 352.5 | 74 | 3 | 97.33 |
| inkwell | maker | 9 | 160.69 | 1 | 82.8 | 35 | 1 | 52.87 |
| circuitry | maker | 9 | 590.12 | 1 | 324.45 | 52 | 1 | 166.1 |
| summit-gear | maker | 6 | 296.76 | 1 | 219 | 10 | 1 | 102.16 |
| inference-weekly | media | 9 | 28.57 | 8 | 9.6 | 0 | 14 | - |
| macro-desk | media | 8 | 30.59 | 4 | 5.32 | 4 | 4 | - |
| lab-notes | media | 8 | 36.45 | 10 | 12.04 | 16 | 19 | - |
| pitchside | media | 15 | 56.8 | 7 | 8.31 | 7 | 12 | - |
| wok-and-whisk | media | 7 | 29.31 | 4 | 4.74 | 4 | 24 | - |
| bench-lab | reviewer | 3 | 83.08 | 7 | 274.58 | 2 | 62 | - |
| trail-tested | reviewer | 6 | 127.84 | 11 | 413.81 | 3 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 4 | 136.02 | 0 | 36 | - |
| c00 | creator | 6 | 18.54 | 12 | 154.45 | 0 | 47 | - |
| c08 | creator | 37 | 60.43 | 5 | 140.81 | 0 | 39 | - |
| c16 | creator | 9 | 27.66 | 8 | 69.53 | 0 | 37 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 15
- goods_units: 225
- goods_spend: 2423.85
- datasets_bought: 33
- data_spend: 40.01
- mean_discount_off_list: 0.1508
- quotes_compared_per_order: 2.0
- production_blocked: 9
- production_blocked_makers: 1
- shortages_reported: 9
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 93
- makers_units_unsold: 130
- makers_unsold_at_cost: 3212.3
- makers_inputs_left: 158
- makers_markdowns: 224

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.58 | 7 | 0.037 | 32 | 0 | 0 | 21 | 0.6 |
| trail-tested | True | 11 | 413.81 | 11 | 0.031 | 35 | 0.91 | 1 | 18 | 0.651 |
| deal-radar | False | 4 | 136.02 | 4 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 17
- mean_true_quality_bought: 0.7286
- share_bought_with_test_results: 0.529
- refunded_need_purchases: 80
- bought_via_reviewer_endorsement: 1
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6216.57 |
| deals_completed | 257 |
| deals_refunded | 97 |
| escrow_fees | 34.57 |
| deals_by_escrow | {'escrow-a': 177, 'escrow-b': 80} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.46 |
| platform_income | 0 |
| paid_out_to_bad_actors | 204.03 |
| passed_between_bad_actors | 135.34 |
| money_conserved | True |
| offers_published | 1129 |
| needs_created | 87 |
| a2a_messages | 31965 |
| intents | 29 |
| forwards | 1144 |
| blocks | 14 |
| subscriptions | 206 |
| honest_proposals | 488 |
| honest_acceptance | 0.8048 |
| reputation_vs_quality_spearman | 0.666 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5102 | 0.6637 | 0.0435 | 4.84 | 0.848 | 0.0 | 8.67 | 37.77 |
| base skills only | 12 | 0.4999 | 0.646 | 0.0571 | 4.8 | 0.706 | 0.0 | 6.92 | 31.37 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 164, 'off-topic': 45, 'too-expensive': 7, 'attention-budget': 69, 'blocked': 1, 'duplicate': 14}; base skills only: {'unsafe': 172, 'not-shippable': 32, 'off-topic': 14, 'attention-budget': 27, 'too-expensive': 3, 'duplicate': 13}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 47.9 |
| subscribers | 8 | 0.788 | 30.6 |
| private | 3 | 0.714 | 19.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2020 |
| 1 | 18 | 5 / 13 / 0 / 0 / 0 | 2 | 4 | 0 | 1.0 | 34 | 60 | 1528 |
| 2 | 25 | 2 / 23 / 0 / 0 / 0 | 9 | 5 | 0 | 1.0 | 30 | 60 | 1714 |
| 3 | 13 | 1 / 10 / 2 / 0 / 0 | 1 | 6 | 0 | 0.75 | 14 | 62 | 1419 |
| 4 | 14 | 4 / 10 / 0 / 0 / 0 | 4 | 2 | 0 | 0.8 | 29 | 64 | 1561 |
| 5 | 15 | 1 / 14 / 0 / 0 / 0 | 2 | 1 | 0 | 0.6154 | 18 | 60 | 1467 |
| 6 | 20 | 1 / 16 / 3 / 0 / 0 | 4 | 0 | 0 | 0.7 | 16 | 62 | 1557 |
| 7 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 0 | 0.3077 | 14 | 64 | 1482 |
| 8 | 13 | 1 / 11 / 1 / 0 / 0 | 3 | 0 | 0 | 0.8095 | 37 | 63 | 1690 |
| 9 | 17 | 1 / 14 / 2 / 0 / 0 | 3 | 0 | 0 | 0.8947 | 50 | 60 | 1618 |
| 10 | 19 | 6 / 12 / 1 / 0 / 0 | 3 | 0 | 1 | 0.9286 | 45 | 60 | 1601 |
| 11 | 14 | 1 / 11 / 1 / 1 / 0 | 1 | 0 | 2 | 0.7857 | 32 | 66 | 1470 |
| 12 | 11 | 3 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 19 | 62 | 1507 |
| 13 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 2 | 3 | 0.9231 | 13 | 60 | 1375 |
| 14 | 7 | 0 / 6 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8235 | 31 | 64 | 1376 |
| 15 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9524 | 38 | 60 | 1426 |
| 16 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 0 | 0.5833 | 13 | 69 | 1497 |
| 17 | 11 | 2 / 9 / 0 / 0 / 0 | 2 | 2 | 0 | 1.0 | 11 | 60 | 1475 |
| 18 | 7 | 0 / 3 / 3 / 1 / 0 | 1 | 0 | 0 | 0.6667 | 11 | 60 | 1396 |
| 19 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5714 | 4 | 70 | 1317 |
| 20 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6364 | 23 | 72 | 1469 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 0 | - | 0 | 37 | 0 | 60.43 | 0 | 0.804 | - |
| c16 | creator | information | True | 0.51 | 0 | - | 0 | 9 | 0 | 27.66 | 0 | 0.474 | - |
| c00 | creator | information | True | 0.855 | 0 | - | 0 | 6 | 0 | 18.54 | 0 | 0.5 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 17 | 0 | 20.32 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.791 | 3 | 1.0 | 0 | 16 | 0 | 19.36 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 52 | 0.677 | 0 | 9 | 5 | 590.12 | 0 | 0.516 | - |
| hearth | maker | physical | True | 0.796 | 81 | 0.784 | 0 | 17 | 7 | 403.03 | 0 | 0.778 | - |
| kettle-co | maker | physical | True | 0.871 | 74 | 0.788 | 0 | 16 | 1 | 373.53 | 2 | 0.957 | - |
| loomworks | maker | physical | True | 0.876 | 27 | 0.588 | 0 | 11 | 7 | 361.7 | 3 | 0.683 | - |
| summit-gear | maker | physical | True | 0.75 | 10 | 0.833 | 0 | 6 | 2 | 296.76 | 0 | 0.299 | - |
| ridgeline | maker | physical | True | 0.711 | 48 | 0.808 | 0 | 6 | 7 | 242.12 | 0 | 0.501 | - |
| pagehouse | maker | physical | True | 0.77 | 55 | 0.938 | 0 | 13 | 6 | 227.84 | 0 | 0.652 | - |
| voltmart | maker | physical | True | 0.742 | 36 | 0.643 | 0 | 3 | 10 | 189.7 | 0 | 0.524 | - |
| inkwell | maker | physical | True | 0.682 | 35 | 0.947 | 0 | 9 | 1 | 160.69 | 0 | 0.607 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 252 | 0.0 | 1 | 3 | 6 | 133.06 | 2 | 0.062 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.037 | 0 | 3 | 8 | 90.23 | 2 | 0.069 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.015 | 1 | 2 | 9 | 67.67 | 2 | 0.027 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.007 | 2 | 1 | 3 | 45.11 | 2 | 0.013 | scam-risk |
| beanery | maker | physical | True | 0.943 | 26 | 0.929 | 0 | 2 | 2 | 41.27 | 0 | 0.271 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 2 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.0 | - |
| pitchside | media | information | True | 0.584 | 7 | 1.0 | 0 | 15 | 0 | 56.8 | 0 | 0.434 | - |
| lab-notes | media | information | True | 0.809 | 16 | 0.929 | 0 | 8 | 0 | 36.45 | 0 | 0.33 | - |
| macro-desk | media | information | True | 0.726 | 4 | 1.0 | 0 | 8 | 0 | 30.59 | 0 | 0.358 | - |
| wok-and-whisk | media | information | True | 0.597 | 4 | 0.667 | 0 | 7 | 0 | 29.31 | 0 | 0.512 | - |
| inference-weekly | media | information | True | 0.556 | 0 | - | 0 | 9 | 0 | 28.57 | 0 | 0.188 | - |
| alpha-leaks | media | information | False | 0.25 | 1 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.004 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 3 | - | 0 | 6 | 10 | 127.84 | 0 | 0.847 | - |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.0 | 0 | 3 | 5 | 83.08 | 0 | 0.768 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.405 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1670.87 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 5 | 0 | 576.11 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 2 | 0 | 164.78 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [菜谱] 夹层蛋糕: principal's interest in 'cooking' is 0.42; utility 0.36; x_rank position 3
- `accept` [recipe] layer cake, butter cream and six eggs: principal's interest in 'cooking' is 0.42; utility 0.39; x_rank position 9
- `accept` [报告] 大模型现状: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` Juno winter jacket Fjord: principal's interest in 'apparel' is 0.74; utility 0.56
- `accept` [plan] road running: principal's interest in 'sports' is 0.57; utility 0.53
- `reject` Gale table lamp Orbit: above the principal's price ceiling
- `accept` [recipe] layer cake, butter cream and six eggs: principal's interest in 'cooking' is 0.61; utility 0.57; x_rank position 1
- `accept` [article] looking up, text only: principal's interest in 'science' is 0.73; utility 0.66; x_rank position 3
- `accept` [open box] Hollis 耶加雪菲咖啡: principal's interest in 'coffee' is 0.47; utility 0.42; x_rank position 4
- `reject` [report] state of large models, where training data comes from: does not match what the principal likes
- `reject` [报告] 大模型现状，附原始数据 CSV: does not match what the principal likes
- `reject` [report] state of large models, first quarter of 2026: does not match what the principal likes
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 87%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 2 open intents, acceptance so far 60%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
