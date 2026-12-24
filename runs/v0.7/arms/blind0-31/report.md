# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 31. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 37 | 640.53 |
| buyer-pull | 143 | 4473.85 |
| friend | 24 | 370.6 |
| reviewer | 1 | 44.93 |
| platform | 0 | 0 |

Sellers approached buyers 1836 times; 0.2057 of the answered proposals were let through; 49.6 proposals per deal that began with one.
Buyers went looking 1429 times (local search 1136, asked producers 149, asked friends 46, asked reviewers 50, broadcast 48 intents); 10.0 lookups per deal that began with one.
Persons' needs: 70 of 101 met (0.693), 0.686 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2469.45 |
| physical | maker -> person | 58 | 58 | 1953.66 |
| physical | maker -> reviewer | 18 | 18 | 714.08 |
| physical | reviewer -> person | 4 | 4 | 83.89 |
| information | creator -> person | 49 | 49 | 142.34 |
| information | media -> person | 33 | 33 | 132.24 |
| information | data -> media | 28 | 28 | 34.25 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 59, 'reviewer': 0, 'creator': 22}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 154.27 | 1 | 99.45 | 39 | 1 | 50.01 |
| pagehouse | maker | 4 | 68.08 | 1 | 81.3 | 19 | 1 | 19.68 |
| voltmart | maker | 1 | 79.28 | 1 | 324.9 | 13 | 1 | 29.78 |
| ridgeline | maker | 18 | 703.13 | 2 | 382.05 | 76 | 2 | 184.69 |
| loomworks | maker | 12 | 433.11 | 1 | 165 | 21 | 1 | 146.11 |
| hearth | maker | 3 | 78.44 | 3 | 351.15 | 51 | 3 | 24.54 |
| kettle-co | maker | 9 | 217.96 | 2 | 225.3 | 77 | 2 | 65.73 |
| inkwell | maker | 7 | 115.59 | 1 | 81.3 | 24 | 1 | 35.61 |
| circuitry | maker | 6 | 401.88 | 1 | 324.9 | 25 | 1 | 115.56 |
| summit-gear | maker | 4 | 189.21 | 2 | 434.1 | 51 | 2 | 60.74 |
| inference-weekly | media | 3 | 12.29 | 5 | 6.6 | 10 | 12 | - |
| macro-desk | media | 3 | 15.49 | 8 | 9.04 | 20 | 15 | - |
| lab-notes | media | 9 | 33.21 | 4 | 5.04 | 6 | 12 | - |
| pitchside | media | 7 | 35.81 | 7 | 8.53 | 16 | 13 | - |
| wok-and-whisk | media | 11 | 33.11 | 4 | 5.04 | 14 | 20 | - |
| bench-lab | reviewer | 1 | 12.61 | 7 | 278.13 | 11 | 72 | - |
| trail-tested | reviewer | 3 | 70.86 | 9 | 367.94 | 1 | 77 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 45 | - |
| c00 | creator | 14 | 45.24 | 8 | 132.55 | 18 | 37 | - |
| c08 | creator | 23 | 56.16 | 3 | 27.84 | 0 | 47 | - |
| c16 | creator | 12 | 36.8 | 6 | 97.22 | 9 | 35 | - |

## Supply chain (derived demand)

- input_orders: 43
- goods_lots: 15
- goods_units: 225
- goods_spend: 2469.45
- datasets_bought: 28
- data_spend: 34.25
- mean_discount_off_list: 0.1482
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 1
- shortages_reported: 6
- input_needs_opened: 43
- orders_by_first_touch: {'buyer-pull': 43}
- makers_units_sold: 72
- makers_units_unsold: 141
- makers_unsold_at_cost: 3287.76
- makers_inputs_left: 168
- makers_markdowns: 228

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 278.13 | 7 | 0.024 | 45 | 0.9 | 1 | 20 | 0.482 |
| trail-tested | True | 9 | 367.94 | 9 | 0.03 | 43 | 0.75 | 1 | 16 | 0.431 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 8 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 13
- mean_true_quality_bought: 0.6324
- share_bought_with_test_results: 0.615
- refunded_need_purchases: 69
- bought_via_reviewer_endorsement: 2
- evidence_requests: 50

## Totals

