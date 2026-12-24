# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 37 | 759.28 |
| buyer-pull | 201 | 5911.25 |
| friend | 28 | 304.93 |
| reviewer | 0 | 0 |
| platform | 0 | 0 |

Sellers approached buyers 2218 times; 0.3285 of the answered proposals were let through; 59.9 proposals per deal that began with one.
Buyers went looking 1645 times (local search 1117, asked producers 303, asked friends 132, asked reviewers 35, broadcast 58 intents); 8.2 lookups per deal that began with one.
Persons' needs: 77 of 90 met (0.856), 0.571 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 15 | 225 | 2643.0 |
| physical | maker -> person | 79 | 79 | 2629.3 |
| physical | maker -> reviewer | 26 | 26 | 1023.34 |
| physical | reviewer -> person | 12 | 12 | 319.22 |
| information | media -> person | 46 | 46 | 180.36 |
| information | creator -> person | 51 | 51 | 135.09 |
| information | data -> media | 37 | 37 | 45.15 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 128, 'reviewer': 16, 'creator': 19}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 105.96 | 1 | 105.15 | 76 | 1 | 31.74 |
| pagehouse | maker | 7 | 120.98 | 1 | 78.6 | 38 | 1 | 39.0 |
| voltmart | maker | 6 | 417.5 | 1 | 326.55 | 45 | 1 | 136.19 |
| ridgeline | maker | 16 | 588.28 | 2 | 386.55 | 170 | 2 | 174.69 |
| loomworks | maker | 16 | 551.65 | 2 | 332.4 | 120 | 2 | 175.01 |
| hearth | maker | 12 | 299.55 | 2 | 233.4 | 90 | 2 | 95.87 |
| kettle-co | maker | 9 | 216.66 | 2 | 233.4 | 47 | 2 | 77.87 |
| inkwell | maker | 7 | 120.19 | 1 | 78.6 | 33 | 1 | 38.21 |
| circuitry | maker | 8 | 561.24 | 2 | 653.1 | 79 | 2 | 186.16 |
| summit-gear | maker | 4 | 185.34 | 1 | 215.25 | 39 | 1 | 60.64 |
| inference-weekly | media | 5 | 22.91 | 7 | 8.61 | 20 | 9 | - |
| macro-desk | media | 7 | 22.5 | 6 | 7.29 | 25 | 17 | - |
| lab-notes | media | 4 | 18.71 | 9 | 11.15 | 13 | 26 | - |
| pitchside | media | 12 | 43.16 | 7 | 7.72 | 35 | 16 | - |
| wok-and-whisk | media | 18 | 69.13 | 8 | 10.38 | 26 | 41 | - |
| bench-lab | reviewer | 7 | 192.35 | 9 | 343.56 | 0 | 66 | - |
| trail-tested | reviewer | 5 | 124.71 | 11 | 475.75 | 2 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 21 | 60.74 | 7 | 175.64 | 6 | 32 | - |
| c08 | creator | 16 | 32.99 | 5 | 232.03 | 0 | 60 | - |
| c16 | creator | 14 | 36.82 | 7 | 119.48 | 2 | 88 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 15
- goods_units: 225
- goods_spend: 2643.0
- datasets_bought: 37
- data_spend: 45.15
- mean_discount_off_list: 0.1593
- quotes_compared_per_order: 2.0
- production_blocked: 30
- production_blocked_makers: 1
- shortages_reported: 30
- input_needs_opened: 56
- orders_by_first_touch: {'buyer-pull': 52}
- makers_units_sold: 90
- makers_units_unsold: 143
- makers_unsold_at_cost: 3577.09
- makers_inputs_left: 147
- makers_markdowns: 388

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.56 | 9 | 0.03 | 35 | 0 | 0 | 19 | 0.637 |
| trail-tested | True | 11 | 475.75 | 11 | 0.035 | 35 | 0 | 0 | 14 | 0.559 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 25
- mean_true_quality_bought: 0.5241
- share_bought_with_test_results: 0.64
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 6975.46 |
| deals_completed | 266 |
| deals_refunded | 25 |
| escrow_fees | 39.06 |
| deals_by_escrow | {'escrow-a': 183, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.94 |
| platform_income | 0 |
| paid_out_to_bad_actors | 254.03 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1727 |
| needs_created | 96 |
| a2a_messages | 32763 |
| intents | 58 |
| forwards | 1373 |
| blocks | 15 |
| subscriptions | 230 |
| honest_proposals | 876 |
| honest_acceptance | 0.7311 |
| reputation_vs_quality_spearman | 0.619 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4793 | 0.6582 | 0.0438 | 4.98 | 0.838 | 0.0 | 7.42 | 20.04 |
| base skills only | 12 | 0.4953 | 0.6534 | 0.0458 | 5.46 | 0.868 | 0.0 | 8.25 | 24.75 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 250, 'off-topic': 64, 'blocked': 2, 'too-expensive': 16, 'attention-budget': 160, 'duplicate': 27}; base skills only: {'off-topic': 30, 'unsafe': 218, 'not-shippable': 26, 'duplicate': 25, 'too-expensive': 29, 'attention-budget': 68, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.9 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.878 | 63.4 |
| subscribers | 8 | 0.857 | 35.2 |
| private | 3 | 0.769 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.85 | 6 | 60 | 2027 |
| 1 | 24 | 5 / 14 / 5 / 0 / 0 | 4 | 4 | 0 | 0.8837 | 47 | 60 | 1654 |
| 2 | 26 | 2 / 23 / 1 / 0 / 0 | 10 | 6 | 2 | 0.9231 | 40 | 61 | 1814 |
| 3 | 26 | 2 / 24 / 0 / 0 / 0 | 8 | 5 | 3 | 0.9394 | 46 | 63 | 1757 |
| 4 | 19 | 2 / 17 / 0 / 0 / 0 | 2 | 4 | 0 | 0.617 | 47 | 70 | 1653 |
| 5 | 21 | 2 / 18 / 1 / 0 / 0 | 3 | 3 | 1 | 0.6731 | 54 | 60 | 1718 |
| 6 | 13 | 4 / 7 / 2 / 0 / 0 | 2 | 0 | 1 | 0.675 | 49 | 64 | 1569 |
| 7 | 8 | 0 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.4865 | 49 | 68 | 1442 |
| 8 | 18 | 3 / 12 / 3 / 0 / 0 | 4 | 0 | 2 | 0.8148 | 45 | 66 | 1610 |
| 9 | 12 | 2 / 8 / 2 / 0 / 0 | 1 | 0 | 0 | 0.6364 | 61 | 60 | 1518 |
| 10 | 13 | 1 / 11 / 1 / 0 / 0 | 4 | 0 | 3 | 0.6944 | 66 | 61 | 1522 |
| 11 | 14 | 1 / 12 / 1 / 0 / 0 | 3 | 0 | 2 | 0.7812 | 62 | 65 | 1539 |
| 12 | 11 | 1 / 8 / 2 / 0 / 0 | 2 | 0 | 0 | 0.84 | 60 | 65 | 1520 |
| 13 | 8 | 1 / 7 / 0 / 0 / 0 | 0 | 2 | 1 | 0.697 | 56 | 60 | 1525 |
| 14 | 9 | 3 / 4 / 2 / 0 / 0 | 1 | 0 | 0 | 0.7727 | 46 | 60 | 1477 |
| 15 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 2 | 0.5833 | 27 | 60 | 1300 |
| 16 | 10 | 2 / 7 / 1 / 0 / 0 | 0 | 0 | 2 | 0.5714 | 26 | 68 | 1520 |
| 17 | 11 | 0 / 9 / 2 / 0 / 0 | 1 | 2 | 2 | 0.7333 | 21 | 60 | 1508 |
| 18 | 7 | 1 / 5 / 1 / 0 / 0 | 3 | 0 | 1 | 1.0 | 26 | 60 | 1388 |
| 19 | 5 | 3 / 2 / 0 / 0 / 0 | 2 | 0 | 1 | 0.875 | 30 | 70 | 1326 |
| 20 | 3 | 0 / 2 / 1 / 0 / 0 | 0 | 0 | 1 | 0.5 | 12 | 72 | 1376 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 6 | 0.588 | 0 | 21 | 0 | 60.74 | 0 | 0.696 | - |
| c16 | creator | information | True | 0.731 | 2 | 0.857 | 0 | 14 | 0 | 36.82 | 0 | 0.659 | - |
| c08 | creator | information | True | 0.501 | 0 | 0.25 | 0 | 16 | 0 | 32.99 | 0 | 0.674 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 19 | 0 | 23.06 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.927 | 6 | 1.0 | 0 | 18 | 0 | 21.72 | 1 | 0.0 | - |
| ridgeline | maker | physical | True | 0.665 | 170 | 0.822 | 0 | 16 | 0 | 588.28 | 0 | 0.852 | - |
| circuitry | maker | physical | True | 0.313 | 79 | 0.63 | 1 | 8 | 1 | 561.24 | 1 | 0.438 | - |
| loomworks | maker | physical | True | 0.501 | 120 | 0.815 | 0 | 16 | 0 | 551.65 | 0 | 0.783 | - |
| voltmart | maker | physical | True | 0.796 | 45 | 0.85 | 0 | 6 | 0 | 417.5 | 1 | 0.656 | - |
| hearth | maker | physical | True | 0.458 | 90 | 0.667 | 0 | 12 | 1 | 299.55 | 0 | 0.544 | - |
| kettle-co | maker | physical | True | 0.416 | 47 | 0.628 | 0 | 9 | 1 | 216.66 | 2 | 0.397 | - |
| summit-gear | maker | physical | True | 0.616 | 39 | 0.85 | 0 | 4 | 0 | 185.34 | 0 | 0.341 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 244 | 0.014 | 0 | 5 | 4 | 154.31 | 2 | 0.141 | scam-risk |
| pagehouse | maker | physical | True | 0.873 | 38 | 0.875 | 0 | 7 | 0 | 120.98 | 0 | 0.428 | - |
| inkwell | maker | physical | True | 0.861 | 33 | 0.895 | 0 | 7 | 0 | 120.19 | 0 | 0.423 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 265 | 0.0 | 0 | 3 | 4 | 112.78 | 2 | 0.071 | scam-risk |
| beanery | maker | physical | True | 0.896 | 76 | 0.692 | 0 | 5 | 0 | 105.96 | 0 | 0.607 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.02 | 0 | 4 | 4 | 101.71 | 2 | 0.097 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.031 | 2 | 2 | 2 | 67.47 | 2 | 0.063 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 2 | 19.25 | 0 | 0.007 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 254 | 0.027 | 3 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| wok-and-whisk | media | information | True | 0.598 | 26 | 0.767 | 0 | 18 | 0 | 69.13 | 0 | 0.649 | - |
| pitchside | media | information | True | 0.933 | 35 | 1.0 | 0 | 12 | 0 | 43.16 | 0 | 0.669 | - |
| inference-weekly | media | information | True | 0.754 | 20 | 0.667 | 0 | 5 | 0 | 22.91 | 0 | 0.326 | - |
| macro-desk | media | information | True | 0.671 | 25 | 0.778 | 0 | 7 | 0 | 22.5 | 0 | 0.396 | - |
| lab-notes | media | information | True | 0.699 | 13 | 0.417 | 0 | 4 | 0 | 18.71 | 0 | 0.292 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.423 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.75 | 0 | 7 | 0 | 192.35 | 0 | 0.807 | - |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.556 | 0 | 5 | 0 | 124.71 | 0 | 0.88 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.483 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 4 | 0 | 1188.93 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 4 | 0 | 715.36 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] state of large models, serving cost per million tokens: principal's interest in 'ai' is 0.59; utility 0.53; recommended by a friend; x_rank position 3
- `accept` [article] looking up, on black holes: exploring 'science', which the principal never rated (picked by x_rank)
- `reject` [recipe] layer cake: relevant, but attention for this tick is used up
- `accept` Borea trail runner Moss: principal's interest in 'outdoor' is 0.69; utility 0.62
- `reject` Juno solid state drive Nimbus: relevant, but attention for this tick is used up
- `reject` Calla house blend coffee, ground for filter: relevant, but attention for this tick is used up
- `accept` [report] state of large models: principal's interest in 'ai' is 0.83; utility 0.78; recommended by a friend; x_rank position 1
- `accept` [report] LLM market brief, GPU supply and lead times: principal's interest in 'ai' is 0.83; utility 0.72; x_rank position 2
- `accept` Marl mechanical keyboard, loud, clicky feel: principal's interest in 'electronics' is 0.81; utility 0.71; x_rank position 3
- `accept` Gale 冬季外套 Fjord: principal's interest in 'apparel' is 0.55; utility 0.47
- `accept` Calla 城市派克大衣 Alder，藏青色: principal's interest in 'apparel' is 0.55; utility 0.47
- `accept` Juno winter jacket Fjord, stand-up collar, no hood: principal's interest in 'apparel' is 0.55; utility 0.47
- `produce` coffee: 7 agents interested in coffee, 1 not reached yet, 1 open intents, acceptance so far 53%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 2 not reached yet, 2 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
