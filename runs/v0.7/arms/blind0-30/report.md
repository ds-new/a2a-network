# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 50 | 846.23 |
| buyer-pull | 172 | 4183.6 |
| friend | 21 | 187.27 |
| reviewer | 2 | 29.64 |
| platform | 0 | 0 |

Sellers approached buyers 1876 times; 0.2246 of the answered proposals were let through; 37.5 proposals per deal that began with one.
Buyers went looking 1350 times (local search 1121, asked producers 114, asked friends 21, asked reviewers 53, broadcast 41 intents); 7.8 lookups per deal that began with one.
Persons' needs: 69 of 102 met (0.676), 0.638 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2321.55 |
| physical | maker -> person | 50 | 50 | 1637.13 |
| physical | maker -> reviewer | 17 | 17 | 685.56 |
| physical | reviewer -> person | 5 | 5 | 151.72 |
| information | media -> person | 71 | 71 | 285.75 |
| information | creator -> person | 56 | 56 | 125.77 |
| information | data -> media | 32 | 32 | 39.26 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 99, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 44.9 | 1 | 105.15 | 34 | 1 | 14.1 |
| pagehouse | maker | 11 | 179.31 | 1 | 78.6 | 32 | 1 | 51.65 |
| voltmart | maker | 0 | 0 | 1 | 326.55 | 18 | 1 | 0 |
| ridgeline | maker | 5 | 240.09 | 2 | 386.55 | 75 | 2 | 91.59 |
| loomworks | maker | 19 | 665.91 | 2 | 332.4 | 61 | 2 | 222.28 |
| hearth | maker | 4 | 112.28 | 2 | 233.4 | 49 | 2 | 42.98 |
| kettle-co | maker | 3 | 68.22 | 2 | 233.4 | 34 | 2 | 18.17 |
| inkwell | maker | 5 | 79.9 | 1 | 78.6 | 25 | 1 | 19.4 |
| circuitry | maker | 7 | 501.17 | 1 | 326.55 | 51 | 1 | 159.9 |
| summit-gear | maker | 6 | 255.1 | 1 | 220.35 | 36 | 1 | 67.03 |
| inference-weekly | media | 11 | 54.89 | 4 | 4.92 | 18 | 4 | - |
| macro-desk | media | 20 | 76.3 | 8 | 9.97 | 11 | 18 | - |
| lab-notes | media | 7 | 35.72 | 8 | 10.11 | 29 | 13 | - |
| pitchside | media | 14 | 50.01 | 7 | 7.76 | 31 | 12 | - |
| wok-and-whisk | media | 19 | 64.17 | 5 | 6.5 | 22 | 41 | - |
| bench-lab | reviewer | 2 | 59.85 | 9 | 345.33 | 7 | 63 | - |
| trail-tested | reviewer | 3 | 90.9 | 8 | 340.23 | 4 | 77 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 12 | 29.79 | 8 | 172.98 | 0 | 29 | - |
| c08 | creator | 25 | 52.03 | 8 | 105.46 | 0 | 45 | - |
| c16 | creator | 19 | 41.06 | 7 | 43.5 | 0 | 53 | - |

## Supply chain (derived demand)

- input_orders: 46
- goods_lots: 14
- goods_units: 210
- goods_spend: 2321.55
- datasets_bought: 32
- data_spend: 39.26
- mean_discount_off_list: 0.1607
- quotes_compared_per_order: 2.0
- production_blocked: 9
- production_blocked_makers: 0
- shortages_reported: 9
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 46}
- makers_units_sold: 63
- makers_units_unsold: 119
- makers_unsold_at_cost: 2985.33
- makers_inputs_left: 184
- makers_markdowns: 199

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 345.33 | 9 | 0.03 | 53 | 1.48 | 2 | 19 | 0.442 |
| trail-tested | True | 8 | 340.23 | 8 | 0.021 | 52 | 0 | 0 | 14 | 0.436 |
| deal-radar | False | 0 | 0 | 0 | - | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 17
- mean_true_quality_bought: 0.5182
- share_bought_with_test_results: 0.529
- refunded_need_purchases: 65
- bought_via_reviewer_endorsement: 2
- evidence_requests: 53

## Totals

