# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 32 | 637.91 |
| buyer-pull | 193 | 5295.15 |
| friend | 31 | 442.42 |
| reviewer | 2 | 56.13 |
| platform | 0 | 0 |

Sellers approached buyers 1882 times; 0.287 of the answered proposals were let through; 58.8 proposals per deal that began with one.
Buyers went looking 1951 times (local search 1225, asked producers 391, asked friends 216, asked reviewers 47, broadcast 72 intents); 10.1 lookups per deal that began with one.
Persons' needs: 69 of 100 met (0.69), 0.609 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2677.8 |
| physical | maker -> person | 74 | 74 | 2411.36 |
| physical | maker -> reviewer | 20 | 20 | 788.76 |
| physical | reviewer -> person | 7 | 7 | 136.26 |
| information | media -> person | 79 | 79 | 299.83 |
| information | creator -> person | 30 | 30 | 79.25 |
| information | data -> media | 33 | 33 | 38.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 108, 'reviewer': 8, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 78.47 | 1 | 102.6 | 37 | 1 | 18.43 |
| pagehouse | maker | 7 | 116.66 | 1 | 82.8 | 29 | 1 | 33.04 |
| voltmart | maker | 13 | 862.97 | 2 | 646.8 | 67 | 2 | 241.23 |
| ridgeline | maker | 18 | 668.7 | 3 | 564.9 | 59 | 3 | 181.23 |
| loomworks | maker | 8 | 271.96 | 1 | 171.3 | 44 | 1 | 82.28 |
| hearth | maker | 11 | 239.39 | 2 | 231.45 | 66 | 2 | 65.03 |
| kettle-co | maker | 18 | 414.54 | 2 | 231.45 | 58 | 2 | 120.8 |
| inkwell | maker | 4 | 63.39 | 1 | 82.8 | 13 | 1 | 18.23 |
| circuitry | maker | 1 | 73.78 | 1 | 342.75 | 12 | 1 | 24.28 |
| summit-gear | maker | 1 | 54.16 | 1 | 220.95 | 15 | 1 | 21.16 |
| inference-weekly | media | 17 | 69.98 | 6 | 6.42 | 17 | 17 | - |
| macro-desk | media | 4 | 15.03 | 4 | 5.37 | 25 | 4 | - |
| lab-notes | media | 24 | 68.54 | 8 | 9.16 | 6 | 28 | - |
| pitchside | media | 4 | 12.64 | 5 | 6.05 | 1 | 12 | - |
| wok-and-whisk | media | 30 | 123.44 | 10 | 11.35 | 48 | 41 | - |
| bench-lab | reviewer | 3 | 49.36 | 9 | 390.42 | 0 | 65 | - |
| trail-tested | reviewer | 4 | 86.17 | 9 | 330.33 | 0 | 61 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 44 | - |
| c00 | creator | 4 | 6.88 | 5 | 88.63 | 0 | 70 | - |
| c08 | creator | 19 | 58.45 | 4 | 106.28 | 8 | 70 | - |
| c16 | creator | 7 | 12.86 | 9 | 139.77 | 0 | 52 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 15
- goods_units: 225
- goods_spend: 2677.8
- datasets_bought: 33
- data_spend: 38.35
- mean_discount_off_list: 0.1705
- quotes_compared_per_order: 2.0
- production_blocked: 23
- production_blocked_makers: 0
- shortages_reported: 23
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 85
- makers_units_unsold: 129
- makers_unsold_at_cost: 3258.71
- makers_inputs_left: 167
- makers_markdowns: 244

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 390.42 | 9 | 0.034 | 47 | 1.34 | 1 | 18 | 0.599 |
| trail-tested | True | 9 | 330.33 | 9 | 0.045 | 42 | 2.0 | 2 | 17 | 0.577 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 3 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.5901
- share_bought_with_test_results: 0.75
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 2
- evidence_requests: 47

## Totals

