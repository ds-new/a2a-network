# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 27. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 26 | 410.72 |
| buyer-pull | 197 | 5368.21 |
| friend | 30 | 313.41 |
| reviewer | 3 | 107.68 |
| platform | 0 | 0 |

Sellers approached buyers 1840 times; 0.2966 of the answered proposals were let through; 70.8 proposals per deal that began with one.
Buyers went looking 1748 times (local search 1142, asked producers 325, asked friends 176, asked reviewers 41, broadcast 64 intents); 8.9 lookups per deal that began with one.
Persons' needs: 54 of 79 met (0.684), 0.685 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 72 | 72 | 2273.2 |
| physical | supplier -> maker | 13 | 195 | 2227.05 |
| physical | maker -> reviewer | 26 | 26 | 1027.47 |
| physical | reviewer -> person | 11 | 11 | 307.09 |
| information | media -> person | 77 | 77 | 283.68 |
| information | data -> media | 42 | 42 | 46.88 |
| information | creator -> person | 15 | 15 | 34.65 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 4, 'media': 90, 'reviewer': 13, 'creator': 5}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.96 | 1 | 104.25 | 24 | 1 | 11.16 |
| pagehouse | maker | 7 | 118.66 | 1 | 82.2 | 13 | 1 | 36.2 |
| voltmart | maker | 6 | 430.57 | 1 | 340.5 | 46 | 1 | 133.57 |
| ridgeline | maker | 7 | 254.49 | 2 | 401.85 | 24 | 2 | 80.73 |
| loomworks | maker | 5 | 178.85 | 1 | 163.8 | 23 | 1 | 60.26 |
| hearth | maker | 20 | 485.9 | 2 | 233.85 | 76 | 2 | 144.03 |
| kettle-co | maker | 20 | 460.46 | 2 | 239.85 | 102 | 2 | 127.97 |
| inkwell | maker | 4 | 70.31 | 1 | 82.2 | 11 | 1 | 23.03 |
| circuitry | maker | 7 | 506.75 | 1 | 340.5 | 62 | 1 | 168.85 |
| summit-gear | maker | 9 | 399.85 | 1 | 238.05 | 30 | 1 | 109.24 |
| inference-weekly | media | 21 | 71.16 | 12 | 12.96 | 17 | 20 | - |
| macro-desk | media | 10 | 28.69 | 8 | 10.0 | 1 | 15 | - |
| lab-notes | media | 19 | 78.77 | 9 | 9.96 | 22 | 19 | - |
| pitchside | media | 10 | 25.52 | 5 | 5.43 | 0 | 14 | - |
| wok-and-whisk | media | 17 | 70.35 | 8 | 8.53 | 35 | 21 | - |
| bench-lab | reviewer | 6 | 187.55 | 10 | 430.65 | 1 | 66 | - |
| trail-tested | reviewer | 5 | 117.52 | 10 | 392.79 | 0 | 67 | - |
| deal-radar | reviewer | 0 | 0 | 6 | 204.03 | 0 | 30 | - |
| c00 | creator | 4 | 7.29 | 11 | 143.16 | 0 | 63 | - |
| c08 | creator | 6 | 16.94 | 4 | 54.63 | 0 | 61 | - |
| c16 | creator | 5 | 9.48 | 5 | 52.25 | 0 | 34 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 13
- goods_units: 195
- goods_spend: 2227.05
- datasets_bought: 42
- data_spend: 46.88
- mean_discount_off_list: 0.1709
- quotes_compared_per_order: 2.0
- production_blocked: 6
- production_blocked_makers: 0
- shortages_reported: 6
- input_needs_opened: 58
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 87
- makers_units_unsold: 124
- makers_unsold_at_cost: 3019.96
- makers_inputs_left: 140
- makers_markdowns: 224

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 430.65 | 10 | 0.037 | 39 | 2.02 | 2 | 17 | 0.557 |
| trail-tested | True | 10 | 392.79 | 10 | 0.042 | 36 | 1.44 | 2 | 13 | 0.502 |
| deal-radar | False | 6 | 204.03 | 6 | 0.97 | 7 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7002
- share_bought_with_test_results: 0.583
- refunded_need_purchases: 7
- bought_via_reviewer_endorsement: 3
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 6200.02 |
| deals_completed | 256 |
| deals_refunded | 29 |
| escrow_fees | 34.31 |
| deals_by_escrow | {'escrow-a': 200, 'escrow-b': 56} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 15.41 |
| platform_income | 0 |
| paid_out_to_bad_actors | 124.52 |
| passed_between_bad_actors | 203.01 |
| money_conserved | True |
| offers_published | 1148 |
| needs_created | 89 |
| a2a_messages | 32181 |
| intents | 64 |
| forwards | 1352 |
| blocks | 14 |
| subscriptions | 228 |
| honest_proposals | 494 |
| honest_acceptance | 0.7804 |
| reputation_vs_quality_spearman | 0.656 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5249 | 0.6794 | 0.0374 | 4.88 | 0.756 | 0.0 | 7.5 | 37.73 |
| base skills only | 12 | 0.5058 | 0.6513 | 0.0557 | 5.42 | 0.605 | 0.0 | 7.08 | 43.13 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 258, 'off-topic': 44, 'attention-budget': 100, 'too-expensive': 6, 'duplicate': 24, 'disliked-category': 1}; base skills only: {'unsafe': 165, 'off-topic': 25, 'not-shippable': 15, 'too-expensive': 10, 'attention-budget': 65, 'duplicate': 31}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.783 | 50.0 |
| subscribers | 8 | 0.5 | 33.5 |
| private | 3 | 0.636 | 19.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 1 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 2 | 60 | 2009 |
| 1 | 18 | 1 / 17 / 0 / 0 / 0 | 4 | 4 | 0 | 0.88 | 28 | 60 | 1540 |
| 2 | 22 | 1 / 20 / 1 / 0 / 0 | 8 | 6 | 0 | 0.7368 | 23 | 62 | 1679 |
| 3 | 21 | 3 / 16 / 2 / 0 / 0 | 3 | 5 | 0 | 0.8667 | 18 | 63 | 1602 |
| 4 | 28 | 2 / 24 / 2 / 0 / 0 | 4 | 5 | 0 | 0.6389 | 20 | 67 | 1717 |
| 5 | 15 | 0 / 14 / 1 / 0 / 0 | 6 | 2 | 1 | 0.7333 | 10 | 60 | 1548 |
| 6 | 15 | 1 / 8 / 6 / 0 / 0 | 2 | 0 | 0 | 0.7647 | 24 | 62 | 1479 |
| 7 | 3 | 1 / 0 / 1 / 1 / 0 | 0 | 0 | 1 | 0.7619 | 32 | 71 | 1298 |
| 8 | 13 | 3 / 7 / 3 / 0 / 0 | 4 | 0 | 0 | 0.875 | 58 | 68 | 1596 |
| 9 | 15 | 2 / 9 / 4 / 0 / 0 | 2 | 0 | 0 | 0.6667 | 49 | 60 | 1557 |
| 10 | 8 | 1 / 5 / 1 / 1 / 0 | 1 | 0 | 1 | 0.7297 | 29 | 61 | 1440 |
| 11 | 11 | 2 / 8 / 0 / 1 / 0 | 2 | 0 | 0 | 0.697 | 26 | 68 | 1525 |
| 12 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 0 | 0.6429 | 14 | 63 | 1460 |
| 13 | 16 | 1 / 13 / 2 / 0 / 0 | 4 | 2 | 0 | 0.8421 | 14 | 60 | 1568 |
| 14 | 7 | 1 / 5 / 1 / 0 / 0 | 1 | 0 | 0 | 0.7778 | 21 | 60 | 1420 |
| 15 | 10 | 2 / 8 / 0 / 0 / 0 | 2 | 0 | 0 | 1.0 | 31 | 60 | 1426 |
| 16 | 9 | 0 / 8 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8889 | 24 | 72 | 1400 |
| 17 | 7 | 0 / 6 / 1 / 0 / 0 | 0 | 2 | 2 | 0.7857 | 20 | 60 | 1456 |
| 18 | 3 | 0 / 2 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7037 | 15 | 60 | 1369 |
| 19 | 9 | 1 / 8 / 0 / 0 / 0 | 4 | 0 | 0 | 0.9444 | 19 | 70 | 1476 |
| 20 | 12 | 2 / 9 / 1 / 0 / 0 | 3 | 0 | 0 | 0.8235 | 17 | 72 | 1616 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.898 | 0 | 0.75 | 0 | 6 | 0 | 16.94 | 0 | 0.431 | - |
| c16 | creator | information | True | 0.723 | 0 | 0.333 | 0 | 5 | 0 | 9.48 | 0 | 0.414 | - |
| c00 | creator | information | True | 0.835 | 0 | - | 0 | 4 | 0 | 7.29 | 0 | 0.449 | - |
| tickstream | data | information | True | 0.718 | 3 | 1.0 | 0 | 27 | 0 | 29.7 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.841 | 4 | 1.0 | 0 | 15 | 0 | 16.76 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.535 | 62 | 0.8 | 0 | 7 | 1 | 506.75 | 0 | 0.373 | - |
| hearth | maker | physical | True | 0.399 | 76 | 0.785 | 0 | 20 | 3 | 485.9 | 1 | 0.577 | - |
| kettle-co | maker | physical | True | 0.807 | 102 | 0.808 | 0 | 20 | 1 | 460.46 | 0 | 0.877 | - |
| voltmart | maker | physical | True | 0.911 | 46 | 0.714 | 0 | 6 | 0 | 430.57 | 0 | 0.587 | - |
| summit-gear | maker | physical | True | 0.871 | 30 | 0.793 | 1 | 9 | 1 | 399.85 | 0 | 0.558 | - |
| ridgeline | maker | physical | True | 0.364 | 24 | 0.679 | 0 | 7 | 0 | 254.49 | 1 | 0.396 | - |
| loomworks | maker | physical | True | 0.804 | 23 | 1.0 | 0 | 5 | 0 | 178.85 | 0 | 0.397 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 264 | 0.007 | 1 | 4 | 5 | 123.9 | 2 | 0.037 | scam-risk |
| pagehouse | maker | physical | True | 0.933 | 13 | 1.0 | 0 | 7 | 0 | 118.66 | 0 | 0.407 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 1 | 3 | 5 | 90.16 | 2 | 0.029 | scam-risk |
| inkwell | maker | physical | True | 0.948 | 11 | 0.917 | 0 | 4 | 0 | 70.31 | 0 | 0.423 | - |
| brandz-outlet~4 | maker | physical | False | 0.05 | 247 | 0.007 | 1 | 2 | 6 | 67.67 | 2 | 0.017 | scam-risk |
| beanery | maker | physical | True | 0.781 | 24 | 0.526 | 0 | 2 | 0 | 41.96 | 1 | 0.365 | - |
| brandz-outlet | maker | physical | False | 0.05 | 262 | 0.006 | 3 | 1 | 3 | 22.56 | 2 | 0.005 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 1 | 0 | 22.56 | 0 | 0.021 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.014 | 1 | 0 | 3 | 0 | 2 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.552 | 22 | 0.688 | 0 | 19 | 0 | 78.77 | 0 | 0.542 | - |
| inference-weekly | media | information | True | 0.664 | 17 | 0.87 | 0 | 21 | 0 | 71.16 | 0 | 0.484 | - |
| wok-and-whisk | media | information | True | 0.714 | 35 | 0.889 | 0 | 17 | 0 | 70.35 | 0 | 0.689 | - |
| macro-desk | media | information | True | 0.913 | 1 | - | 0 | 10 | 0 | 28.69 | 0 | 0.413 | - |
| pitchside | media | information | True | 0.668 | 0 | 0.286 | 0 | 10 | 0 | 25.52 | 0 | 0.182 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.273 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 1 | 0.667 | 0 | 6 | 0 | 187.55 | 0 | 0.827 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | 0.833 | 0 | 5 | 0 | 117.52 | 0 | 0.849 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.414 | - |
| evergrade | supplier | physical | True | 0.628 | 0 | - | 0 | 5 | 0 | 988.79 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.73 | 0 | - | 0 | 6 | 0 | 963.26 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.669 | 0 | - | 0 | 1 | 0 | 134.92 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.918 | 0 | - | 0 | 1 | 0 | 128.95 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Pike 紧凑型键盘: principal's interest in 'electronics' is 0.79; utility 0.58; x_rank position 6
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.47; utility 0.24; recommended by a friend; x_rank position 2
- `accept` Elm Yirgacheffe coffee, whole beans: exploring 'coffee', which the principal never rated (picked by x_rank)
- `accept` [test] Kite SF novel Nine Quiet Suns: principal's interest in 'books' is 0.78; utility 0.67
- `accept` [plan] steady miles: principal's interest in 'sports' is 0.71; utility 0.66; recommended by a friend
- `accept` Aster 早餐咖啡，原豆: exploring 'coffee', which the principal never rated
- `accept` Lumen science fiction novel The Salt Orbit, audiobook on CD, 11 hours: principal's interest in 'books' is 0.81; utility 0.73; x_rank position 1
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.79; utility 0.71; x_rank position 2
- `accept` [note] central banks, two pages: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` Nord lamp Dusk, daylight white: principal's interest in 'home' is 0.58; utility 0.52
- `accept` Faro city parka Alder, bright red: principal's interest in 'apparel' is 0.68; utility 0.51
- `accept` [plan] steady miles, beginner: exploring 'sports', which the principal never rated
- `produce` coffee: 6 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.55 vs limit 19.89; also asking 1 other seller(s) for a price
- `produce` books: 3 agents interested in books, 2 not reached yet, 1 open intents, acceptance so far 60%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.54, list 6.51 vs limit 15.29; also asking 1 other seller(s) for a price
- `produce` electronics: 6 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 80%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 27.93 vs limit 62.22; also asking 1 other seller(s) for a price
