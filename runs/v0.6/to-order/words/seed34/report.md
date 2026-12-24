# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 34. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 28 | 311.19 |
| buyer-pull | 214 | 6317.27 |
| friend | 23 | 220.12 |
| reviewer | 1 | 22.76 |
| platform | 0 | 0 |

Sellers approached buyers 1892 times; 0.3017 of the answered proposals were let through; 67.6 proposals per deal that began with one.
Buyers went looking 1857 times (local search 1193, asked producers 368, asked friends 185, asked reviewers 43, broadcast 68 intents); 8.7 lookups per deal that began with one.
Persons' needs: 78 of 99 met (0.788), 0.628 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 19 | 285 | 2956.5 |
| physical | maker -> person | 77 | 77 | 2394.87 |
| physical | maker -> reviewer | 23 | 23 | 928.61 |
| physical | reviewer -> person | 7 | 7 | 175.35 |
| information | media -> person | 69 | 69 | 263.34 |
| information | creator -> person | 30 | 30 | 101.88 |
| information | data -> media | 41 | 41 | 50.79 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 152, 'reviewer': 7, 'creator': 12}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 316.02 | 2 | 201.3 | 25 | 2 | 98.54 |
| pagehouse | maker | 2 | 36.23 | 1 | 87.6 | 6 | 1 | 12.03 |
| voltmart | maker | 2 | 139.69 | 1 | 353.85 | 9 | 1 | 40.69 |
| ridgeline | maker | 15 | 569.24 | 2 | 396.45 | 91 | 2 | 155.0 |
| loomworks | maker | 10 | 362.62 | 1 | 167.85 | 62 | 1 | 124.36 |
| hearth | maker | 7 | 154.04 | 5 | 603.9 | 40 | 5 | 35.28 |
| kettle-co | maker | 13 | 304.92 | 4 | 475.5 | 56 | 4 | 80.02 |
| inkwell | maker | 8 | 138.3 | 1 | 87.6 | 30 | 1 | 43.02 |
| circuitry | maker | 6 | 413.53 | 1 | 353.85 | 18 | 1 | 119.94 |
| summit-gear | maker | 11 | 501.81 | 1 | 228.6 | 31 | 1 | 147.09 |
| inference-weekly | media | 7 | 25.27 | 7 | 8.47 | 32 | 19 | - |
| macro-desk | media | 5 | 23.82 | 9 | 10.67 | 30 | 17 | - |
| lab-notes | media | 26 | 76.83 | 10 | 12.05 | 10 | 17 | - |
| pitchside | media | 8 | 27.91 | 5 | 6.59 | 8 | 20 | - |
| wok-and-whisk | media | 23 | 104.45 | 10 | 13.01 | 48 | 41 | - |
| bench-lab | reviewer | 3 | 68.38 | 10 | 362.53 | 0 | 66 | - |
| trail-tested | reviewer | 4 | 105.85 | 8 | 384.72 | 0 | 63 | - |
| deal-radar | reviewer | 0 | 0 | 5 | 181.36 | 0 | 34 | - |
| c00 | creator | 4 | 13.52 | 6 | 30.88 | 1 | 64 | - |
| c08 | creator | 15 | 49.42 | 7 | 123.87 | 13 | 73 | - |
| c16 | creator | 11 | 35.8 | 9 | 150.9 | 0 | 59 | - |

## Supply chain (derived demand)

- input_orders: 60
- goods_lots: 19
- goods_units: 285
- goods_spend: 2956.5
- datasets_bought: 41
- data_spend: 50.79
- mean_discount_off_list: 0.1793
- quotes_compared_per_order: 2.0
- production_blocked: 24
- production_blocked_makers: 6
- shortages_reported: 24
- input_needs_opened: 64
- orders_by_first_touch: {'buyer-pull': 60}
- makers_units_sold: 89
- makers_units_unsold: 205
- makers_unsold_at_cost: 4520.65
- makers_inputs_left: 147
- makers_markdowns: 348

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 362.53 | 10 | 0.038 | 43 | 0.68 | 1 | 18 | 0.585 |
| trail-tested | True | 8 | 384.72 | 8 | 0.025 | 35 | 0 | 0 | 11 | 0.534 |
| deal-radar | False | 5 | 181.36 | 5 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 30
- mean_true_quality_bought: 0.5508
- share_bought_with_test_results: 0.633
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 1
- evidence_requests: 43

## Totals

