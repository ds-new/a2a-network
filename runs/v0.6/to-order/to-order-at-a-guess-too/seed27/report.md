# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 28 | 585.21 |
| buyer-pull | 201 | 5848.79 |
| friend | 40 | 367.32 |
| reviewer | 2 | 123.06 |
| platform | 0 | 0 |

Sellers approached buyers 1934 times; 0.3142 of the answered proposals were let through; 69.1 proposals per deal that began with one.
Buyers went looking 1611 times (local search 1090, asked producers 286, asked friends 126, asked reviewers 42, broadcast 67 intents); 8.0 lookups per deal that began with one.
Persons' needs: 70 of 79 met (0.886), 0.529 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2697.15 |
| physical | maker -> person | 73 | 73 | 2404.73 |
| physical | maker -> reviewer | 28 | 28 | 1095.48 |
| physical | reviewer -> person | 14 | 14 | 340.04 |
| information | media -> person | 87 | 87 | 315.68 |
| information | data -> media | 41 | 41 | 45.6 |
| information | creator -> person | 13 | 13 | 25.7 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 7, 'media': 107, 'reviewer': 14, 'creator': 4}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.96 | 1 | 104.25 | 43 | 1 | 11.16 |
| pagehouse | maker | 6 | 98.34 | 1 | 82.2 | 18 | 1 | 26.86 |
| voltmart | maker | 9 | 594.19 | 1 | 340.5 | 52 | 1 | 165.89 |
| ridgeline | maker | 4 | 156.17 | 2 | 401.85 | 20 | 2 | 51.5 |
| loomworks | maker | 7 | 246.12 | 1 | 163.8 | 34 | 1 | 78.03 |
| hearth | maker | 20 | 483.94 | 3 | 363.45 | 114 | 3 | 143.39 |
| kettle-co | maker | 16 | 395.39 | 2 | 239.85 | 89 | 2 | 124.54 |
| inkwell | maker | 6 | 98.26 | 1 | 82.2 | 18 | 1 | 26.78 |
| circuitry | maker | 10 | 648.38 | 2 | 681.0 | 65 | 2 | 170.58 |
| summit-gear | maker | 7 | 304.64 | 1 | 238.05 | 34 | 1 | 77.9 |
| inference-weekly | media | 17 | 60.01 | 8 | 8.64 | 16 | 16 | - |
| macro-desk | media | 14 | 39.1 | 6 | 7.48 | 0 | 13 | - |
| lab-notes | media | 20 | 82.63 | 12 | 13.28 | 46 | 19 | - |
| pitchside | media | 17 | 44.55 | 7 | 7.62 | 0 | 12 | - |
| wok-and-whisk | media | 19 | 78.59 | 8 | 8.58 | 32 | 41 | - |
| bench-lab | reviewer | 6 | 116.66 | 10 | 430.65 | 2 | 65 | - |
| trail-tested | reviewer | 8 | 221.4 | 10 | 392.79 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 5 | 8.56 | 9 | 130.24 | 0 | 45 | - |
| c08 | creator | 1 | 2.92 | 7 | 62.92 | 0 | 55 | - |
| c16 | creator | 7 | 12.89 | 8 | 56.36 | 0 | 37 | - |

## Supply chain (derived demand)

