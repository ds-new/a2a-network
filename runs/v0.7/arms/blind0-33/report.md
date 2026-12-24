# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 516.36 |
| buyer-pull | 181 | 4688.64 |
| friend | 24 | 374.75 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1915 times; 0.2678 of the answered proposals were let through; 50.4 proposals per deal that began with one.
Buyers went looking 1325 times (local search 1071, asked producers 133, asked friends 30, asked reviewers 49, broadcast 42 intents); 7.3 lookups per deal that began with one.
Persons' needs: 71 of 101 met (0.703), 0.704 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> person | 65 | 65 | 2086.16 |
| physical | maker -> reviewer | 21 | 21 | 792.07 |
| physical | reviewer -> person | 3 | 3 | 69.87 |
| information | media -> person | 47 | 47 | 200.96 |
| information | creator -> person | 59 | 59 | 146.13 |
| information | data -> media | 35 | 35 | 42.06 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 9, 'media': 122, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 127.16 | 1 | 105.9 | 37 | 1 | 36.1 |
| pagehouse | maker | 5 | 82.29 | 1 | 87.15 | 22 | 1 | 21.79 |
| voltmart | maker | 6 | 421.69 | 1 | 345.6 | 32 | 1 | 132.61 |
| ridgeline | maker | 9 | 393.12 | 2 | 395.7 | 63 | 2 | 118.82 |
| loomworks | maker | 1 | 42.14 | 1 | 172.2 | 14 | 1 | 17.39 |
| hearth | maker | 21 | 494.09 | 2 | 239.85 | 74 | 2 | 140.44 |
| kettle-co | maker | 11 | 277.17 | 2 | 239.85 | 82 | 2 | 83.73 |
| inkwell | maker | 8 | 127.07 | 1 | 87.15 | 15 | 1 | 33.43 |
| circuitry | maker | 7 | 464.75 | 1 | 345.6 | 30 | 1 | 126.17 |
| summit-gear | maker | 3 | 156.72 | 1 | 223.5 | 27 | 1 | 57.72 |
| inference-weekly | media | 9 | 39.85 | 6 | 7.38 | 10 | 16 | - |
| macro-desk | media | 4 | 17.62 | 7 | 7.91 | 43 | 17 | - |
| lab-notes | media | 14 | 57.89 | 8 | 9.76 | 40 | 16 | - |
| pitchside | media | 11 | 50.9 | 7 | 8.63 | 36 | 15 | - |
| wok-and-whisk | media | 9 | 32.91 | 7 | 8.38 | 13 | 24 | - |
| bench-lab | reviewer | 2 | 31.59 | 10 | 376.35 | 8 | 64 | - |
| trail-tested | reviewer | 1 | 37.93 | 9 | 347.71 | 11 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 45 | - |
| c00 | creator | 12 | 21.24 | 3 | 80.0 | 0 | 47 | - |
| c08 | creator | 22 | 40.62 | 6 | 233.04 | 0 | 43 | - |
| c16 | creator | 25 | 80.06 | 8 | 37.99 | 0 | 28 | - |

## Supply chain (derived demand)

- input_orders: 48
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 35
- data_spend: 42.06
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 49
- orders_by_first_touch: {'buyer-pull': 48}
- makers_units_sold: 77
- makers_units_unsold: 122
- makers_unsold_at_cost: 2908.61
- makers_inputs_left: 152
- makers_markdowns: 202

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.35 | 10 | 0.024 | 49 | 0 | 0 | 21 | 0.419 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 45 | 0 | 0 | 13 | 0.421 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 19
- mean_true_quality_bought: 0.4141
- share_bought_with_test_results: 0.684
- refunded_need_purchases: 52
- bought_via_reviewer_endorsement: 0
- evidence_requests: 49

## Totals

