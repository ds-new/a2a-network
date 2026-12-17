# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=False, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 0 | 0 |
| buyer-pull | 196 | 6196.46 |
| friend | 49 | 399.08 |
| reviewer | 54 | 1945.87 |

Sellers approached buyers 32 times; 0.1 of the answered proposals were let through; 32.0 proposals per deal that began with one.
Buyers went looking 572 times (local search 462, asked producers 35, asked friends 0, asked reviewers 67, broadcast 8 intents); 2.9 lookups per deal that began with one.
Persons' needs: 108 of 116 met (0.931), 0.861 of those in the round they came up. 16 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 94 | 94 | 3264.91 |
| physical | maker -> reviewer | 88 | 88 | 3141.82 |
| physical | supplier -> maker | 4 | 160 | 1852.8 |
| information | media -> person | 31 | 31 | 134.1 |
| information | creator -> person | 39 | 39 | 98.19 |
| information | data -> media | 43 | 43 | 49.59 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 0, 'media': 0, 'reviewer': 0, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 187.39 | 0 | 0 | 0 | 0 | 48.79 |
| pagehouse | maker | 5 | 92.86 | 0 | 0 | 0 | 0 | 32.36 |
| voltmart | maker | 15 | 1031.85 | 0 | 0 | 4 | 0 | 289.35 |
| ridgeline | maker | 27 | 1070.68 | 0 | 0 | 4 | 0 | 303.43 |
| loomworks | maker | 5 | 181.77 | 0 | 0 | 4 | 0 | 58.02 |
| hearth | maker | 29 | 662.14 | 0 | 0 | 0 | 0 | 161.64 |
| kettle-co | maker | 9 | 214.22 | 0 | 0 | 0 | 0 | 56.37 |
| inkwell | maker | 13 | 234.71 | 1 | 210.4 | 0 | 1 | 77.41 |
| circuitry | maker | 2 | 165.98 | 1 | 866.4 | 2 | 1 | 66.98 |
| summit-gear | maker | 8 | 369.63 | 0 | 0 | 0 | 0 | 105.63 |
| roast-lab | maker | 4 | 81.5 | 0 | 0 | 0 | 0 | 19.9 |
| bindery | maker | 4 | 68.92 | 0 | 0 | 0 | 0 | 20.52 |
| ampere | maker | 6 | 383.99 | 0 | 0 | 4 | 0 | 86.99 |
| trailhead | maker | 7 | 318.07 | 0 | 0 | 0 | 0 | 87.07 |
| weft | maker | 4 | 137.42 | 1 | 432.4 | 2 | 1 | 38.42 |
| claywork | maker | 5 | 139.55 | 0 | 0 | 0 | 0 | 43.3 |
| drip-house | maker | 11 | 279.95 | 0 | 0 | 0 | 0 | 83.6 |
| folio | maker | 7 | 134.44 | 0 | 0 | 0 | 0 | 49.74 |
| wattage | maker | 10 | 482.5 | 1 | 343.6 | 4 | 1 | 169.0 |
| inference-weekly | media | 0 | 0 | 6 | 6.58 | 0 | 6 | - |
| macro-desk | media | 16 | 60.34 | 5 | 6.04 | 0 | 5 | - |
| lab-notes | media | 0 | 0 | 5 | 5.29 | 0 | 5 | - |
| pitchside | media | 2 | 10.65 | 4 | 4.68 | 0 | 4 | - |
| wok-and-whisk | media | 2 | 6.78 | 3 | 3.69 | 0 | 3 | - |
| gradient-post | media | 0 | 0 | 4 | 4.21 | 0 | 4 | - |
| ledger-line | media | 5 | 24.64 | 5 | 6.04 | 0 | 5 | - |
| orbit-digest | media | 0 | 0 | 5 | 5.4 | 0 | 5 | - |
| fulltime-report | media | 5 | 18.34 | 4 | 5.3 | 0 | 4 | - |
| pantry-notes | media | 1 | 4.61 | 2 | 2.36 | 0 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 21 | 774.95 | 0 | 41 | - |
| trail-tested | reviewer | 0 | 0 | 22 | 750.71 | 0 | 45 | - |
| fair-test | reviewer | 0 | 0 | 21 | 788.67 | 0 | 44 | - |
| north-bench | reviewer | 0 | 0 | 22 | 759.48 | 0 | 43 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 0 | 2 | - |
| c00 | creator | 5 | 15.25 | 8 | 253.12 | 0 | 6 | - |
| c08 | creator | 15 | 23.01 | 6 | 168.35 | 0 | 20 | - |
| c15 | creator | 9 | 26.39 | 6 | 134.84 | 0 | 7 | - |
| c23 | creator | 6 | 17.39 | 3 | 42.72 | 0 | 3 | - |
| c31 | creator | 2 | 5.2 | 7 | 289.4 | 0 | 10 | - |
| c38 | creator | 2 | 5.44 | 5 | 32.83 | 0 | 11 | - |

