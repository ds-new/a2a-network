# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 30. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 38 | 737.47 |
| buyer-pull | 199 | 5514.91 |
| friend | 27 | 305.59 |
| reviewer | 1 | 15.09 |
| platform | 0 | 0 |

Sellers approached buyers 2017 times; 0.3496 of the answered proposals were let through; 53.1 proposals per deal that began with one.
Buyers went looking 1761 times (local search 1150, asked producers 341, asked friends 170, asked reviewers 40, broadcast 60 intents); 8.8 lookups per deal that began with one.
Persons' needs: 68 of 93 met (0.731), 0.691 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 78 | 78 | 2459.64 |
| physical | supplier -> maker | 14 | 210 | 2316.45 |
| physical | maker -> reviewer | 28 | 28 | 1093.75 |
| physical | reviewer -> person | 13 | 13 | 332.82 |
| information | media -> person | 51 | 51 | 213.94 |
| information | creator -> person | 40 | 40 | 106.25 |
| information | data -> media | 41 | 41 | 50.21 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 2, 'media': 141, 'reviewer': 16, 'creator': 22}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 5 | 108.44 | 1 | 105.15 | 55 | 1 | 31.44 |
| pagehouse | maker | 9 | 153.34 | 1 | 78.6 | 29 | 1 | 45.8 |
| voltmart | maker | 5 | 351.6 | 1 | 326.55 | 34 | 1 | 114.56 |
| ridgeline | maker | 12 | 475.11 | 2 | 386.55 | 113 | 2 | 136.86 |
| loomworks | maker | 22 | 716.9 | 2 | 332.4 | 74 | 2 | 199.02 |
| hearth | maker | 13 | 308.84 | 2 | 233.4 | 57 | 2 | 88.93 |
| kettle-co | maker | 9 | 215.47 | 2 | 233.4 | 50 | 2 | 66.76 |
| inkwell | maker | 8 | 136.92 | 1 | 78.6 | 26 | 1 | 40.12 |
| circuitry | maker | 7 | 494.82 | 1 | 326.55 | 73 | 1 | 158.78 |
| summit-gear | maker | 2 | 101.56 | 1 | 215.25 | 19 | 1 | 35.56 |
| inference-weekly | media | 5 | 23.32 | 8 | 9.84 | 30 | 23 | - |
| macro-desk | media | 8 | 33.03 | 4 | 4.76 | 9 | 9 | - |
| lab-notes | media | 7 | 35.01 | 9 | 11.15 | 18 | 15 | - |
| pitchside | media | 10 | 34.13 | 8 | 8.84 | 35 | 15 | - |
| wok-and-whisk | media | 21 | 83.59 | 12 | 15.62 | 24 | 38 | - |
| bench-lab | reviewer | 4 | 99.35 | 9 | 343.56 | 0 | 68 | - |
| trail-tested | reviewer | 9 | 231.39 | 11 | 478.15 | 2 | 69 | - |
| deal-radar | reviewer | 0 | 0 | 8 | 272.04 | 0 | 20 | - |
| c00 | creator | 15 | 41.58 | 8 | 141.54 | 6 | 34 | - |
| c08 | creator | 14 | 28.54 | 9 | 231.6 | 1 | 60 | - |
| c16 | creator | 11 | 32.9 | 8 | 126.65 | 4 | 113 | - |

## Supply chain (derived demand)

- input_orders: 55
- goods_lots: 14
- goods_units: 210
- goods_spend: 2316.45
- datasets_bought: 41
- data_spend: 50.21
- mean_discount_off_list: 0.1598
- quotes_compared_per_order: 2.0
- production_blocked: 15
- production_blocked_makers: 1
- shortages_reported: 15
- input_needs_opened: 59
- orders_by_first_touch: {'buyer-pull': 55}
- makers_units_sold: 92
- makers_units_unsold: 136
- makers_unsold_at_cost: 3502.81
- makers_inputs_left: 138
- makers_markdowns: 262

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 343.56 | 9 | 0.03 | 40 | 0.3 | 1 | 19 | 0.592 |
| trail-tested | True | 11 | 478.15 | 11 | 0.035 | 40 | 0 | 0 | 14 | 0.562 |
| deal-radar | False | 8 | 272.04 | 8 | 0.97 | 0 | 0 | 0 | 0 | 0.109 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.5507
- share_bought_with_test_results: 0.696
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 1
- evidence_requests: 40

## Totals

