# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 95 | 1994.34 |
| friend | 12 | 91.37 |
| reviewer | 24 | 970.17 |

Sellers approached buyers 12 times; 0.1333 of the answered proposals were let through; 12.0 proposals per deal that began with one.
Buyers went looking 272 times (local search 217, asked producers 15, asked friends 0, asked reviewers 36, broadcast 4 intents); 2.9 lookups per deal that began with one.
Persons' needs: 54 of 61 met (0.885), 0.815 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 53 | 53 | 1698.72 |
| physical | maker -> reviewer | 26 | 26 | 992.77 |
| physical | supplier -> maker | 1 | 40 | 228.8 |
| information | media -> person | 16 | 16 | 70.33 |
| information | creator -> person | 15 | 15 | 40.85 |
| information | data -> media | 20 | 20 | 24.41 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.11 | 0 | 0 | 0 | 0 | 10.31 |
| pagehouse | maker | 12 | 207.81 | 1 | 228.8 | 0 | 1 | 62.61 |
| voltmart | maker | 5 | 411.01 | 0 | 0 | 2 | 0 | 163.51 |
| ridgeline | maker | 19 | 792.45 | 0 | 0 | 2 | 0 | 256.2 |
| loomworks | maker | 3 | 92.47 | 0 | 0 | 2 | 0 | 18.22 |
| hearth | maker | 11 | 262.9 | 0 | 0 | 0 | 0 | 81.95 |
| kettle-co | maker | 10 | 249.46 | 0 | 0 | 0 | 0 | 68.51 |
| inkwell | maker | 9 | 158.44 | 0 | 0 | 0 | 0 | 49.54 |
| circuitry | maker | 5 | 314.47 | 0 | 0 | 2 | 0 | 66.97 |
| summit-gear | maker | 1 | 49.14 | 0 | 0 | 0 | 0 | 16.14 |
| inference-weekly | media | 0 | 0 | 4 | 5.28 | 0 | 4 | - |
| macro-desk | media | 3 | 14.42 | 5 | 5.51 | 0 | 5 | - |
| lab-notes | media | 1 | 4.06 | 4 | 4.74 | 0 | 4 | - |
| pitchside | media | 10 | 39.74 | 4 | 5.19 | 0 | 4 | - |
| wok-and-whisk | media | 2 | 7.8 | 3 | 3.69 | 0 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 11 | 427.95 | 0 | 31 | - |
| trail-tested | reviewer | 0 | 0 | 13 | 496.81 | 0 | 34 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 0 | 0 | 2 | 60.89 | 0 | 6 | - |
| c08 | creator | 13 | 34.56 | 2 | 62.44 | 0 | 10 | - |
| c16 | creator | 2 | 5.58 | 3 | 128.1 | 0 | 7 | - |

## Supply chain (derived demand)

- input_orders: 21
- goods_lots: 1
- goods_units: 40
- goods_spend: 228.8
- datasets_bought: 20
- data_spend: 24.41
- mean_discount_off_list: 0.1875
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 21
- orders_by_first_touch: {'buyer-pull': 21}
- makers_units_sold: 77
- makers_units_unsold: 371
- makers_unsold_at_cost: 9034.3
- makers_inputs_left: 372
- makers_markdowns: 130

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 11 | 427.95 | 11 | 0.054 | 35 | 18.93 | 15 | 20 | 0.645 |
| trail-tested | True | 13 | 496.81 | 13 | 0.051 | 33 | 9.08 | 10 | 14 | 0.569 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.7974
- share_bought_with_test_results: 0.778
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 23
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 3055.88 |
| deals_completed | 131 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 17.09 |
| deals_by_escrow | {'escrow-a': 108, 'escrow-b': 23} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 33.83 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 372 |
| needs_created | 75 |
| a2a_messages | 4753 |
| intents | 4 |
| forwards | 265 |
| blocks | 0 |
| subscriptions | 61 |
| honest_proposals | 8 |
| honest_acceptance | 0.25 |
| reputation_vs_quality_spearman | 0.362 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5696 | 0.7027 | 0.0162 | 1.28 | 0.828 | 0.0 | 3.33 | 29.4 |
| base skills only | 12 | 0.5481 | 0.6083 | 0.0092 | 1.51 | 0.938 | 0.0 | 3.67 | 38.64 |

