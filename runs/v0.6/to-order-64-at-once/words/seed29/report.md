# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 41 | 851.48 |
| buyer-pull | 200 | 5639.71 |
| friend | 30 | 189.56 |
| reviewer | 4 | 110.5 |
| platform | 0 | 0 |

Sellers approached buyers 1943 times; 0.3167 of the answered proposals were let through; 47.4 proposals per deal that began with one.
Buyers went looking 1882 times (local search 1214, asked producers 369, asked friends 189, asked reviewers 46, broadcast 64 intents); 9.4 lookups per deal that began with one.
Persons' needs: 66 of 98 met (0.673), 0.758 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 3122.4 |
| physical | maker -> person | 68 | 68 | 2165.62 |
| physical | maker -> reviewer | 20 | 20 | 787.68 |
| physical | reviewer -> person | 12 | 12 | 266.79 |
| information | media -> person | 76 | 76 | 297.74 |
| information | creator -> person | 40 | 40 | 102.29 |
| information | data -> media | 41 | 41 | 48.73 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 140, 'reviewer': 10, 'creator': 9}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 136.29 | 1 | 102.6 | 35 | 1 | 30.05 |
| pagehouse | maker | 11 | 173.39 | 3 | 248.4 | 30 | 3 | 45.69 |
| voltmart | maker | 11 | 701.24 | 2 | 646.8 | 80 | 2 | 194.82 |
| ridgeline | maker | 12 | 470.16 | 2 | 405.3 | 57 | 2 | 129.35 |
| loomworks | maker | 7 | 252.55 | 1 | 184.35 | 47 | 1 | 82.93 |
| hearth | maker | 8 | 185.53 | 2 | 231.45 | 50 | 2 | 54.63 |
| kettle-co | maker | 18 | 407.77 | 2 | 231.45 | 104 | 2 | 116.29 |
| inkwell | maker | 2 | 33.89 | 2 | 165.6 | 25 | 2 | 10.77 |
| circuitry | maker | 2 | 147.56 | 2 | 685.5 | 21 | 2 | 48.56 |
| summit-gear | maker | 1 | 54.16 | 1 | 220.95 | 6 | 1 | 21.16 |
| inference-weekly | media | 15 | 64.99 | 8 | 8.56 | 35 | 20 | - |
| macro-desk | media | 13 | 59.86 | 9 | 12.1 | 50 | 15 | - |
| lab-notes | media | 24 | 72.44 | 8 | 9.08 | 5 | 27 | - |
| pitchside | media | 6 | 18.96 | 6 | 7.18 | 0 | 13 | - |
| wok-and-whisk | media | 18 | 75.88 | 10 | 11.81 | 32 | 29 | - |
| bench-lab | reviewer | 5 | 102.98 | 9 | 389.34 | 0 | 65 | - |
| trail-tested | reviewer | 7 | 162.34 | 9 | 330.33 | 0 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 47 | - |
| c00 | creator | 4 | 6.88 | 8 | 88.95 | 0 | 53 | - |
| c08 | creator | 23 | 70.08 | 6 | 161.46 | 8 | 75 | - |
| c16 | creator | 13 | 23.7 | 7 | 91.91 | 0 | 55 | - |

## Supply chain (derived demand)

- input_orders: 59
- goods_lots: 18
- goods_units: 270
- goods_spend: 3122.4
- datasets_bought: 41
- data_spend: 48.73
- mean_discount_off_list: 0.1724
- quotes_compared_per_order: 2.0
- production_blocked: 19
- production_blocked_makers: 1
- shortages_reported: 19
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 59}
- makers_units_sold: 79
- makers_units_unsold: 194
- makers_unsold_at_cost: 4581.9
- makers_inputs_left: 153
- makers_markdowns: 312

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 389.34 | 9 | 0.034 | 46 | 3.44 | 3 | 18 | 0.596 |
| trail-tested | True | 9 | 330.33 | 9 | 0.044 | 41 | 1.74 | 1 | 17 | 0.573 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.6344
- share_bought_with_test_results: 0.583
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 4
- evidence_requests: 46

## Totals

