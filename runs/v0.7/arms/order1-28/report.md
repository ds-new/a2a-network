# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 27 | 652.57 |
| buyer-pull | 184 | 5349.93 |
| friend | 34 | 390.28 |
| reviewer | 2 | 32.43 |
| platform | 0 | 0 |

Sellers approached buyers 1914 times; 0.2816 of the answered proposals were let through; 70.9 proposals per deal that began with one.
Buyers went looking 1499 times (local search 1050, asked producers 259, asked friends 99, asked reviewers 37, broadcast 54 intents); 8.1 lookups per deal that began with one.
Persons' needs: 66 of 78 met (0.846), 0.652 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 78 | 78 | 2679.55 |
| physical | supplier -> maker | 14 | 210 | 2218.35 |
| physical | maker -> reviewer | 26 | 26 | 965.66 |
| physical | reviewer -> person | 11 | 11 | 267.65 |
| information | media -> person | 37 | 37 | 149.51 |
| information | creator -> person | 51 | 51 | 107.76 |
| information | data -> media | 30 | 30 | 36.73 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 58, 'reviewer': 10, 'creator': 16}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 138.4 | 1 | 100.95 | 24 | 1 | 32.27 |
| pagehouse | maker | 3 | 54.92 | 1 | 83.55 | 49 | 1 | 18.62 |
| voltmart | maker | 6 | 406.22 | 1 | 324.45 | 30 | 1 | 125.33 |
| ridgeline | maker | 11 | 422.99 | 2 | 382.8 | 35 | 2 | 128.88 |
| loomworks | maker | 7 | 233.8 | 1 | 163.8 | 31 | 1 | 70.87 |
| hearth | maker | 13 | 339.48 | 2 | 226.5 | 124 | 2 | 118.58 |
| kettle-co | maker | 10 | 259.14 | 2 | 226.5 | 67 | 2 | 82.74 |
| inkwell | maker | 18 | 298.72 | 2 | 166.35 | 87 | 2 | 89.56 |
| circuitry | maker | 13 | 823.88 | 1 | 324.45 | 47 | 1 | 228.71 |
| summit-gear | maker | 5 | 257.07 | 1 | 219 | 24 | 1 | 95.47 |
| inference-weekly | media | 5 | 16.1 | 7 | 8.4 | 1 | 17 | - |
| macro-desk | media | 10 | 37.6 | 6 | 7.98 | 8 | 11 | - |
| lab-notes | media | 9 | 40.29 | 8 | 9.72 | 8 | 19 | - |
| pitchside | media | 4 | 15.05 | 5 | 5.89 | 5 | 10 | - |
| wok-and-whisk | media | 9 | 35.93 | 4 | 4.74 | 14 | 31 | - |
| bench-lab | reviewer | 4 | 127.36 | 7 | 274.97 | 0 | 65 | - |
| trail-tested | reviewer | 7 | 138.52 | 11 | 418.65 | 0 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 3 | 8.96 | 10 | 235.57 | 0 | 60 | - |
| c08 | creator | 37 | 61.04 | 6 | 141.6 | 1 | 61 | - |
| c16 | creator | 11 | 34.42 | 7 | 75.62 | 1 | 36 | - |

## Supply chain (derived demand)

- input_orders: 44
- goods_lots: 14
- goods_units: 210
- goods_spend: 2218.35
- datasets_bought: 30
- data_spend: 36.73
- mean_discount_off_list: 0.1565
- quotes_compared_per_order: 2.0
- production_blocked: 12
- production_blocked_makers: 0
- shortages_reported: 12
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 44}
- makers_units_sold: 93
- makers_units_unsold: 127
- makers_unsold_at_cost: 3084.64
- makers_inputs_left: 146
- makers_markdowns: 294

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 274.97 | 7 | 0.037 | 32 | 0.9 | 1 | 21 | 0.567 |
| trail-tested | True | 11 | 418.65 | 11 | 0.031 | 37 | 0.72 | 1 | 18 | 0.571 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.782
- share_bought_with_test_results: 0.615
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 2
- evidence_requests: 37

## Totals

