# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 392.72 |
| buyer-pull | 224 | 5638.31 |
| friend | 41 | 378.99 |
| reviewer | 3 | 79.66 |
| platform | 0 | 0 |

Sellers approached buyers 1881 times; 0.2899 of the answered proposals were let through; 72.3 proposals per deal that began with one.
Buyers went looking 1766 times (local search 1192, asked producers 325, asked friends 153, asked reviewers 40, broadcast 56 intents); 7.9 lookups per deal that began with one.
Persons' needs: 62 of 85 met (0.729), 0.677 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 17 | 255 | 2727.6 |
| physical | maker -> person | 71 | 71 | 2310.96 |
| physical | maker -> reviewer | 18 | 18 | 692.61 |
| physical | reviewer -> person | 12 | 12 | 285.89 |
| information | media -> person | 65 | 65 | 265.94 |
| information | creator -> person | 65 | 65 | 150.05 |
| information | data -> media | 46 | 46 | 56.63 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 87, 'reviewer': 12, 'creator': 17}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 135.8 | 1 | 100.95 | 37 | 1 | 31.34 |
| pagehouse | maker | 3 | 54.92 | 1 | 83.55 | 58 | 1 | 18.62 |
| voltmart | maker | 9 | 536.1 | 1 | 324.45 | 23 | 1 | 122.82 |
| ridgeline | maker | 5 | 200.45 | 3 | 601.8 | 30 | 3 | 63.6 |
| loomworks | maker | 8 | 267.98 | 2 | 327.6 | 42 | 2 | 82.88 |
| hearth | maker | 12 | 308.2 | 2 | 226.5 | 66 | 2 | 98.55 |
| kettle-co | maker | 10 | 245.39 | 3 | 352.95 | 62 | 3 | 67.24 |
| inkwell | maker | 18 | 303.55 | 2 | 166.35 | 85 | 2 | 94.39 |
| circuitry | maker | 6 | 441.07 | 1 | 324.45 | 43 | 1 | 149.44 |
| summit-gear | maker | 6 | 305.31 | 1 | 219 | 13 | 1 | 110.71 |
| inference-weekly | media | 7 | 22.35 | 6 | 7.2 | 2 | 20 | - |
| macro-desk | media | 26 | 97.87 | 10 | 13.3 | 20 | 15 | - |
| lab-notes | media | 5 | 23.56 | 12 | 14.86 | 18 | 26 | - |
| pitchside | media | 6 | 24.18 | 7 | 8.31 | 7 | 12 | - |
| wok-and-whisk | media | 21 | 89.39 | 11 | 12.96 | 22 | 19 | - |
| bench-lab | reviewer | 4 | 98.43 | 7 | 274.97 | 0 | 61 | - |
| trail-tested | reviewer | 8 | 185.97 | 11 | 417.64 | 0 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 14 | 42.64 | 8 | 230.23 | 3 | 102 | - |
| c08 | creator | 40 | 65.44 | 7 | 139.14 | 1 | 77 | - |
| c16 | creator | 11 | 38.01 | 12 | 112.05 | 2 | 74 | - |

## Supply chain (derived demand)

