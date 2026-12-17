# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 105 | 6982.89 |
| buyer-pull | 48 | 1391.45 |
| friend | 19 | 540.47 |
| reviewer | 16 | 718.54 |

Sellers approached buyers 1539 times; 0.4289 of the answered proposals were let through; 14.7 proposals per deal that began with one.
Buyers went looking 251 times (local search 189, asked producers 21, asked friends 0, asked reviewers 36, broadcast 5 intents); 5.2 lookups per deal that began with one.
Persons' needs: 58 of 61 met (0.951), 0.793 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 111 | 111 | 4636.51 |
| physical | supplier -> maker | 6 | 240 | 4061.2 |
| physical | maker -> reviewer | 21 | 21 | 804.67 |
| information | media -> person | 21 | 21 | 83.28 |
| information | creator -> person | 16 | 16 | 30.58 |
| information | data -> media | 13 | 13 | 17.11 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 34, 'media': 164, 'reviewer': 60, 'creator': 62}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 157.98 | 0 | 0 | 18 | 0 | 50.18 |
| pagehouse | maker | 10 | 173.32 | 0 | 0 | 24 | 0 | 52.32 |
| voltmart | maker | 2 | 148.62 | 1 | 1080 | 15 | 0 | 49.62 |
| ridgeline | maker | 24 | 1003.88 | 1 | 598.8 | 50 | 1 | 289.16 |
| loomworks | maker | 20 | 726.89 | 1 | 465.2 | 58 | 1 | 231.89 |
| hearth | maker | 10 | 245.49 | 0 | 0 | 31 | 0 | 64.54 |
| kettle-co | maker | 12 | 327.1 | 1 | 356 | 15 | 1 | 107.65 |
| inkwell | maker | 5 | 84.48 | 0 | 0 | 24 | 0 | 23.98 |
| circuitry | maker | 23 | 1625.38 | 1 | 959.2 | 63 | 0 | 486.88 |
| summit-gear | maker | 17 | 823.39 | 1 | 602 | 44 | 1 | 262.39 |
| inference-weekly | media | 1 | 2.68 | 1 | 1.35 | 14 | 0 | - |
| macro-desk | media | 5 | 16.65 | 2 | 2.58 | 46 | 1 | - |
| lab-notes | media | 5 | 25.53 | 4 | 5.39 | 60 | 3 | - |
| pitchside | media | 4 | 11.04 | 2 | 2.55 | 57 | 13 | - |
| wok-and-whisk | media | 6 | 24.96 | 4 | 5.24 | 62 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 361.81 | 43 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 374.85 | 50 | 32 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 15 | 2 | - |
| c00 | creator | 2 | 4.32 | 3 | 37.18 | 56 | 4 | - |
| c08 | creator | 14 | 25.53 | 6 | 279.62 | 46 | 11 | - |
| c16 | creator | 0 | 0 | 8 | 375.07 | 0 | 7 | - |

## Supply chain (derived demand)

- input_orders: 19
- goods_lots: 6
- goods_units: 240
- goods_spend: 4061.2
- datasets_bought: 13
- data_spend: 17.11
- mean_discount_off_list: 0.1833
- quotes_compared_per_order: 1.0
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 20
- orders_by_first_touch: {'seller-push': 17, 'buyer-pull': 2}
- makers_units_sold: 130
- makers_units_unsold: 458
- makers_unsold_at_cost: 12107.99
- makers_inputs_left: 432
- makers_markdowns: 130

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 361.81 | 9 | 0.03 | 36 | 6.0 | 8 | 23 | 0.676 |
| trail-tested | True | 10 | 374.85 | 10 | 0.034 | 36 | 10.32 | 10 | 17 | 0.65 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.7891
- share_bought_with_test_results: 0.914
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 15
- evidence_requests: 36

## Totals

