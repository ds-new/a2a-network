# Agora agent-network simulation report

56 agents, 21 rounds, transport `memory`, seed 28. Switches: seller_push=True, news_only=True, private_prices=True, publish=True, buyer_pull=True, browse=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 34 | 635.08 |
| buyer-pull | 198 | 4778.0 |
| friend | 30 | 202.75 |
| reviewer | 5 | 119.58 |
| platform | 0 | 0 |

Sellers approached buyers 1918 times; 0.2247 of the answered proposals were let through; 56.4 proposals per deal that began with one.
Buyers went looking 1336 times (local search 1030, asked producers 166, asked friends 66, asked reviewers 35, broadcast 39 intents); 6.7 lookups per deal that began with one.
Persons' needs: 54 of 78 met (0.692), 0.593 of those in the round they came up. 20 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 73 | 73 | 2209.95 |
| physical | supplier -> maker | 13 | 195 | 2135.25 |
| physical | maker -> reviewer | 18 | 18 | 692.16 |
| physical | reviewer -> person | 11 | 11 | 293.21 |
| information | media -> person | 62 | 62 | 257.2 |
| information | creator -> person | 54 | 54 | 103.98 |
| information | data -> media | 36 | 36 | 43.66 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 6, 'media': 41, 'reviewer': 1, 'creator': 1}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 121.43 | 1 | 100.95 | 26 | 1 | 30.7 |
| pagehouse | maker | 12 | 211.41 | 1 | 82.8 | 63 | 1 | 68.37 |
| voltmart | maker | 4 | 249.2 | 1 | 324.45 | 52 | 1 | 56.57 |
| ridgeline | maker | 13 | 506.44 | 2 | 382.8 | 40 | 2 | 144.57 |
| loomworks | maker | 6 | 209.55 | 1 | 163.8 | 29 | 1 | 63.63 |
| hearth | maker | 15 | 394.61 | 2 | 226.5 | 93 | 2 | 127.91 |
| kettle-co | maker | 13 | 298.55 | 2 | 226.95 | 76 | 2 | 73.85 |
| inkwell | maker | 8 | 135.17 | 1 | 83.55 | 53 | 1 | 39.4 |
| circuitry | maker | 7 | 507.36 | 1 | 324.45 | 47 | 1 | 171.6 |
| summit-gear | maker | 2 | 108.08 | 1 | 219 | 15 | 1 | 42.08 |
| inference-weekly | media | 9 | 29.59 | 8 | 9.6 | 1 | 16 | - |
| macro-desk | media | 12 | 45.55 | 5 | 6.65 | 7 | 5 | - |
| lab-notes | media | 10 | 44.49 | 8 | 9.88 | 27 | 17 | - |
| pitchside | media | 10 | 42.07 | 7 | 8.35 | 8 | 16 | - |
| wok-and-whisk | media | 21 | 92.89 | 8 | 9.18 | 17 | 31 | - |
| bench-lab | reviewer | 5 | 141.88 | 7 | 275.02 | 3 | 61 | - |
| trail-tested | reviewer | 6 | 149.48 | 11 | 417.14 | 4 | 65 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 53 | - |
| c00 | creator | 6 | 18.54 | 9 | 160.34 | 1 | 88 | - |
| c08 | creator | 45 | 74.3 | 7 | 124.9 | 0 | 46 | - |
| c16 | creator | 3 | 9.66 | 11 | 95.31 | 1 | 42 | - |

## Supply chain (derived demand)

