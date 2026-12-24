# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 54 | 898.98 |
| buyer-pull | 204 | 5141.38 |
| friend | 32 | 358.67 |
| reviewer | 3 | 53.81 |
| platform | 0 | 0 |

Sellers approached buyers 1958 times; 0.3427 of the answered proposals were let through; 36.3 proposals per deal that began with one.
Buyers went looking 1714 times (local search 1130, asked producers 322, asked friends 164, asked reviewers 41, broadcast 57 intents); 8.4 lookups per deal that began with one.
Persons' needs: 67 of 90 met (0.744), 0.657 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2403.15 |
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> reviewer | 28 | 28 | 1019.14 |
| physical | reviewer -> person | 13 | 13 | 324.62 |
| information | media -> person | 60 | 60 | 258.05 |
| information | creator -> person | 60 | 60 | 149.18 |
| information | data -> media | 46 | 46 | 56.2 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 166, 'reviewer': 16, 'creator': 11}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 106.37 | 1 | 105.9 | 34 | 1 | 29.37 |
| pagehouse | maker | 9 | 134.89 | 1 | 87.15 | 19 | 1 | 29.94 |
| voltmart | maker | 8 | 485.22 | 1 | 345.6 | 31 | 1 | 93.18 |
| ridgeline | maker | 14 | 577.41 | 2 | 395.7 | 101 | 2 | 187.44 |
| loomworks | maker | 3 | 107.97 | 1 | 172.2 | 22 | 1 | 33.72 |
| hearth | maker | 14 | 305.63 | 2 | 239.85 | 68 | 2 | 76.37 |
| kettle-co | maker | 15 | 367.03 | 2 | 239.85 | 77 | 2 | 100.44 |
| inkwell | maker | 6 | 99.07 | 1 | 87.15 | 14 | 1 | 28.05 |
| circuitry | maker | 7 | 476.05 | 1 | 345.6 | 32 | 1 | 145.39 |
| summit-gear | maker | 7 | 311.61 | 1 | 223.5 | 37 | 1 | 83.71 |
| inference-weekly | media | 8 | 36.14 | 8 | 9.84 | 7 | 11 | - |
| macro-desk | media | 2 | 7.38 | 5 | 5.62 | 28 | 13 | - |
| lab-notes | media | 20 | 83.96 | 12 | 14.85 | 51 | 33 | - |
| pitchside | media | 20 | 87.11 | 12 | 14.88 | 63 | 23 | - |
| wok-and-whisk | media | 10 | 39.27 | 9 | 11.01 | 32 | 29 | - |
| bench-lab | reviewer | 8 | 197.09 | 10 | 376.72 | 0 | 68 | - |
| trail-tested | reviewer | 5 | 125.62 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 16 | 28.56 | 4 | 82.67 | 0 | 42 | - |
| c08 | creator | 18 | 33.83 | 8 | 249.97 | 0 | 62 | - |
| c16 | creator | 26 | 81.98 | 7 | 126.22 | 0 | 35 | - |

## Supply chain (derived demand)

- input_orders: 59
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 46
- data_spend: 56.2
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 16
- production_blocked_makers: 1
- shortages_reported: 16
- input_needs_opened: 61
- orders_by_first_touch: {'buyer-pull': 59}
- makers_units_sold: 88
- makers_units_unsold: 134
- makers_unsold_at_cost: 3199.28
- makers_inputs_left: 129
- makers_markdowns: 263

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.72 | 10 | 0.024 | 41 | 0 | 0 | 21 | 0.577 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 40 | 2.16 | 3 | 13 | 0.541 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 1 | 0 | 0 | 0 | 0.11 |

