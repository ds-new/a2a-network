# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 29. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 31 | 512.91 |
| buyer-pull | 156 | 4640.55 |
| friend | 22 | 236.73 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 1802 times; 0.159 of the answered proposals were let through; 58.1 proposals per deal that began with one.
Buyers went looking 1434 times (local search 1140, asked producers 152, asked friends 46, asked reviewers 51, broadcast 45 intents); 9.2 lookups per deal that began with one.
Persons' needs: 71 of 104 met (0.683), 0.69 of those in the round they came up. 19 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 18 | 270 | 2656.2 |
| physical | maker -> person | 47 | 47 | 1599.54 |
| physical | maker -> reviewer | 11 | 11 | 517.37 |
| physical | reviewer -> person | 9 | 9 | 246.21 |
| information | media -> person | 67 | 67 | 260.69 |
| information | creator -> person | 30 | 30 | 78.83 |
| information | data -> media | 27 | 27 | 31.35 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 2, 'media': 67, 'reviewer': 1, 'creator': 10}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 78.04 | 2 | 205.2 | 52 | 2 | 19.56 |
| pagehouse | maker | 6 | 108.11 | 3 | 248.4 | 28 | 3 | 39.83 |
| voltmart | maker | 8 | 547.0 | 1 | 323.4 | 44 | 1 | 151.0 |
| ridgeline | maker | 8 | 314.49 | 2 | 393.6 | 52 | 2 | 102.07 |
| loomworks | maker | 9 | 298.99 | 1 | 171.3 | 45 | 1 | 80.4 |
| hearth | maker | 4 | 89.66 | 3 | 368.7 | 48 | 3 | 18.07 |
| kettle-co | maker | 9 | 205.05 | 2 | 235.65 | 67 | 2 | 60.31 |
| inkwell | maker | 0 | 0 | 2 | 165.6 | 10 | 2 | 0 |
| circuitry | maker | 1 | 73.78 | 1 | 323.4 | 10 | 1 | 24.28 |
| summit-gear | maker | 2 | 98.22 | 1 | 220.95 | 9 | 1 | 32.22 |
| inference-weekly | media | 16 | 70.09 | 6 | 6.42 | 18 | 14 | - |
| macro-desk | media | 13 | 54.88 | 5 | 6.71 | 38 | 7 | - |
| lab-notes | media | 13 | 37.27 | 3 | 3.21 | 2 | 3 | - |
| pitchside | media | 7 | 22.12 | 6 | 7.18 | 0 | 11 | - |
| wok-and-whisk | media | 18 | 69.61 | 7 | 7.83 | 16 | 24 | - |
| bench-lab | reviewer | 5 | 128.76 | 7 | 338.56 | 5 | 70 | - |
| trail-tested | reviewer | 4 | 116.04 | 4 | 178.81 | 1 | 76 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 4 | 6.88 | 6 | 77.74 | 0 | 59 | - |
| c08 | creator | 17 | 54.01 | 5 | 108.08 | 12 | 39 | - |
| c16 | creator | 9 | 16.62 | 6 | 87.25 | 0 | 37 | - |

## Supply chain (derived demand)

- input_orders: 45
- goods_lots: 18
- goods_units: 270
- goods_spend: 2656.2
- datasets_bought: 27
- data_spend: 31.35
- mean_discount_off_list: 0.1675
- quotes_compared_per_order: 2.0
- production_blocked: 7
- production_blocked_makers: 5
- shortages_reported: 7
- input_needs_opened: 47
- orders_by_first_touch: {'buyer-pull': 45}
- makers_units_sold: 51
- makers_units_unsold: 210
- makers_unsold_at_cost: 3981.83
- makers_inputs_left: 165
- makers_markdowns: 317

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 338.56 | 7 | 0.036 | 47 | 0.62 | 1 | 18 | 0.448 |
| trail-tested | True | 4 | 178.81 | 4 | 0.028 | 43 | 0 | 0 | 17 | 0.472 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 16
- mean_true_quality_bought: 0.6584
- share_bought_with_test_results: 0.625
- refunded_need_purchases: 54
- bought_via_reviewer_endorsement: 1
- evidence_requests: 51

## Totals