- input_orders: 56
- goods_lots: 15
- goods_units: 225
- goods_spend: 2697.15
- datasets_bought: 41
- data_spend: 45.6
- mean_discount_off_list: 0.17
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 0
- shortages_reported: 22
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 56}
- makers_units_sold: 87
- makers_units_unsold: 136
- makers_unsold_at_cost: 3268.91
- makers_inputs_left: 158
- makers_markdowns: 266

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 40 | 1.29 | 1 | 17 | 0.532 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 37 | 1.17 | 1 | 13 | 0.502 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 7 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 37
- mean_true_quality_bought: 0.676
- share_bought_with_test_results: 0.622
- refunded_need_purchases: 4
- bought_via_reviewer_endorsement: 2
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 6924.38 |
| deals_completed | 271 |
| deals_refunded | 35 |
| escrow_fees | 38.08 |
| deals_by_escrow | {'escrow-a': 205, 'escrow-b': 66} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.64 |
| platform_income | 0 |
| paid_out_to_bad_actors | 134.45 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1307 |
| needs_created | 92 |
| a2a_messages | 32505 |
| intents | 67 |
| forwards | 1285 |
| blocks | 21 |
| subscriptions | 226 |
| honest_proposals | 595 |
| honest_acceptance | 0.7439 |
| reputation_vs_quality_spearman | 0.608 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.534 | 0.665 | 0.0351 | 4.86 | 0.878 | 0.0 | 7.58 | 36.87 |
| base skills only | 12 | 0.5188 | 0.6436 | 0.0509 | 5.22 | 0.895 | 16.0 | 8.0 | 44.28 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 281, 'off-topic': 43, 'too-expensive': 17, 'attention-budget': 101, 'duplicate': 33, 'blocked': 7, 'disliked-category': 3}; base skills only: {'unsafe': 156, 'off-topic': 38, 'not-shippable': 15, 'attention-budget': 54, 'too-expensive': 20, 'duplicate': 34, 'blocked': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.889 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.848 | 54.5 |
| subscribers | 8 | 0.909 | 39.1 |
| private | 3 | 1.0 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2009 |
| 1 | 18 | 1 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.88 | 28 | 60 | 1540 |
| 2 | 25 | 1 / 24 / 0 / 0 / 0 | 9 | 6 | 1 | 0.7805 | 25 | 62 | 1693 |
| 3 | 20 | 2 / 17 / 1 / 0 / 0 | 2 | 5 | 1 | 0.6842 | 23 | 63 | 1518 |
| 4 | 20 | 2 / 15 / 3 / 0 / 0 | 2 | 5 | 0 | 0.7037 | 20 | 67 | 1545 |
| 5 | 12 | 2 / 9 / 1 / 0 / 0 | 5 | 2 | 0 | 0.5938 | 33 | 60 | 1546 |
| 6 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8125 | 38 | 62 | 1380 |
| 7 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7778 | 35 | 68 | 1369 |
| 8 | 12 | 1 / 8 / 3 / 0 / 0 | 2 | 0 | 1 | 0.7143 | 46 | 67 | 1632 |
| 9 | 23 | 3 / 17 / 3 / 0 / 0 | 4 | 2 | 1 | 0.7073 | 41 | 60 | 1780 |
| 10 | 9 | 3 / 2 / 3 / 1 / 0 | 0 | 0 | 0 | 0.5 | 34 | 60 | 1501 |
| 11 | 17 | 1 / 12 / 4 / 0 / 0 | 2 | 0 | 2 | 0.5152 | 26 | 66 | 1573 |
| 12 | 15 | 0 / 13 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8205 | 38 | 68 | 1622 |
| 13 | 11 | 1 / 8 / 2 / 0 / 0 | 3 | 2 | 4 | 0.8148 | 27 | 60 | 1511 |
| 14 | 12 | 0 / 9 / 3 / 0 / 0 | 3 | 0 | 3 | 0.8571 | 22 | 60 | 1456 |
| 15 | 5 | 0 / 3 / 2 / 0 / 0 | 2 | 0 | 1 | 0.6875 | 20 | 61 | 1326 |
| 16 | 8 | 0 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8889 | 30 | 71 | 1396 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 2 | 1 | 0.7083 | 34 | 60 | 1460 |
| 18 | 12 | 3 / 5 / 4 / 0 / 0 | 3 | 0 | 0 | 0.8519 | 24 | 60 | 1471 |
| 19 | 12 | 3 / 7 / 2 / 0 / 0 | 3 | 0 | 2 | 0.913 | 25 | 70 | 1510 |
| 20 | 14 | 1 / 9 / 3 / 1 / 0 | 4 | 0 | 2 | 0.75 | 24 | 68 | 1667 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | 0.5 | 0 | 7 | 0 | 12.89 | 0 | 0.426 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 5 | 0 | 8.56 | 0 | 0.483 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.333 | 0 | 1 | 0 | 2.92 | 0 | 0.401 | - |
| tickstream | data | information | True | 0.718 | 4 | 1.0 | 0 | 25 | 0 | 27.43 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 8 | 1.0 | 0 | 16 | 0 | 17.76 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.535 | 65 | 0.689 | 0 | 10 | 0 | 648.38 | 0 | 0.456 | - |
| voltmart | maker | physical | True | 0.911 | 52 | 0.767 | 0 | 9 | 0 | 594.19 | 0 | 0.631 | - |
| hearth | maker | physical | True | 0.399 | 114 | 0.728 | 2 | 20 | 3 | 483.94 | 1 | 0.574 | - |
| kettle-co | maker | physical | True | 0.807 | 89 | 0.765 | 0 | 16 | 2 | 395.39 | 0 | 0.716 | - |
| summit-gear | maker | physical | True | 0.871 | 34 | 0.844 | 0 | 7 | 1 | 304.64 | 0 | 0.466 | - |
| loomworks | maker | physical | True | 0.804 | 34 | 0.931 | 0 | 7 | 0 | 246.12 | 0 | 0.664 | - |
| ridgeline | maker | physical | True | 0.364 | 20 | 0.652 | 0 | 4 | 0 | 156.17 | 1 | 0.333 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.014 | 1 | 4 | 6 | 110.53 | 2 | 0.035 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 18 | 0.889 | 0 | 6 | 0 | 98.34 | 0 | 0.421 | - |
| inkwell | maker | physical | True | 0.948 | 18 | 0.688 | 0 | 6 | 0 | 98.26 | 0 | 0.418 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.013 | 0 | 3 | 5 | 90.23 | 2 | 0.028 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.007 | 2 | 3 | 6 | 89.55 | 2 | 0.037 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.027 | 0 | 2 | 5 | 67.67 | 2 | 0.019 | scam-risk |
| beanery | maker | physical | True | 0.781 | 43 | 0.289 | 1 | 2 | 1 | 41.96 | 2 | 0.15 | - |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.0 | 3 | 1 | 3 | 22.56 | 2 | 0.009 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 1 | 22.56 | 0 | 0.005 | - |
| lab-notes | media | information | True | 0.552 | 46 | 0.868 | 0 | 20 | 0 | 82.63 | 1 | 0.562 | - |
| wok-and-whisk | media | information | True | 0.714 | 32 | 0.932 | 0 | 19 | 0 | 78.59 | 0 | 0.584 | - |
| inference-weekly | media | information | True | 0.664 | 16 | 0.882 | 0 | 17 | 0 | 60.01 | 0 | 0.564 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 17 | 0 | 44.55 | 0 | 0.271 | - |
| macro-desk | media | information | True | 0.913 | 0 | 1.0 | 0 | 14 | 0 | 39.1 | 0 | 0.537 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.2 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 8 | 0 | 221.4 | 0 | 0.9 | - |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.615 | 0 | 6 | 1 | 116.66 | 0 | 0.593 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.473 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 6 | 0 | 1327.59 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 2 | 0 | 257.9 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Nord office keyboard: principal's interest in 'electronics' is 0.67; utility 0.49; x_rank position 3
- `accept` Borea 科幻小说《盐轨道》: principal's interest in 'books' is 0.74; utility 0.70; recommended by a friend; x_rank position 7
- `accept` [report] state of large models, GPU supply and lead times: principal's interest in 'ai' is 0.52; utility 0.47; x_rank position 5
- `accept` [plan] steady miles, advanced, not for beginners: principal's interest in 'sports' is 0.77; utility 0.71
- `accept` Calla SF novel Nine Quiet Suns: principal's interest in 'books' is 0.61; utility 0.56
- `accept` Gale 科幻小说《盐轨道》: principal's interest in 'books' is 0.61; utility 0.56
- `accept` Juno skillet Ember, aluminium base, gas only: principal's interest in 'home' is 0.89; utility 0.82; recommended by a friend; x_rank position 1
- `accept` [report] state of large models: principal's interest in 'ai' is 0.77; utility 0.71; x_rank position 2
- `accept` [test] Opal winter jacket Fjord: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` Borea 台灯 Dusk，单一亮度: principal's interest in 'home' is 0.66; utility 0.57
- `accept` Marl winter jacket Fjord: principal's interest in 'apparel' is 0.71; utility 0.54
- `accept` [report] LLM market brief: exploring 'ai', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 2 not reached yet, 2 open intents, acceptance so far 46%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.58, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 67%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