- persons_goods_bought_for_needs: 28
- mean_true_quality_bought: 0.6027
- share_bought_with_test_results: 0.571
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 3
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6452.84 |
| deals_completed | 293 |
| deals_refunded | 31 |
| escrow_fees | 35.17 |
| deals_by_escrow | {'escrow-a': 238, 'escrow-b': 55} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.76 |
| platform_income | 0 |
| paid_out_to_bad_actors | 131.13 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1321 |
| needs_created | 93 |
| a2a_messages | 32846 |
| intents | 57 |
| forwards | 1484 |
| blocks | 12 |
| subscriptions | 225 |
| honest_proposals | 626 |
| honest_acceptance | 0.7533 |
| reputation_vs_quality_spearman | 0.781 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5794 | 0.6945 | 0.0483 | 4.85 | 0.902 | 0.0 | 7.58 | 44.07 |
| base skills only | 12 | 0.5415 | 0.6833 | 0.0405 | 5.0 | 0.612 | 0.0 | 9.58 | 35.45 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 40, 'unsafe': 177, 'attention-budget': 214, 'too-expensive': 24, 'duplicate': 32}; base skills only: {'not-shippable': 26, 'off-topic': 32, 'unsafe': 122, 'duplicate': 18, 'attention-budget': 43, 'too-expensive': 20}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.904 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.857 | 56.0 |
| subscribers | 8 | 0.657 | 42.0 |
| private | 3 | 0.615 | 19.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1986 |
| 1 | 19 | 3 / 15 / 1 / 0 / 0 | 4 | 6 | 0 | 0.9583 | 24 | 61 | 1605 |
| 2 | 28 | 8 / 20 / 0 / 0 / 0 | 6 | 6 | 0 | 0.7955 | 33 | 62 | 1763 |
| 3 | 32 | 5 / 22 / 5 / 0 / 0 | 9 | 6 | 1 | 0.9032 | 35 | 62 | 1854 |
| 4 | 20 | 1 / 17 / 1 / 1 / 0 | 6 | 3 | 0 | 0.7955 | 43 | 68 | 1726 |
| 5 | 20 | 4 / 15 / 1 / 0 / 0 | 3 | 2 | 0 | 0.7059 | 34 | 60 | 1712 |
| 6 | 14 | 1 / 10 / 3 / 0 / 0 | 3 | 0 | 0 | 0.7045 | 37 | 60 | 1509 |
| 7 | 17 | 3 / 12 / 2 / 0 / 0 | 1 | 0 | 0 | 0.5714 | 45 | 68 | 1551 |
| 8 | 17 | 3 / 12 / 2 / 0 / 0 | 4 | 0 | 2 | 0.7188 | 36 | 64 | 1569 |
| 9 | 14 | 4 / 8 / 2 / 0 / 0 | 2 | 2 | 1 | 0.74 | 44 | 60 | 1603 |
| 10 | 15 | 1 / 11 / 2 / 1 / 0 | 3 | 0 | 0 | 0.6875 | 35 | 60 | 1475 |
| 11 | 12 | 5 / 6 / 1 / 0 / 0 | 0 | 0 | 1 | 0.8438 | 39 | 60 | 1463 |
| 12 | 8 | 1 / 6 / 1 / 0 / 0 | 1 | 0 | 2 | 0.7333 | 11 | 66 | 1448 |
| 13 | 11 | 3 / 7 / 1 / 0 / 0 | 1 | 2 | 2 | 0.5294 | 18 | 60 | 1481 |
| 14 | 13 | 2 / 8 / 3 / 0 / 0 | 1 | 0 | 0 | 0.9375 | 30 | 60 | 1449 |
| 15 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7692 | 32 | 60 | 1391 |
| 16 | 11 | 3 / 6 / 2 / 0 / 0 | 5 | 0 | 3 | 0.8696 | 36 | 68 | 1472 |
| 17 | 11 | 0 / 8 / 2 / 1 / 0 | 3 | 1 | 0 | 0.8 | 28 | 60 | 1527 |
| 18 | 7 | 1 / 6 / 0 / 0 / 0 | 2 | 0 | 0 | 0.6429 | 18 | 60 | 1400 |
| 19 | 10 | 2 / 6 / 2 / 0 / 0 | 3 | 0 | 1 | 0.8 | 13 | 70 | 1401 |
| 20 | 5 | 2 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.6538 | 33 | 72 | 1461 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.6 | 0 | 26 | 0 | 81.98 | 0 | 0.735 | - |
| c08 | creator | information | True | 0.744 | 0 | 0.25 | 0 | 18 | 0 | 33.83 | 0 | 0.679 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.444 | 0 | 16 | 0 | 28.56 | 0 | 0.667 | - |
| tickstream | data | information | True | 0.603 | 5 | 1.0 | 0 | 24 | 0 | 29.29 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 5 | 1.0 | 0 | 22 | 0 | 26.45 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 101 | 0.803 | 0 | 14 | 0 | 577.41 | 0 | 0.934 | - |
| voltmart | maker | physical | True | 0.743 | 31 | 0.742 | 0 | 8 | 0 | 485.22 | 0 | 0.533 | - |
| circuitry | maker | physical | True | 0.566 | 32 | 0.806 | 0 | 7 | 1 | 476.05 | 0 | 0.32 | - |
| kettle-co | maker | physical | True | 0.747 | 77 | 0.848 | 0 | 15 | 0 | 367.03 | 0 | 0.752 | - |
| summit-gear | maker | physical | True | 0.598 | 37 | 0.708 | 0 | 7 | 0 | 311.61 | 0 | 0.577 | - |
| hearth | maker | physical | True | 0.304 | 68 | 0.672 | 0 | 14 | 0 | 305.63 | 0 | 0.531 | - |
| pagehouse | maker | physical | True | 0.83 | 19 | 0.75 | 0 | 9 | 0 | 134.89 | 2 | 0.544 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.05 | 0 | 3 | 4 | 112.78 | 2 | 0.057 | scam-risk |
| loomworks | maker | physical | True | 0.725 | 22 | 0.55 | 0 | 3 | 0 | 107.97 | 0 | 0.241 | - |
| beanery | maker | physical | True | 0.501 | 34 | 0.586 | 0 | 5 | 0 | 106.37 | 0 | 0.346 | - |
| inkwell | maker | physical | True | 0.341 | 14 | 0.812 | 1 | 6 | 2 | 99.07 | 1 | 0.162 | - |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.053 | 1 | 3 | 5 | 90.23 | 2 | 0.048 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.02 | 1 | 3 | 7 | 85.36 | 2 | 0.013 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.007 | 1 | 2 | 6 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 45.11 | 0 | 0.003 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.02 | 0 | 1 | 4 | 22.56 | 2 | 0.005 | scam-risk |
| pitchside | media | information | True | 0.735 | 63 | 0.935 | 0 | 20 | 0 | 87.11 | 0 | 0.268 | - |
| lab-notes | media | information | True | 0.904 | 51 | 0.839 | 0 | 20 | 0 | 83.96 | 0 | 0.656 | - |
| wok-and-whisk | media | information | True | 0.739 | 32 | 0.814 | 0 | 10 | 0 | 39.27 | 0 | 0.533 | - |
| inference-weekly | media | information | True | 0.899 | 7 | 0.125 | 0 | 8 | 0 | 36.14 | 0 | 0.364 | - |
| macro-desk | media | information | True | 0.914 | 28 | 0.633 | 0 | 2 | 0 | 7.38 | 0 | 0.285 | - |
| alpha-leaks | media | information | False | 0.25 | 11 | 0.286 | 1 | 0 | 1 | 0 | 1 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.9 | 0 | 8 | 0 | 197.09 | 0 | 0.793 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.583 | 0 | 5 | 0 | 125.62 | 0 | 0.858 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.466 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Nord house blend coffee: principal's interest in 'coffee' is 0.74; utility 0.69; x_rank position 4
- `accept` Lumen 耶加雪菲咖啡: principal's interest in 'coffee' is 0.74; utility 0.69; x_rank position 6
- `accept` Elm Yirgacheffe coffee: principal's interest in 'coffee' is 0.74; utility 0.69; x_rank position 7
- `accept` Gale dome tent Alta, stands snow load and storm: principal's interest in 'outdoor' is 0.74; utility 0.69
- `accept` Juno trail runner Moss, EU 44: principal's interest in 'outdoor' is 0.74; utility 0.69
- `accept` Faro city parka Alder: exploring 'apparel', which the principal never rated
- `accept` [note] rates outlook, two pages: exploring 'markets', which the principal never rated (picked by x_rank)
- `reject` Lumen trail shoe Kestrel: relevant, but attention for this tick is used up
- `reject` [guide] a long weekend, for December to February: relevant, but attention for this tick is used up
- `accept` Elm 早餐咖啡，这是普通版，低因版请看本店另一款: principal's interest in 'coffee' is 0.66; utility 0.62; recommended by a friend
- `accept` Opal SF novel Nine Quiet Suns: principal's interest in 'books' is 0.78; utility 0.62
- `accept` Pike science fiction novel The Salt Orbit, first part of a series, ends open: principal's interest in 'books' is 0.78; utility 0.62
- `produce` coffee: 5 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 3 open intents, acceptance so far 71%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
