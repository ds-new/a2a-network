# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 240 | 11795.09 |
| buyer-pull | 118 | 3651.23 |
| friend | 67 | 1311.02 |
| reviewer | 26 | 1032.03 |

Sellers approached buyers 4260 times; 0.3785 of the answered proposals were let through; 17.8 proposals per deal that began with one.
Buyers went looking 539 times (local search 439, asked producers 29, asked friends 0, asked reviewers 63, broadcast 8 intents); 4.6 lookups per deal that began with one.
Persons' needs: 109 of 118 met (0.924), 0.807 of those in the round they came up. 29 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 211 | 211 | 7354.15 |
| physical | supplier -> maker | 13 | 520 | 6906.0 |
| physical | maker -> reviewer | 88 | 88 | 3108.85 |
| information | media -> person | 67 | 67 | 291.41 |
| information | creator -> person | 35 | 35 | 84.26 |
| information | data -> media | 37 | 37 | 44.7 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 111, 'media': 353, 'reviewer': 217, 'creator': 173}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 21 | 460.26 | 1 | 267.6 | 82 | 1 | 136.86 |
| pagehouse | maker | 7 | 122.73 | 0 | 0 | 60 | 0 | 38.03 |
| voltmart | maker | 19 | 1321.66 | 1 | 1073.6 | 52 | 0 | 381.16 |
| ridgeline | maker | 39 | 1501.67 | 1 | 440.4 | 121 | 1 | 379.67 |
| loomworks | maker | 11 | 387.32 | 0 | 0 | 48 | 0 | 115.07 |
| hearth | maker | 36 | 915.85 | 1 | 272.8 | 105 | 0 | 296.0 |
| kettle-co | maker | 15 | 344.93 | 0 | 0 | 78 | 0 | 86.98 |
| inkwell | maker | 16 | 261.71 | 1 | 240 | 57 | 1 | 68.11 |
| circuitry | maker | 6 | 463.84 | 1 | 1066.8 | 27 | 0 | 167.5 |
| summit-gear | maker | 19 | 884.64 | 1 | 674 | 78 | 0 | 257.64 |
| roast-lab | maker | 8 | 162.49 | 0 | 0 | 75 | 0 | 39.29 |
| bindery | maker | 13 | 222.04 | 1 | 278.4 | 67 | 0 | 64.74 |
| ampere | maker | 18 | 1191.34 | 1 | 982.4 | 64 | 0 | 300.34 |
| trailhead | maker | 2 | 84.02 | 0 | 0 | 30 | 0 | 18.02 |
| weft | maker | 2 | 69.33 | 1 | 528 | 11 | 0 | 19.83 |
| claywork | maker | 11 | 311.72 | 1 | 392.8 | 65 | 0 | 99.97 |
| drip-house | maker | 19 | 482.19 | 1 | 340.4 | 79 | 1 | 131.84 |
| folio | maker | 15 | 272.38 | 0 | 0 | 65 | 0 | 90.88 |
| wattage | maker | 20 | 805.51 | 1 | 348.8 | 118 | 0 | 269.26 |
| inference-weekly | media | 9 | 33.06 | 6 | 7.29 | 92 | 3 | - |
| macro-desk | media | 10 | 38.9 | 4 | 4.9 | 102 | 6 | - |
| lab-notes | media | 1 | 3.62 | 1 | 1.16 | 89 | 0 | - |
| pitchside | media | 1 | 5.32 | 1 | 1.1 | 35 | 0 | - |
| wok-and-whisk | media | 4 | 15.37 | 3 | 3.8 | 70 | 2 | - |
| gradient-post | media | 7 | 31.98 | 6 | 7.2 | 79 | 2 | - |
| ledger-line | media | 5 | 24.67 | 2 | 2.45 | 106 | 2 | - |
| orbit-digest | media | 8 | 40.18 | 4 | 4.56 | 78 | 1 | - |
| fulltime-report | media | 15 | 55.13 | 6 | 7.48 | 90 | 3 | - |
| pantry-notes | media | 7 | 31.37 | 4 | 4.76 | 68 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 21 | 778.82 | 129 | 46 | - |
| trail-tested | reviewer | 0 | 0 | 22 | 739.99 | 130 | 48 | - |
| fair-test | reviewer | 0 | 0 | 21 | 766.48 | 132 | 42 | - |
| north-bench | reviewer | 0 | 0 | 22 | 755.55 | 126 | 47 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 10 | 2 | - |
| c00 | creator | 4 | 12.05 | 6 | 123.61 | 65 | 9 | - |
| c08 | creator | 15 | 23.81 | 9 | 316.82 | 77 | 8 | - |
| c15 | creator | 3 | 9.21 | 5 | 147.68 | 71 | 3 | - |
| c23 | creator | 3 | 8.71 | 4 | 10.08 | 73 | 2 | - |
| c31 | creator | 6 | 16.05 | 6 | 168.06 | 34 | 9 | - |
| c38 | creator | 4 | 11.37 | 9 | 178.36 | 83 | 11 | - |