| metric | value |
|---|---|
| gmv | 6573.06 |
| deals_completed | 265 |
| deals_refunded | 28 |
| escrow_fees | 37.09 |
| deals_by_escrow | {'escrow-a': 182, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 14.52 |
| platform_income | 0 |
| paid_out_to_bad_actors | 191.48 |
| passed_between_bad_actors | 270.68 |
| money_conserved | True |
| offers_published | 1371 |
| needs_created | 101 |
| a2a_messages | 32567 |
| intents | 60 |
| forwards | 1237 |
| blocks | 16 |
| subscriptions | 242 |
| honest_proposals | 667 |
| honest_acceptance | 0.7571 |
| reputation_vs_quality_spearman | 0.556 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.4732 | 0.6337 | 0.0584 | 4.82 | 0.707 | 0.0 | 7.25 | 35.72 |
| base skills only | 12 | 0.4774 | 0.6721 | 0.0596 | 5.4 | 0.75 | 0.0 | 7.92 | 24.84 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 189, 'off-topic': 61, 'blocked': 4, 'attention-budget': 117, 'too-expensive': 16, 'duplicate': 50}; base skills only: {'off-topic': 29, 'unsafe': 206, 'duplicate': 29, 'not-shippable': 17, 'too-expensive': 31, 'attention-budget': 71, 'disliked-category': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.907 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.725 | 63.4 |
| subscribers | 8 | 0.679 | 38.8 |
| private | 3 | 0.857 | 20.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 2 / 1 / 0 / 0 | 0 | 0 | 0 | 0.85 | 6 | 60 | 2027 |
| 1 | 24 | 5 / 14 / 5 / 0 / 0 | 4 | 4 | 0 | 0.8837 | 47 | 60 | 1654 |
| 2 | 25 | 3 / 22 / 0 / 0 / 0 | 10 | 6 | 0 | 0.9474 | 37 | 61 | 1786 |
| 3 | 23 | 2 / 21 / 0 / 0 / 0 | 7 | 5 | 0 | 0.7778 | 34 | 63 | 1724 |
| 4 | 20 | 4 / 15 / 1 / 0 / 0 | 6 | 4 | 0 | 0.6875 | 36 | 71 | 1663 |
| 5 | 24 | 1 / 20 / 3 / 0 / 0 | 4 | 3 | 0 | 0.5405 | 15 | 60 | 1714 |
| 6 | 13 | 0 / 11 / 2 / 0 / 0 | 4 | 0 | 0 | 0.6136 | 40 | 62 | 1572 |
| 7 | 20 | 5 / 14 / 1 / 0 / 0 | 3 | 0 | 0 | 0.5435 | 46 | 68 | 1613 |
| 8 | 7 | 0 / 5 / 2 / 0 / 0 | 1 | 0 | 0 | 0.76 | 36 | 65 | 1442 |
| 9 | 13 | 2 / 7 / 4 / 0 / 0 | 1 | 2 | 0 | 0.75 | 45 | 60 | 1580 |
| 10 | 10 | 0 / 10 / 0 / 0 / 0 | 3 | 0 | 0 | 0.8387 | 46 | 63 | 1470 |
| 11 | 16 | 6 / 8 / 2 / 0 / 0 | 0 | 0 | 2 | 0.7941 | 55 | 64 | 1502 |
| 12 | 10 | 1 / 9 / 0 / 0 / 0 | 2 | 0 | 1 | 0.8 | 31 | 71 | 1523 |
| 13 | 9 | 1 / 7 / 0 / 1 / 0 | 1 | 2 | 2 | 0.8696 | 27 | 60 | 1561 |
| 14 | 3 | 0 / 3 / 0 / 0 / 0 | 0 | 0 | 2 | 0.6429 | 26 | 60 | 1321 |
| 15 | 8 | 0 / 7 / 1 / 0 / 0 | 2 | 0 | 2 | 0.9167 | 39 | 60 | 1402 |
| 16 | 7 | 1 / 5 / 1 / 0 / 0 | 2 | 0 | 1 | 0.8462 | 30 | 68 | 1379 |
| 17 | 10 | 1 / 8 / 1 / 0 / 0 | 3 | 2 | 1 | 0.7143 | 32 | 60 | 1440 |
| 18 | 6 | 1 / 4 / 1 / 0 / 0 | 1 | 0 | 0 | 0.8947 | 13 | 61 | 1371 |
| 19 | 9 | 2 / 6 / 1 / 0 / 0 | 1 | 0 | 1 | 0.8667 | 11 | 74 | 1409 |
| 20 | 3 | 1 / 1 / 1 / 0 / 0 | 0 | 0 | 2 | 0.619 | 15 | 73 | 1414 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.781 | 6 | 0.812 | 0 | 15 | 0 | 41.58 | 0 | 0.608 | - |
| c16 | creator | information | True | 0.731 | 4 | 1.0 | 0 | 11 | 0 | 32.9 | 0 | 0.588 | - |
| c08 | creator | information | True | 0.501 | 1 | 0.25 | 0 | 14 | 0 | 28.54 | 0 | 0.636 | - |
| fieldwire | data | information | True | 0.927 | 4 | 1.0 | 0 | 22 | 0 | 26.85 | 0 | 0.0 | - |
| tickstream | data | information | True | 0.665 | 4 | 1.0 | 0 | 19 | 0 | 22.95 | 1 | 0.0 | - |
| loomworks | maker | physical | True | 0.501 | 74 | 0.87 | 0 | 22 | 0 | 716.9 | 0 | 0.793 | - |
| circuitry | maker | physical | True | 0.313 | 73 | 0.72 | 0 | 7 | 0 | 494.82 | 1 | 0.521 | - |
| ridgeline | maker | physical | True | 0.665 | 113 | 0.87 | 0 | 12 | 0 | 475.11 | 0 | 0.758 | - |
| voltmart | maker | physical | True | 0.796 | 34 | 0.76 | 0 | 5 | 0 | 351.6 | 1 | 0.588 | - |
| hearth | maker | physical | True | 0.458 | 57 | 0.585 | 0 | 13 | 1 | 308.84 | 0 | 0.484 | - |
| kettle-co | maker | physical | True | 0.416 | 50 | 0.721 | 0 | 9 | 0 | 215.47 | 2 | 0.444 | - |
| pagehouse | maker | physical | True | 0.873 | 29 | 0.889 | 0 | 9 | 0 | 153.34 | 0 | 0.398 | - |
| inkwell | maker | physical | True | 0.861 | 26 | 0.929 | 0 | 8 | 0 | 136.92 | 0 | 0.389 | - |
| brandz-outlet~2 | maker | physical | False | 0.05 | 268 | 0.05 | 1 | 4 | 5 | 135.34 | 2 | 0.06 | scam-risk |
| beanery | maker | physical | True | 0.896 | 55 | 0.645 | 0 | 5 | 0 | 108.44 | 0 | 0.54 | - |
| summit-gear | maker | physical | True | 0.616 | 19 | 0.714 | 0 | 2 | 0 | 101.56 | 0 | 0.311 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 255 | 0.02 | 1 | 3 | 6 | 100.3 | 2 | 0.02 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 250 | 0.047 | 1 | 3 | 5 | 90.16 | 2 | 0.034 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 245 | 0.014 | 2 | 2 | 6 | 67.67 | 2 | 0.012 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 261 | 0.031 | 2 | 2 | 2 | 67.47 | 2 | 0.08 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 65 | 0.016 | 0 | 0 | 1 | 0 | 0 | 0.005 | - |
| wok-and-whisk | media | information | True | 0.598 | 24 | 0.875 | 0 | 21 | 0 | 83.59 | 0 | 0.617 | - |
| lab-notes | media | information | True | 0.699 | 18 | 0.576 | 0 | 7 | 0 | 35.01 | 0 | 0.278 | - |
| pitchside | media | information | True | 0.933 | 35 | 1.0 | 0 | 10 | 0 | 34.13 | 0 | 0.613 | - |
| macro-desk | media | information | True | 0.671 | 9 | 0.789 | 0 | 8 | 0 | 33.03 | 0 | 0.409 | - |
| inference-weekly | media | information | True | 0.754 | 30 | 0.744 | 0 | 5 | 0 | 23.32 | 0 | 0.214 | - |
| alpha-leaks | media | information | False | 0.25 | 6 | 0.538 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| trail-tested | reviewer | information | True | 0.8 | 2 | 0.542 | 0 | 9 | 0 | 231.39 | 0 | 0.917 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | 0.429 | 0 | 4 | 1 | 99.35 | 0 | 0.453 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.486 | - |
| evergrade | supplier | physical | True | 0.895 | 0 | - | 0 | 3 | 0 | 864.01 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.829 | 0 | - | 0 | 7 | 0 | 725.5 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.825 | 0 | - | 0 | 4 | 0 | 715.36 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.948 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [报告] 大模型现状，GPU 供应与交期: principal's interest in 'ai' is 0.57; utility 0.50; x_rank position 4
- `accept` [report] state of large models: principal's interest in 'ai' is 0.57; utility 0.55; recommended by a friend; x_rank position 11
- `accept` [note] rates outlook: exploring 'markets', which the principal never rated (picked by x_rank)
- `accept` [report] state of large models, text only, no data files: principal's interest in 'ai' is 0.47; utility 0.44; recommended by a friend
- `accept` [report] state of large models: principal's interest in 'ai' is 0.47; utility 0.43
- `accept` [报告] 大模型市场简报，每百万 token 的推理成本: principal's interest in 'ai' is 0.47; utility 0.43
- `accept` [report] LLM market brief: principal's interest in 'ai' is 0.70; utility 0.67; recommended by a friend; x_rank position 2
- `accept` Pike compact keyboard, clicky blue switches: principal's interest in 'electronics' is 0.82; utility 0.74; x_rank position 3
- `reject` [report] LLM market brief, raw data as CSV included: relevant, but attention for this tick is used up
- `accept` Elm city parka Alder: principal's interest in 'apparel' is 0.56; utility 0.49
- `accept` Dovre winter jacket Fjord, recycled polyester filling, no down: principal's interest in 'apparel' is 0.56; utility 0.49
- `accept` Nord 城市派克大衣 Alder: principal's interest in 'apparel' is 0.56; utility 0.43
- `produce` coffee: 8 agents interested in coffee, 3 not reached yet, 1 open intents, acceptance so far 61%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.61, list 8.63 vs limit 21.82; also asking 1 other seller(s) for a price
- `produce` books: 5 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 67%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.51, list 6.6 vs limit 14.13; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 6 not reached yet, 6 open intents, acceptance so far 80%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.47, list 25.7 vs limit 61.35; also asking 1 other seller(s) for a price