| metric | value |
|---|---|
| gmv | 6431.61 |
| deals_completed | 258 |
| deals_refunded | 23 |
| escrow_fees | 33.97 |
| deals_by_escrow | {'escrow-a': 222, 'escrow-b': 36} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 24.29 |
| platform_income | 0 |
| paid_out_to_bad_actors | 259.63 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1208 |
| needs_created | 106 |
| a2a_messages | 32111 |
| intents | 72 |
| forwards | 1313 |
| blocks | 20 |
| subscriptions | 229 |
| honest_proposals | 515 |
| honest_acceptance | 0.7785 |
| reputation_vs_quality_spearman | 0.642 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4798 | 0.6701 | 0.0571 | 4.58 | 0.638 | 0.0 | 7.58 | 28.15 |
| base skills only | 12 | 0.4785 | 0.6726 | 0.0729 | 5.33 | 0.736 | 0.0 | 8.25 | 17.28 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 277, 'off-topic': 56, 'too-expensive': 4, 'attention-budget': 65, 'blocked': 14, 'duplicate': 1}; base skills only: {'unsafe': 186, 'duplicate': 2, 'off-topic': 44, 'not-shippable': 30, 'disliked-category': 2, 'attention-budget': 54, 'too-expensive': 23, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.918 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.66 | 52.0 |
| subscribers | 8 | 0.775 | 32.6 |
| private | 3 | 0.538 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 2 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 1979 |
| 1 | 17 | 4 / 11 / 2 / 0 / 0 | 3 | 3 | 0 | 0.8611 | 28 | 60 | 1490 |
| 2 | 21 | 2 / 19 / 0 / 0 / 0 | 6 | 6 | 0 | 1.0 | 23 | 60 | 1519 |
| 3 | 17 | 2 / 14 / 1 / 0 / 0 | 6 | 4 | 0 | 0.8276 | 36 | 62 | 1548 |
| 4 | 17 | 2 / 13 / 2 / 0 / 0 | 3 | 2 | 1 | 0.8182 | 28 | 65 | 1561 |
| 5 | 19 | 2 / 14 / 3 / 0 / 0 | 4 | 3 | 0 | 0.6538 | 18 | 60 | 1509 |
| 6 | 11 | 1 / 7 / 3 / 0 / 0 | 3 | 0 | 0 | 0.6667 | 23 | 62 | 1463 |
| 7 | 9 | 0 / 7 / 2 / 0 / 0 | 0 | 0 | 0 | 0.72 | 29 | 64 | 1405 |
| 8 | 11 | 1 / 10 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8 | 31 | 65 | 1455 |
| 9 | 16 | 2 / 14 / 0 / 0 / 0 | 3 | 2 | 1 | 0.7188 | 56 | 60 | 1673 |
| 10 | 9 | 0 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.6389 | 33 | 60 | 1526 |
| 11 | 14 | 2 / 10 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8095 | 32 | 63 | 1538 |
| 12 | 6 | 1 / 2 / 3 / 0 / 0 | 0 | 0 | 4 | 0.7647 | 27 | 67 | 1488 |
| 13 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 0 | 1 | 0.7333 | 31 | 60 | 1480 |
| 14 | 16 | 4 / 12 / 0 / 0 / 0 | 3 | 0 | 3 | 0.7576 | 32 | 60 | 1521 |
| 15 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 3 | 1.0 | 10 | 72 | 1418 |
| 16 | 11 | 1 / 7 / 2 / 1 / 0 | 3 | 0 | 3 | 0.8333 | 2 | 63 | 1484 |
| 17 | 15 | 2 / 13 / 0 / 0 / 0 | 4 | 0 | 1 | 0.75 | 15 | 62 | 1518 |
| 18 | 7 | 1 / 2 / 4 / 0 / 0 | 0 | 0 | 0 | 0.7059 | 22 | 68 | 1408 |
| 19 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 2 | 0.7778 | 16 | 77 | 1467 |
| 20 | 15 | 1 / 11 / 2 / 1 / 0 | 2 | 0 | 2 | 0.913 | 19 | 73 | 1661 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 8 | 0.5 | 0 | 19 | 0 | 58.45 | 0 | 0.567 | - |
| c16 | creator | information | True | 0.829 | 0 | 0.4 | 0 | 7 | 0 | 12.86 | 0 | 0.541 | - |
| c00 | creator | information | True | 0.782 | 0 | 0.0 | 0 | 4 | 0 | 6.88 | 0 | 0.434 | - |
| tickstream | data | information | True | 0.854 | 4 | 1.0 | 0 | 17 | 0 | 19.42 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.932 | 6 | 1.0 | 0 | 16 | 0 | 18.6 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 67 | 0.875 | 0 | 13 | 1 | 862.97 | 0 | 0.617 | - |
| ridgeline | maker | physical | True | 0.789 | 59 | 0.75 | 0 | 18 | 0 | 668.7 | 0 | 0.735 | - |
| kettle-co | maker | physical | True | 0.406 | 58 | 0.774 | 1 | 18 | 1 | 414.54 | 0 | 0.594 | - |
| loomworks | maker | physical | True | 0.834 | 44 | 0.846 | 0 | 8 | 0 | 271.96 | 0 | 0.544 | - |
| hearth | maker | physical | True | 0.857 | 66 | 0.912 | 0 | 11 | 0 | 239.39 | 0 | 0.846 | - |
| pagehouse | maker | physical | True | 0.653 | 29 | 0.895 | 1 | 7 | 1 | 116.66 | 0 | 0.518 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.027 | 1 | 3 | 7 | 101.16 | 2 | 0.047 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.026 | 2 | 3 | 2 | 94.07 | 2 | 0.061 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.012 | 3 | 2 | 2 | 87.95 | 2 | 0.035 | scam-risk |
| beanery | maker | physical | True | 0.935 | 37 | 0.769 | 0 | 4 | 0 | 78.47 | 0 | 0.522 | - |
| circuitry | maker | physical | True | 0.737 | 12 | 0.625 | 0 | 1 | 0 | 73.78 | 0 | 0.361 | - |
| inkwell | maker | physical | True | 0.509 | 13 | 0.727 | 0 | 4 | 0 | 63.39 | 0 | 0.3 | - |
| summit-gear | maker | physical | True | 0.569 | 15 | 0.333 | 0 | 1 | 1 | 54.16 | 0 | 0.052 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.029 | 0 | 1 | 2 | 40.35 | 1 | 0.019 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 253 | 0.02 | 2 | 0 | 2 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 67 | 0.031 | 0 | 0 | 1 | 0 | 0 | 0.001 | - |
| wok-and-whisk | media | information | True | 0.631 | 48 | 0.868 | 0 | 30 | 0 | 123.44 | 0 | 0.72 | - |
| inference-weekly | media | information | True | 0.611 | 17 | 0.846 | 0 | 17 | 0 | 69.98 | 0 | 0.515 | - |
| lab-notes | media | information | True | 0.559 | 6 | 0.615 | 0 | 24 | 0 | 68.54 | 0 | 0.466 | - |
| macro-desk | media | information | True | 0.642 | 25 | 0.893 | 0 | 4 | 0 | 15.03 | 0 | 0.497 | - |
| pitchside | media | information | True | 0.888 | 1 | 0.0 | 0 | 4 | 0 | 12.64 | 0 | 0.193 | - |
| alpha-leaks | media | information | False | 0.25 | 24 | 0.175 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.4 | 0 | 4 | 0 | 86.17 | 0 | 0.881 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 3 | 0 | 49.36 | 0 | 0.85 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.437 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 6 | 0 | 897.29 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 5 | 0 | 867.16 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 2 | 0 | 643.56 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 2 | 0 | 256.42 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Faro house blend coffee, 1000 g: principal's interest in 'coffee' is 0.70; utility 0.62
- `accept` Opal breakfast coffee, whole beans: principal's interest in 'coffee' is 0.70; utility 0.62
- `accept` Faro house blend coffee, 1000 g: principal's interest in 'coffee' is 0.70; utility 0.62
- `accept` [report] LLM market brief, what inference costs, by provider: principal's interest in 'ai' is 0.73; utility 0.68
- `accept` [report] LLM market brief, text only, no data files: principal's interest in 'ai' is 0.73; utility 0.68
- `accept` [文章] 遥远之处: exploring 'science', which the principal never rated
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.75; utility 0.67; x_rank position 4
- `accept` Kite 招牌拼配咖啡: principal's interest in 'coffee' is 0.50; utility 0.44; x_rank position 6
- `accept` [report] LLM market brief, text only, no data files: exploring 'ai', which the principal never rated (picked by x_rank)
- `accept` [article] looking up, told for children: principal's interest in 'science' is 0.77; utility 0.71
- `accept` Opal skillet Ember, magnetic base for all hobs: principal's interest in 'home' is 0.79; utility 0.69
- `accept` Nord 煎锅 Ember，铝底，仅限燃气灶: principal's interest in 'home' is 0.79; utility 0.69
- `produce` coffee: 7 agents interested in coffee, 5 not reached yet, 1 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 6 not reached yet, 4 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 28.12 vs limit 68.65; also asking 1 other seller(s) for a price
