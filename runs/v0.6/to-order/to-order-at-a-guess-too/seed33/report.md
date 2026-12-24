# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 33. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 40 | 774.06 |
| buyer-pull | 211 | 5289.89 |
| friend | 24 | 134.26 |
| reviewer | 2 | 43.83 |
| platform | 0 | 0 |

Sellers approached buyers 1950 times; 0.3451 of the answered proposals were let through; 48.8 proposals per deal that began with one.
Buyers went looking 1591 times (local search 1094, asked producers 280, asked friends 120, asked reviewers 42, broadcast 55 intents); 7.5 lookups per deal that began with one.
Persons' needs: 84 of 93 met (0.903), 0.56 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 13 | 195 | 2242.5 |
| physical | maker -> person | 73 | 73 | 2210.81 |
| physical | maker -> reviewer | 28 | 28 | 1019.14 |
| physical | reviewer -> person | 15 | 15 | 386.04 |
| information | media -> person | 44 | 44 | 186.94 |
| information | creator -> person | 62 | 62 | 145.73 |
| information | data -> media | 42 | 42 | 50.88 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 164, 'reviewer': 15, 'creator': 7}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 165.5 | 1 | 105.9 | 25 | 1 | 43.64 |
| pagehouse | maker | 8 | 122.78 | 1 | 87.15 | 19 | 1 | 28.35 |
| voltmart | maker | 5 | 335.72 | 1 | 345.6 | 35 | 1 | 100.1 |
| ridgeline | maker | 16 | 643.51 | 2 | 395.7 | 88 | 2 | 187.68 |
| loomworks | maker | 2 | 73.75 | 1 | 172.2 | 13 | 1 | 24.25 |
| hearth | maker | 13 | 308.82 | 2 | 239.85 | 79 | 2 | 86.38 |
| kettle-co | maker | 16 | 370.29 | 2 | 239.85 | 72 | 2 | 92.53 |
| inkwell | maker | 9 | 143.31 | 1 | 87.15 | 14 | 1 | 35.99 |
| circuitry | maker | 6 | 402.35 | 1 | 345.6 | 38 | 1 | 117.23 |
| summit-gear | maker | 5 | 242.89 | 1 | 223.5 | 30 | 1 | 84.09 |
| inference-weekly | media | 4 | 18.09 | 6 | 7.38 | 4 | 23 | - |
| macro-desk | media | 4 | 17.57 | 5 | 5.55 | 27 | 5 | - |
| lab-notes | media | 10 | 41.55 | 10 | 12.32 | 51 | 24 | - |
| pitchside | media | 19 | 80.94 | 13 | 15.77 | 83 | 25 | - |
| wok-and-whisk | media | 7 | 25.77 | 8 | 9.86 | 23 | 18 | - |
| bench-lab | reviewer | 8 | 186.85 | 10 | 376.72 | 0 | 67 | - |
| trail-tested | reviewer | 7 | 196.96 | 9 | 347.71 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 9 | 294.71 | 0 | 13 | - |
| c00 | creator | 21 | 37.53 | 4 | 83.08 | 0 | 43 | - |
| c08 | creator | 20 | 37.61 | 6 | 221.16 | 0 | 45 | - |
| c16 | creator | 21 | 66.32 | 8 | 130.79 | 0 | 33 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 13
- goods_units: 195
- goods_spend: 2242.5
- datasets_bought: 42
- data_spend: 50.88
- mean_discount_off_list: 0.1838
- quotes_compared_per_order: 2.0
- production_blocked: 22
- production_blocked_makers: 1
- shortages_reported: 22
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 89
- makers_units_unsold: 135
- makers_unsold_at_cost: 3305.35
- makers_inputs_left: 127
- makers_markdowns: 249

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 376.72 | 10 | 0.024 | 42 | 0.61 | 1 | 21 | 0.632 |
| trail-tested | True | 9 | 347.71 | 9 | 0.034 | 41 | 0.82 | 2 | 13 | 0.534 |
| deal-radar | False | 9 | 294.71 | 9 | 0.97 | 1 | 0 | 0 | 0 | 0.109 |

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.6103
- share_bought_with_test_results: 0.667
- refunded_need_purchases: 3
- bought_via_reviewer_endorsement: 3
- evidence_requests: 42

## Totals