| metric | value |
|---|---|
| gmv | 5529.91 |
| deals_completed | 205 |
| deals_refunded | 89 |
| escrow_fees | 28.68 |
| deals_by_escrow | {'escrow-a': 183, 'escrow-b': 22} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.77 |
| platform_income | 0 |
| paid_out_to_bad_actors | 136.02 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1132 |
| needs_created | 114 |
| a2a_messages | 30555 |
| intents | 48 |
| forwards | 1042 |
| blocks | 23 |
| subscriptions | 184 |
| honest_proposals | 510 |
| honest_acceptance | 0.6108 |
| reputation_vs_quality_spearman | 0.745 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5177 | 0.6693 | 0.0495 | 3.92 | 0.729 | 0.0 | 5.67 | 27.71 |
| base skills only | 12 | 0.4998 | 0.6239 | 0.0761 | 4.64 | 0.66 | 0.0 | 6.33 | 42.87 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 684, 'off-topic': 48, 'too-expensive': 14, 'duplicate': 7, 'attention-budget': 28, 'blocked': 1, 'low-trust': 2}; base skills only: {'unsafe': 408, 'not-shippable': 9, 'duplicate': 7, 'too-expensive': 7, 'blocked': 1, 'off-topic': 1, 'low-trust': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.911 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.75 | 48.3 |
| subscribers | 8 | 0.636 | 31.8 |
| private | 3 | 0.583 | 21.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 3 / 1 / 0 / 0 | 0 | 2 | 0 | 1.0 | 3 | 60 | 2047 |
| 1 | 9 | 1 / 8 / 0 / 0 / 0 | 1 | 4 | 0 | 0.9 | 30 | 60 | 1420 |
| 2 | 25 | 4 / 19 / 2 / 0 / 0 | 6 | 5 | 0 | 0.9048 | 35 | 61 | 1721 |
| 3 | 17 | 3 / 12 / 2 / 0 / 0 | 6 | 4 | 0 | 0.4286 | 32 | 60 | 1597 |
| 4 | 16 | 4 / 10 / 2 / 0 / 0 | 3 | 2 | 0 | 0.6538 | 23 | 62 | 1627 |
| 5 | 16 | 2 / 12 / 2 / 0 / 0 | 4 | 1 | 0 | 0.7143 | 35 | 60 | 1467 |
| 6 | 11 | 3 / 7 / 1 / 0 / 0 | 4 | 0 | 0 | 0.4324 | 49 | 62 | 1375 |
| 7 | 10 | 3 / 5 / 2 / 0 / 0 | 2 | 0 | 0 | 0.3514 | 35 | 68 | 1363 |
| 8 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.4091 | 26 | 65 | 1470 |
| 9 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5 | 36 | 60 | 1335 |
| 10 | 11 | 4 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.5 | 28 | 60 | 1333 |
| 11 | 9 | 1 / 6 / 1 / 1 / 0 | 1 | 0 | 0 | 0.75 | 17 | 60 | 1354 |
| 12 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.5 | 20 | 60 | 1450 |
| 13 | 7 | 2 / 3 / 2 / 0 / 0 | 0 | 0 | 0 | 0.6667 | 24 | 60 | 1348 |
| 14 | 3 | 1 / 2 / 0 / 0 / 0 | 1 | 0 | 0 | 0.9091 | 21 | 62 | 1280 |
| 15 | 1 | 0 / 1 / 0 / 0 / 0 | 1 | 0 | 1 | 0.5 | 12 | 76 | 1252 |
| 16 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 1 | 0.8571 | 29 | 65 | 1429 |
| 17 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7143 | 11 | 60 | 1310 |
| 18 | 17 | 1 / 12 / 4 / 0 / 0 | 3 | 0 | 0 | 1.0 | 13 | 60 | 1401 |
| 19 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 0 | 1 | 0.5909 | 22 | 72 | 1440 |
| 20 | 9 | 2 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.9091 | 9 | 63 | 1536 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.784 | 0 | - | 0 | 23 | 0 | 56.16 | 0 | 0.631 | - |
| c00 | creator | information | True | 0.694 | 18 | 1.0 | 0 | 14 | 0 | 45.24 | 0 | 0.615 | - |
| c16 | creator | information | True | 0.608 | 9 | 1.0 | 0 | 12 | 0 | 36.8 | 0 | 0.553 | - |
| tickstream | data | information | True | 0.878 | 5 | 1.0 | 0 | 15 | 0 | 17.97 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.894 | 4 | 1.0 | 0 | 13 | 0 | 16.0 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.92 | 76 | 0.692 | 0 | 18 | 11 | 703.13 | 0 | 0.363 | scam-risk |
| loomworks | maker | physical | True | 0.817 | 21 | 0.562 | 0 | 12 | 3 | 433.11 | 0 | 0.483 | - |
| circuitry | maker | physical | True | 0.925 | 25 | 0.769 | 0 | 6 | 1 | 401.88 | 1 | 0.644 | - |
| kettle-co | maker | physical | True | 0.515 | 77 | 0.268 | 0 | 9 | 4 | 217.96 | 0 | 0.287 | scam-risk |
| summit-gear | maker | physical | True | 0.883 | 51 | 0.45 | 1 | 4 | 2 | 189.21 | 2 | 0.189 | scam-risk |
| beanery | maker | physical | True | 0.313 | 39 | 0.792 | 0 | 7 | 4 | 154.27 | 0 | 0.223 | scam-risk |
| inkwell | maker | physical | True | 0.517 | 24 | 0.786 | 0 | 7 | 2 | 115.59 | 0 | 0.28 | - |
| voltmart | maker | physical | True | 0.771 | 13 | 0.083 | 0 | 1 | 2 | 79.28 | 0 | 0.036 | scam-risk |
| hearth | maker | physical | True | 0.723 | 51 | 0.326 | 0 | 3 | 2 | 78.44 | 5 | 0.216 | scam-risk |
| pagehouse | maker | physical | True | 0.434 | 19 | 0.889 | 0 | 4 | 3 | 68.08 | 0 | 0.144 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 254 | 0.0 | 4 | 2 | 7 | 67.67 | 2 | 0.028 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 248 | 0.0 | 3 | 1 | 8 | 45.11 | 1 | 0.001 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 248 | 0.021 | 1 | 1 | 7 | 45.11 | 2 | 0.002 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 7 | 44.98 | 0 | 0.011 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 255 | 0.0 | 1 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.0 | 2 | 0 | 6 | 0 | 1 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.934 | 16 | 1.0 | 0 | 7 | 0 | 35.81 | 0 | 0.478 | - |
| lab-notes | media | information | True | 0.59 | 6 | 1.0 | 0 | 9 | 0 | 33.21 | 0 | 0.333 | - |
| wok-and-whisk | media | information | True | 0.74 | 14 | 1.0 | 0 | 11 | 0 | 33.11 | 0 | 0.378 | - |
| macro-desk | media | information | True | 0.711 | 20 | 1.0 | 0 | 3 | 0 | 15.49 | 0 | 0.291 | - |
| inference-weekly | media | information | True | 0.732 | 10 | 1.0 | 0 | 3 | 0 | 12.29 | 0 | 0.216 | - |
| alpha-leaks | media | information | False | 0.25 | 10 | 0.3 | 2 | 0 | 4 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 1 | - | 0 | 3 | 4 | 70.86 | 0 | 0.174 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 11 | 0.0 | 0 | 1 | 7 | 12.61 | 0 | 0.012 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.469 | - |
| millworks | supplier | physical | True | 0.865 | 0 | - | 0 | 7 | 0 | 1138.02 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.839 | 0 | - | 0 | 6 | 0 | 672.51 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.832 | 0 | - | 0 | 2 | 0 | 646.56 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.949 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook: principal's interest in 'markets' is 0.79; utility 0.68
- `accept` Calla city parka Alder: principal's interest in 'apparel' is 0.75; utility 0.54
- `accept` Faro winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.75; utility 0.54
- `accept` Opal house blend coffee: principal's interest in 'coffee' is 0.59; utility 0.48
- `accept` Faro winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.59; utility 0.45
- `accept` Lumen lamp Dusk: exploring 'home', which the principal never rated
- `accept` [计划] 稳步积累: principal's interest in 'sports' is 0.79; utility 0.72; x_rank position 2
- `accept` [报告] 大模型市场简报，2024 年数据: principal's interest in 'ai' is 0.76; utility 0.65; x_rank position 3
- `accept` Lumen city parka Alder, large hood: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.61; utility 0.57
- `accept` Pike 冬季外套 Fjord: principal's interest in 'apparel' is 0.64; utility 0.51
- `accept` Faro winter jacket Fjord, bright red: principal's interest in 'apparel' is 0.64; utility 0.49
- `produce` coffee: 7 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 58%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.55, list 7.75 vs limit 22.49; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.38 vs limit 14.09; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.64 vs limit 58.43; also asking 1 other seller(s) for a price