Rejection reasons the agents sent back: with X skills: {'unsafe': 2, 'attention-budget': 77, 'off-topic': 35, 'too-expensive': 1}; base skills only: {'not-shippable': 2, 'unsafe': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.869 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.767 | 0.0 |
| subscribers | 8 | 1.0 | 0.0 |
| private | 3 | 1.0 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 12 | 0 / 12 / 0 / 0 | 0 | 6 | 0 | - | 0 | 0 | 1126 |
| 1 | 14 | 0 / 11 / 0 / 3 | 1 | 4 | 0 | - | 0 | 0 | 491 |
| 2 | 18 | 0 / 15 / 1 / 2 | 2 | 6 | 0 | - | 0 | 0 | 456 |
| 3 | 11 | 0 / 9 / 0 / 2 | 2 | 6 | 0 | 1.0 | 1 | 0 | 298 |
| 4 | 9 | 0 / 8 / 0 / 1 | 2 | 4 | 0 | 0.3333 | 3 | 2 | 272 |
| 5 | 9 | 0 / 7 / 1 / 1 | 2 | 0 | 0 | - | 0 | 0 | 263 |
| 6 | 7 | 0 / 4 / 1 / 2 | 1 | 0 | 0 | 0.0 | 3 | 2 | 297 |
| 7 | 9 | 0 / 2 / 2 / 5 | 1 | 0 | 0 | 0.0 | 1 | 0 | 317 |
| 8 | 6 | 0 / 5 / 1 / 0 | 4 | 0 | 0 | - | 0 | 0 | 212 |
| 9 | 9 | 0 / 8 / 0 / 1 | 2 | 0 | 0 | - | 0 | 0 | 331 |
| 10 | 8 | 0 / 5 / 1 / 2 | 1 | 0 | 0 | - | 0 | 0 | 260 |
| 11 | 19 | 0 / 9 / 5 / 5 | 3 | 0 | 0 | - | 0 | 0 | 430 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.781 | 0 | - | 0 | 13 | 0 | 34.56 | 0 | 0.768 | - |
| c16 | creator | information | True | 0.732 | 0 | - | 0 | 2 | 0 | 5.58 | 0 | 0.464 | - |
| c00 | creator | information | True | 0.633 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.401 | - |
| tickstream | data | information | True | 0.755 | 0 | - | 0 | 10 | 0 | 12.35 | 0 | 0.653 | - |
| fieldwire | data | information | True | 0.772 | 0 | - | 0 | 10 | 0 | 11.86 | 0 | 0.817 | - |
| ridgeline | maker | physical | True | 0.922 | 2 | 0.0 | 0 | 19 | 0 | 792.45 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.734 | 2 | 0.0 | 0 | 5 | 0 | 411.01 | 0 | 0.577 | - |
| circuitry | maker | physical | True | 0.919 | 2 | 0.0 | 0 | 5 | 0 | 314.47 | 0 | 0.399 | - |
| hearth | maker | physical | True | 0.796 | 0 | - | 0 | 11 | 0 | 262.9 | 0 | 0.727 | - |
| kettle-co | maker | physical | True | 0.748 | 0 | - | 0 | 10 | 0 | 249.46 | 0 | 0.617 | - |
| pagehouse | maker | physical | True | 0.643 | 0 | - | 0 | 12 | 0 | 207.81 | 0 | 0.82 | - |
| inkwell | maker | physical | True | 0.579 | 0 | - | 0 | 9 | 0 | 158.44 | 0 | 0.437 | - |
| loomworks | maker | physical | True | 0.928 | 2 | 1.0 | 0 | 3 | 0 | 92.47 | 0 | 0.272 | - |
| brandz-outlet | maker | physical | False | 0.05 | 4 | 0.0 | 0 | 2 | 8 | 67.67 | 0 | 0.017 | scam-risk |
| summit-gear | maker | physical | True | 0.581 | 0 | - | 0 | 1 | 0 | 49.14 | 0 | 0.055 | - |
| beanery | maker | physical | True | 0.869 | 0 | - | 0 | 2 | 0 | 41.11 | 0 | 0.347 | - |
| pitchside | media | information | True | 0.899 | 0 | - | 0 | 10 | 0 | 39.74 | 0 | 0.65 | - |
| macro-desk | media | information | True | 0.576 | 0 | - | 0 | 3 | 0 | 14.42 | 0 | 0.413 | - |
| wok-and-whisk | media | information | True | 0.887 | 0 | - | 0 | 2 | 0 | 7.8 | 0 | 0.525 | - |
| lab-notes | media | information | True | 0.613 | 0 | - | 0 | 1 | 0 | 4.06 | 0 | 0.181 | - |
| inference-weekly | media | information | True | 0.921 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.165 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.049 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.573 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.594 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.342 | - |
| terra-agri | supplier | physical | True | 0.655 | 0 | - | 0 | 1 | 0 | 227.66 | 0 | 0.801 | - |
| millworks | supplier | physical | True | 0.838 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.684 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.68 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` usb-c hub: exploring 'electronics', which the principal never rated (picked by x_rank)
- `accept` Kyoto on a budget: principal's interest in 'travel' is 0.64; utility 0.59; recommended by a friend
- `buy` usb-c hub: best match for need 'need usb-c hub (electronics)': fit 1.00, trust 0.62, list 59.8 vs limit 100.5, tested quality 0.85 from 2 report(s); also asking 1 other seller(s) for a price
- `accept` [report] Patagonia trek log: exploring 'travel', which the principal never rated
- `accept` [report] league preview: principal's interest in 'sports' is 0.63; utility 0.58; recommended by a friend
- `accept` [report] league preview: principal's interest in 'sports' is 0.63; utility 0.58; recommended by a friend
- `accept` [report] league preview: principal's interest in 'sports' is 0.77; utility 0.69; recommended by a friend
- `buy` [report] league preview: best match for need 'need a good read on league preview (sports)': fit 0.99, trust 0.79, list 4.25 vs limit 4.7
- `accept` [report] league preview: principal's interest in 'sports' is 0.74; utility 0.70; recommended by a friend
- `accept` [report] league preview: principal's interest in 'sports' is 0.53; utility 0.48; recommended by a friend
- `accept` [report] league preview: principal's interest in 'sports' is 0.53; utility 0.48; recommended by a friend
- `accept` trail running shoes: exploring 'outdoor', which the principal never rated
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.50, list 7.04 vs limit 14.86; also asking 1 other seller(s) for a price
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