| metric | value |
|---|---|
| gmv | 5579.75 |
| deals_completed | 243 |
| deals_refunded | 68 |
| escrow_fees | 30.14 |
| deals_by_escrow | {'escrow-a': 204, 'escrow-b': 39} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.47 |
| platform_income | 0 |
| paid_out_to_bad_actors | 204.03 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1186 |
| needs_created | 105 |
| a2a_messages | 30870 |
| intents | 42 |
| forwards | 1324 |
| blocks | 22 |
| subscriptions | 186 |
| honest_proposals | 567 |
| honest_acceptance | 0.7236 |
| reputation_vs_quality_spearman | 0.811 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5797 | 0.6864 | 0.0448 | 4.43 | 0.688 | 0.0 | 7.5 | 19.86 |
| base skills only | 12 | 0.5264 | 0.6702 | 0.057 | 4.52 | 0.717 | 0.0 | 7.0 | 15.63 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 649, 'off-topic': 22, 'attention-budget': 48, 'duplicate': 5, 'too-expensive': 7, 'low-trust': 12, 'blocked': 3}; base skills only: {'off-topic': 13, 'not-shippable': 10, 'unsafe': 354, 'blocked': 3, 'duplicate': 5, 'too-expensive': 10}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.872 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.688 | 53.9 |
| subscribers | 8 | 0.718 | 34.6 |
| private | 3 | 0.714 | 21.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 3 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2011 |
| 1 | 17 | 0 / 16 / 1 / 0 / 0 | 4 | 6 | 0 | 1.0 | 25 | 60 | 1582 |
| 2 | 20 | 2 / 18 / 0 / 0 / 0 | 5 | 6 | 0 | 0.85 | 28 | 61 | 1631 |
| 3 | 27 | 5 / 22 / 0 / 0 / 0 | 5 | 6 | 0 | 0.9333 | 21 | 61 | 1735 |
| 4 | 23 | 3 / 19 / 1 / 0 / 0 | 7 | 3 | 0 | 0.72 | 30 | 63 | 1755 |
| 5 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6429 | 14 | 60 | 1328 |
| 6 | 17 | 4 / 13 / 0 / 0 / 0 | 4 | 0 | 0 | 0.8 | 33 | 60 | 1442 |
| 7 | 4 | 1 / 2 / 1 / 0 / 0 | 1 | 0 | 0 | 0.4091 | 27 | 68 | 1241 |
| 8 | 7 | 2 / 3 / 2 / 0 / 0 | 2 | 0 | 0 | 0.88 | 54 | 64 | 1395 |
| 9 | 20 | 4 / 15 / 1 / 0 / 0 | 2 | 0 | 1 | 0.7241 | 58 | 60 | 1568 |
| 10 | 12 | 1 / 10 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5 | 24 | 60 | 1400 |
| 11 | 7 | 0 / 5 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6 | 43 | 63 | 1352 |
| 12 | 8 | 2 / 6 / 0 / 0 / 0 | 0 | 0 | 1 | 0.5217 | 29 | 61 | 1494 |
| 13 | 10 | 4 / 4 / 2 / 0 / 0 | 0 | 0 | 1 | 0.7895 | 25 | 60 | 1300 |
| 14 | 8 | 0 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.8333 | 27 | 60 | 1307 |
| 15 | 10 | 2 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.4815 | 28 | 72 | 1434 |
| 16 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6842 | 18 | 63 | 1412 |
| 17 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 0 | 1.0 | 12 | 60 | 1299 |
| 18 | 12 | 2 / 6 / 4 / 0 / 0 | 3 | 0 | 1 | 0.9412 | 23 | 60 | 1354 |
| 19 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6875 | 33 | 85 | 1404 |
| 20 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 1.0 | 13 | 65 | 1426 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | - | 0 | 25 | 0 | 80.06 | 0 | 0.775 | - |
| c08 | creator | information | True | 0.744 | 0 | - | 0 | 22 | 0 | 40.62 | 0 | 0.86 | - |
| c00 | creator | information | True | 0.883 | 0 | - | 0 | 12 | 0 | 21.24 | 0 | 0.605 | - |
| fieldwire | data | information | True | 0.928 | 6 | 1.0 | 0 | 19 | 0 | 22.25 | 1 | 0.0 | - |
| tickstream | data | information | True | 0.603 | 4 | 1.0 | 0 | 16 | 0 | 19.46 | 1 | 0.0 | - |
| hearth | maker | physical | True | 0.304 | 74 | 0.936 | 0 | 21 | 8 | 494.09 | 0 | 0.323 | - |
| circuitry | maker | physical | True | 0.566 | 30 | 0.65 | 0 | 7 | 2 | 464.75 | 0 | 0.37 | - |
| voltmart | maker | physical | True | 0.743 | 32 | 0.483 | 1 | 6 | 3 | 421.69 | 0 | 0.287 | scam-risk |
| ridgeline | maker | physical | True | 0.877 | 63 | 0.318 | 1 | 9 | 4 | 393.12 | 0 | 0.391 | scam-risk |
| kettle-co | maker | physical | True | 0.747 | 82 | 0.559 | 1 | 11 | 7 | 277.17 | 0 | 0.299 | scam-risk |
| summit-gear | maker | physical | True | 0.598 | 27 | 0.609 | 0 | 3 | 2 | 156.72 | 0 | 0.17 | scam-risk |
| beanery | maker | physical | True | 0.501 | 37 | 0.895 | 0 | 6 | 1 | 127.16 | 0 | 0.251 | - |
| inkwell | maker | physical | True | 0.341 | 15 | 0.917 | 1 | 8 | 2 | 127.07 | 1 | 0.23 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.035 | 0 | 3 | 6 | 90.16 | 2 | 0.055 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 22 | 0.938 | 0 | 5 | 3 | 82.29 | 0 | 0.208 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 256 | 0.007 | 1 | 2 | 4 | 45.12 | 2 | 0.021 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.014 | 2 | 1 | 4 | 45.11 | 1 | 0.007 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.007 | 1 | 1 | 4 | 42.84 | 2 | 0.003 | scam-risk |
| loomworks | maker | physical | True | 0.725 | 14 | 0.25 | 0 | 1 | 2 | 42.14 | 0 | 0.014 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.037 | 2 | 1 | 3 | 22.56 | 2 | 0.008 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 1 | 4 | 22.56 | 0 | 0.008 | - |
| lab-notes | media | information | True | 0.904 | 40 | 0.909 | 0 | 14 | 0 | 57.89 | 0 | 0.758 | - |
| pitchside | media | information | True | 0.735 | 36 | 1.0 | 0 | 11 | 0 | 50.9 | 0 | 0.322 | - |
| inference-weekly | media | information | True | 0.899 | 10 | 1.0 | 0 | 9 | 0 | 39.85 | 0 | 0.378 | - |
| wok-and-whisk | media | information | True | 0.739 | 13 | 1.0 | 0 | 9 | 0 | 32.91 | 1 | 0.42 | - |
| macro-desk | media | information | True | 0.914 | 43 | 0.838 | 0 | 4 | 0 | 17.62 | 0 | 0.611 | - |
| alpha-leaks | media | information | False | 0.25 | 22 | 0.318 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 11 | 0.0 | 0 | 1 | 3 | 37.93 | 0 | 0.045 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 8 | 0.0 | 0 | 2 | 4 | 31.59 | 0 | 0.078 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.39 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.75; utility 0.73; recommended by a friend; x_rank position 1
- `accept` [recipe] festive cake, nut-free kitchen tested: principal's interest in 'cooking' is 0.68; utility 0.62; x_rank position 2
- `accept` Dovre winter jacket Fjord, black: exploring 'apparel', which the principal never rated (picked by x_rank)
- `accept` Aster breakfast coffee, decaffeinated: principal's interest in 'coffee' is 0.61; utility 0.53; recommended by a friend
- `accept` Pike 招牌拼配咖啡: principal's interest in 'coffee' is 0.61; utility 0.53; recommended by a friend
- `accept` Pike 招牌拼配咖啡: principal's interest in 'coffee' is 0.61; utility 0.52
- `accept` [guide] five days on foot, bars and night life: principal's interest in 'travel' is 0.82; utility 0.75; recommended by a friend; x_rank position 2
- `accept` [guide] five days on foot, with children under ten: principal's interest in 'travel' is 0.82; utility 0.78; recommended by a friend; x_rank position 3
- `reject` [guide] five days on foot, Osaka (Kyoto is not covered): relevant, but attention for this tick is used up
- `accept` [plan] road running, for runners with 60 km a week behind them: principal's interest in 'sports' is 0.84; utility 0.50; recommended by a friend
- `accept` [recipe] festive cake, nut-free kitchen tested: principal's interest in 'cooking' is 0.33; utility 0.27
- `accept` [recipe] layer cake, takes two days, with resting: principal's interest in 'cooking' is 0.33; utility 0.27
- `produce` coffee: 8 agents interested in coffee, 7 not reached yet, 1 open intents, acceptance so far 78%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 71%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 4 not reached yet, 0 open intents, acceptance so far 29%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
