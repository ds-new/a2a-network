# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 526.19 |
| buyer-pull | 207 | 5905.72 |
| friend | 39 | 464.55 |
| reviewer | 1 | 30.29 |
| platform | 0 | 0 |

Sellers approached buyers 2024 times; 0.3345 of the answered proposals were let through; 53.3 proposals per deal that began with one.
Buyers went looking 1604 times (local search 1104, asked producers 278, asked friends 128, asked reviewers 40, broadcast 54 intents); 7.7 lookups per deal that began with one.
Persons' needs: 80 of 92 met (0.87), 0.562 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2830.95 |
| physical | maker -> person | 74 | 74 | 2482.96 |
| physical | maker -> reviewer | 28 | 28 | 1019.52 |
| physical | reviewer -> person | 8 | 8 | 166.92 |
| information | media -> person | 51 | 51 | 217.45 |
| information | creator -> person | 64 | 64 | 154.06 |
| information | data -> media | 45 | 45 | 54.89 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 144, 'reviewer': 13, 'creator': 8}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 127.73 | 1 | 105.9 | 40 | 1 | 36.67 |
| pagehouse | maker | 4 | 63.13 | 1 | 87.15 | 27 | 1 | 15.52 |
| voltmart | maker | 10 | 643.08 | 2 | 691.2 | 43 | 2 | 163.92 |
| ridgeline | maker | 20 | 803.09 | 3 | 619.2 | 121 | 3 | 231.73 |
| loomworks | maker | 1 | 42.14 | 1 | 172.2 | 18 | 1 | 17.39 |
| hearth | maker | 14 | 332.67 | 2 | 239.85 | 75 | 2 | 92.8 |
| kettle-co | maker | 18 | 416.76 | 2 | 239.85 | 92 | 2 | 116.07 |
| inkwell | maker | 7 | 115.81 | 1 | 87.15 | 21 | 1 | 32.69 |
| circuitry | maker | 5 | 336.48 | 1 | 364.95 | 51 | 1 | 96.99 |
| summit-gear | maker | 5 | 217.04 | 1 | 223.5 | 34 | 1 | 61.34 |
| inference-weekly | media | 8 | 35.67 | 10 | 12.3 | 10 | 16 | - |
| macro-desk | media | 2 | 7.8 | 6 | 6.73 | 27 | 6 | - |
| lab-notes | media | 22 | 90.12 | 14 | 17.51 | 60 | 19 | - |
| pitchside | media | 12 | 51.76 | 6 | 7.34 | 33 | 13 | - |
| wok-and-whisk | media | 7 | 27.54 | 9 | 11.01 | 29 | 22 | - |
| bench-lab | reviewer | 3 | 47.18 | 10 | 377.1 | 0 | 68 | - |
| trail-tested | reviewer | 5 | 118.68 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 15 | 27.27 | 5 | 80.46 | 1 | 63 | - |
| c08 | creator | 25 | 45.5 | 6 | 210.59 | 0 | 63 | - |
| c16 | creator | 24 | 75.1 | 9 | 122.68 | 0 | 32 | - |

## Supply chain (derived demand)