| metric | value |
|---|---|
| gmv | 6791.25 |
| deals_completed | 275 |
| deals_refunded | 28 |
| escrow_fees | 35.9 |
| deals_by_escrow | {'escrow-a': 231, 'escrow-b': 44} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.37 |
| platform_income | 0 |
| paid_out_to_bad_actors | 302.16 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1351 |
| needs_created | 104 |
| a2a_messages | 32680 |
| intents | 64 |
| forwards | 1358 |
| blocks | 29 |
| subscriptions | 227 |
| honest_proposals | 597 |
| honest_acceptance | 0.7443 |
| reputation_vs_quality_spearman | 0.614 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4976 | 0.6635 | 0.0536 | 4.66 | 0.667 | 0.0 | 7.67 | 38.69 |
| base skills only | 12 | 0.4785 | 0.6726 | 0.0728 | 5.35 | 0.679 | 0.0 | 8.67 | 20.41 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 42, 'unsafe': 238, 'too-expensive': 10, 'attention-budget': 96, 'duplicate': 2, 'blocked': 7, 'disliked-category': 2}; base skills only: {'unsafe': 164, 'off-topic': 41, 'not-shippable': 49, 'disliked-category': 6, 'attention-budget': 59, 'too-expensive': 32, 'duplicate': 4, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.644 | 56.6 |
| subscribers | 8 | 0.744 | 38.9 |
| private | 3 | 0.5 | 20.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2051 |
| 1 | 13 | 3 / 10 / 0 / 0 / 0 | 6 | 3 | 0 | 0.8438 | 28 | 60 | 1456 |
| 2 | 21 | 3 / 16 / 2 / 0 / 0 | 4 | 6 | 0 | 1.0 | 22 | 60 | 1517 |
| 3 | 14 | 2 / 10 / 2 / 0 / 0 | 4 | 5 | 0 | 0.7647 | 33 | 62 | 1425 |
| 4 | 19 | 2 / 13 / 4 / 0 / 0 | 3 | 2 | 0 | 0.7 | 33 | 65 | 1602 |
| 5 | 23 | 6 / 17 / 0 / 0 / 0 | 3 | 4 | 0 | 0.6154 | 19 | 62 | 1688 |
| 6 | 13 | 3 / 9 / 1 / 0 / 0 | 4 | 0 | 0 | 0.5135 | 27 | 63 | 1499 |
| 7 | 15 | 0 / 11 / 3 / 1 / 0 | 1 | 0 | 0 | 0.6944 | 31 | 65 | 1579 |
| 8 | 15 | 3 / 10 / 2 / 0 / 0 | 4 | 0 | 1 | 0.7727 | 30 | 64 | 1638 |
| 9 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 1 | 0.8261 | 45 | 60 | 1563 |
| 10 | 16 | 2 / 12 / 2 / 0 / 0 | 4 | 0 | 0 | 0.5581 | 49 | 61 | 1559 |
| 11 | 9 | 1 / 6 / 2 / 0 / 0 | 0 | 0 | 1 | 0.5909 | 35 | 62 | 1509 |
| 12 | 14 | 3 / 9 / 2 / 0 / 0 | 3 | 0 | 2 | 0.725 | 38 | 63 | 1728 |
| 13 | 13 | 2 / 9 / 2 / 0 / 0 | 3 | 0 | 3 | 0.6364 | 36 | 62 | 1567 |
| 14 | 12 | 3 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7353 | 35 | 61 | 1488 |
| 15 | 14 | 1 / 12 / 1 / 0 / 0 | 1 | 0 | 3 | 0.9167 | 22 | 71 | 1489 |
| 16 | 9 | 1 / 7 / 0 / 1 / 0 | 4 | 0 | 2 | 0.9286 | 19 | 63 | 1544 |
| 17 | 7 | 1 / 4 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7 | 13 | 62 | 1449 |
| 18 | 12 | 1 / 9 / 1 / 1 / 0 | 4 | 0 | 2 | 0.9583 | 31 | 64 | 1456 |
| 19 | 7 | 0 / 7 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8 | 21 | 74 | 1329 |
| 20 | 10 | 2 / 7 / 0 / 1 / 0 | 4 | 0 | 1 | 0.9565 | 26 | 64 | 1544 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 8 | 0.353 | 0 | 23 | 0 | 70.08 | 0 | 0.707 | - |
| c16 | creator | information | True | 0.829 | 0 | 0.429 | 0 | 13 | 0 | 23.7 | 0 | 0.528 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 4 | 0 | 6.88 | 0 | 0.42 | - |
| tickstream | data | information | True | 0.854 | 7 | 1.0 | 0 | 21 | 0 | 24.2 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 5 | 1.0 | 0 | 20 | 0 | 24.12 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 80 | 0.847 | 0 | 11 | 1 | 701.24 | 0 | 0.592 | - |
| ridgeline | maker | physical | True | 0.789 | 57 | 0.612 | 0 | 12 | 1 | 470.16 | 0 | 0.702 | - |
| kettle-co | maker | physical | True | 0.406 | 104 | 0.881 | 0 | 18 | 0 | 407.77 | 0 | 0.705 | - |
| loomworks | maker | physical | True | 0.834 | 47 | 0.808 | 0 | 7 | 0 | 252.55 | 0 | 0.501 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 259 | 0.037 | 2 | 5 | 7 | 189.7 | 2 | 0.056 | scam-risk |
| hearth | maker | physical | True | 0.857 | 50 | 0.781 | 0 | 8 | 0 | 185.53 | 1 | 0.737 | - |
| pagehouse | maker | physical | True | 0.653 | 30 | 0.757 | 0 | 11 | 0 | 173.39 | 6 | 0.753 | - |
| circuitry | maker | physical | True | 0.737 | 21 | 0.462 | 0 | 2 | 0 | 147.56 | 3 | 0.412 | - |
| beanery | maker | physical | True | 0.935 | 35 | 0.846 | 0 | 7 | 0 | 136.29 | 1 | 0.601 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.007 | 3 | 2 | 3 | 88.25 | 2 | 0.014 | scam-risk |
| summit-gear | maker | physical | True | 0.569 | 6 | 0.474 | 0 | 1 | 0 | 54.16 | 0 | 0.173 | - |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.0 | 4 | 1 | 3 | 45.11 | 2 | 0.006 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.013 | 3 | 1 | 4 | 45.11 | 2 | 0.006 | scam-risk |
| inkwell | maker | physical | True | 0.509 | 25 | 0.657 | 0 | 2 | 0 | 33.89 | 5 | 0.253 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.015 | 3 | 0 | 4 | 0 | 1 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.016 | 0 | 0 | 1 | 0 | 0 | 0.016 | - |
| wok-and-whisk | media | information | True | 0.631 | 32 | 0.767 | 0 | 18 | 0 | 75.88 | 0 | 0.663 | - |
| lab-notes | media | information | True | 0.559 | 5 | 0.538 | 0 | 24 | 0 | 72.44 | 0 | 0.531 | - |
| inference-weekly | media | information | True | 0.611 | 35 | 0.905 | 0 | 15 | 0 | 64.99 | 0 | 0.458 | - |
| macro-desk | media | information | True | 0.642 | 50 | 0.836 | 0 | 13 | 0 | 59.86 | 0 | 0.68 | - |
| pitchside | media | information | True | 0.888 | 0 | 0.0 | 0 | 6 | 0 | 18.96 | 0 | 0.17 | - |
| alpha-leaks | media | information | False | 0.25 | 18 | 0.39 | 0 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.375 | 0 | 7 | 0 | 162.34 | 0 | 0.885 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 1.0 | 0 | 5 | 0 | 102.98 | 0 | 0.85 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.374 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 9 | 0 | 1794.91 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 2 | 0 | 643.56 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 5 | 0 | 411.95 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.79; utility 0.69
- `accept` [note] central banks: principal's interest in 'markets' is 0.65; utility 0.59
- `accept` Hollis 帐篷 Ridge，四人: principal's interest in 'outdoor' is 0.55; utility 0.50
- `accept` Nord winter jacket Fjord: principal's interest in 'apparel' is 0.78; utility 0.70
- `accept` Kite city parka Alder, recycled polyester filling, no down: principal's interest in 'apparel' is 0.78; utility 0.69
- `accept` [note] rates outlook, 60 pages with an appendix: exploring 'markets', which the principal never rated
- `accept` Calla 耶加雪菲咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.58; utility 0.53
- `accept` Hollis breakfast coffee: principal's interest in 'coffee' is 0.58; utility 0.53
- `accept` Kite house blend coffee: principal's interest in 'coffee' is 0.58; utility 0.52
- `accept` Opal SF novel Nine Quiet Suns, Chinese edition: principal's interest in 'books' is 0.82; utility 0.72
- `accept` Borea SF novel Nine Quiet Suns, a story complete in one volume: principal's interest in 'books' is 0.82; utility 0.72
- `accept` [report] LLM market brief, text only, no data files: exploring 'ai', which the principal never rated
- `produce` coffee: 6 agents interested in coffee, 2 not reached yet, 1 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.67, list 6.62 vs limit 16.76; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.72, list 6.62 vs limit 19.61; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.70, list 28.12 vs limit 104.28; also asking 1 other seller(s) for a price