## Supply chain (derived demand)

- input_orders: 50
- goods_lots: 13
- goods_units: 520
- goods_spend: 6906.0
- datasets_bought: 37
- data_spend: 44.7
- mean_discount_off_list: 0.1774
- quotes_compared_per_order: 1.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 51
- orders_by_first_touch: {'seller-push': 49, 'buyer-pull': 1}
- makers_units_sold: 297
- makers_units_unsold: 797
- makers_unsold_at_cost: 20507.8
- makers_inputs_left: 866
- makers_markdowns: 245

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 21 | 778.82 | 21 | 0.037 | 58 | 21.7 | 20 | 34 | 0.644 |
| trail-tested | True | 22 | 739.99 | 22 | 0.029 | 48 | 7.47 | 7 | 23 | 0.572 |
| fair-test | True | 21 | 766.48 | 21 | 0.028 | 10 | 3.91 | 4 | 23 | 0.574 |
| north-bench | True | 22 | 755.55 | 22 | 0.039 | 10 | 2.97 | 3 | 23 | 0.545 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.099 |

- persons_goods_bought_for_needs: 60
- mean_true_quality_bought: 0.8195
- share_bought_with_test_results: 0.667
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 33
- evidence_requests: 63

## Totals

| metric | value |
|---|---|
| gmv | 17789.37 |
| deals_completed | 451 |
| deals_refunded | 20 |
| platform_fee | 0.0 |
| escrow_fees | 97.8 |
| deals_by_escrow | {'escrow-a': 329, 'escrow-b': 122} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 81.65 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 773 |
| needs_created | 140 |
| a2a_messages | 20629 |
| intents | 8 |
| forwards | 1301 |
| blocks | 77 |
| subscriptions | 335 |
| honest_proposals | 3422 |
| honest_acceptance | 0.4535 |
| reputation_vs_quality_spearman | 0.3 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.5675 | 0.6966 | 0.0043 | 4.2 | 0.897 | 0.0 | 7.43 | 87.1 |
| base skills only | 23 | 0.5638 | 0.681 | 0.025 | 3.62 | 0.95 | 0.0 | 6.17 | 74.07 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 2, 'off-topic': 95, 'too-expensive': 61, 'unsafe': 112, 'attention-budget': 1043, 'blocked': 5}; base skills only: {'off-topic': 18, 'too-expensive': 83, 'not-shippable': 7, 'attention-budget': 659, 'disliked-category': 7, 'unsafe': 38, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.901 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.933 | 130.0 |
| subscribers | 19 | 0.913 | 33.1 |
| private | 5 | 0.917 | 7.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 28 | 5 / 20 / 3 / 0 | 0 | 13 | 0 | 0.875 | 40 | 48 | 2408 |
| 1 | 28 | 18 / 5 / 5 / 0 | 4 | 5 | 0 | 0.3942 | 411 | 60 | 1833 |
| 2 | 58 | 38 / 15 / 4 / 1 | 8 | 12 | 0 | 0.3926 | 377 | 60 | 2088 |
| 3 | 49 | 24 / 19 / 4 / 2 | 3 | 12 | 0 | 0.3954 | 349 | 60 | 1909 |
| 4 | 51 | 24 / 19 / 8 / 0 | 5 | 12 | 0 | 0.3868 | 380 | 64 | 1974 |
| 5 | 36 | 20 / 9 / 6 / 1 | 4 | 8 | 0 | 0.3873 | 377 | 61 | 1750 |
| 6 | 33 | 14 / 12 / 4 / 3 | 8 | 12 | 0 | 0.6959 | 148 | 60 | 1204 |
| 7 | 29 | 7 / 12 / 4 / 6 | 3 | 11 | 0 | 0.6952 | 105 | 61 | 1058 |
| 8 | 17 | 8 / 1 / 4 / 4 | 5 | 0 | 0 | 0.7262 | 84 | 62 | 881 |
| 9 | 38 | 26 / 0 / 9 / 3 | 2 | 0 | 1 | 0.4506 | 395 | 60 | 1793 |
| 10 | 48 | 30 / 6 / 9 / 3 | 4 | 3 | 0 | 0.4602 | 390 | 60 | 1961 |
| 11 | 36 | 26 / 0 / 7 / 3 | 4 | 0 | 0 | 0.4959 | 366 | 60 | 1770 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.793 | 77 | 0.506 | 0 | 15 | 0 | 23.81 | 0 | 0.592 | - |
| c31 | creator | information | True | 0.631 | 34 | 0.735 | 0 | 6 | 0 | 16.05 | 0 | 0.411 | - |
| c00 | creator | information | True | 0.707 | 65 | 0.385 | 0 | 4 | 0 | 12.05 | 0 | 0.376 | - |
| c38 | creator | information | True | 0.893 | 83 | 0.506 | 0 | 4 | 0 | 11.37 | 0 | 0.45 | - |
| c15 | creator | information | True | 0.655 | 71 | 0.268 | 3 | 3 | 0 | 9.21 | 0 | 0.335 | - |
| c23 | creator | information | True | 0.79 | 73 | 0.315 | 0 | 3 | 0 | 8.71 | 0 | 0.207 | - |
| openfield | data | information | True | 0.877 | 34 | 0.912 | 0 | 17 | 0 | 20.14 | 0 | 0.785 | - |
| tickstream | data | information | True | 0.775 | 33 | 0.909 | 0 | 9 | 0 | 10.63 | 0 | 0.628 | - |
| signalbase | data | information | True | 0.642 | 30 | 0.8 | 0 | 6 | 0 | 7.02 | 0 | 0.497 | - |
| fieldwire | data | information | True | 0.886 | 27 | 0.963 | 0 | 5 | 0 | 6.54 | 0 | 0.569 | - |
| ridgeline | maker | physical | True | 0.894 | 121 | 0.43 | 2 | 39 | 0 | 1501.67 | 0 | 0.904 | - |
| voltmart | maker | physical | True | 0.928 | 52 | 0.5 | 1 | 19 | 0 | 1321.66 | 0 | 0.774 | - |
| ampere | maker | physical | True | 0.857 | 64 | 0.531 | 1 | 18 | 0 | 1191.34 | 0 | 0.81 | - |
| hearth | maker | physical | True | 0.791 | 105 | 0.581 | 0 | 36 | 0 | 915.85 | 0 | 0.802 | - |
| summit-gear | maker | physical | True | 0.657 | 78 | 0.474 | 1 | 19 | 0 | 884.64 | 0 | 0.707 | - |
| wattage | maker | physical | True | 0.606 | 118 | 0.39 | 3 | 20 | 0 | 805.51 | 0 | 0.645 | - |
| drip-house | maker | physical | True | 0.593 | 79 | 0.38 | 0 | 19 | 0 | 482.19 | 0 | 0.618 | - |
| circuitry | maker | physical | True | 0.688 | 27 | 0.519 | 0 | 6 | 0 | 463.84 | 0 | 0.572 | - |
| beanery | maker | physical | True | 0.827 | 82 | 0.573 | 0 | 21 | 0 | 460.26 | 0 | 0.657 | - |
| loomworks | maker | physical | True | 0.693 | 48 | 0.457 | 0 | 11 | 0 | 387.32 | 0 | 0.491 | - |
| kettle-co | maker | physical | True | 0.751 | 78 | 0.308 | 3 | 15 | 0 | 344.93 | 0 | 0.43 | - |
| claywork | maker | physical | True | 0.578 | 65 | 0.385 | 2 | 11 | 0 | 311.72 | 0 | 0.385 | - |
| folio | maker | physical | True | 0.609 | 65 | 0.385 | 1 | 15 | 0 | 272.38 | 0 | 0.333 | - |
| inkwell | maker | physical | True | 0.813 | 57 | 0.193 | 4 | 16 | 0 | 261.71 | 0 | 0.538 | - |
| bindery | maker | physical | True | 0.616 | 67 | 0.284 | 1 | 13 | 0 | 222.04 | 0 | 0.528 | - |
| roast-lab | maker | physical | True | 0.832 | 75 | 0.213 | 4 | 8 | 0 | 162.49 | 0 | 0.271 | - |
| pagehouse | maker | physical | True | 0.633 | 60 | 0.117 | 4 | 7 | 0 | 122.73 | 0 | 0.293 | - |
| trailhead | maker | physical | True | 0.687 | 30 | 0.133 | 1 | 2 | 0 | 84.02 | 0 | 0.098 | - |
| weft | maker | physical | True | 0.714 | 11 | 0.182 | 0 | 2 | 0 | 69.33 | 0 | 0.458 | - |
| brandz-outlet | maker | physical | False | 0.05 | 716 | 0.032 | 35 | 2 | 17 | 67.67 | 0 | 0.004 | scam-risk |
| fulltime-report | media | information | True | 0.553 | 90 | 0.567 | 0 | 15 | 0 | 55.13 | 0 | 0.49 | - |
| orbit-digest | media | information | True | 0.751 | 78 | 0.385 | 2 | 8 | 0 | 40.18 | 0 | 0.319 | - |
| macro-desk | media | information | True | 0.838 | 102 | 0.324 | 1 | 10 | 0 | 38.9 | 0 | 0.514 | - |
| inference-weekly | media | information | True | 0.782 | 92 | 0.315 | 0 | 9 | 0 | 33.06 | 0 | 0.358 | - |
| gradient-post | media | information | True | 0.812 | 79 | 0.278 | 2 | 7 | 0 | 31.98 | 0 | 0.211 | - |
| pantry-notes | media | information | True | 0.847 | 68 | 0.5 | 1 | 7 | 0 | 31.37 | 0 | 0.311 | - |
| ledger-line | media | information | True | 0.941 | 106 | 0.377 | 1 | 5 | 0 | 24.67 | 0 | 0.392 | - |
| wok-and-whisk | media | information | True | 0.634 | 70 | 0.529 | 0 | 4 | 0 | 15.37 | 0 | 0.312 | - |
| pitchside | media | information | True | 0.64 | 35 | 0.486 | 0 | 1 | 0 | 5.32 | 0 | 0.129 | - |
| lab-notes | media | information | True | 0.776 | 89 | 0.281 | 2 | 1 | 0 | 3.62 | 0 | 0.182 | - |
| alpha-leaks | media | information | False | 0.25 | 112 | 0.312 | 2 | 0 | 3 | 0 | 0 | 0.11 | - |
| bench-lab | reviewer | information | True | 0.8 | 129 | 0.45 | 0 | 0 | 0 | 0 | 0 | 0.514 | - |
| trail-tested | reviewer | information | True | 0.8 | 130 | 0.362 | 0 | 0 | 0 | 0 | 0 | 0.543 | - |
| fair-test | reviewer | information | True | 0.8 | 132 | 0.424 | 0 | 0 | 0 | 0 | 0 | 0.553 | - |
| north-bench | reviewer | information | True | 0.8 | 126 | 0.429 | 0 | 0 | 0 | 0 | 0 | 0.575 | - |
| deal-radar | reviewer | information | False | 0.1 | 10 | 0.2 | 0 | 0 | 0 | 0 | 0 | 0.217 | - |
| evergrade | supplier | physical | True | 0.682 | 41 | 0.854 | 0 | 4 | 0 | 3154.55 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.759 | 36 | 1.0 | 0 | 2 | 0 | 1408.53 | 0 | 0.805 | - |
| highland-coop | supplier | physical | True | 0.743 | 42 | 0.786 | 0 | 3 | 0 | 876.4 | 0 | 0.829 | - |
| fibreline | supplier | physical | True | 0.64 | 26 | 0.923 | 0 | 1 | 0 | 525.36 | 0 | 0.488 | - |
| millworks | supplier | physical | True | 0.673 | 29 | 0.931 | 0 | 2 | 0 | 515.81 | 0 | 0.741 | - |
| pulp-and-board | supplier | physical | True | 0.622 | 39 | 0.641 | 0 | 1 | 0 | 390.84 | 0 | 0.103 | - |
| terra-agri | supplier | physical | True | 0.847 | 44 | 0.773 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.831 | 30 | 0.633 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] CRISPR explainer: principal's interest in 'science' is 0.63; utility 0.55; recommended by a friend
- `accept` [report] exoplanet roundup: principal's interest in 'science' is 0.63; utility 0.52
- `accept` battery chemistry: principal's interest in 'science' is 0.63; utility 0.51
- `reject` [report] rates outlook: relevant, but attention for this tick is used up
- `reject` [report] commodities note: relevant, but attention for this tick is used up
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` ceramic mug set: relevant, but attention for this tick is used up
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` spice blending: relevant, but attention for this tick is used up
- `accept` [test] wireless earbuds: principal's interest in 'electronics' is 0.64; utility 0.56; recommended by a friend
- `accept` [report] rates outlook: principal's interest in 'markets' is 0.62; utility 0.37
- `accept` training science: exploring 'sports', which the principal never rated
- `produce` coffee: 10 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 56%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.75, list 7.76 vs limit 19.16
- `produce` books: 7 agents interested in books, 7 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 6 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 47%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.80, list 33.04 vs limit 61.41