- input_orders: 60
- goods_lots: 15
- goods_units: 225
- goods_spend: 2830.95
- datasets_bought: 45
- data_spend: 54.89
- mean_discount_off_list: 0.1837
- quotes_compared_per_order: 2.0
- production_blocked: 11
- production_blocked_makers: 0
- shortages_reported: 11
- input_needs_opened: 60
- orders_by_first_touch: {'buyer-pull': 60}
- makers_units_sold: 90
- makers_units_unsold: 134
- makers_unsold_at_cost: 3347.33
- makers_inputs_left: 157
- makers_markdowns: 262

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 377.1 | 10 | 0.024 | 40 | 0.61 | 1 | 21 | 0.639 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 38 | 0 | 0 | 13 | 0.586 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 2 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.6411
- share_bought_with_test_results: 0.812
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 1
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6926.75 |
| deals_completed | 285 |
| deals_refunded | 27 |
| escrow_fees | 37.37 |
| deals_by_escrow | {'escrow-a': 231, 'escrow-b': 54} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.01 |
| platform_income | 0 |
| paid_out_to_bad_actors | 83.78 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1416 |
| needs_created | 95 |
| a2a_messages | 32852 |
| intents | 54 |
| forwards | 1629 |
| blocks | 9 |
| subscriptions | 223 |
| honest_proposals | 688 |
| honest_acceptance | 0.715 |
| reputation_vs_quality_spearman | 0.769 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.596 | 0.6998 | 0.0362 | 4.83 | 0.925 | 0.0 | 8.25 | 47.09 |
| base skills only | 12 | 0.5306 | 0.6632 | 0.045 | 5.38 | 0.827 | 0.0 | 8.17 | 31.35 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 48, 'unsafe': 137, 'attention-budget': 246, 'too-expensive': 24, 'duplicate': 34, 'blocked': 2}; base skills only: {'off-topic': 28, 'not-shippable': 29, 'unsafe': 111, 'attention-budget': 67, 'duplicate': 20, 'too-expensive': 23}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.9 | 58.1 |
| subscribers | 8 | 0.868 | 45.8 |
| private | 3 | 0.786 | 17.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 1 / 3 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1973 |
| 1 | 15 | 0 / 13 / 2 / 0 / 0 | 3 | 6 | 0 | 1.0 | 24 | 61 | 1531 |
| 2 | 26 | 4 / 21 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7632 | 33 | 62 | 1731 |
| 3 | 26 | 3 / 22 / 1 / 0 / 0 | 7 | 6 | 1 | 0.8378 | 37 | 62 | 1750 |
| 4 | 20 | 3 / 16 / 1 / 0 / 0 | 7 | 3 | 0 | 0.6429 | 36 | 67 | 1745 |
| 5 | 19 | 4 / 15 / 0 / 0 / 0 | 3 | 2 | 0 | 0.6216 | 40 | 60 | 1702 |
| 6 | 20 | 3 / 14 / 3 / 0 / 0 | 2 | 0 | 1 | 0.6905 | 42 | 60 | 1653 |
| 7 | 15 | 2 / 9 / 4 / 0 / 0 | 3 | 0 | 0 | 0.5741 | 43 | 68 | 1567 |
| 8 | 14 | 1 / 8 / 5 / 0 / 0 | 1 | 0 | 1 | 0.5556 | 38 | 64 | 1503 |
| 9 | 14 | 0 / 13 / 1 / 0 / 0 | 5 | 2 | 1 | 0.5217 | 29 | 61 | 1536 |
| 10 | 9 | 0 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.76 | 28 | 62 | 1392 |
| 11 | 8 | 2 / 6 / 0 / 0 / 0 | 4 | 0 | 2 | 0.8 | 38 | 60 | 1337 |
| 12 | 15 | 4 / 7 / 4 / 0 / 0 | 2 | 0 | 0 | 0.7742 | 45 | 67 | 1667 |
| 13 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 2 | 0 | 0.6923 | 38 | 60 | 1514 |
| 14 | 15 | 2 / 8 / 5 / 0 / 0 | 2 | 0 | 3 | 0.7353 | 48 | 60 | 1477 |
| 15 | 16 | 0 / 13 / 3 / 0 / 0 | 3 | 0 | 0 | 0.7097 | 30 | 60 | 1424 |
| 16 | 11 | 2 / 6 / 2 / 1 / 0 | 2 | 0 | 0 | 0.8095 | 33 | 68 | 1485 |
| 17 | 10 | 1 / 7 / 2 / 0 / 0 | 2 | 1 | 0 | 0.72 | 25 | 60 | 1584 |
| 18 | 6 | 2 / 3 / 1 / 0 / 0 | 2 | 0 | 0 | 0.75 | 30 | 60 | 1407 |
| 19 | 3 | 2 / 1 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7143 | 25 | 70 | 1391 |
| 20 | 8 | 1 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8 | 24 | 72 | 1483 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.5 | 0 | 24 | 0 | 75.1 | 0 | 0.655 | - |
| c08 | creator | information | True | 0.744 | 0 | 0.0 | 0 | 25 | 0 | 45.5 | 0 | 0.702 | - |
| c00 | creator | information | True | 0.883 | 1 | 0.5 | 0 | 15 | 0 | 27.27 | 0 | 0.536 | - |
| tickstream | data | information | True | 0.603 | 3 | 1.0 | 0 | 26 | 0 | 32.01 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 3 | 1.0 | 0 | 19 | 0 | 22.43 | 2 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 121 | 0.8 | 0 | 20 | 0 | 803.09 | 0 | 0.934 | - |
| voltmart | maker | physical | True | 0.743 | 43 | 0.6 | 0 | 10 | 0 | 643.08 | 0 | 0.655 | - |
| kettle-co | maker | physical | True | 0.747 | 92 | 0.785 | 0 | 18 | 0 | 416.76 | 0 | 0.715 | - |
| circuitry | maker | physical | True | 0.566 | 51 | 0.618 | 0 | 5 | 0 | 336.48 | 0 | 0.486 | - |
| hearth | maker | physical | True | 0.304 | 75 | 0.672 | 1 | 14 | 2 | 332.67 | 0 | 0.347 | - |
| summit-gear | maker | physical | True | 0.598 | 34 | 0.8 | 0 | 5 | 0 | 217.04 | 0 | 0.455 | - |
| beanery | maker | physical | True | 0.501 | 40 | 0.567 | 0 | 6 | 0 | 127.73 | 0 | 0.231 | - |
| inkwell | maker | physical | True | 0.341 | 21 | 1.0 | 0 | 7 | 0 | 115.81 | 0 | 0.339 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.007 | 1 | 3 | 5 | 110.78 | 2 | 0.031 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 258 | 0.059 | 1 | 3 | 4 | 90.23 | 2 | 0.056 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.02 | 0 | 3 | 6 | 85.36 | 2 | 0.027 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.015 | 0 | 2 | 4 | 67.67 | 2 | 0.022 | scam-risk |
| pagehouse | maker | physical | True | 0.83 | 27 | 0.864 | 0 | 4 | 0 | 63.13 | 0 | 0.449 | - |
| loomworks | maker | physical | True | 0.725 | 18 | 0.474 | 0 | 1 | 0 | 42.14 | 0 | 0.1 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.015 | 1 | 1 | 5 | 22.56 | 2 | 0.004 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| lab-notes | media | information | True | 0.904 | 60 | 0.765 | 0 | 22 | 0 | 90.12 | 0 | 0.665 | - |
| pitchside | media | information | True | 0.735 | 33 | 0.917 | 0 | 12 | 0 | 51.76 | 0 | 0.269 | - |
| inference-weekly | media | information | True | 0.899 | 10 | 0.467 | 0 | 8 | 0 | 35.67 | 0 | 0.355 | - |
| wok-and-whisk | media | information | True | 0.739 | 29 | 0.722 | 0 | 7 | 0 | 27.54 | 0 | 0.365 | - |
| macro-desk | media | information | True | 0.914 | 27 | 0.517 | 0 | 2 | 0 | 7.8 | 0 | 0.275 | - |
| alpha-leaks | media | information | False | 0.25 | 12 | 0.524 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 5 | 0 | 118.68 | 0 | 0.731 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 3 | 0 | 47.18 | 0 | 0.685 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.461 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 6 | 0 | 1372.95 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Calla dome tent Alta: principal's interest in 'outdoor' is 0.61; utility 0.58
- `accept` Lumen dome tent Alta, 2.6 kg: principal's interest in 'outdoor' is 0.61; utility 0.58
- `accept` Lumen trail shoe Kestrel: principal's interest in 'outdoor' is 0.61; utility 0.54
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.84; utility 0.78
- `accept` [攻略] 五日步行，适合六月到八月: principal's interest in 'travel' is 0.80; utility 0.75
- `accept` [guide] five days on foot, for December to February: principal's interest in 'travel' is 0.80; utility 0.74
- `accept` [文章] 仰望星空，含大量张量方程: principal's interest in 'science' is 0.78; utility 0.71; x_rank position 4
- `accept` Hollis dome tent Alta, 2.6 kg: principal's interest in 'outdoor' is 0.66; utility 0.63; x_rank position 3
- `reject` [攻略] 五日步行，适合十二月到二月: relevant, but attention for this tick is used up
- `accept` Pike SF novel Nine Quiet Suns, German edition: principal's interest in 'books' is 0.77; utility 0.72
- `accept` Juno 科幻小说《九个安静的太阳》: principal's interest in 'books' is 0.77; utility 0.72
- `accept` Juno 煎锅 Ember: exploring 'home', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 57%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 89%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.70, list 29.94 vs limit 57.24; also asking 1 other seller(s) for a price
