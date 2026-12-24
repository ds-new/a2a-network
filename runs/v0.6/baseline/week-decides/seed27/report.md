# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 27 | 561.83 |
| buyer-pull | 180 | 4500.54 |
| friend | 26 | 249.79 |
| reviewer | 2 | 74.69 |
| platform | 0 | 0 |

Sellers approached buyers 1854 times; 0.1889 of the answered proposals were let through; 68.7 proposals per deal that began with one.
Buyers went looking 1479 times (local search 1121, asked producers 187, asked friends 71, asked reviewers 48, broadcast 52 intents); 8.2 lookups per deal that began with one.
Persons' needs: 52 of 82 met (0.634), 0.577 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 14 | 210 | 2334.6 |
| physical | maker -> person | 69 | 69 | 2006.42 |
| physical | maker -> reviewer | 18 | 18 | 645.32 |
| physical | reviewer -> person | 3 | 3 | 59.89 |
| information | media -> person | 69 | 69 | 237.42 |
| information | creator -> person | 34 | 34 | 71.78 |
| information | data -> media | 28 | 28 | 31.42 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 32, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 87.24 | 2 | 208.5 | 66 | 2 | 28.54 |
| pagehouse | maker | 10 | 162.94 | 1 | 82.2 | 18 | 1 | 47.54 |
| voltmart | maker | 4 | 271.64 | 1 | 340.5 | 53 | 1 | 82.24 |
| ridgeline | maker | 11 | 426.56 | 2 | 401.85 | 29 | 2 | 137.3 |
| loomworks | maker | 3 | 96.97 | 1 | 163.8 | 34 | 1 | 25.3 |
| hearth | maker | 13 | 315.36 | 2 | 239.85 | 61 | 2 | 88.74 |
| kettle-co | maker | 21 | 493.16 | 2 | 237.15 | 84 | 2 | 133.46 |
| inkwell | maker | 4 | 72.03 | 1 | 82.2 | 15 | 1 | 23.63 |
| circuitry | maker | 1 | 83.72 | 1 | 340.5 | 34 | 1 | 34.22 |
| summit-gear | maker | 9 | 400.91 | 1 | 238.05 | 46 | 1 | 112.43 |
| inference-weekly | media | 18 | 61.48 | 6 | 6.48 | 8 | 16 | - |
| macro-desk | media | 11 | 31.0 | 6 | 7.4 | 0 | 13 | - |
| lab-notes | media | 16 | 61.19 | 7 | 7.8 | 28 | 26 | - |
| pitchside | media | 14 | 37.33 | 7 | 7.62 | 0 | 12 | - |
| wok-and-whisk | media | 10 | 41.61 | 2 | 2.12 | 10 | 21 | - |
| bench-lab | reviewer | 1 | 26.39 | 9 | 335.09 | 12 | 68 | - |
| trail-tested | reviewer | 2 | 33.13 | 9 | 310.23 | 3 | 64 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 10 | 18.48 | 8 | 143.65 | 0 | 31 | - |
| c08 | creator | 7 | 20.15 | 7 | 42.38 | 1 | 38 | - |
| c16 | creator | 17 | 31.86 | 5 | 54.4 | 0 | 36 | - |

## Supply chain (derived demand)

- input_orders: 42
- goods_lots: 14
- goods_units: 210
- goods_spend: 2334.6
- datasets_bought: 28
- data_spend: 31.42
- mean_discount_off_list: 0.1721
- quotes_compared_per_order: 2.0
- production_blocked: 11
- production_blocked_makers: 0
- shortages_reported: 11
- input_needs_opened: 43
- orders_by_first_touch: {'buyer-pull': 42}
- makers_units_sold: 81
- makers_units_unsold: 157
- makers_unsold_at_cost: 3948.71
- makers_inputs_left: 128
- makers_markdowns: 208

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 335.09 | 9 | 0.03 | 42 | 0 | 0 | 17 | 0.474 |
| trail-tested | True | 9 | 310.23 | 9 | 0.036 | 41 | 2.49 | 3 | 13 | 0.372 |
| deal-radar | False | 0 | 0 | 0 | - | 3 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 20
- mean_true_quality_bought: 0.6254
- share_bought_with_test_results: 0.6
- refunded_need_purchases: 59
- bought_via_reviewer_endorsement: 3
- evidence_requests: 48

## Totals

