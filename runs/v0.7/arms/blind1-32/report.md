# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 32. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 22 | 378.74 |
| buyer-pull | 204 | 5364.85 |
| friend | 24 | 326.34 |
| reviewer | 1 | 54.7 |
| platform | 0 | 0 |

Sellers approached buyers 1705 times; 0.2214 of the answered proposals were let through; 77.5 proposals per deal that began with one.
Buyers went looking 1221 times (local search 1020, asked producers 105, asked friends 26, asked reviewers 37, broadcast 33 intents); 6.0 lookups per deal that began with one.
Persons' needs: 79 of 93 met (0.849), 0.671 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2394.6 |
| physical | maker -> person | 69 | 69 | 2233.3 |
| physical | maker -> reviewer | 27 | 27 | 987.58 |
| physical | reviewer -> person | 8 | 8 | 160.05 |
| information | media -> person | 65 | 65 | 235.15 |
| information | creator -> person | 33 | 33 | 73.98 |
| information | data -> media | 34 | 34 | 39.97 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 40, 'reviewer': 2, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 3 | 70.89 | 1 | 100.05 | 28 | 1 | 24.69 |
| pagehouse | maker | 6 | 96.45 | 1 | 80.7 | 4 | 1 | 23.85 |
| voltmart | maker | 3 | 193.32 | 1 | 352.5 | 14 | 1 | 48.32 |
| ridgeline | maker | 9 | 353.21 | 2 | 383.1 | 56 | 2 | 91.41 |
| loomworks | maker | 5 | 166.39 | 1 | 169.5 | 16 | 1 | 47.04 |
| hearth | maker | 18 | 444.8 | 3 | 354.45 | 36 | 3 | 130.92 |
| kettle-co | maker | 12 | 300.95 | 2 | 227.25 | 52 | 2 | 93.05 |
| inkwell | maker | 16 | 278.24 | 2 | 160.95 | 53 | 2 | 93.39 |
| circuitry | maker | 10 | 705.43 | 1 | 352.5 | 45 | 1 | 227.93 |
| summit-gear | maker | 6 | 321.9 | 1 | 213.6 | 19 | 1 | 127.66 |
| inference-weekly | media | 8 | 33.44 | 7 | 8.12 | 8 | 15 | - |
| macro-desk | media | 12 | 44.39 | 4 | 4.6 | 4 | 4 | - |
| lab-notes | media | 19 | 75.73 | 9 | 10.03 | 22 | 14 | - |
| pitchside | media | 10 | 28.76 | 6 | 7.14 | 0 | 13 | - |
| wok-and-whisk | media | 16 | 47.84 | 8 | 10.08 | 10 | 23 | - |
| bench-lab | reviewer | 3 | 43.49 | 11 | 406.64 | 2 | 68 | - |
| trail-tested | reviewer | 5 | 115.38 | 10 | 376.91 | 2 | 68 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 5 | 10.62 | 5 | 127.42 | 0 | 33 | - |
| c08 | creator | 13 | 25.12 | 13 | 184.52 | 0 | 40 | - |
| c16 | creator | 15 | 37.08 | 9 | 153.89 | 0 | 47 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 15
- goods_units: 225
- goods_spend: 2394.6
- datasets_bought: 34
- data_spend: 39.97
- mean_discount_off_list: 0.1589
- quotes_compared_per_order: 2.0
- production_blocked: 3
- production_blocked_makers: 0
- shortages_reported: 3
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 89
- makers_units_unsold: 124
- makers_unsold_at_cost: 2992.11
- makers_inputs_left: 168
- makers_markdowns: 222

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 406.64 | 11 | 0.044 | 37 | 1.64 | 1 | 19 | 0.562 |
| trail-tested | True | 10 | 376.91 | 10 | 0.039 | 36 | 0 | 0 | 17 | 0.536 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.4758
- share_bought_with_test_results: 0.458
- refunded_need_purchases: 56
- bought_via_reviewer_endorsement: 1
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6124.63 |
| deals_completed | 251 |
| deals_refunded | 81 |
| escrow_fees | 34.27 |
| deals_by_escrow | {'escrow-a': 180, 'escrow-b': 71} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.5 |
| platform_income | 0 |
| paid_out_to_bad_actors | 61.44 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1039 |
| needs_created | 104 |
| a2a_messages | 30889 |
| intents | 33 |
| forwards | 866 |
| blocks | 14 |
| subscriptions | 225 |
| honest_proposals | 378 |
| honest_acceptance | 0.825 |
| reputation_vs_quality_spearman | 0.708 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4861 | 0.6751 | 0.0798 | 4.73 | 0.875 | 0.0 | 7.25 | 31.0 |
| base skills only | 12 | 0.486 | 0.6677 | 0.0376 | 4.96 | 0.822 | 0.0 | 7.33 | 23.22 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 130, 'blocked': 1, 'off-topic': 19, 'attention-budget': 61, 'duplicate': 20, 'too-expensive': 1}; base skills only: {'unsafe': 109, 'not-shippable': 9, 'attention-budget': 44, 'off-topic': 4, 'duplicate': 14, 'too-expensive': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.907 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.83 | 41.9 |
| subscribers | 8 | 0.889 | 30.9 |
| private | 3 | 0.846 | 17.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2050 |
| 1 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 2 | 0 | 1.0 | 8 | 60 | 1349 |
| 2 | 26 | 1 / 25 / 0 / 0 / 0 | 5 | 6 | 0 | 1.0 | 8 | 60 | 1616 |
| 3 | 25 | 1 / 23 / 1 / 0 / 0 | 4 | 6 | 0 | 0.8182 | 13 | 63 | 1653 |
| 4 | 14 | 0 / 12 / 2 / 0 / 0 | 1 | 6 | 0 | 0.5833 | 14 | 66 | 1518 |
| 5 | 17 | 1 / 13 / 3 / 0 / 0 | 6 | 3 | 0 | 1.0 | 15 | 60 | 1584 |
| 6 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8571 | 11 | 60 | 1388 |
| 7 | 11 | 1 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.6923 | 22 | 64 | 1330 |
| 8 | 13 | 3 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 1.0 | 29 | 62 | 1456 |
| 9 | 11 | 0 / 10 / 1 / 0 / 0 | 2 | 2 | 0 | 0.8462 | 17 | 60 | 1550 |
| 10 | 10 | 0 / 8 / 2 / 0 / 0 | 2 | 0 | 0 | 0.9 | 21 | 60 | 1416 |
| 11 | 12 | 3 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8421 | 27 | 60 | 1470 |
| 12 | 13 | 1 / 10 / 1 / 1 / 0 | 2 | 0 | 0 | 0.6 | 22 | 66 | 1469 |
| 13 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 1.0 | 28 | 60 | 1472 |
| 14 | 13 | 2 / 10 / 1 / 0 / 0 | 3 | 0 | 2 | 0.8462 | 28 | 62 | 1454 |
| 15 | 10 | 1 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 32 | 74 | 1470 |
| 16 | 5 | 1 / 3 / 1 / 0 / 0 | 1 | 0 | 0 | 0.875 | 23 | 64 | 1333 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 2 | 2 | 1 | 0.6923 | 18 | 60 | 1457 |
| 18 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 1.0 | 12 | 60 | 1248 |
| 19 | 9 | 0 / 9 / 0 / 0 / 0 | 3 | 0 | 0 | 0.5714 | 13 | 70 | 1258 |
| 20 | 8 | 2 / 5 / 1 / 0 / 0 | 3 | 0 | 0 | 0.75 | 13 | 72 | 1348 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.574 | 0 | - | 0 | 15 | 0 | 37.08 | 0 | 0.609 | - |
| c08 | creator | information | True | 0.677 | 0 | - | 0 | 13 | 0 | 25.12 | 0 | 0.606 | - |
| c00 | creator | information | True | 0.567 | 0 | - | 0 | 5 | 0 | 10.62 | 0 | 0.502 | - |
| tickstream | data | information | True | 0.933 | 3 | 1.0 | 0 | 21 | 0 | 23.0 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.816 | 4 | 1.0 | 0 | 13 | 0 | 16.63 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.756 | 45 | 0.636 | 0 | 10 | 3 | 705.43 | 0 | 0.917 | - |
| hearth | maker | physical | True | 0.674 | 36 | 0.727 | 0 | 18 | 4 | 444.8 | 0 | 0.708 | - |
| ridgeline | maker | physical | True | 0.325 | 56 | 0.765 | 0 | 9 | 5 | 353.21 | 1 | 0.452 | - |
| summit-gear | maker | physical | True | 0.469 | 19 | 1.0 | 0 | 6 | 2 | 321.9 | 1 | 0.466 | - |
| kettle-co | maker | physical | True | 0.514 | 52 | 0.889 | 0 | 12 | 6 | 300.95 | 0 | 0.572 | - |
| inkwell | maker | physical | True | 0.345 | 53 | 0.943 | 1 | 16 | 9 | 278.24 | 0 | 0.434 | - |
| voltmart | maker | physical | True | 0.773 | 14 | 0.667 | 0 | 3 | 0 | 193.32 | 0 | 0.594 | - |
| loomworks | maker | physical | True | 0.409 | 16 | 0.636 | 0 | 5 | 0 | 166.39 | 0 | 0.294 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 258 | 0.034 | 1 | 3 | 8 | 111.87 | 2 | 0.041 | scam-risk |
| pagehouse | maker | physical | True | 0.59 | 4 | 0.5 | 0 | 6 | 0 | 96.45 | 0 | 0.294 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.048 | 0 | 3 | 5 | 83.64 | 2 | 0.055 | scam-risk |
| beanery | maker | physical | True | 0.775 | 28 | 0.938 | 0 | 3 | 0 | 70.89 | 0 | 0.308 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.062 | 1 | 2 | 7 | 67.67 | 2 | 0.023 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.0 | 3 | 0 | 6 | 0 | 2 | 0.004 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.041 | 2 | 0 | 4 | 0 | 2 | 0.022 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.012 | - |
| lab-notes | media | information | True | 0.808 | 22 | 0.789 | 0 | 19 | 0 | 75.73 | 0 | 0.686 | - |
| wok-and-whisk | media | information | True | 0.787 | 10 | 1.0 | 0 | 16 | 0 | 47.84 | 0 | 0.515 | - |
| macro-desk | media | information | True | 0.628 | 4 | 1.0 | 0 | 12 | 0 | 44.39 | 0 | 0.425 | - |
| inference-weekly | media | information | True | 0.64 | 8 | 1.0 | 0 | 8 | 0 | 33.44 | 0 | 0.358 | - |
| pitchside | media | information | True | 0.937 | 0 | - | 0 | 10 | 0 | 28.76 | 0 | 0.394 | - |
| alpha-leaks | media | information | False | 0.25 | 4 | 0.75 | 1 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 2 | 1.0 | 0 | 5 | 8 | 115.38 | 0 | 0.739 | - |
| bench-lab | reviewer | information | True | 0.8 | 2 | 0.0 | 0 | 3 | 10 | 43.49 | 0 | 0.74 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.544 | - |
| evergrade | supplier | physical | True | 0.644 | 0 | - | 0 | 6 | 0 | 1463.84 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 8 | 0 | 838.93 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 0 | - | 0 | 1 | 0 | 79.85 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.931 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Marl winter jacket Fjord: principal's interest in 'apparel' is 0.56; utility 0.49
- `accept` Elm 冬季外套 Fjord: principal's interest in 'apparel' is 0.56; utility 0.41
- `accept` Elm city parka Alder, stand-up collar, no hood: principal's interest in 'apparel' is 0.56; utility 0.41
- `accept` Elm 冬季外套 Fjord: principal's interest in 'apparel' is 0.58; utility 0.44
- `accept` Elm 帐篷 Ridge: principal's interest in 'outdoor' is 0.40; utility 0.36
- `reject` [article] far away: above the principal's price ceiling
- `accept` Nord mechanical keyboard: principal's interest in 'electronics' is 0.61; utility 0.58; x_rank position 1
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.63; utility 0.58; x_rank position 2
- `accept` [recipe] layer cake, almond base: principal's interest in 'cooking' is 0.63; utility 0.57; x_rank position 3
- `accept` Marl house blend coffee: principal's interest in 'coffee' is 0.75; utility 0.69
- `accept` [test] Gale 早餐咖啡: principal's interest in 'coffee' is 0.75; utility 0.60
- `accept` [test] Opal 冬季外套 Fjord: exploring 'apparel', which the principal never rated
- `produce` coffee: 3 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 9.21 vs limit 21.02; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 50%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.55, list 6.47 vs limit 13.81; also asking 1 other seller(s) for a price
- `produce` electronics: 8 agents interested in electronics, 7 not reached yet, 3 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.61, list 28.92 vs limit 58.86; also asking 1 other seller(s) for a price