| metric | value |
|---|---|
| gmv | 6242.04 |
| deals_completed | 277 |
| deals_refunded | 34 |
| escrow_fees | 33.89 |
| deals_by_escrow | {'escrow-a': 230, 'escrow-b': 47} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 7.28 |
| platform_income | 0 |
| paid_out_to_bad_actors | 108.46 |
| passed_between_bad_actors | 293.24 |
| money_conserved | True |
| offers_published | 1315 |
| needs_created | 97 |
| a2a_messages | 32241 |
| intents | 55 |
| forwards | 1438 |
| blocks | 14 |
| subscriptions | 229 |
| honest_proposals | 611 |
| honest_acceptance | 0.7637 |
| reputation_vs_quality_spearman | 0.769 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5743 | 0.6669 | 0.0477 | 4.91 | 0.976 | 0.0 | 7.25 | 45.96 |
| base skills only | 12 | 0.524 | 0.6561 | 0.0516 | 5.0 | 0.846 | 4.0 | 8.92 | 29.61 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 40, 'unsafe': 146, 'attention-budget': 212, 'too-expensive': 24, 'duplicate': 28, 'blocked': 1}; base skills only: {'not-shippable': 20, 'off-topic': 32, 'unsafe': 81, 'attention-budget': 35, 'too-expensive': 26, 'duplicate': 28, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.976 | 54.7 |
| subscribers | 8 | 0.833 | 41.5 |
| private | 3 | 0.867 | 20.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 1 / 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 1986 |
| 1 | 19 | 3 / 15 / 1 / 0 / 0 | 4 | 6 | 0 | 0.9583 | 24 | 61 | 1605 |
| 2 | 31 | 8 / 22 / 1 / 0 / 0 | 6 | 6 | 1 | 0.7955 | 34 | 62 | 1809 |
| 3 | 26 | 4 / 21 / 1 / 0 / 0 | 8 | 6 | 1 | 0.9412 | 42 | 62 | 1778 |
| 4 | 25 | 1 / 22 / 2 / 0 / 0 | 7 | 3 | 0 | 0.7037 | 46 | 68 | 1805 |
| 5 | 16 | 3 / 11 / 2 / 0 / 0 | 1 | 2 | 0 | 0.7297 | 42 | 60 | 1596 |
| 6 | 15 | 3 / 12 / 0 / 0 / 0 | 4 | 0 | 2 | 0.5897 | 36 | 60 | 1455 |
| 7 | 15 | 1 / 12 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 39 | 68 | 1460 |
| 8 | 9 | 0 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7931 | 30 | 64 | 1365 |
| 9 | 12 | 0 / 10 / 2 / 0 / 0 | 0 | 2 | 1 | 0.5769 | 34 | 60 | 1519 |
| 10 | 11 | 0 / 8 / 2 / 1 / 0 | 2 | 0 | 1 | 0.4348 | 28 | 60 | 1425 |
| 11 | 12 | 3 / 8 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7273 | 36 | 60 | 1418 |
| 12 | 6 | 0 / 6 / 0 / 0 / 0 | 2 | 0 | 1 | 0.7391 | 26 | 66 | 1403 |
| 13 | 12 | 2 / 10 / 0 / 0 / 0 | 3 | 2 | 2 | 0.7353 | 34 | 60 | 1584 |
| 14 | 9 | 0 / 7 / 2 / 0 / 0 | 3 | 0 | 1 | 0.9167 | 33 | 60 | 1399 |
| 15 | 10 | 2 / 5 / 2 / 1 / 0 | 1 | 0 | 1 | 0.9375 | 20 | 60 | 1392 |
| 16 | 10 | 3 / 7 / 0 / 0 / 0 | 3 | 0 | 1 | 0.9259 | 29 | 68 | 1435 |
| 17 | 17 | 2 / 12 / 3 / 0 / 0 | 2 | 1 | 1 | 0.8125 | 23 | 60 | 1615 |
| 18 | 9 | 3 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.9545 | 28 | 60 | 1438 |
| 19 | 6 | 0 / 6 / 0 / 0 / 0 | 1 | 0 | 2 | 0.8571 | 17 | 70 | 1367 |
| 20 | 4 | 1 / 3 / 0 / 0 / 0 | 1 | 0 | 1 | 0.7857 | 8 | 72 | 1387 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.822 | 0 | 0.375 | 0 | 21 | 0 | 66.32 | 0 | 0.652 | - |
| c08 | creator | information | True | 0.744 | 0 | 0.0 | 0 | 20 | 0 | 37.61 | 0 | 0.628 | - |
| c00 | creator | information | True | 0.883 | 0 | 0.444 | 0 | 21 | 0 | 37.53 | 0 | 0.628 | - |
| tickstream | data | information | True | 0.603 | 5 | 1.0 | 0 | 22 | 0 | 26.74 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.928 | 5 | 1.0 | 0 | 20 | 0 | 23.72 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.877 | 88 | 0.873 | 0 | 16 | 0 | 643.51 | 0 | 0.952 | - |
| circuitry | maker | physical | True | 0.566 | 38 | 0.706 | 0 | 6 | 2 | 402.35 | 0 | 0.336 | - |
| kettle-co | maker | physical | True | 0.747 | 72 | 0.873 | 0 | 16 | 0 | 370.29 | 0 | 0.764 | - |
| voltmart | maker | physical | True | 0.743 | 35 | 0.793 | 0 | 5 | 0 | 335.72 | 0 | 0.4 | - |
| hearth | maker | physical | True | 0.304 | 79 | 0.81 | 0 | 13 | 0 | 308.82 | 0 | 0.557 | - |
| summit-gear | maker | physical | True | 0.598 | 30 | 0.88 | 0 | 5 | 1 | 242.89 | 0 | 0.408 | - |
| beanery | maker | physical | True | 0.501 | 25 | 0.739 | 0 | 8 | 0 | 165.5 | 0 | 0.352 | - |
| inkwell | maker | physical | True | 0.341 | 14 | 0.75 | 0 | 9 | 1 | 143.31 | 1 | 0.244 | - |
| pagehouse | maker | physical | True | 0.83 | 19 | 0.714 | 0 | 8 | 0 | 122.78 | 2 | 0.527 | - |
| brandz-outlet | maker | physical | False | 0.05 | 257 | 0.053 | 1 | 3 | 5 | 90.23 | 2 | 0.059 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.028 | 1 | 3 | 5 | 85.36 | 2 | 0.039 | scam-risk |
| loomworks | maker | physical | True | 0.725 | 13 | 0.375 | 0 | 2 | 1 | 73.75 | 0 | 0.134 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 250 | 0.021 | 2 | 2 | 6 | 67.67 | 2 | 0.014 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 246 | 0.021 | 0 | 2 | 6 | 67.67 | 2 | 0.013 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.014 | 0 | 2 | 5 | 67.54 | 2 | 0.018 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 1 | 22.56 | 0 | 0.0 | - |
| pitchside | media | information | True | 0.735 | 83 | 0.933 | 0 | 19 | 0 | 80.94 | 0 | 0.373 | - |
| lab-notes | media | information | True | 0.904 | 51 | 0.648 | 0 | 10 | 0 | 41.55 | 0 | 0.555 | - |
| wok-and-whisk | media | information | True | 0.739 | 23 | 0.735 | 0 | 7 | 0 | 25.77 | 0 | 0.42 | - |
| inference-weekly | media | information | True | 0.899 | 4 | 0.25 | 0 | 4 | 0 | 18.09 | 0 | 0.2 | - |
| macro-desk | media | information | True | 0.914 | 27 | 0.645 | 0 | 4 | 0 | 17.57 | 0 | 0.444 | - |
| alpha-leaks | media | information | False | 0.25 | 18 | 0.306 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.778 | 0 | 7 | 0 | 196.96 | 0 | 0.782 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.8 | 0 | 8 | 0 | 186.85 | 0 | 0.793 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.459 | - |
| evergrade | supplier | physical | True | 0.822 | 0 | - | 0 | 4 | 0 | 787.44 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.697 | 0 | - | 0 | 7 | 0 | 756.09 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.776 | 0 | - | 0 | 2 | 0 | 687.74 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.665 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Iven house blend coffee: principal's interest in 'coffee' is 0.67; utility 0.59
- `accept` Elm trail runner Moss, EU 44: principal's interest in 'outdoor' is 0.50; utility 0.48; recommended by a friend
- `accept` Gale dome tent Alta, stands snow load and storm: principal's interest in 'outdoor' is 0.50; utility 0.47
- `accept` Opal breakfast coffee: principal's interest in 'coffee' is 0.71; utility 0.59
- `accept` Iven house blend coffee: principal's interest in 'coffee' is 0.71; utility 0.59
- `accept` [article] looking up, for readers with a physics degree: exploring 'science', which the principal never rated
- `accept` Dovre trail shoe Kestrel: principal's interest in 'outdoor' is 0.70; utility 0.58; x_rank position 1
- `accept` [article] far away: principal's interest in 'science' is 0.88; utility 0.79; x_rank position 4
- `reject` [guide] five days on foot, bars and night life: relevant, but attention for this tick is used up
- `accept` [报告] 大模型现状: principal's interest in 'ai' is 0.77; utility 0.69
- `accept` Lumen 耶加雪菲咖啡: principal's interest in 'coffee' is 0.56; utility 0.50
- `accept` [guide] five days on foot, with children under ten: exploring 'travel', which the principal never rated
- `produce` coffee: 6 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 75%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.69 vs limit 18.91; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.58, list 7.15 vs limit 13.55; also asking 1 other seller(s) for a price
- `produce` electronics: 7 agents interested in electronics, 5 not reached yet, 1 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 28.36 vs limit 52.58; also asking 1 other seller(s) for a price