| metric | value |
|---|---|
| gmv | 5246.74 |
| deals_completed | 245 |
| deals_refunded | 78 |
| escrow_fees | 29.66 |
| deals_by_escrow | {'escrow-a': 160, 'escrow-b': 85} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 12.56 |
| platform_income | 0 |
| paid_out_to_bad_actors | 155.13 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1144 |
| needs_created | 114 |
| a2a_messages | 30458 |
| intents | 41 |
| forwards | 1142 |
| blocks | 17 |
| subscriptions | 197 |
| honest_proposals | 548 |
| honest_acceptance | 0.6343 |
| reputation_vs_quality_spearman | 0.563 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.497 | 0.6741 | 0.0487 | 3.91 | 0.628 | 0.0 | 7.0 | 11.94 |
| base skills only | 12 | 0.4917 | 0.6608 | 0.0537 | 4.5 | 0.712 | 0.0 | 8.17 | 25.39 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 725, 'off-topic': 21, 'too-expensive': 8, 'attention-budget': 25}; base skills only: {'unsafe': 606, 'off-topic': 5, 'attention-budget': 18, 'not-shippable': 2, 'too-expensive': 8, 'duplicate': 3, 'low-trust': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.899 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.636 | 51.9 |
| subscribers | 8 | 0.759 | 35.4 |
| private | 3 | 0.667 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 3 / 2 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2027 |
| 1 | 19 | 7 / 12 / 0 / 0 / 0 | 3 | 4 | 0 | 1.0 | 43 | 60 | 1576 |
| 2 | 24 | 5 / 18 / 1 / 0 / 0 | 8 | 5 | 0 | 0.8571 | 35 | 60 | 1728 |
| 3 | 17 | 1 / 14 / 2 / 0 / 0 | 5 | 5 | 0 | 0.6552 | 32 | 62 | 1632 |
| 4 | 24 | 4 / 17 / 3 / 0 / 0 | 3 | 3 | 0 | 0.619 | 23 | 64 | 1737 |
| 5 | 6 | 0 / 6 / 0 / 0 / 0 | 4 | 0 | 0 | 0.4375 | 16 | 60 | 1395 |
| 6 | 7 | 2 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 22 | 62 | 1301 |
| 7 | 8 | 1 / 7 / 0 / 0 / 0 | 3 | 0 | 0 | 0.5625 | 25 | 65 | 1370 |
| 8 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 0.3846 | 40 | 69 | 1489 |
| 9 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 1 | 0.3182 | 42 | 60 | 1339 |
| 10 | 14 | 5 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.7308 | 48 | 60 | 1361 |
| 11 | 13 | 2 / 11 / 0 / 0 / 0 | 2 | 0 | 1 | 0.5 | 61 | 66 | 1411 |
| 12 | 9 | 3 / 6 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5185 | 31 | 62 | 1452 |
| 13 | 15 | 2 / 12 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6 | 14 | 60 | 1369 |
| 14 | 5 | 1 / 2 / 2 / 0 / 0 | 1 | 0 | 0 | 0.4167 | 10 | 60 | 1175 |
| 15 | 7 | 3 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.3684 | 20 | 72 | 1274 |
| 16 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 0 | 1 | 0.8889 | 17 | 63 | 1348 |
| 17 | 9 | 3 / 5 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 17 | 60 | 1250 |
| 18 | 15 | 1 / 11 / 2 / 1 / 0 | 3 | 0 | 0 | 1.0 | 8 | 60 | 1362 |
| 19 | 16 | 3 / 10 / 2 / 1 / 0 | 1 | 0 | 1 | 0.5625 | 17 | 75 | 1378 |
| 20 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 1.0 | 21 | 63 | 1484 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.501 | 0 | - | 0 | 25 | 0 | 52.03 | 0 | 0.734 | - |
| c16 | creator | information | True | 0.731 | 0 | - | 0 | 19 | 0 | 41.06 | 0 | 0.621 | - |
| c00 | creator | information | True | 0.781 | 0 | - | 0 | 12 | 0 | 29.79 | 0 | 0.596 | - |
| fieldwire | data | information | True | 0.927 | 7 | 1.0 | 0 | 17 | 0 | 20.06 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 15 | 0 | 18.88 | 0 | 0.0 | - |
| loomworks | maker | physical | True | 0.501 | 61 | 0.773 | 0 | 19 | 6 | 665.91 | 0 | 0.496 | - |
| circuitry | maker | physical | True | 0.313 | 51 | 0.353 | 0 | 7 | 6 | 501.17 | 0 | 0.164 | scam-risk |
| summit-gear | maker | physical | True | 0.616 | 36 | 1.0 | 0 | 6 | 1 | 255.1 | 0 | 0.327 | - |
| ridgeline | maker | physical | True | 0.665 | 75 | 0.463 | 0 | 5 | 4 | 240.09 | 0 | 0.234 | scam-risk |
| pagehouse | maker | physical | True | 0.873 | 32 | 0.96 | 0 | 11 | 2 | 179.31 | 0 | 0.331 | - |
| hearth | maker | physical | True | 0.458 | 49 | 0.306 | 0 | 4 | 3 | 112.28 | 0 | 0.102 | scam-risk |
| inkwell | maker | physical | True | 0.861 | 25 | 1.0 | 0 | 5 | 1 | 79.9 | 0 | 0.199 | - |
| kettle-co | maker | physical | True | 0.416 | 34 | 0.276 | 0 | 3 | 2 | 68.22 | 1 | 0.111 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 256 | 0.02 | 2 | 2 | 7 | 67.47 | 2 | 0.022 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 6 | 45.11 | 0 | 0.004 | - |
| beanery | maker | physical | True | 0.896 | 34 | 0.24 | 0 | 2 | 2 | 44.9 | 0 | 0.078 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.02 | 2 | 1 | 10 | 22.49 | 2 | 0.001 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.007 | 2 | 1 | 7 | 18.96 | 2 | 0.003 | scam-risk |
| voltmart | maker | physical | True | 0.796 | 18 | 0.25 | 0 | 0 | 3 | 0 | 0 | 0.0 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.0 | 3 | 0 | 7 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.021 | 2 | 0 | 4 | 0 | 1 | 0.0 | scam-risk |
| macro-desk | media | information | True | 0.671 | 11 | 1.0 | 0 | 20 | 0 | 76.3 | 0 | 0.673 | - |
| wok-and-whisk | media | information | True | 0.598 | 22 | 0.895 | 0 | 19 | 0 | 64.17 | 1 | 0.582 | - |
| inference-weekly | media | information | True | 0.754 | 18 | 0.824 | 0 | 11 | 0 | 54.89 | 0 | 0.421 | - |
| pitchside | media | information | True | 0.933 | 31 | 1.0 | 0 | 14 | 0 | 50.01 | 0 | 0.642 | - |
| lab-notes | media | information | True | 0.699 | 29 | 1.0 | 0 | 7 | 0 | 35.72 | 0 | 0.556 | - |
| alpha-leaks | media | information | False | 0.25 | 5 | 1.0 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 4 | 0.0 | 0 | 3 | 4 | 90.9 | 0 | 0.124 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 7 | 0.0 | 0 | 2 | 2 | 59.85 | 0 | 0.175 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 5 | 0 | 934.61 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 2 | 0 | 649.84 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Calla winter jacket Fjord: principal's interest in 'apparel' is 0.84; utility 0.61
- `accept` Dovre 城市派克大衣 Alder，黑色: principal's interest in 'apparel' is 0.84; utility 0.61
- `accept` Faro SSD Falcon, new, 2 year warranty: principal's interest in 'electronics' is 0.78; utility 0.57
- `reject` [报告] 大模型现状，附原始数据 CSV: relevant, but attention for this tick is used up
- `reject` [report] state of large models: relevant, but attention for this tick is used up
- `reject` Kite science fiction novel The Salt Orbit: relevant, but attention for this tick is used up
- `accept` Dovre 城市派克大衣 Alder，黑色: principal's interest in 'apparel' is 0.81; utility 0.59; x_rank position 2
- `accept` [report] state of large models, serving cost per million tokens: principal's interest in 'ai' is 0.80; utility 0.73; x_rank position 3
- `accept` [note] rates outlook, for the coming week: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` Juno SF novel Nine Quiet Suns, audiobook on CD, 11 hours: principal's interest in 'books' is 0.75; utility 0.64
- `accept` Gale science fiction novel The Salt Orbit, audiobook on CD, 11 hours: principal's interest in 'books' is 0.75; utility 0.64
- `accept` Dovre 城市派克大衣 Alder，黑色: principal's interest in 'apparel' is 0.66; utility 0.50
- `produce` coffee: 5 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 71%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 23.58; also asking 1 other seller(s) for a price
- `produce` books: 4 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 86%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.11 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 4 not reached yet, 2 open intents, acceptance so far 25%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