| metric | value |
|---|---|
| gmv | 5386.85 |
| deals_completed | 235 |
| deals_refunded | 81 |
| escrow_fees | 29.44 |
| deals_by_escrow | {'escrow-a': 178, 'escrow-b': 57} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 9.04 |
| platform_income | 0 |
| paid_out_to_bad_actors | 222.59 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 965 |
| needs_created | 96 |
| a2a_messages | 32089 |
| intents | 52 |
| forwards | 1165 |
| blocks | 29 |
| subscriptions | 183 |
| honest_proposals | 511 |
| honest_acceptance | 0.5944 |
| reputation_vs_quality_spearman | 0.565 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5284 | 0.6763 | 0.0422 | 4.51 | 0.659 | 0.0 | 7.08 | 33.27 |
| base skills only | 12 | 0.5082 | 0.6549 | 0.0573 | 4.15 | 0.61 | 8.0 | 7.5 | 25.27 |

Rejection reasons the agents sent back: with X skills: {'duplicate': 25, 'unsolicited': 29, 'unsafe': 488, 'too-expensive': 10, 'attention-budget': 37, 'low-trust': 62, 'off-topic': 42, 'need-match': 1, 'need-closed': 1}; base skills only: {'need-match': 37, 'duplicate': 30, 'unsolicited': 49, 'unsafe': 316, 'low-trust': 119, 'off-topic': 52, 'not-shippable': 6, 'need-closed': 7, 'attention-budget': 29, 'too-expensive': 16, 'min-quantity': 3, 'blocked': 6}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.905 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.673 | 47.8 |
| subscribers | 8 | 0.762 | 37.4 |
| private | 3 | 0.25 | 24.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 1 / 4 / 1 / 0 / 0 | 0 | 0 | 0 | 0.5 | 2 | 60 | 2051 |
| 1 | 15 | 2 / 12 / 1 / 0 / 0 | 2 | 4 | 0 | 0.6923 | 19 | 61 | 1505 |
| 2 | 25 | 1 / 21 / 2 / 1 / 0 | 6 | 6 | 0 | 0.6667 | 20 | 60 | 1700 |
| 3 | 14 | 1 / 11 / 2 / 0 / 0 | 6 | 4 | 0 | 0.4667 | 33 | 63 | 1688 |
| 4 | 10 | 0 / 9 / 1 / 0 / 0 | 1 | 4 | 0 | 0.4545 | 23 | 65 | 1515 |
| 5 | 15 | 4 / 11 / 0 / 0 / 0 | 4 | 0 | 0 | 0.7619 | 32 | 60 | 1513 |
| 6 | 18 | 3 / 10 / 5 / 0 / 0 | 2 | 0 | 0 | 0.6522 | 30 | 64 | 1526 |
| 7 | 10 | 2 / 5 / 3 / 0 / 0 | 1 | 0 | 0 | 0.6296 | 39 | 66 | 1415 |
| 8 | 14 | 3 / 11 / 0 / 0 / 0 | 3 | 0 | 0 | 0.5 | 47 | 65 | 1587 |
| 9 | 12 | 3 / 7 / 2 / 0 / 0 | 2 | 0 | 0 | 0.4706 | 45 | 60 | 1545 |
| 10 | 8 | 2 / 3 / 3 / 0 / 0 | 0 | 0 | 0 | 0.5 | 46 | 60 | 1450 |
| 11 | 15 | 2 / 11 / 1 / 1 / 0 | 3 | 0 | 0 | 0.64 | 36 | 66 | 1539 |
| 12 | 16 | 0 / 16 / 0 / 0 / 0 | 3 | 0 | 1 | 0.7059 | 27 | 62 | 1612 |
| 13 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 2 | 0.8 | 11 | 60 | 1432 |
| 14 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 1 | 0.875 | 14 | 60 | 1399 |
| 15 | 2 | 0 / 2 / 0 / 0 / 0 | 1 | 0 | 0 | 0.8571 | 13 | 73 | 1300 |
| 16 | 6 | 0 / 4 / 2 / 0 / 0 | 2 | 0 | 2 | 0.5556 | 16 | 66 | 1427 |
| 17 | 11 | 1 / 10 / 0 / 0 / 0 | 2 | 0 | 2 | 0.8 | 15 | 60 | 1430 |
| 18 | 7 | 0 / 7 / 0 / 0 / 0 | 2 | 0 | 1 | 0.75 | 15 | 60 | 1404 |
| 19 | 8 | 1 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.4 | 14 | 75 | 1445 |
| 20 | 10 | 0 / 10 / 0 / 0 / 0 | 0 | 0 | 1 | 0.2857 | 14 | 68 | 1606 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.723 | 0 | - | 0 | 17 | 0 | 31.86 | 0 | 0.586 | - |
| c08 | creator | information | True | 0.898 | 1 | - | 0 | 7 | 0 | 20.15 | 0 | 0.554 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 10 | 0 | 18.48 | 0 | 0.588 | - |
| tickstream | data | information | True | 0.718 | 5 | 1.0 | 0 | 18 | 0 | 19.6 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 4 | 1.0 | 0 | 10 | 0 | 11.54 | 1 | 0.0 | - |
| kettle-co | maker | physical | True | 0.807 | 84 | 0.875 | 0 | 21 | 8 | 493.16 | 0 | 0.551 | - |
| ridgeline | maker | physical | True | 0.364 | 29 | 0.667 | 1 | 11 | 3 | 426.56 | 2 | 0.414 | - |
| summit-gear | maker | physical | True | 0.871 | 46 | 0.952 | 0 | 9 | 3 | 400.91 | 0 | 0.416 | - |
| hearth | maker | physical | True | 0.399 | 61 | 0.426 | 2 | 13 | 7 | 315.36 | 0 | 0.286 | scam-risk |
| voltmart | maker | physical | True | 0.911 | 53 | 0.333 | 0 | 4 | 4 | 271.64 | 0 | 0.145 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 18 | 0.48 | 0 | 10 | 3 | 162.94 | 0 | 0.279 | - |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.027 | 3 | 3 | 5 | 112.58 | 2 | 0.043 | scam-risk |
| loomworks | maker | physical | True | 0.804 | 34 | 0.692 | 0 | 3 | 2 | 96.97 | 0 | 0.122 | scam-risk |
| beanery | maker | physical | True | 0.781 | 66 | 0.795 | 0 | 4 | 1 | 87.24 | 3 | 0.341 | - |
| circuitry | maker | physical | True | 0.535 | 34 | 0.069 | 1 | 1 | 4 | 83.72 | 0 | 0.007 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 15 | 0.474 | 0 | 4 | 2 | 72.03 | 0 | 0.255 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.0 | 5 | 1 | 10 | 45.11 | 2 | 0.001 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 2 | 3 | 41.98 | 0 | 0.011 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 2 | 1 | 6 | 21.48 | 2 | 0.004 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 260 | 0.0 | 1 | 0 | 7 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 247 | 0.0 | 1 | 0 | 6 | 0 | 1 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.664 | 8 | 1.0 | 0 | 18 | 0 | 61.48 | 0 | 0.683 | - |
| lab-notes | media | information | True | 0.552 | 28 | 0.789 | 0 | 16 | 0 | 61.19 | 1 | 0.543 | - |
| wok-and-whisk | media | information | True | 0.714 | 10 | 0.9 | 0 | 10 | 0 | 41.61 | 0 | 0.581 | - |
| pitchside | media | information | True | 0.668 | 0 | - | 0 | 14 | 0 | 37.33 | 0 | 0.442 | - |
| macro-desk | media | information | True | 0.913 | 0 | - | 0 | 11 | 0 | 31.0 | 0 | 0.487 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.222 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 3 | 0.0 | 0 | 2 | 4 | 33.13 | 0 | 0.151 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 12 | 0.0 | 1 | 1 | 2 | 26.39 | 0 | 0.08 | scam-risk |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 2 | 0 | 241.93 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [note] rates outlook, for the next twelve months: principal's interest in 'markets' is 0.81; utility 0.74; recommended by a friend; x_rank position 4
- `accept` [guide] a long weekend, bars and night life: principal's interest in 'travel' is 0.86; utility 0.77; x_rank position 5
- `accept` Nord 科幻小说《九个安静的太阳》，有声书 CD，11 小时: principal's interest in 'books' is 0.74; utility 0.61; x_rank position 6
- `accept` [recipe] festive cake, ready in 40 minutes: principal's interest in 'cooking' is 0.51; utility 0.46
- `accept` [recipe] festive cake, no egg, no milk: principal's interest in 'cooking' is 0.51; utility 0.46
- `accept` Faro city parka Alder, bright red: principal's interest in 'apparel' is 0.63; utility 0.45
- `accept` [report] state of large models, where training data comes from: principal's interest in 'ai' is 0.67; utility 0.65; recommended by a friend; x_rank position 1
- `accept` [guide] five days on foot, for June to August: principal's interest in 'travel' is 0.68; utility 0.60; x_rank position 2
- `accept` Faro city parka Alder, bright red: exploring 'apparel', which the principal never rated (picked by x_rank)
- `buy` Iven 冬季外套 Fjord: best match for need '冬季外套，不含任何动物制品': fit 0.84, trust 0.39, list 26.89 vs limit 42.58; also asking 1 other seller(s) for a price
- `accept` Faro city parka Alder, bright red: principal's interest in 'apparel' is 0.64; utility 0.50
- `accept` [guide] five days on foot, bars and night life: exploring 'travel', which the principal never rated
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.47, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.73, list 8.55 vs limit 15.82; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 46%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: An agent asks for a quiet wireless keyboard and pays well above the cost of 45.20.
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