| metric | value |
|---|---|
| gmv | 5390.19 |
| deals_completed | 209 |
| deals_refunded | 73 |
| escrow_fees | 28.39 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 27} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.75 |
| platform_income | 0 |
| paid_out_to_bad_actors | 290.16 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1203 |
| needs_created | 109 |
| a2a_messages | 30681 |
| intents | 45 |
| forwards | 1304 |
| blocks | 31 |
| subscriptions | 181 |
| honest_proposals | 462 |
| honest_acceptance | 0.4464 |
| reputation_vs_quality_spearman | 0.567 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4704 | 0.6937 | 0.0631 | 3.96 | 0.66 | 0.0 | 6.08 | 15.92 |
| base skills only | 12 | 0.4618 | 0.6694 | 0.0651 | 4.75 | 0.704 | 0.0 | 6.67 | 12.39 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 841, 'off-topic': 28, 'attention-budget': 20, 'too-expensive': 4, 'blocked': 14, 'low-trust': 10}; base skills only: {'unsafe': 666, 'disliked-category': 4, 'attention-budget': 8, 'not-shippable': 5, 'too-expensive': 6, 'blocked': 4, 'off-topic': 9, 'low-trust': 1, 'duplicate': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.91 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.6 | 53.7 |
| subscribers | 8 | 0.744 | 25.1 |
| private | 3 | 0.818 | 20.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 60 | 2027 |
| 1 | 12 | 2 / 10 / 0 / 0 / 0 | 3 | 3 | 0 | 0.85 | 28 | 60 | 1443 |
| 2 | 23 | 3 / 20 / 0 / 0 / 0 | 7 | 5 | 0 | 0.7778 | 22 | 60 | 1534 |
| 3 | 16 | 3 / 11 / 2 / 0 / 0 | 4 | 2 | 0 | 0.5652 | 21 | 62 | 1465 |
| 4 | 10 | 1 / 9 / 0 / 0 / 0 | 3 | 1 | 0 | 0.32 | 25 | 65 | 1469 |
| 5 | 11 | 2 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.44 | 32 | 60 | 1404 |
| 6 | 14 | 2 / 9 / 3 / 0 / 0 | 3 | 0 | 0 | 0.25 | 18 | 62 | 1460 |
| 7 | 13 | 3 / 8 / 2 / 0 / 0 | 2 | 0 | 0 | 0.4 | 37 | 62 | 1526 |
| 8 | 12 | 2 / 8 / 2 / 0 / 0 | 3 | 0 | 0 | 0.2105 | 23 | 62 | 1602 |
| 9 | 7 | 0 / 4 / 3 / 0 / 0 | 2 | 0 | 0 | 0.2727 | 34 | 60 | 1490 |
| 10 | 10 | 0 / 9 / 1 / 0 / 0 | 1 | 0 | 0 | 0.25 | 23 | 63 | 1429 |
| 11 | 11 | 3 / 6 / 2 / 0 / 0 | 1 | 0 | 0 | 0.4688 | 28 | 66 | 1394 |
| 12 | 15 | 3 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.4615 | 26 | 63 | 1605 |
| 13 | 4 | 0 / 4 / 0 / 0 / 0 | 1 | 0 | 0 | 0.3889 | 23 | 60 | 1333 |
| 14 | 5 | 1 / 4 / 0 / 0 / 0 | 1 | 0 | 0 | 0.2222 | 20 | 60 | 1238 |
| 15 | 8 | 0 / 8 / 0 / 0 / 0 | 5 | 0 | 0 | 0.3 | 22 | 69 | 1347 |
| 16 | 9 | 2 / 5 / 2 / 0 / 0 | 0 | 0 | 0 | 0.5 | 19 | 63 | 1508 |
| 17 | 7 | 2 / 5 / 0 / 0 / 0 | 1 | 0 | 1 | 0.4444 | 18 | 60 | 1352 |
| 18 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.7143 | 13 | 60 | 1360 |
| 19 | 5 | 0 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.4706 | 19 | 75 | 1272 |
| 20 | 6 | 1 / 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7143 | 7 | 63 | 1423 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.735 | 12 | 0.909 | 0 | 17 | 0 | 54.01 | 0 | 0.717 | - |
| c16 | creator | information | True | 0.829 | 0 | - | 0 | 9 | 0 | 16.62 | 0 | 0.481 | - |
| c00 | creator | information | True | 0.782 | 0 | - | 0 | 4 | 0 | 6.88 | 0 | 0.414 | - |
| fieldwire | data | information | True | 0.932 | 3 | 1.0 | 0 | 15 | 0 | 17.56 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.854 | 2 | 1.0 | 0 | 12 | 0 | 13.52 | 0 | 0.0 | - |
| voltmart | maker | physical | True | 0.443 | 44 | 0.781 | 0 | 8 | 4 | 547.0 | 0 | 0.3 | scam-risk |
| ridgeline | maker | physical | True | 0.789 | 52 | 0.477 | 0 | 8 | 4 | 314.49 | 0 | 0.347 | scam-risk |
| loomworks | maker | physical | True | 0.834 | 45 | 0.625 | 0 | 9 | 1 | 298.99 | 0 | 0.548 | - |
| kettle-co | maker | physical | True | 0.406 | 67 | 0.255 | 3 | 9 | 7 | 205.05 | 0 | 0.217 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 1 | 3 | 5 | 131.61 | 2 | 0.005 | scam-risk |
| pagehouse | maker | physical | True | 0.653 | 28 | 0.324 | 0 | 6 | 3 | 108.11 | 7 | 0.261 | scam-risk |
| summit-gear | maker | physical | True | 0.569 | 9 | 0.333 | 0 | 2 | 2 | 98.22 | 0 | 0.093 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 253 | 0.013 | 2 | 2 | 4 | 90.22 | 2 | 0.028 | scam-risk |
| hearth | maker | physical | True | 0.857 | 48 | 0.156 | 0 | 4 | 6 | 89.66 | 6 | 0.041 | scam-risk |
| beanery | maker | physical | True | 0.935 | 52 | 0.173 | 0 | 4 | 3 | 78.04 | 5 | 0.104 | scam-risk |
| circuitry | maker | physical | True | 0.737 | 10 | 0.222 | 0 | 1 | 0 | 73.78 | 0 | 0.409 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 253 | 0.021 | 1 | 1 | 3 | 43.02 | 1 | 0.006 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 1 | 6 | 21.57 | 0 | 0.01 | - |
| inkwell | maker | physical | True | 0.509 | 10 | 0.067 | 2 | 0 | 3 | 0 | 5 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 251 | 0.007 | 3 | 0 | 9 | 0 | 2 | 0.003 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.0 | 3 | 0 | 5 | 0 | 1 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.611 | 18 | 1.0 | 0 | 16 | 0 | 70.09 | 0 | 0.505 | - |
| wok-and-whisk | media | information | True | 0.631 | 16 | 0.727 | 0 | 18 | 0 | 69.61 | 0 | 0.743 | - |
| macro-desk | media | information | True | 0.642 | 38 | 0.917 | 0 | 13 | 0 | 54.88 | 0 | 0.829 | - |
| lab-notes | media | information | True | 0.559 | 2 | 1.0 | 0 | 13 | 0 | 37.27 | 0 | 0.536 | - |
| pitchside | media | information | True | 0.888 | 0 | - | 0 | 7 | 0 | 22.12 | 0 | 0.212 | - |
| alpha-leaks | media | information | False | 0.25 | 25 | 0.333 | 0 | 0 | 5 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 5 | 0.25 | 0 | 5 | 3 | 128.76 | 0 | 0.449 | scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 1 | 0.0 | 0 | 4 | 0 | 116.04 | 0 | 0.837 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.679 | 0 | - | 0 | 5 | 0 | 1040.7 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.941 | 0 | - | 0 | 8 | 0 | 974.02 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.747 | 0 | - | 0 | 5 | 0 | 628.21 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.701 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook: principal's interest in 'markets' is 0.71; utility 0.66
- `accept` [plan] road running, 8 weeks: principal's interest in 'sports' is 0.70; utility 0.62
- `accept` Hollis compact keyboard: principal's interest in 'electronics' is 0.42; utility 0.31
- `accept` Gale 冬季外套 Fjord: principal's interest in 'apparel' is 0.84; utility 0.64
- `accept` Pike city parka Alder, 90% down: principal's interest in 'apparel' is 0.84; utility 0.64
- `accept` [plan] road running, 8 weeks: principal's interest in 'sports' is 0.46; utility 0.42
- `reject` Iven 早餐咖啡，250 克装: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `reject` Marl house blend coffee, 1 kg bag: a subscribed labeler warns of the seller, or too many of its orders were paid back
- `accept` [guide] five days on foot, Sapporo: free and matches need '旅行攻略，午夜之后去哪里，京都' (fit 0.67)
- `accept` Gale 冬季外套 Fjord: principal's interest in 'apparel' is 0.82; utility 0.63
- `accept` Pike city parka Alder, 90% down: principal's interest in 'apparel' is 0.82; utility 0.63
- `accept` [guide] five days on foot, Sapporo: principal's interest in 'travel' is 0.64; utility 0.59
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.32 vs limit 17.23; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.73, list 8.32 vs limit 21.13; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.74, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.78, list 6.62 vs limit 14.22; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 78%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.4 vs limit 58.31; also asking 1 other seller(s) for a price