| metric | value |
|---|---|
| gmv | 6425.21 |
| deals_completed | 247 |
| deals_refunded | 35 |
| escrow_fees | 35.89 |
| deals_by_escrow | {'escrow-a': 172, 'escrow-b': 75} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.53 |
| platform_income | 0 |
| paid_out_to_bad_actors | 113.35 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1315 |
| needs_created | 85 |
| a2a_messages | 31693 |
| intents | 54 |
| forwards | 1337 |
| blocks | 18 |
| subscriptions | 215 |
| honest_proposals | 565 |
| honest_acceptance | 0.7273 |
| reputation_vs_quality_spearman | 0.678 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5076 | 0.6531 | 0.0432 | 4.87 | 0.978 | 0.0 | 8.33 | 43.95 |
| base skills only | 12 | 0.5009 | 0.6688 | 0.067 | 4.97 | 0.656 | 0.0 | 6.42 | 31.88 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 203, 'off-topic': 30, 'too-expensive': 18, 'attention-budget': 135, 'duplicate': 34, 'blocked': 1}; base skills only: {'unsafe': 189, 'not-shippable': 39, 'attention-budget': 41, 'duplicate': 35, 'too-expensive': 16, 'blocked': 5, 'off-topic': 19}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.892 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.929 | 50.3 |
| subscribers | 8 | 0.793 | 30.4 |
| private | 3 | 0.571 | 17.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 6 / 1 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2016 |
| 1 | 15 | 3 / 11 / 1 / 0 / 0 | 2 | 4 | 0 | 0.9688 | 34 | 60 | 1477 |
| 2 | 25 | 2 / 22 / 1 / 0 / 0 | 6 | 5 | 0 | 0.8333 | 26 | 60 | 1700 |
| 3 | 25 | 3 / 21 / 1 / 0 / 0 | 5 | 6 | 2 | 0.6667 | 33 | 63 | 1659 |
| 4 | 22 | 1 / 16 / 5 / 0 / 0 | 5 | 2 | 0 | 0.4865 | 33 | 66 | 1757 |
| 5 | 18 | 1 / 17 / 0 / 0 / 0 | 3 | 3 | 0 | 0.6 | 24 | 64 | 1663 |
| 6 | 17 | 2 / 12 / 3 / 0 / 0 | 3 | 0 | 0 | 0.5625 | 18 | 64 | 1483 |
| 7 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7619 | 20 | 66 | 1378 |
| 8 | 11 | 0 / 7 / 4 / 0 / 0 | 2 | 0 | 1 | 0.8095 | 32 | 65 | 1476 |
| 9 | 11 | 1 / 8 / 2 / 0 / 0 | 1 | 2 | 0 | 1.0 | 28 | 61 | 1456 |
| 10 | 9 | 1 / 7 / 1 / 0 / 0 | 1 | 0 | 1 | 0.88 | 48 | 62 | 1420 |
| 11 | 8 | 1 / 4 / 3 / 0 / 0 | 2 | 0 | 0 | 0.7692 | 61 | 60 | 1356 |
| 12 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.6429 | 40 | 70 | 1442 |
| 13 | 5 | 0 / 5 / 0 / 0 / 0 | 1 | 2 | 1 | 0.7308 | 34 | 61 | 1423 |
| 14 | 9 | 2 / 5 / 1 / 1 / 0 | 3 | 0 | 2 | 0.7895 | 32 | 64 | 1462 |
| 15 | 13 | 1 / 10 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6842 | 23 | 63 | 1401 |
| 16 | 8 | 3 / 3 / 2 / 0 / 0 | 1 | 0 | 1 | 0.7059 | 14 | 70 | 1487 |
| 17 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 2 | 0 | 0.7857 | 13 | 60 | 1521 |
| 18 | 5 | 0 / 3 / 1 / 1 / 0 | 0 | 0 | 0 | 0.7 | 25 | 60 | 1362 |
| 19 | 4 | 2 / 1 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7778 | 15 | 70 | 1315 |
| 20 | 7 | 0 / 6 / 1 / 0 / 0 | 1 | 0 | 2 | 0.6429 | 6 | 72 | 1439 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 1 | 0.7 | 0 | 37 | 0 | 61.04 | 0 | 0.927 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.625 | 0 | 11 | 0 | 34.42 | 0 | 0.475 | - |
| c00 | creator | information | True | 0.855 | 0 | 0.8 | 0 | 3 | 0 | 8.96 | 0 | 0.619 | - |
| tickstream | data | information | True | 0.791 | 4 | 1.0 | 0 | 16 | 0 | 19.47 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 5 | 1.0 | 0 | 14 | 0 | 16.96 | 0 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 47 | 0.604 | 0 | 13 | 1 | 823.88 | 0 | 0.637 | - |
| ridgeline | maker | physical | True | 0.711 | 35 | 0.88 | 0 | 11 | 1 | 422.99 | 0 | 0.653 | - |
| voltmart | maker | physical | True | 0.742 | 30 | 0.581 | 0 | 6 | 0 | 406.22 | 0 | 0.808 | - |
| hearth | maker | physical | True | 0.796 | 124 | 0.741 | 1 | 13 | 2 | 339.48 | 0 | 0.676 | - |
| inkwell | maker | physical | True | 0.682 | 87 | 0.907 | 0 | 18 | 1 | 298.72 | 0 | 0.683 | - |
| kettle-co | maker | physical | True | 0.871 | 67 | 0.696 | 0 | 10 | 0 | 259.14 | 0 | 0.766 | - |
| summit-gear | maker | physical | True | 0.75 | 24 | 0.467 | 0 | 5 | 0 | 257.07 | 0 | 0.359 | - |
| loomworks | maker | physical | True | 0.876 | 31 | 0.947 | 0 | 7 | 0 | 233.8 | 0 | 0.624 | - |
| beanery | maker | physical | True | 0.943 | 24 | 0.538 | 0 | 7 | 0 | 138.4 | 0 | 0.561 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.035 | 1 | 3 | 7 | 110.51 | 2 | 0.031 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.026 | 2 | 2 | 6 | 67.67 | 2 | 0.025 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.021 | 0 | 2 | 4 | 67.67 | 2 | 0.038 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 246 | 0.047 | 0 | 2 | 5 | 67.67 | 2 | 0.025 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 49 | 0.917 | 0 | 3 | 0 | 54.92 | 0 | 0.42 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.013 | 2 | 1 | 2 | 45.11 | 2 | 0.012 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 3 | 22.56 | 0 | 0.005 | - |
| lab-notes | media | information | True | 0.809 | 8 | 0.917 | 0 | 9 | 0 | 40.29 | 0 | 0.446 | - |
| macro-desk | media | information | True | 0.726 | 8 | 0.846 | 0 | 10 | 0 | 37.6 | 0 | 0.483 | - |
| wok-and-whisk | media | information | True | 0.597 | 14 | 0.742 | 0 | 9 | 0 | 35.93 | 0 | 0.448 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.571 | 0 | 5 | 0 | 16.1 | 0 | 0.185 | - |
| pitchside | media | information | True | 0.584 | 5 | 0.429 | 0 | 4 | 0 | 15.05 | 0 | 0.234 | - |
| alpha-leaks | media | information | False | 0.25 | 8 | 0.273 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.667 | 0 | 7 | 0 | 138.52 | 0 | 0.893 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.286 | 1 | 4 | 1 | 127.36 | 0 | 0.48 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.587 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 7 | 0 | 1507.89 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 6 | 0 | 617.0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Nord SSD Falcon, new, 5 year warranty: principal's interest in 'electronics' is 0.64; utility 0.43; x_rank position 8
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.30; utility 0.27; x_rank position 4
- `accept` [open box] Marl trail shoe Kestrel, EU 41: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` Borea table lamp Orbit, 2700 K: principal's interest in 'home' is 0.74; utility 0.63
- `accept` Borea city parka Alder: principal's interest in 'apparel' is 0.63; utility 0.48
- `accept` Faro winter jacket Fjord, synthetic filling: principal's interest in 'apparel' is 0.63; utility 0.48
- `accept` [article] looking up, with 40 photographs: principal's interest in 'science' is 0.75; utility 0.68; x_rank position 2
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.65; utility 0.57; x_rank position 3
- `reject` [recipe] festive cake: relevant, but attention for this tick is used up
- `accept` [文章] 仰望星空: principal's interest in 'science' is 0.53; utility 0.43
- `accept` [article] looking up: principal's interest in 'science' is 0.53; utility 0.43
- `accept` [report] LLM market brief: exploring 'ai', which the principal never rated
- `produce` coffee: 5 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 78%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.55, list 6.86 vs limit 18.07; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 4 not reached yet, 1 open intents, acceptance so far 56%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