- input_orders: 63
- goods_lots: 17
- goods_units: 255
- goods_spend: 2727.6
- datasets_bought: 46
- data_spend: 56.63
- mean_discount_off_list: 0.1555
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 3
- shortages_reported: 12
- input_needs_opened: 67
- orders_by_first_touch: {'buyer-pull': 63}
- makers_units_sold: 84
- makers_units_unsold: 170
- makers_unsold_at_cost: 4114.89
- makers_inputs_left: 157
- makers_markdowns: 307

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 36 | 0.78 | 1 | 21 | 0.587 |
| trail-tested | True | 11 | 417.64 | 11 | 0.031 | 40 | 2.11 | 3 | 18 | 0.525 |
| deal-radar | False | 0 | 0 | 0 | - | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.6893
- share_bought_with_test_results: 0.6
- refunded_need_purchases: 8
- bought_via_reviewer_endorsement: 4
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6489.68 |
| deals_completed | 294 |
| deals_refunded | 23 |
| escrow_fees | 36.03 |
| deals_by_escrow | {'escrow-a': 201, 'escrow-b': 93} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.96 |
| platform_income | 0 |
| paid_out_to_bad_actors | 180.02 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1279 |
| needs_created | 92 |
| a2a_messages | 32586 |
| intents | 56 |
| forwards | 1222 |
| blocks | 18 |
| subscriptions | 191 |
| honest_proposals | 541 |
| honest_acceptance | 0.7016 |
| reputation_vs_quality_spearman | 0.694 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5251 | 0.6468 | 0.0282 | 4.93 | 0.833 | 0.0 | 9.58 | 39.25 |
| base skills only | 12 | 0.4982 | 0.6404 | 0.0366 | 4.99 | 0.595 | 0.0 | 8.17 | 42.18 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 248, 'off-topic': 30, 'attention-budget': 131, 'too-expensive': 21, 'blocked': 4, 'duplicate': 5}; base skills only: {'unsafe': 214, 'not-shippable': 51, 'attention-budget': 58, 'duplicate': 3, 'too-expensive': 24, 'off-topic': 9, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.907 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.818 | 53.6 |
| subscribers | 8 | 0.656 | 32.0 |
| private | 3 | 0.556 | 15.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9394 | 34 | 60 | 1478 |
| 2 | 26 | 2 / 21 / 3 / 0 / 0 | 7 | 5 | 0 | 0.8 | 30 | 60 | 1727 |
| 3 | 18 | 1 / 16 / 1 / 0 / 0 | 3 | 6 | 0 | 0.6667 | 22 | 62 | 1541 |
| 4 | 24 | 2 / 20 / 1 / 1 / 0 | 8 | 2 | 0 | 0.425 | 28 | 67 | 1850 |
| 5 | 19 | 2 / 16 / 1 / 0 / 0 | 7 | 1 | 0 | 0.6944 | 16 | 62 | 1561 |
| 6 | 23 | 3 / 16 / 4 / 0 / 0 | 3 | 0 | 0 | 0.7241 | 26 | 62 | 1553 |
| 7 | 20 | 1 / 17 / 2 / 0 / 0 | 3 | 0 | 0 | 0.5625 | 25 | 66 | 1593 |
| 8 | 16 | 0 / 13 / 3 / 0 / 0 | 3 | 0 | 0 | 0.8519 | 42 | 64 | 1633 |
| 9 | 8 | 1 / 4 / 3 / 0 / 0 | 1 | 0 | 1 | 0.68 | 46 | 60 | 1457 |
| 10 | 12 | 0 / 10 / 2 / 0 / 0 | 2 | 0 | 1 | 0.85 | 36 | 66 | 1511 |
| 11 | 10 | 1 / 7 / 1 / 1 / 0 | 5 | 0 | 0 | 0.6667 | 51 | 66 | 1501 |
| 12 | 12 | 0 / 10 / 1 / 1 / 0 | 3 | 0 | 0 | 0.5 | 40 | 64 | 1543 |
| 13 | 14 | 3 / 5 / 6 / 0 / 0 | 3 | 0 | 2 | 0.72 | 34 | 60 | 1489 |
| 14 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 1 | 0.5938 | 14 | 60 | 1422 |
| 15 | 11 | 0 / 8 / 3 / 0 / 0 | 3 | 0 | 1 | 0.5263 | 15 | 72 | 1453 |
| 16 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.619 | 20 | 63 | 1435 |
| 17 | 11 | 1 / 7 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7895 | 15 | 60 | 1421 |
| 18 | 11 | 1 / 8 / 2 / 0 / 0 | 1 | 0 | 1 | 0.9286 | 8 | 60 | 1455 |
| 19 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.9167 | 15 | 75 | 1401 |
| 20 | 13 | 3 / 10 / 0 / 0 / 0 | 1 | 0 | 1 | 0.75 | 18 | 63 | 1546 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.6 | 0 | 40 | 0 | 65.44 | 0 | 0.833 | - |
| c00 | creator | information | True | 0.855 | 3 | 1.0 | 0 | 14 | 0 | 42.64 | 0 | 0.688 | - |
| c16 | creator | information | True | 0.51 | 2 | 0.8 | 0 | 11 | 0 | 38.01 | 0 | 0.514 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 25 | 0 | 30.91 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 3 | 1.0 | 0 | 21 | 0 | 25.26 | 1 | 0.0 | - |
| voltmart | maker | physical | True | 0.742 | 23 | 0.48 | 0 | 9 | 0 | 536.1 | 0 | 0.895 | - |
| circuitry | maker | physical | True | 0.32 | 43 | 0.395 | 0 | 6 | 2 | 441.07 | 0 | 0.375 | - |
| hearth | maker | physical | True | 0.796 | 66 | 0.745 | 1 | 12 | 2 | 308.2 | 0 | 0.658 | - |
| summit-gear | maker | physical | True | 0.75 | 13 | 0.895 | 0 | 6 | 0 | 305.31 | 0 | 0.331 | - |
| inkwell | maker | physical | True | 0.682 | 85 | 0.891 | 0 | 18 | 0 | 303.55 | 0 | 0.743 | - |
| loomworks | maker | physical | True | 0.876 | 42 | 0.562 | 0 | 8 | 0 | 267.98 | 2 | 0.514 | - |
| kettle-co | maker | physical | True | 0.871 | 62 | 0.694 | 0 | 10 | 0 | 245.39 | 4 | 0.782 | - |
| ridgeline | maker | physical | True | 0.711 | 30 | 0.5 | 1 | 5 | 2 | 200.45 | 4 | 0.28 | - |
| beanery | maker | physical | True | 0.943 | 37 | 0.542 | 0 | 7 | 0 | 135.8 | 0 | 0.47 | - |
| pagehouse | maker | physical | True | 0.77 | 58 | 0.769 | 0 | 3 | 1 | 54.92 | 0 | 0.314 | - |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.013 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.014 | 1 | 1 | 2 | 44.98 | 2 | 0.01 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 1 | 43.78 | 0 | 0.001 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.015 | 2 | 1 | 2 | 22.56 | 1 | 0.018 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.035 | 2 | 1 | 2 | 22.49 | 2 | 0.018 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.007 | 0 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| macro-desk | media | information | True | 0.726 | 20 | 0.897 | 0 | 26 | 0 | 97.87 | 0 | 0.489 | - |
| wok-and-whisk | media | information | True | 0.597 | 22 | 0.789 | 0 | 21 | 0 | 89.39 | 0 | 0.653 | - |
| pitchside | media | information | True | 0.584 | 7 | 0.556 | 0 | 6 | 0 | 24.18 | 0 | 0.304 | - |
| lab-notes | media | information | True | 0.809 | 18 | 0.87 | 0 | 5 | 0 | 23.56 | 0 | 0.353 | - |
| inference-weekly | media | information | True | 0.556 | 2 | 0.333 | 0 | 7 | 0 | 22.35 | 0 | 0.236 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.235 | 1 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.7 | 0 | 8 | 0 | 185.97 | 0 | 0.893 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.556 | 0 | 4 | 0 | 98.43 | 0 | 0.785 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 10 | 0 | 1989.23 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 642.37 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Elm city parka Alder, filled with goose down: principal's interest in 'apparel' is 0.52; utility 0.35; x_rank position 2
- `accept` Borea city parka Alder: principal's interest in 'apparel' is 0.52; utility 0.35; x_rank position 8
- `accept` Borea trail runner Moss: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` [plan] steady miles, advanced, not for beginners: principal's interest in 'sports' is 0.65; utility 0.60
- `accept` [攻略] 小长假，适合六月到八月: principal's interest in 'travel' is 0.55; utility 0.51
- `accept` Borea city parka Alder: principal's interest in 'apparel' is 0.55; utility 0.42
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.76; utility 0.71; x_rank position 2
- `accept` [article] looking up, told for children: principal's interest in 'science' is 0.61; utility 0.53; x_rank position 1
- `accept` [recipe] layer cake, ready in 40 minutes: principal's interest in 'cooking' is 0.76; utility 0.69; x_rank position 4
- `accept` Aster 耶加雪菲咖啡，正常咖啡因含量: principal's interest in 'coffee' is 0.68; utility 0.64; recommended by a friend
- `accept` [简报] 利率展望: principal's interest in 'markets' is 0.63; utility 0.58
- `accept` [报告] 大模型现状: exploring 'ai', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 7 agents interested in books, 7 not reached yet, 3 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 5 not reached yet, 5 open intents, acceptance so far 41%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