| metric | value |
|---|---|
| gmv | 9633.35 |
| deals_completed | 188 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 52.11 |
| deals_by_escrow | {'escrow-a': 146, 'escrow-b': 42} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 28.46 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 374 |
| needs_created | 72 |
| a2a_messages | 8548 |
| intents | 5 |
| forwards | 413 |
| blocks | 20 |
| subscriptions | 116 |
| honest_proposals | 891 |
| honest_acceptance | 0.688 |
| reputation_vs_quality_spearman | 0.284 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5547 | 0.6735 | 0.039 | 3.74 | 0.97 | 0.0 | 7.92 | 115.45 |
| base skills only | 12 | 0.5538 | 0.6415 | 0.0252 | 2.21 | 0.929 | 0.0 | 4.42 | 60.38 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 61, 'too-expensive': 13, 'attention-budget': 221, 'unsafe': 79}; base skills only: {'off-topic': 6, 'disliked-category': 10, 'attention-budget': 26, 'too-expensive': 9, 'not-shippable': 32, 'unsafe': 24}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.896 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.971 | 70.1 |
| subscribers | 8 | 1.0 | 26.1 |
| private | 3 | 0.75 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 7 / 0 / 0 | 0 | 6 | 0 | 1.0 | 17 | 36 | 1145 |
| 1 | 15 | 6 / 6 / 0 / 3 | 1 | 4 | 0 | 0.5841 | 113 | 60 | 826 |
| 2 | 25 | 13 / 12 / 0 / 0 | 2 | 6 | 0 | 0.6667 | 102 | 59 | 860 |
| 3 | 25 | 16 / 6 / 0 / 3 | 3 | 5 | 0 | 0.6389 | 108 | 60 | 872 |
| 4 | 15 | 14 / 1 / 0 / 0 | 3 | 0 | 0 | 0.6455 | 110 | 60 | 709 |
| 5 | 18 | 14 / 1 / 2 / 1 | 2 | 0 | 0 | 0.7835 | 97 | 56 | 762 |
| 6 | 15 | 3 / 7 / 5 / 0 | 2 | 0 | 0 | 0.6471 | 17 | 50 | 508 |
| 7 | 11 | 2 / 4 / 1 / 4 | 1 | 0 | 0 | 0.8125 | 16 | 43 | 394 |
| 8 | 4 | 2 / 0 / 0 / 2 | 0 | 0 | 1 | 0.8333 | 12 | 42 | 288 |
| 9 | 21 | 15 / 2 / 2 / 2 | 2 | 0 | 1 | 0.7184 | 103 | 42 | 757 |
| 10 | 18 | 10 / 1 / 6 / 1 | 0 | 0 | 0 | 0.6768 | 99 | 42 | 751 |
| 11 | 13 | 9 / 1 / 3 / 0 | 3 | 0 | 0 | 0.732 | 97 | 42 | 676 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.559 | 46 | 0.652 | 0 | 14 | 0 | 25.53 | 0 | 0.441 | - |
| c00 | creator | information | True | 0.614 | 56 | 0.571 | 0 | 2 | 0 | 4.32 | 0 | 0.152 | - |
| c16 | creator | information | True | 0.611 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.323 | - |
| fieldwire | data | information | True | 0.801 | 16 | 0.938 | 0 | 7 | 0 | 9.02 | 0 | 0.572 | - |
| tickstream | data | information | True | 0.614 | 20 | 0.95 | 0 | 6 | 0 | 7.96 | 0 | 0.523 | - |
| circuitry | maker | physical | True | 0.779 | 63 | 0.667 | 0 | 23 | 0 | 1625.38 | 0 | 0.772 | - |
| ridgeline | maker | physical | True | 0.915 | 50 | 0.82 | 0 | 24 | 0 | 1003.88 | 0 | 0.784 | - |
| summit-gear | maker | physical | True | 0.709 | 44 | 0.886 | 0 | 17 | 0 | 823.39 | 0 | 0.623 | - |
| loomworks | maker | physical | True | 0.905 | 58 | 0.672 | 0 | 20 | 0 | 726.89 | 0 | 0.706 | - |
| kettle-co | maker | physical | True | 0.598 | 15 | 0.933 | 0 | 12 | 0 | 327.1 | 0 | 0.48 | - |
| hearth | maker | physical | True | 0.606 | 31 | 0.645 | 0 | 10 | 0 | 245.49 | 0 | 0.259 | - |
| pagehouse | maker | physical | True | 0.825 | 24 | 0.583 | 0 | 10 | 0 | 173.32 | 0 | 0.39 | - |
| beanery | maker | physical | True | 0.594 | 18 | 0.667 | 0 | 7 | 0 | 157.98 | 0 | 0.29 | - |
| voltmart | maker | physical | True | 0.82 | 15 | 0.533 | 0 | 2 | 0 | 148.62 | 0 | 0.483 | - |
| inkwell | maker | physical | True | 0.907 | 24 | 0.708 | 0 | 5 | 0 | 84.48 | 0 | 0.256 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 22 | 2 | 9 | 67.67 | 0 | 0.009 | scam-risk |
| lab-notes | media | information | True | 0.897 | 60 | 0.6 | 0 | 5 | 0 | 25.53 | 0 | 0.33 | - |
| wok-and-whisk | media | information | True | 0.702 | 62 | 0.645 | 0 | 6 | 0 | 24.96 | 0 | 0.358 | - |
| macro-desk | media | information | True | 0.844 | 46 | 0.565 | 0 | 5 | 0 | 16.65 | 0 | 0.258 | - |
| pitchside | media | information | True | 0.731 | 57 | 0.526 | 0 | 4 | 0 | 11.04 | 0 | 0.253 | - |
| inference-weekly | media | information | True | 0.93 | 14 | 0.929 | 0 | 1 | 0 | 2.68 | 0 | 0.109 | - |
| alpha-leaks | media | information | False | 0.25 | 41 | 0.463 | 1 | 0 | 1 | 0 | 0 | 0.029 | - |
| bench-lab | reviewer | information | True | 0.8 | 43 | 0.488 | 0 | 0 | 0 | 0 | 0 | 0.389 | - |
| trail-tested | reviewer | information | True | 0.8 | 50 | 0.54 | 0 | 0 | 0 | 0 | 0 | 0.381 | - |
| deal-radar | reviewer | information | False | 0.1 | 15 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.186 | - |
| voltparts | supplier | physical | True | 0.614 | 18 | 0.944 | 0 | 3 | 0 | 2383.22 | 0 | 0.836 | - |
| evergrade | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 3 | 0 | 1657.67 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 24 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.628 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` FX weekly: principal's interest in 'markets' is 0.59; utility 0.47; recommended by a friend; x_rank position 6
- `reject` merino t-shirt: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` earnings preview: principal's interest in 'markets' is 0.80; utility 0.66; recommended by a friend
- `accept` battery chemistry: principal's interest in 'science' is 0.47; utility 0.43; recommended by a friend
- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.47; utility 0.42; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.60; utility 0.52
- `accept` league preview: principal's interest in 'sports' is 0.60; utility 0.50
- `accept` wireless earbuds: principal's interest in 'electronics' is 0.49; utility 0.36
- `accept` [report] Kyoto on a budget: principal's interest in 'travel' is 0.73; utility 0.69
- `accept` desk lamp: principal's interest in 'home' is 0.68; utility 0.48
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 8 not reached yet, 1 open intents, acceptance so far 50%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.76, list 33.23 vs limit 66.05