| metric | value |
|---|---|
| gmv | 6871.34 |
| deals_completed | 266 |
| deals_refunded | 27 |
| escrow_fees | 38.68 |
| deals_by_escrow | {'escrow-a': 184, 'escrow-b': 82} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.04 |
| platform_income | 0 |
| paid_out_to_bad_actors | 180.38 |
| passed_between_bad_actors | 180.45 |
| money_conserved | True |
| offers_published | 1344 |
| needs_created | 106 |
| a2a_messages | 32191 |
| intents | 68 |
| forwards | 1098 |
| blocks | 18 |
| subscriptions | 197 |
| honest_proposals | 523 |
| honest_acceptance | 0.6758 |
| reputation_vs_quality_spearman | 0.679 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4459 | 0.654 | 0.0556 | 4.5 | 0.774 | 0.0 | 7.08 | 11.75 |
| base skills only | 12 | 0.4457 | 0.6546 | 0.0504 | 5.04 | 0.804 | 0.0 | 8.17 | 20.31 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 180, 'attention-budget': 116, 'duplicate': 24, 'off-topic': 61, 'too-expensive': 30, 'blocked': 13, 'disliked-category': 2}; base skills only: {'off-topic': 72, 'not-shippable': 49, 'unsafe': 64, 'duplicate': 13, 'attention-budget': 58, 'too-expensive': 16, 'disliked-category': 4, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.784 | 51.0 |
| subscribers | 8 | 0.833 | 37.5 |
| private | 3 | 0.667 | 18.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 9 | 1 / 8 / 0 / 0 / 0 | 0 | 1 | 0 | 0.6364 | 2 | 60 | 2068 |
| 1 | 17 | 0 / 15 / 2 / 0 / 0 | 5 | 4 | 0 | 0.8667 | 20 | 60 | 1510 |
| 2 | 21 | 3 / 18 / 0 / 0 / 0 | 8 | 6 | 0 | 1.0 | 26 | 61 | 1650 |
| 3 | 17 | 0 / 15 / 2 / 0 / 0 | 0 | 5 | 0 | 0.5926 | 16 | 62 | 1483 |
| 4 | 19 | 2 / 17 / 0 / 0 / 0 | 6 | 3 | 1 | 0.7826 | 29 | 67 | 1549 |
| 5 | 11 | 3 / 6 / 2 / 0 / 0 | 2 | 0 | 0 | 0.3659 | 19 | 62 | 1466 |
| 6 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6 | 27 | 62 | 1403 |
| 7 | 14 | 3 / 10 / 1 / 0 / 0 | 3 | 0 | 0 | 0.5769 | 31 | 68 | 1544 |
| 8 | 15 | 2 / 11 / 2 / 0 / 0 | 3 | 0 | 0 | 0.7143 | 35 | 67 | 1535 |
| 9 | 15 | 1 / 13 / 1 / 0 / 0 | 3 | 2 | 0 | 0.8235 | 27 | 60 | 1553 |
| 10 | 12 | 2 / 6 / 3 / 1 / 0 | 1 | 0 | 0 | 0.8387 | 35 | 60 | 1478 |
| 11 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.5366 | 31 | 60 | 1438 |
| 12 | 11 | 2 / 8 / 1 / 0 / 0 | 3 | 0 | 1 | 0.7879 | 46 | 66 | 1548 |
| 13 | 11 | 0 / 10 / 1 / 0 / 0 | 2 | 2 | 2 | 0.5161 | 28 | 60 | 1609 |
| 14 | 12 | 0 / 12 / 0 / 0 / 0 | 3 | 0 | 2 | 0.4889 | 27 | 61 | 1534 |
| 15 | 12 | 1 / 9 / 2 / 0 / 0 | 5 | 0 | 2 | 0.7083 | 23 | 63 | 1530 |
| 16 | 10 | 1 / 7 / 2 / 0 / 0 | 1 | 0 | 2 | 0.7857 | 23 | 69 | 1515 |
| 17 | 11 | 1 / 9 / 1 / 0 / 0 | 3 | 0 | 3 | 0.7857 | 25 | 60 | 1459 |
| 18 | 8 | 0 / 7 / 1 / 0 / 0 | 3 | 0 | 1 | 0.9286 | 18 | 61 | 1421 |
| 19 | 16 | 2 / 14 / 0 / 0 / 0 | 3 | 0 | 2 | 0.8421 | 19 | 75 | 1470 |
| 20 | 6 | 1 / 5 / 0 / 0 / 0 | 2 | 0 | 2 | 1.0 | 16 | 67 | 1428 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.622 | 13 | 0.476 | 0 | 15 | 0 | 49.42 | 0 | 0.705 | - |
| c16 | creator | information | True | 0.636 | 0 | 0.286 | 0 | 11 | 0 | 35.8 | 0 | 0.589 | - |
| c00 | creator | information | True | 0.562 | 1 | 0.0 | 0 | 4 | 0 | 13.52 | 0 | 0.325 | - |
| tickstream | data | information | True | 0.743 | 6 | 1.0 | 0 | 22 | 0 | 26.62 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.86 | 7 | 1.0 | 0 | 19 | 0 | 23.76 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.416 | 91 | 0.683 | 1 | 15 | 1 | 569.24 | 0 | 0.821 | - |
| summit-gear | maker | physical | True | 0.402 | 31 | 0.852 | 1 | 11 | 1 | 501.81 | 0 | 0.491 | - |
| circuitry | maker | physical | True | 0.6 | 18 | 0.731 | 0 | 6 | 0 | 413.53 | 0 | 0.52 | - |
| loomworks | maker | physical | True | 0.461 | 62 | 0.711 | 0 | 10 | 0 | 362.62 | 0 | 0.715 | - |
| beanery | maker | physical | True | 0.34 | 25 | 0.714 | 1 | 15 | 2 | 316.02 | 1 | 0.424 | - |
| kettle-co | maker | physical | True | 0.815 | 56 | 0.582 | 0 | 13 | 0 | 304.92 | 6 | 0.902 | - |
| hearth | maker | physical | True | 0.828 | 40 | 0.473 | 0 | 7 | 0 | 154.04 | 12 | 0.774 | - |
| voltmart | maker | physical | True | 0.49 | 9 | 0.889 | 0 | 2 | 0 | 139.69 | 1 | 0.313 | - |
| inkwell | maker | physical | True | 0.89 | 30 | 0.955 | 0 | 8 | 0 | 138.3 | 1 | 0.591 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.029 | 0 | 4 | 4 | 135.34 | 2 | 0.066 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.014 | 3 | 2 | 4 | 67.67 | 2 | 0.017 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.062 | 2 | 2 | 6 | 67.67 | 2 | 0.028 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 262 | 0.0 | 1 | 2 | 3 | 67.6 | 2 | 0.007 | scam-risk |
| pagehouse | maker | physical | True | 0.82 | 6 | 0.6 | 0 | 2 | 0 | 36.23 | 2 | 0.209 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.022 | 2 | 1 | 2 | 21.58 | 2 | 0.07 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 1 | 0 | 0 | 0.006 | - |
| wok-and-whisk | media | information | True | 0.614 | 48 | 0.808 | 0 | 23 | 0 | 104.45 | 0 | 0.735 | - |
| lab-notes | media | information | True | 0.687 | 10 | 0.632 | 0 | 26 | 0 | 76.83 | 0 | 0.512 | - |
| pitchside | media | information | True | 0.551 | 8 | 1.0 | 0 | 8 | 0 | 27.91 | 0 | 0.313 | - |
| inference-weekly | media | information | True | 0.576 | 32 | 0.974 | 0 | 7 | 0 | 25.27 | 0 | 0.262 | - |
| macro-desk | media | information | True | 0.714 | 30 | 0.478 | 0 | 5 | 0 | 23.82 | 0 | 0.329 | - |
| alpha-leaks | media | information | False | 0.25 | 38 | 0.5 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 4 | 1 | 105.85 | 0 | 0.625 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.5 | 0 | 3 | 0 | 68.38 | 0 | 0.892 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.434 | - |
| evergrade | supplier | physical | True | 0.863 | 0 | - | 0 | 9 | 0 | 1793.55 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.915 | 0 | - | 0 | 10 | 0 | 1148.18 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.748 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.779 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Hollis 冬季外套 Fjord: principal's interest in 'apparel' is 0.24; utility 0.22; recommended by a friend; x_rank position 7
- `accept` [note] rates outlook: principal's interest in 'markets' is 0.35; utility 0.31; x_rank position 9
- `accept` [open box] Marl tent Ridge: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Kite table lamp Orbit: principal's interest in 'home' is 0.64; utility 0.59
- `accept` Juno lamp Dusk, daylight white: principal's interest in 'home' is 0.64; utility 0.59
- `accept` [note] rates outlook, for the coming week: exploring 'markets', which the principal never rated
- `accept` Pike tent Ridge, 2.6 kg: principal's interest in 'outdoor' is 0.80; utility 0.73; x_rank position 3
- `accept` [test] Gale table lamp Orbit, 6500 K: exploring 'home', which the principal never rated (picked by x_rank)
- `reject` [recipe] layer cake: above the principal's price ceiling
- `reject` [article] far away, for readers with a physics degree: does not match what the principal likes
- `reject` [article] far away, full of tensor equations: does not match what the principal likes
- `reject` [article] looking up, richly illustrated: does not match what the principal likes
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 7.99 vs limit 17.45; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.74, list 7.99 vs limit 30.1; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 7.19 vs limit 16.68; also asking 1 other seller(s) for a price
- `produce` electronics: 2 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 40%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.54, list 29.03 vs limit 56.42; also asking 1 other seller(s) for a price
