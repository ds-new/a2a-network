# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 41. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 29 | 767.41 |
| buyer-pull | 200 | 5554.01 |
| friend | 24 | 107.08 |
| reviewer | 3 | 58.22 |
| platform | 0 | 0 |

Sellers approached buyers 1769 times; 0.1938 of the answered proposals were let through; 61.0 proposals per deal that began with one.
Buyers went looking 1335 times (local search 1077, asked producers 130, asked friends 39, asked reviewers 51, broadcast 38 intents); 6.7 lookups per deal that began with one.
Persons' needs: 76 of 99 met (0.768), 0.684 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 2615.78 |
| physical | supplier -> maker | 15 | 225 | 2530.8 |
| physical | maker -> reviewer | 21 | 21 | 765.45 |
| physical | reviewer -> person | 8 | 8 | 187.23 |
| information | media -> person | 67 | 67 | 264.94 |
| information | creator -> person | 37 | 37 | 87.51 |
| information | data -> media | 31 | 31 | 35.01 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 3, 'media': 31, 'reviewer': 1, 'creator': 2}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 107.42 | 1 | 107.7 | 9 | 1 | 30.42 |
| pagehouse | maker | 10 | 154.94 | 1 | 79.65 | 10 | 1 | 37.81 |
| voltmart | maker | 4 | 252.51 | 1 | 326.55 | 20 | 1 | 59.74 |
| ridgeline | maker | 21 | 846.49 | 3 | 626.1 | 77 | 3 | 242.77 |
| loomworks | maker | 3 | 108.13 | 1 | 172.35 | 10 | 1 | 33.88 |
| hearth | maker | 14 | 348.91 | 2 | 230.7 | 69 | 2 | 106.36 |
| kettle-co | maker | 20 | 502.64 | 3 | 358.05 | 104 | 3 | 150.96 |
| inkwell | maker | 3 | 46.99 | 1 | 79.65 | 3 | 1 | 10.69 |
| circuitry | maker | 9 | 629.97 | 1 | 326.55 | 55 | 1 | 200.16 |
| summit-gear | maker | 7 | 293.65 | 1 | 223.5 | 32 | 1 | 71.95 |
| inference-weekly | media | 4 | 17.84 | 6 | 6.84 | 11 | 13 | - |
| macro-desk | media | 12 | 43.59 | 4 | 4.28 | 5 | 4 | - |
| lab-notes | media | 15 | 48.51 | 7 | 7.97 | 7 | 14 | - |
| pitchside | media | 14 | 54.85 | 6 | 6.44 | 0 | 11 | - |
| wok-and-whisk | media | 22 | 96.54 | 8 | 9.48 | 13 | 22 | - |
| bench-lab | reviewer | 4 | 113.22 | 10 | 367.24 | 3 | 68 | - |
| trail-tested | reviewer | 4 | 73.07 | 9 | 330.2 | 5 | 66 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 47 | - |
| c00 | creator | 6 | 9.56 | 10 | 147.82 | 0 | 44 | - |
| c08 | creator | 14 | 34.88 | 7 | 86.61 | 0 | 47 | - |
| c16 | creator | 17 | 40.54 | 5 | 128.88 | 0 | 52 | - |

## Supply chain (derived demand)

- input_orders: 46
- goods_lots: 15
- goods_units: 225
- goods_spend: 2530.8
- datasets_bought: 31
- data_spend: 35.01
- mean_discount_off_list: 0.1698
- quotes_compared_per_order: 2.0
- production_blocked: 5
- production_blocked_makers: 0
- shortages_reported: 5
- input_needs_opened: 48
- orders_by_first_touch: {'buyer-pull': 46}
- makers_units_sold: 98
- makers_units_unsold: 125
- makers_unsold_at_cost: 3074.36
- makers_inputs_left: 151
- makers_markdowns: 240

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 367.24 | 10 | 0.039 | 50 | 3.2 | 4 | 20 | 0.64 |
| trail-tested | True | 9 | 330.2 | 9 | 0.045 | 48 | 0 | 0 | 15 | 0.576 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 2 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 27
- mean_true_quality_bought: 0.5967
- share_bought_with_test_results: 0.556
- refunded_need_purchases: 98
- bought_via_reviewer_endorsement: 4
- evidence_requests: 51

## Totals

| metric | value |
|---|---|
| gmv | 6486.72 |
| deals_completed | 256 |
| deals_refunded | 118 |
| escrow_fees | 33.64 |
| deals_by_escrow | {'escrow-a': 225, 'escrow-b': 31} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 8.34 |
| platform_income | 0 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 1127 |
| needs_created | 111 |
| a2a_messages | 32591 |
| intents | 38 |
| forwards | 1320 |
| blocks | 18 |
| subscriptions | 213 |
| honest_proposals | 439 |
| honest_acceptance | 0.6958 |
| reputation_vs_quality_spearman | 0.771 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5222 | 0.6491 | 0.0427 | 4.83 | 0.755 | 0.0 | 7.58 | 33.68 |
| base skills only | 12 | 0.5154 | 0.6373 | 0.0368 | 4.96 | 0.78 | 0.0 | 8.17 | 41.18 |