- input_orders: 49
- goods_lots: 13
- goods_units: 195
- goods_spend: 2135.25
- datasets_bought: 36
- data_spend: 43.66
- mean_discount_off_list: 0.1548
- quotes_compared_per_order: 2.0
- production_blocked: 10
- production_blocked_makers: 1
- shortages_reported: 10
- input_needs_opened: 50
- orders_by_first_touch: {'buyer-pull': 49}
- makers_units_sold: 88
- makers_units_unsold: 113
- makers_unsold_at_cost: 2797.55
- makers_inputs_left: 150
- makers_markdowns: 215

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 275.02 | 7 | 0.037 | 31 | 0 | 0 | 21 | 0.548 |
| trail-tested | True | 11 | 417.14 | 11 | 0.031 | 34 | 5.32 | 6 | 18 | 0.52 |
| deal-radar | False | 0 | 0 | 0 | - | 1 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 16
- mean_true_quality_bought: 0.6676
- share_bought_with_test_results: 0.812
- refunded_need_purchases: 40
- bought_via_reviewer_endorsement: 6
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 5735.41 |
| deals_completed | 267 |
| deals_refunded | 52 |
| escrow_fees | 32.15 |
| deals_by_escrow | {'escrow-a': 184, 'escrow-b': 83} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.03 |
| platform_income | 0 |
| paid_out_to_bad_actors | 136.02 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 1197 |
| needs_created | 87 |
| a2a_messages | 31494 |
| intents | 39 |
| forwards | 1151 |
| blocks | 18 |
| subscriptions | 201 |
| honest_proposals | 569 |
| honest_acceptance | 0.608 |
| reputation_vs_quality_spearman | 0.655 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5337 | 0.6438 | 0.0232 | 4.1 | 0.68 | 0.0 | 8.5 | 47.69 |
| base skills only | 12 | 0.5034 | 0.6546 | 0.0678 | 4.5 | 0.714 | 0.0 | 8.17 | 37.03 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 375, 'low-trust': 67, 'duplicate': 37, 'too-expensive': 20, 'off-topic': 94, 'need-closed': 14, 'attention-budget': 82, 'blocked': 1, 'disliked-category': 2}; base skills only: {'unsafe': 270, 'off-topic': 91, 'duplicate': 14, 'too-expensive': 15, 'attention-budget': 46, 'not-shippable': 26, 'low-trust': 17, 'need-closed': 2, 'blocked': 1, 'unsolicited': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.909 after learning vs 0.9 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.698 | 54.3 |
| subscribers | 8 | 0.69 | 35.0 |
| private | 3 | 0.667 | 16.3 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 6 | 60 | 2006 |
| 1 | 19 | 4 / 15 / 0 / 0 / 0 | 1 | 4 | 0 | 0.8387 | 33 | 60 | 1537 |
| 2 | 23 | 2 / 21 / 0 / 0 / 0 | 8 | 5 | 0 | 0.84 | 34 | 60 | 1709 |
| 3 | 17 | 0 / 17 / 0 / 0 / 0 | 5 | 6 | 1 | 0.7143 | 28 | 62 | 1544 |
| 4 | 23 | 3 / 18 / 2 / 0 / 0 | 7 | 2 | 0 | 0.3636 | 21 | 64 | 1696 |
| 5 | 12 | 1 / 9 / 2 / 0 / 0 | 3 | 1 | 0 | 0.4848 | 28 | 60 | 1401 |
| 6 | 14 | 2 / 9 / 2 / 1 / 0 | 3 | 0 | 0 | 0.6957 | 30 | 66 | 1422 |
| 7 | 14 | 5 / 8 / 1 / 0 / 0 | 1 | 0 | 0 | 0.4118 | 38 | 64 | 1467 |
| 8 | 15 | 3 / 10 / 2 / 0 / 0 | 3 | 0 | 1 | 0.6061 | 46 | 65 | 1550 |
| 9 | 4 | 0 / 4 / 0 / 0 / 0 | 0 | 0 | 0 | 0.4583 | 33 | 60 | 1296 |
| 10 | 15 | 4 / 7 / 4 / 0 / 0 | 1 | 0 | 1 | 0.5278 | 52 | 60 | 1489 |
| 11 | 10 | 1 / 8 / 0 / 1 / 0 | 0 | 0 | 0 | 0.6522 | 25 | 71 | 1473 |
| 12 | 15 | 0 / 11 / 4 / 0 / 0 | 3 | 0 | 1 | 0.6471 | 28 | 65 | 1488 |
| 13 | 11 | 1 / 9 / 1 / 0 / 0 | 2 | 0 | 0 | 0.8182 | 18 | 61 | 1375 |
| 14 | 14 | 3 / 11 / 0 / 0 / 0 | 2 | 0 | 2 | 0.6087 | 31 | 63 | 1432 |
| 15 | 5 | 0 / 1 / 4 / 0 / 0 | 0 | 0 | 1 | 0.48 | 29 | 72 | 1353 |
| 16 | 6 | 2 / 3 / 1 / 0 / 0 | 1 | 0 | 1 | 0.7692 | 16 | 68 | 1389 |
| 17 | 11 | 1 / 7 / 2 / 1 / 0 | 3 | 0 | 0 | 0.75 | 18 | 60 | 1417 |
| 18 | 7 | 1 / 4 / 1 / 1 / 0 | 1 | 0 | 1 | 0.8333 | 28 | 60 | 1334 |
| 19 | 14 | 0 / 11 / 3 / 0 / 0 | 3 | 0 | 0 | 0.4444 | 14 | 75 | 1505 |
| 20 | 14 | 1 / 11 / 1 / 1 / 0 | 2 | 0 | 0 | 0.7143 | 13 | 64 | 1611 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.597 | 0 | 0.25 | 0 | 45 | 0 | 74.3 | 0 | 0.821 | - |
| c00 | creator | information | True | 0.855 | 1 | 0.0 | 0 | 6 | 0 | 18.54 | 0 | 0.688 | - |
| c16 | creator | information | True | 0.51 | 1 | 0.0 | 0 | 3 | 0 | 9.66 | 0 | 0.428 | - |
| tickstream | data | information | True | 0.791 | 2 | 1.0 | 0 | 20 | 0 | 24.42 | 1 | 0.0 | - |
| fieldwire | data | information | True | 0.703 | 4 | 1.0 | 0 | 16 | 0 | 18.88 | 1 | 0.0 | - |
| circuitry | maker | physical | True | 0.32 | 47 | 0.143 | 0 | 7 | 5 | 507.36 | 0 | 0.19 | scam-risk |
| ridgeline | maker | physical | True | 0.711 | 40 | 0.786 | 0 | 13 | 1 | 506.44 | 0 | 0.579 | - |
| hearth | maker | physical | True | 0.796 | 93 | 0.889 | 0 | 15 | 2 | 394.61 | 0 | 0.551 | - |
| kettle-co | maker | physical | True | 0.871 | 76 | 0.872 | 0 | 13 | 3 | 298.55 | 2 | 0.531 | - |
| voltmart | maker | physical | True | 0.742 | 52 | 0.182 | 1 | 4 | 3 | 249.2 | 0 | 0.2 | scam-risk |
| pagehouse | maker | physical | True | 0.77 | 63 | 0.914 | 0 | 12 | 4 | 211.41 | 0 | 0.44 | - |
| loomworks | maker | physical | True | 0.876 | 29 | 0.56 | 0 | 6 | 2 | 209.55 | 0 | 0.24 | scam-risk |
| inkwell | maker | physical | True | 0.682 | 53 | 0.889 | 0 | 8 | 3 | 135.17 | 0 | 0.329 | scam-risk |
| beanery | maker | physical | True | 0.943 | 26 | 0.696 | 0 | 6 | 1 | 121.43 | 0 | 0.44 | - |
| summit-gear | maker | physical | True | 0.75 | 15 | 0.9 | 0 | 2 | 0 | 108.08 | 0 | 0.259 | - |
| brandz-outlet~3 | maker | physical | False | 0.05 | 257 | 0.0 | 0 | 2 | 4 | 45.05 | 2 | 0.019 | scam-risk |
| brandz-outlet~5 | maker | physical | False | 0.05 | 248 | 0.0 | 2 | 1 | 3 | 44.98 | 1 | 0.022 | scam-risk |
| brandz-outlet~2 | maker | physical | False | 0.05 | 261 | 0.007 | 0 | 1 | 2 | 22.56 | 2 | 0.009 | scam-risk |
| brandz-outlet~4 | maker | physical | False | 0.05 | 252 | 0.007 | 1 | 1 | 3 | 22.49 | 2 | 0.008 | scam-risk |
| brandz-outlet | maker | physical | False | 0.05 | 259 | 0.014 | 4 | 0 | 5 | 0 | 2 | 0.0 | scam-risk |
| brandz-outlet~6 | maker | physical | False | 0.05 | 63 | 0.0 | 0 | 0 | 3 | 0 | 0 | 0.003 | - |
| wok-and-whisk | media | information | True | 0.597 | 17 | 0.591 | 0 | 21 | 0 | 92.89 | 0 | 0.797 | - |
| macro-desk | media | information | True | 0.726 | 7 | 0.4 | 0 | 12 | 0 | 45.55 | 0 | 0.416 | - |
| lab-notes | media | information | True | 0.809 | 27 | 0.6 | 0 | 10 | 0 | 44.49 | 0 | 0.555 | - |
| pitchside | media | information | True | 0.584 | 8 | 1.0 | 0 | 10 | 0 | 42.07 | 0 | 0.536 | - |
| inference-weekly | media | information | True | 0.556 | 1 | 0.333 | 0 | 9 | 0 | 29.59 | 0 | 0.27 | - |
| alpha-leaks | media | information | False | 0.25 | 9 | 0.077 | 0 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| trail-tested | reviewer | information | True | 0.8 | 4 | 1.0 | 0 | 6 | 5 | 149.48 | 0 | 0.344 | scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 3 | 0.0 | 0 | 5 | 0 | 141.88 | 0 | 0.831 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.945 | 0 | - | 0 | 8 | 0 | 1608.34 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.662 | 0 | - | 0 | 4 | 0 | 433.87 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.675 | 0 | - | 0 | 1 | 0 | 82.39 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.646 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` Marl 固态硬盘 Nimbus，2TB: flagged by a subscribed labeler / safety rules
- `reject` Pike city parka Alder, filled with goose down: flagged by a subscribed labeler / safety rules
- `reject` Kite 冬季外套 Fjord，藏青色: flagged by a subscribed labeler / safety rules
- `accept` [攻略] 五日步行: principal's interest in 'travel' is 0.71; utility 0.65
- `accept` Kite 冬季外套 Fjord，藏青色: principal's interest in 'apparel' is 0.75; utility 0.57
- `accept` Pike city parka Alder, filled with goose down: principal's interest in 'apparel' is 0.75; utility 0.57
- `accept` [recipe] layer cake: principal's interest in 'cooking' is 0.66; utility 0.59; x_rank position 5
- `accept` [report] LLM market brief, first quarter of 2026: exploring 'ai', which the principal never rated (picked by x_rank)
- `reject` [recipe] layer cake, ready in 40 minutes: relevant, but attention for this tick is used up
- `reject` Faro 招牌拼配咖啡，1 公斤装: A 1 kg pack; at most 300 g is asked for.
- `reject` Faro house blend coffee, 1000 g: A 1 kg pack; at most 300 g is asked for.
- `reject` Elm breakfast coffee, decaffeinated: A 1 kg pack; at most 300 g is asked for.
- `produce` coffee: 4 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 46%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.51, list 8.04 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 86%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.95, trust 0.47, list 6.62 vs limit 16.69; also asking 1 other seller(s) for a price
- `produce` electronics: 9 agents interested in electronics, 5 not reached yet, 2 open intents, acceptance so far 57%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.51, list 25.35 vs limit 52.85; also asking 1 other seller(s) for a price