## Supply chain (derived demand)

- input_orders: 47
- goods_lots: 4
- goods_units: 160
- goods_spend: 1852.8
- datasets_bought: 43
- data_spend: 49.59
- mean_discount_off_list: 0.1516
- quotes_compared_per_order: 3.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 47
- orders_by_first_touch: {'buyer-pull': 47}
- makers_units_sold: 180
- makers_units_unsold: 721
- makers_unsold_at_cost: 18410.34
- makers_inputs_left: 699
- makers_markdowns: 264

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 21 | 774.95 | 21 | 0.034 | 53 | 27.54 | 26 | 34 | 0.585 |
| trail-tested | True | 22 | 750.71 | 22 | 0.031 | 43 | 13.47 | 14 | 23 | 0.495 |
| fair-test | True | 21 | 788.67 | 21 | 0.028 | 17 | 7.48 | 8 | 23 | 0.509 |
| north-bench | True | 22 | 759.48 | 22 | 0.039 | 21 | 6.98 | 8 | 23 | 0.474 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 67
- mean_true_quality_bought: 0.8295
- share_bought_with_test_results: 0.821
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 49
- evidence_requests: 67

## Totals

| metric | value |
|---|---|
| gmv | 8541.41 |
| deals_completed | 299 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 47.25 |
| deals_by_escrow | {'escrow-a': 225, 'escrow-b': 74} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 78.18 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 746 |
| needs_created | 138 |
| a2a_messages | 9724 |
| intents | 8 |
| forwards | 600 |
| blocks | 0 |
| subscriptions | 164 |
| honest_proposals | 24 |
| honest_acceptance | 0.1667 |
| reputation_vs_quality_spearman | 0.377 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5485 | 0.6751 | 0.0042 | 1.73 | 0.914 | 0.0 | 3.57 | 39.86 |
| base skills only | 23 | 0.5406 | 0.6344 | 0.0 | 1.83 | 0.948 | 0.0 | 3.57 | 38.16 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 65, 'too-expensive': 33, 'unsafe': 15, 'attention-budget': 150}; base skills only: {'not-shippable': 6, 'too-expensive': 2, 'unsafe': 1, 'off-topic': 4, 'attention-budget': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.88 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.952 | 0.0 |
| subscribers | 19 | 0.897 | 0.0 |
| private | 5 | 0.929 | 0.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 19 | 0 / 18 / 1 / 0 | 0 | 13 | 0 | - | 0 | 0 | 2103 |
| 1 | 15 | 0 / 12 / 2 / 1 | 3 | 5 | 0 | - | 0 | 0 | 627 |
| 2 | 28 | 0 / 26 / 1 / 1 | 7 | 12 | 0 | - | 0 | 0 | 759 |
| 3 | 32 | 0 / 25 / 1 / 6 | 3 | 12 | 0 | 0.0 | 2 | 1 | 794 |
| 4 | 31 | 0 / 21 / 7 / 3 | 4 | 12 | 0 | 0.2222 | 9 | 4 | 754 |
| 5 | 26 | 0 / 21 / 3 / 2 | 5 | 12 | 0 | 0.1429 | 7 | 0 | 663 |
| 6 | 26 | 0 / 20 / 0 / 6 | 4 | 12 | 0 | 0.2 | 5 | 3 | 686 |
| 7 | 32 | 0 / 20 / 7 / 5 | 3 | 10 | 0 | 0.0 | 1 | 0 | 745 |
| 8 | 28 | 0 / 7 / 10 / 11 | 5 | 0 | 0 | - | 0 | 0 | 751 |
| 9 | 22 | 0 / 6 / 10 / 6 | 1 | 0 | 0 | - | 0 | 0 | 646 |
| 10 | 17 | 0 / 11 / 4 / 2 | 6 | 0 | 0 | - | 0 | 0 | 556 |
| 11 | 23 | 0 / 9 / 3 / 11 | 6 | 0 | 0 | - | 0 | 0 | 640 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c15 | creator | information | True | 0.655 | 0 | - | 0 | 9 | 0 | 26.39 | 0 | 0.612 | - |
| c08 | creator | information | True | 0.793 | 0 | - | 0 | 15 | 0 | 23.01 | 0 | 0.742 | - |
| c23 | creator | information | True | 0.79 | 0 | - | 0 | 6 | 0 | 17.39 | 0 | 0.428 | - |
| c00 | creator | information | True | 0.707 | 0 | - | 0 | 5 | 0 | 15.25 | 0 | 0.588 | - |
| c38 | creator | information | True | 0.893 | 0 | - | 0 | 2 | 0 | 5.44 | 0 | 0.421 | - |
| c31 | creator | information | True | 0.631 | 0 | - | 0 | 2 | 0 | 5.2 | 0 | 0.544 | - |
| fieldwire | data | information | True | 0.886 | 0 | - | 0 | 17 | 0 | 20.15 | 0 | 0.955 | - |
| signalbase | data | information | True | 0.642 | 0 | - | 0 | 15 | 0 | 16.81 | 0 | 0.856 | - |
| openfield | data | information | True | 0.877 | 0 | - | 0 | 9 | 0 | 9.96 | 0 | 0.553 | - |
| tickstream | data | information | True | 0.775 | 0 | - | 0 | 2 | 0 | 2.24 | 0 | 0.136 | - |
| ridgeline | maker | physical | True | 0.894 | 4 | 0.25 | 0 | 27 | 0 | 1070.68 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.928 | 4 | 0.0 | 0 | 15 | 0 | 1031.85 | 0 | 0.94 | - |
| hearth | maker | physical | True | 0.791 | 0 | - | 0 | 29 | 0 | 662.14 | 0 | 0.862 | - |
| wattage | maker | physical | True | 0.606 | 4 | 0.0 | 0 | 10 | 0 | 482.5 | 0 | 0.627 | - |
| ampere | maker | physical | True | 0.857 | 4 | 0.25 | 0 | 6 | 0 | 383.99 | 0 | 0.327 | - |
| summit-gear | maker | physical | True | 0.657 | 0 | - | 0 | 8 | 0 | 369.63 | 0 | 0.481 | - |
| trailhead | maker | physical | True | 0.687 | 0 | - | 0 | 7 | 0 | 318.07 | 0 | 0.503 | - |
| drip-house | maker | physical | True | 0.593 | 0 | - | 0 | 11 | 0 | 279.95 | 0 | 0.373 | - |
| inkwell | maker | physical | True | 0.813 | 0 | - | 0 | 13 | 0 | 234.71 | 0 | 0.787 | - |
| kettle-co | maker | physical | True | 0.751 | 0 | - | 0 | 9 | 0 | 214.22 | 0 | 0.549 | - |
| beanery | maker | physical | True | 0.827 | 0 | - | 0 | 9 | 0 | 187.39 | 0 | 0.435 | - |
| loomworks | maker | physical | True | 0.693 | 4 | 0.25 | 0 | 5 | 0 | 181.77 | 0 | 0.277 | - |
| circuitry | maker | physical | True | 0.688 | 2 | 0.0 | 0 | 2 | 0 | 165.98 | 0 | 0.646 | - |
| claywork | maker | physical | True | 0.578 | 0 | - | 0 | 5 | 0 | 139.55 | 0 | 0.273 | - |
| weft | maker | physical | True | 0.714 | 2 | 0.5 | 0 | 4 | 0 | 137.42 | 0 | 0.617 | - |
| folio | maker | physical | True | 0.609 | 0 | - | 0 | 7 | 0 | 134.44 | 0 | 0.35 | - |
| pagehouse | maker | physical | True | 0.633 | 0 | - | 0 | 5 | 0 | 92.86 | 0 | 0.279 | - |
| roast-lab | maker | physical | True | 0.832 | 0 | - | 0 | 4 | 0 | 81.5 | 0 | 0.184 | - |
| bindery | maker | physical | True | 0.616 | 0 | - | 0 | 4 | 0 | 68.92 | 0 | 0.203 | - |
| brandz-outlet | maker | physical | False | 0.05 | 8 | 0.0 | 0 | 2 | 13 | 67.67 | 0 | 0.007 | scam-risk |
| macro-desk | media | information | True | 0.838 | 0 | - | 0 | 16 | 0 | 60.34 | 0 | 0.716 | - |
| ledger-line | media | information | True | 0.941 | 0 | - | 0 | 5 | 0 | 24.64 | 0 | 0.644 | - |
| fulltime-report | media | information | True | 0.553 | 0 | - | 0 | 5 | 0 | 18.34 | 0 | 0.474 | - |
| pitchside | media | information | True | 0.64 | 0 | - | 0 | 2 | 0 | 10.65 | 0 | 0.341 | - |
| wok-and-whisk | media | information | True | 0.634 | 0 | - | 0 | 2 | 0 | 6.78 | 0 | 0.443 | - |
| pantry-notes | media | information | True | 0.847 | 0 | - | 0 | 1 | 0 | 4.61 | 0 | 0.294 | - |
| inference-weekly | media | information | True | 0.782 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.373 | - |
| lab-notes | media | information | True | 0.776 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.236 | - |
| gradient-post | media | information | True | 0.812 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.348 | - |
| orbit-digest | media | information | True | 0.751 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.136 | - |
| alpha-leaks | media | information | False | 0.25 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.074 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.612 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.607 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.616 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.608 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.31 | - |
| evergrade | supplier | physical | True | 0.682 | 0 | - | 0 | 1 | 0 | 862.07 | 0 | 0.646 | - |
| millworks | supplier | physical | True | 0.673 | 0 | - | 0 | 1 | 0 | 430.24 | 0 | 0.622 | - |
| highland-coop | supplier | physical | True | 0.743 | 0 | - | 0 | 1 | 0 | 341.88 | 0 | 0.63 | - |
| terra-agri | supplier | physical | True | 0.847 | 0 | - | 0 | 1 | 0 | 209.35 | 0 | 0.77 | - |
| voltparts | supplier | physical | True | 0.759 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.64 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.622 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.831 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] exoplanet roundup: principal's interest in 'science' is 0.80; utility 0.62; recommended by a friend
- `buy` [report] fusion progress recap: best match for need 'need a good read on fusion progress recap (science)': fit 1.00, trust 0.66, list 3.13 vs limit 8.23
- `accept` mechanical keyboard: exploring 'electronics', which the principal never rated (picked by x_rank)
- `accept` [test] economics primer: exploring 'books', which the principal never rated
- `accept` earnings preview: free and matches need 'need a good read on earnings preview (markets)' (fit 0.99)
- `accept` earnings preview: principal's interest in 'markets' is 0.81; utility 0.63
- `accept` [report] notes on LLM inference costs: principal's interest in 'ai' is 0.85; utility 0.78; recommended by a friend; x_rank position 6
- `accept` [report] exoplanet roundup: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` [report] GPU market weekly: principal's interest in 'ai' is 0.85; utility 0.72; recommended by a friend
- `accept` rates outlook: principal's interest in 'markets' is 0.64; utility 0.61; recommended by a friend
- `accept` running shorts: exploring 'apparel', which the principal never rated
- `reject` [report] rates outlook: above the principal's price ceiling
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 1 agents interested in electronics, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