Rejection reasons the agents sent back: with X skills: {'duplicate': 34, 'unsafe': 179, 'off-topic': 57, 'attention-budget': 78, 'low-trust': 11, 'disliked-category': 4, 'too-expensive': 10}; base skills only: {'off-topic': 45, 'unsafe': 109, 'low-trust': 22, 'too-expensive': 20, 'not-shippable': 22, 'need-closed': 6, 'duplicate': 24, 'attention-budget': 36, 'blocked': 4, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.898 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.782 | 44.0 |
| subscribers | 8 | 0.742 | 29.1 |
| private | 3 | 0.769 | 17.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.5714 | 3 | 60 | 2147 |
| 1 | 25 | 5 / 19 / 1 / 0 / 0 | 6 | 5 | 0 | 0.8077 | 26 | 60 | 1676 |
| 2 | 21 | 1 / 19 / 1 / 0 / 0 | 8 | 5 | 0 | 0.75 | 29 | 60 | 1770 |
| 3 | 22 | 4 / 18 / 0 / 0 / 0 | 3 | 4 | 0 | 0.8889 | 30 | 62 | 1671 |
| 4 | 18 | 1 / 14 / 3 / 0 / 0 | 2 | 5 | 0 | 0.7222 | 27 | 64 | 1714 |
| 5 | 14 | 1 / 12 / 1 / 0 / 0 | 4 | 0 | 0 | 0.5882 | 20 | 60 | 1564 |
| 6 | 15 | 3 / 10 / 2 / 0 / 0 | 4 | 0 | 0 | 0.55 | 34 | 64 | 1600 |
| 7 | 5 | 0 / 4 / 0 / 1 / 0 | 1 | 0 | 0 | 0.6316 | 28 | 64 | 1365 |
| 8 | 12 | 2 / 7 / 3 / 0 / 0 | 2 | 0 | 0 | 0.75 | 25 | 64 | 1588 |
| 9 | 14 | 0 / 11 / 3 / 0 / 0 | 2 | 0 | 0 | 0.375 | 15 | 60 | 1515 |
| 10 | 19 | 1 / 18 / 0 / 0 / 0 | 2 | 0 | 0 | 0.9167 | 25 | 60 | 1563 |
| 11 | 9 | 2 / 7 / 0 / 0 / 0 | 1 | 0 | 0 | 0.6667 | 19 | 63 | 1333 |
| 12 | 9 | 0 / 7 / 1 / 1 / 0 | 0 | 0 | 0 | 0.875 | 37 | 61 | 1488 |
| 13 | 10 | 2 / 7 / 0 / 1 / 0 | 2 | 0 | 1 | 0.65 | 26 | 64 | 1414 |
| 14 | 10 | 3 / 6 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8 | 22 | 60 | 1421 |
| 15 | 9 | 1 / 6 / 2 / 0 / 0 | 2 | 0 | 1 | 0.7 | 13 | 72 | 1409 |
| 16 | 6 | 1 / 5 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 13 | 63 | 1447 |
| 17 | 7 | 1 / 6 / 0 / 0 / 0 | 0 | 2 | 1 | 0.4615 | 12 | 60 | 1500 |
| 18 | 6 | 0 / 4 / 2 / 0 / 0 | 0 | 0 | 1 | 0.5 | 11 | 60 | 1432 |
| 19 | 6 | 0 / 5 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8 | 16 | 70 | 1430 |
| 20 | 14 | 1 / 10 / 3 / 0 / 0 | 3 | 0 | 1 | 0.2 | 8 | 72 | 1544 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.861 | 0 | 1.0 | 0 | 17 | 0 | 40.54 | 0 | 0.71 | - |
| c08 | creator | information | True | 0.868 | 0 | - | 0 | 14 | 0 | 34.88 | 0 | 0.48 | - |
| c00 | creator | information | True | 0.721 | 0 | 0.5 | 0 | 6 | 0 | 9.56 | 0 | 0.529 | - |
| tickstream | data | information | True | 0.902 | 2 | 1.0 | 0 | 20 | 0 | 21.64 | 0 | 0.0 | - |
| fieldwire | data | information | True | 0.911 | 4 | 1.0 | 0 | 11 | 0 | 13.06 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.735 | 77 | 0.743 | 0 | 21 | 28 | 846.49 | 0 | 0.836 | - |
| circuitry | maker | physical | True | 0.773 | 55 | 0.533 | 0 | 9 | 8 | 629.97 | 0 | 0.764 | - |
| kettle-co | maker | physical | True | 0.395 | 104 | 0.895 | 0 | 20 | 6 | 502.64 | 0 | 0.679 | - |
| hearth | maker | physical | True | 0.676 | 69 | 0.683 | 0 | 14 | 4 | 348.91 | 0 | 0.825 | - |
| summit-gear | maker | physical | True | 0.318 | 32 | 0.593 | 1 | 7 | 5 | 293.65 | 1 | 0.293 | - |
| voltmart | maker | physical | True | 0.347 | 20 | 0.833 | 0 | 4 | 3 | 252.51 | 0 | 0.341 | - |
| pagehouse | maker | physical | True | 0.81 | 10 | 1.0 | 0 | 10 | 2 | 154.94 | 1 | 0.511 | - |
| loomworks | maker | physical | True | 0.335 | 10 | 0.0 | 0 | 3 | 0 | 108.13 | 2 | 0.124 | - |
| beanery | maker | physical | True | 0.467 | 9 | 0.5 | 0 | 5 | 3 | 107.42 | 0 | 0.402 | - |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.022 | 0 | 2 | 7 | 67.67 | 2 | 0.043 | scam-risk |
| inkwell | maker | physical | True | 0.45 | 3 | 0.667 | 0 | 3 | 0 | 46.99 | 1 | 0.132 | - |
| brandz-outlet | maker | physical | False | 0.05 | 255 | 0.007 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 257 | 0.021 | 1 | 0 | 10 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~3 | maker | physical | False | 0.05 | 253 | 0.0 | 3 | 0 | 7 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 249 | 0.0 | 2 | 0 | 4 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 64 | 0.0 | 0 | 0 | 4 | 0 | 0 | 0.011 | - |
| wok-and-whisk | media | information | True | 0.661 | 13 | 0.75 | 0 | 22 | 0 | 96.54 | 0 | 0.56 | - |
| pitchside | media | information | True | 0.583 | 0 | - | 0 | 14 | 0 | 54.85 | 0 | 0.368 | - |
| lab-notes | media | information | True | 0.822 | 7 | 0.7 | 0 | 15 | 0 | 48.51 | 0 | 0.544 | - |
| macro-desk | media | information | True | 0.935 | 5 | 0.75 | 0 | 12 | 0 | 43.59 | 0 | 0.369 | - |
| inference-weekly | media | information | True | 0.794 | 11 | 0.75 | 0 | 4 | 0 | 17.84 | 0 | 0.338 | - |
| alpha-leaks | media | information | False | 0.25 | 7 | 0.0 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 3 | 0.25 | 0 | 4 | 7 | 113.22 | 0 | 0.766 | - |
| trail-tested | reviewer | information | True | 0.8 | 5 | - | 0 | 4 | 13 | 73.07 | 0 | 0.764 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.271 | - |
| evergrade | supplier | physical | True | 0.652 | 0 | - | 0 | 7 | 0 | 1602.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.92 | 0 | - | 0 | 7 | 0 | 744.29 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.734 | 0 | - | 0 | 1 | 0 | 171.49 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.873 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] LLM market brief, GPU supply and lead times: principal's interest in 'ai' is 0.76; utility 0.71; recommended by a friend; x_rank position 10
- `accept` [简报] 利率展望，展望未来十二个月: principal's interest in 'markets' is 0.54; utility 0.51; recommended by a friend; x_rank position 5
- `accept` [plan] steady miles: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` Calla compact keyboard, silent switches: Electronics is liked and 55.80 is under the 78.42 ceiling; the seller is new, with nothing against them.
- `accept` [plan] steady miles, 16 weeks: Sports is liked and the plan costs 3.94, under the ceiling.
- `accept` [菜谱] 节日蛋糕，黄油奶油霜，六个鸡蛋: Cooking is liked, 2.54 is cheap, and attention still has room.
- `accept` Calla winter jacket Fjord: principal's interest in 'apparel' is 0.58; utility 0.55; x_rank position 3
- `reject` [test] Elm SSD Falcon, new, 5 year warranty: the same text in another offer
- `reject` Pike 冬季外套 Fjord，S 码: relevant, but attention for this tick is used up
- `accept` [菜谱] 节日蛋糕，纯素，用燕麦奶: principal's interest in 'cooking' is 0.71; utility 0.67; recommended by a friend
- `accept` [菜谱] 节日蛋糕，黄油奶油霜，六个鸡蛋: principal's interest in 'cooking' is 0.71; utility 0.66
- `reject` [recipe] layer cake: above the principal's price ceiling
- `produce` coffee: Unsold seven is below the wanted eight and it sells one and a half a day at double its unit cost.
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.54, list 8.84 vs limit 20.1; also asking 1 other seller(s) for a price
- `produce` books: 2 agents interested in books, 2 not reached yet, 0 open intents, acceptance so far 78%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.29 vs limit 12.36; also asking 1 other seller(s) for a price
- `produce` electronics: Unsold 6 is below the 7 wanted and the line still sells, so another batch goes on the shelf.
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.68 vs limit 57.32; also asking 1 other seller(s) for a price
