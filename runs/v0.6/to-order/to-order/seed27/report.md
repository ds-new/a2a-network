# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 27 | 436.8 |
| buyer-pull | 232 | 5817.18 |
| friend | 35 | 292.81 |
| reviewer | 2 | 90.88 |
| platform | 0 | 0 |

Sellers approached buyers 1888 times; 0.2994 of the answered proposals were let through; 69.9 proposals per deal that began with one.
Buyers went looking 1554 times (local search 1069, asked producers 274, asked friends 111, asked reviewers 37, broadcast 63 intents); 6.7 lookups per deal that began with one.
Persons' needs: 67 of 73 met (0.918), 0.493 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2465.1 |
| physical | maker -> person | 74 | 74 | 2361.14 |
| physical | maker -> reviewer | 28 | 28 | 1096.93 |
| physical | reviewer -> person | 10 | 10 | 256.68 |
| information | media -> person | 102 | 102 | 363.4 |
| information | data -> media | 49 | 49 | 54.23 |
| information | creator -> person | 19 | 19 | 40.19 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 8, 'media': 127, 'reviewer': 5, 'creator': 6}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 43.4 | 1 | 104.25 | 29 | 1 | 12.6 |
| pagehouse | maker | 6 | 103.76 | 1 | 82.2 | 11 | 1 | 31.16 |
| voltmart | maker | 8 | 530.01 | 1 | 340.5 | 50 | 1 | 159.81 |
| ridgeline | maker | 4 | 164.23 | 2 | 401.85 | 26 | 2 | 56.98 |
| loomworks | maker | 6 | 216.16 | 1 | 163.8 | 28 | 1 | 72.82 |
| hearth | maker | 21 | 502.35 | 2 | 233.85 | 89 | 2 | 141.64 |
| kettle-co | maker | 17 | 402.39 | 2 | 239.85 | 75 | 2 | 118.51 |
| inkwell | maker | 5 | 87.74 | 1 | 82.2 | 15 | 1 | 27.24 |
| circuitry | maker | 6 | 412.73 | 1 | 340.5 | 59 | 1 | 128.63 |
| summit-gear | maker | 13 | 562.54 | 2 | 476.1 | 42 | 2 | 150.58 |
| inference-weekly | media | 21 | 76.56 | 9 | 9.72 | 24 | 15 | - |
| macro-desk | media | 16 | 44.89 | 8 | 9.92 | 1 | 14 | - |
| lab-notes | media | 29 | 114.48 | 16 | 17.32 | 47 | 26 | - |
| pitchside | media | 20 | 52.64 | 7 | 7.53 | 0 | 14 | - |
| wok-and-whisk | media | 16 | 64.79 | 9 | 9.74 | 32 | 54 | - |
| bench-lab | reviewer | 5 | 138.73 | 10 | 430.65 | 2 | 69 | - |
| trail-tested | reviewer | 5 | 116.24 | 10 | 394.24 | 1 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 6 | 10.81 | 12 | 142.68 | 1 | 40 | - |
| c08 | creator | 4 | 11.39 | 5 | 49.49 | 0 | 39 | - |
| c16 | creator | 9 | 16.51 | 9 | 58.45 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 63
- goods_lots: 14
- goods_units: 210
- goods_spend: 2465.1
- datasets_bought: 49
- data_spend: 54.23
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 2.0
- production_blocked: 17
- production_blocked_makers: 0
- shortages_reported: 17
- input_needs_opened: 67
- orders_by_first_touch: {'buyer-pull': 63}
- makers_units_sold: 88
- makers_units_unsold: 129
- makers_unsold_at_cost: 3289.69
- makers_inputs_left: 149
- makers_markdowns: 249

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 36 | 0 | 0 | 17 | 0.56 |
| trail-tested | True | 10 | 394.24 | 10 | 0.042 | 29 | 1.82 | 2 | 13 | 0.581 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 8 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.6865
- share_bought_with_test_results: 0.633
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 2
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6637.67 |
| deals_completed | 296 |
| deals_refunded | 30 |
| escrow_fees | 36.54 |
| deals_by_escrow | {'escrow-a': 224, 'escrow-b': 72} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.28 |
| platform_income | 0 |
| paid_out_to_bad_actors | 135.78 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1253 |
| needs_created | 86 |
| a2a_messages | 32517 |
| intents | 63 |
| forwards | 1307 |
| blocks | 17 |
| subscriptions | 225 |
| honest_proposals | 545 |
| honest_acceptance | 0.7569 |
| reputation_vs_quality_spearman | 0.572 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5404 | 0.6621 | 0.0354 | 4.93 | 0.972 | 0.0 | 8.92 | 44.34 |
| base skills only | 12 | 0.5116 | 0.6408 | 0.0551 | 5.26 | 0.865 | 16.0 | 8.17 | 42.87 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 267, 'off-topic': 48, 'attention-budget': 119, 'too-expensive': 15, 'disliked-category': 3, 'blocked': 7, 'duplicate': 21}; base skills only: {'unsafe': 208, 'off-topic': 29, 'not-shippable': 19, 'attention-budget': 57, 'too-expensive': 17, 'duplicate': 29}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.952 | 52.5 |
| subscribers | 8 | 0.9 | 36.0 |
| private | 3 | 0.818 | 21.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1999 |
| 1 | 21 | 1 / 17 / 3 / 0 / 0 | 4 | 4 | 0 | 0.92 | 25 | 60 | 1586 |
| 2 | 27 | 3 / 23 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7297 | 20 | 60 | 1675 |
| 3 | 30 | 2 / 24 / 4 / 0 / 0 | 8 | 4 | 2 | 0.9333 | 26 | 65 | 1777 |
| 4 | 18 | 2 / 14 / 2 / 0 / 0 | 1 | 5 | 0 | 0.5862 | 33 | 67 | 1568 |
| 5 | 19 | 1 / 17 / 1 / 0 / 0 | 5 | 3 | 0 | 0.6923 | 24 | 60 | 1595 |
| 6 | 15 | 2 / 13 / 0 / 0 / 0 | 4 | 0 | 0 | 0.7353 | 38 | 64 | 1516 |
| 7 | 9 | 1 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.6818 | 19 | 66 | 1321 |
| 8 | 12 | 1 / 11 / 0 / 0 / 0 | 4 | 0 | 2 | 0.7333 | 36 | 65 | 1503 |
| 9 | 15 | 3 / 12 / 0 / 0 / 0 | 3 | 2 | 1 | 0.8667 | 42 | 60 | 1620 |
| 10 | 12 | 1 / 7 / 4 / 0 / 0 | 2 | 0 | 0 | 0.7647 | 44 | 62 | 1510 |
| 11 | 13 | 3 / 7 / 3 / 0 / 0 | 3 | 0 | 0 | 0.7059 | 47 | 63 | 1472 |
| 12 | 17 | 2 / 14 / 1 / 0 / 0 | 2 | 0 | 0 | 0.6364 | 27 | 69 | 1634 |
| 13 | 18 | 0 / 14 / 4 / 0 / 0 | 4 | 2 | 2 | 0.7222 | 41 | 60 | 1660 |
| 14 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9091 | 32 | 60 | 1498 |
| 15 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 0 | 2 | 0.7647 | 14 | 60 | 1392 |
| 16 | 9 | 0 / 6 / 3 / 0 / 0 | 1 | 0 | 0 | 0.625 | 16 | 72 | 1437 |
| 17 | 8 | 0 / 7 / 1 / 0 / 0 | 3 | 2 | 0 | 0.8824 | 16 | 60 | 1416 |
| 18 | 13 | 1 / 10 / 2 / 0 / 0 | 4 | 0 | 0 | 0.6429 | 19 | 60 | 1438 |
| 19 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8182 | 12 | 70 | 1355 |
| 20 | 7 | 1 / 3 / 1 / 2 / 0 | 2 | 0 | 2 | 0.9286 | 12 | 72 | 1545 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | 0.333 | 0 | 9 | 0 | 16.51 | 0 | 0.458 | - |
| c08 | creator | information | True | 0.898 | 0 | 0.75 | 0 | 4 | 0 | 11.39 | 0 | 0.481 | - |
| c00 | creator | information | True | 0.835 | 1 | 1.0 | 0 | 6 | 0 | 10.81 | 0 | 0.556 | - |
| tickstream | data | information | True | 0.718 | 5 | 1.0 | 0 | 27 | 0 | 29.42 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 8 | 1.0 | 0 | 22 | 0 | 24.32 | 2 | 0.0 | - |
| summit-gear | maker | physical | True | 0.871 | 42 | 0.84 | 0 | 13 | 0 | 562.54 | 0 | 0.79 | - |
| voltmart | maker | physical | True | 0.911 | 50 | 0.475 | 0 | 8 | 0 | 530.01 | 0 | 0.54 | - |
| hearth | maker | physical | True | 0.399 | 89 | 0.831 | 0 | 21 | 1 | 502.35 | 0 | 0.743 | - |
| circuitry | maker | physical | True | 0.535 | 59 | 0.609 | 0 | 6 | 0 | 412.73 | 0 | 0.408 | - |
| kettle-co | maker | physical | True | 0.807 | 75 | 0.855 | 1 | 17 | 1 | 402.39 | 0 | 0.846 | - |
| loomworks | maker | physical | True | 0.804 | 28 | 0.75 | 0 | 6 | 0 | 216.16 | 0 | 0.447 | - |
| ridgeline | maker | physical | True | 0.364 | 26 | 0.9 | 0 | 4 | 0 | 164.23 | 0 | 0.454 | - |
| pagehouse | maker | physical | True | 0.933 | 11 | 0.8 | 0 | 6 | 0 | 103.76 | 0 | 0.391 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 263 | 0.007 | 1 | 3 | 6 | 90.23 | 2 | 0.028 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 0 | 3 | 4 | 90.23 | 2 | 0.043 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.007 | 2 | 3 | 6 | 90.16 | 2 | 0.025 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.025 | 3 | 3 | 8 | 89.92 | 2 | 0.019 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 15 | 0.833 | 0 | 5 | 0 | 87.74 | 0 | 0.367 | - |
| beanery | maker | physical | True | 0.781 | 29 | 0.591 | 0 | 2 | 0 | 43.4 | 0 | 0.37 | - |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.006 | 3 | 1 | 2 | 22.56 | 2 | 0.007 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 21.88 | 0 | 0.017 | - |
| lab-notes | media | information | True | 0.552 | 47 | 0.855 | 0 | 29 | 0 | 114.48 | 0 | 0.569 | - |
| inference-weekly | media | information | True | 0.664 | 24 | 0.9 | 0 | 21 | 0 | 76.56 | 0 | 0.642 | - |
| wok-and-whisk | media | information | True | 0.714 | 32 | 0.896 | 0 | 16 | 0 | 64.79 | 0 | 0.674 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.0 | 0 | 20 | 0 | 52.64 | 0 | 0.32 | - |
| macro-desk | media | information | True | 0.913 | 1 | - | 0 | 16 | 0 | 44.89 | 0 | 0.607 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.286 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.364 | 0 | 5 | 0 | 138.73 | 0 | 0.875 | - |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.2 | 0 | 5 | 1 | 116.24 | 0 | 0.587 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.45 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 7 | 0 | 1200.12 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [test] Gale trail runner Moss: principal's interest in 'outdoor' is 0.54; utility 0.47; x_rank position 5
- `accept` Opal science fiction novel The Salt Orbit: principal's interest in 'books' is 0.74; utility 0.66; x_rank position 9
- `reject` [report] LLM market brief: above the principal's price ceiling
- `accept` [plan] steady miles, 8 weeks: principal's interest in 'sports' is 0.73; utility 0.68
- `accept` Dovre SF novel Nine Quiet Suns: principal's interest in 'books' is 0.49; utility 0.42
- `accept` Juno house blend coffee, pre-ground: exploring 'coffee', which the principal never rated
- `accept` Iven science fiction novel The Salt Orbit, hardcover: principal's interest in 'books' is 0.75; utility 0.67; x_rank position 1
- `accept` Lumen lamp Dusk, on/off switch, not dimmable: principal's interest in 'home' is 0.73; utility 0.68; x_rank position 2
- `accept` [open box] Nord science fiction novel The Salt Orbit: principal's interest in 'books' is 0.75; utility 0.63; x_rank position 3
- `accept` Kite winter jacket Fjord: principal's interest in 'apparel' is 0.67; utility 0.51
- `accept` Kite 台灯 Orbit，十档亮度: principal's interest in 'home' is 0.55; utility 0.50
- `accept` [报告] 大模型市场简报: exploring 'ai', which the principal never rated
- `produce` coffee: 7 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 60%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 3 not reached yet, 2 open intents, acceptance so far 46%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
