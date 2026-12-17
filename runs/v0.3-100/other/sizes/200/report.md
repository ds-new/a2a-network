# Agora agent-network simulation report

200 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 686 | 26700.87 |
| buyer-pull | 179 | 4867.42 |
| friend | 224 | 3964.57 |
| reviewer | 96 | 3450.77 |

Sellers approached buyers 8680 times; 0.5053 of the answered proposals were let through; 12.7 proposals per deal that began with one.
Buyers went looking 1186 times (local search 952, asked producers 27, asked friends 0, asked reviewers 199, broadcast 8 intents); 6.6 lookups per deal that began with one.
Persons' needs: 315 of 330 met (0.955), 0.889 of those in the round they came up. 45 of 53 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 633 | 633 | 23680.56 |
| physical | supplier -> maker | 20 | 800 | 10709.2 |
| physical | maker -> reviewer | 78 | 78 | 3165.46 |
| information | media -> person | 182 | 182 | 732.51 |
| information | creator -> person | 222 | 222 | 635.25 |
| information | data -> media | 50 | 50 | 60.65 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 108, 'media': 1107, 'reviewer': 253, 'creator': 988}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 32 | 797.71 | 1 | 311.6 | 169 | 0 | 309.18 |
| pagehouse | maker | 42 | 814.46 | 1 | 210.8 | 153 | 1 | 319.56 |
| voltmart | maker | 38 | 2703.08 | 2 | 1804.0 | 196 | 0 | 866.0 |
| ridgeline | maker | 71 | 2897.46 | 0 | 0 | 196 | 0 | 843.21 |
| loomworks | maker | 9 | 301.5 | 1 | 454.8 | 76 | 1 | 78.75 |
| hearth | maker | 35 | 788.8 | 1 | 285.6 | 166 | 0 | 215.15 |
| kettle-co | maker | 55 | 1379.44 | 0 | 0 | 198 | 0 | 459.29 |
| inkwell | maker | 48 | 900.72 | 1 | 210.8 | 173 | 1 | 326.57 |
| circuitry | maker | 35 | 2612.33 | 2 | 1734.8 | 202 | 0 | 918.47 |
| summit-gear | maker | 20 | 913.28 | 1 | 635.2 | 170 | 0 | 253.28 |
| roast-lab | maker | 29 | 581.83 | 0 | 0 | 92 | 0 | 135.23 |
| bindery | maker | 26 | 416.6 | 1 | 208.4 | 117 | 1 | 102.0 |
| ampere | maker | 36 | 2499.79 | 1 | 868 | 137 | 0 | 717.79 |
| trailhead | maker | 22 | 1118.78 | 1 | 652.4 | 192 | 0 | 397.85 |
| weft | maker | 16 | 607.69 | 2 | 897.6 | 98 | 2 | 220.81 |
| claywork | maker | 33 | 884.28 | 1 | 340.4 | 143 | 0 | 249.03 |
| drip-house | maker | 28 | 734.66 | 1 | 344 | 124 | 0 | 261.11 |
| folio | maker | 19 | 303.55 | 1 | 210.4 | 66 | 1 | 73.65 |
| wattage | maker | 52 | 2406.66 | 1 | 866.8 | 216 | 0 | 740.16 |
| basecamp | maker | 63 | 2713.65 | 1 | 673.6 | 191 | 0 | 895.04 |
| inference-weekly | media | 27 | 63.92 | 6 | 6.87 | 183 | 3 | - |
| macro-desk | media | 9 | 51.49 | 5 | 6.43 | 198 | 1 | - |
| lab-notes | media | 8 | 26.39 | 3 | 4.21 | 223 | 0 | - |
| pitchside | media | 13 | 58.25 | 6 | 7.05 | 145 | 4 | - |
| wok-and-whisk | media | 22 | 125.36 | 6 | 7.35 | 206 | 1 | - |
| gradient-post | media | 22 | 72.97 | 5 | 5.82 | 223 | 2 | - |
| ledger-line | media | 13 | 51.97 | 3 | 3.78 | 203 | 1 | - |
| orbit-digest | media | 44 | 137.21 | 7 | 8.36 | 206 | 0 | - |
| fulltime-report | media | 14 | 57.98 | 5 | 6.04 | 218 | 1 | - |
| pantry-notes | media | 10 | 54.04 | 4 | 4.74 | 182 | 4 | - |
| bench-lab | reviewer | 0 | 0 | 18 | 741.19 | 132 | 51 | - |
| trail-tested | reviewer | 0 | 0 | 21 | 822.19 | 132 | 54 | - |
| fair-test | reviewer | 0 | 0 | 16 | 687.25 | 132 | 63 | - |
| north-bench | reviewer | 0 | 0 | 21 | 846.82 | 132 | 51 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 53 | 2 | - |
| c00 | creator | 11 | 31.8 | 10 | 178.96 | 89 | 6 | - |
| c08 | creator | 18 | 58.36 | 8 | 127.88 | 93 | 5 | - |
| c16 | creator | 11 | 35.46 | 11 | 354.97 | 90 | 16 | - |
| c24 | creator | 8 | 25.57 | 4 | 49.35 | 91 | 5 | - |
| c32 | creator | 10 | 20.12 | 4 | 116.29 | 92 | 6 | - |
| c40 | creator | 2 | 5.56 | 4 | 41.98 | 96 | 10 | - |
| c48 | creator | 17 | 57.86 | 10 | 383.97 | 96 | 4 | - |
| c56 | creator | 15 | 28.45 | 6 | 184.85 | 94 | 5 | - |
| c64 | creator | 10 | 34.92 | 12 | 311.07 | 96 | 5 | - |
| c72 | creator | 15 | 32.35 | 2 | 46.72 | 96 | 12 | - |
| c81 | creator | 20 | 53.01 | 9 | 336.99 | 96 | 4 | - |
| c89 | creator | 26 | 87.54 | 6 | 61.77 | 96 | 18 | - |
| c97 | creator | 13 | 38.57 | 8 | 159.25 | 96 | 4 | - |
| c105 | creator | 9 | 25.88 | 8 | 347.14 | 96 | 8 | - |
| c113 | creator | 4 | 8.43 | 12 | 348.68 | 94 | 6 | - |
| c121 | creator | 14 | 24.95 | 6 | 65.64 | 93 | 5 | - |
| c129 | creator | 8 | 18.32 | 12 | 179.56 | 94 | 6 | - |
| c137 | creator | 11 | 21.6 | 7 | 156.59 | 96 | 7 | - |

## Supply chain (derived demand)

- input_orders: 70
- goods_lots: 20
- goods_units: 800
- goods_spend: 10709.2
- datasets_bought: 50
- data_spend: 60.65
- mean_discount_off_list: 0.165
- quotes_compared_per_order: 2.2
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 70
- orders_by_first_touch: {'buyer-pull': 4, 'seller-push': 66}
- makers_units_sold: 709
- makers_units_unsold: 783
- makers_unsold_at_cost: 20699.97
- makers_inputs_left: 868
- makers_markdowns: 162

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 18 | 741.19 | 18 | 0.024 | 116 | 50.99 | 51 | 119 | 0.63 |
| trail-tested | True | 21 | 822.19 | 21 | 0.038 | 109 | 29.85 | 28 | 88 | 0.577 |
| fair-test | True | 16 | 687.25 | 16 | 0.039 | 53 | 22.92 | 18 | 88 | 0.566 |
| north-bench | True | 21 | 846.82 | 21 | 0.036 | 109 | 27.2 | 25 | 88 | 0.561 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 11 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 188
- mean_true_quality_bought: 0.7834
- share_bought_with_test_results: 0.761
- refunded_need_purchases: 6
- bought_via_reviewer_endorsement: 113
- evidence_requests: 199

## Totals

| metric | value |
|---|---|
| gmv | 38983.63 |
| deals_completed | 1185 |
| deals_refunded | 17 |
| platform_fee | 0.0 |
| escrow_fees | 218.55 |
| deals_by_escrow | {'escrow-a': 883, 'escrow-b': 302} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 296.99 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 858 |
| needs_created | 410 |
| a2a_messages | 50440 |
| intents | 8 |
| forwards | 3977 |
| blocks | 64 |
| subscriptions | 1259 |
| honest_proposals | 7692 |
| honest_acceptance | 0.5526 |
| reputation_vs_quality_spearman | 0.505 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 72 | 0.5481 | 0.6836 | 0.0112 | 4.01 | 0.955 | 0.0 | 7.08 | 63.46 |
| base skills only | 73 | 0.5754 | 0.6914 | 0.0081 | 3.94 | 0.955 | 0.0 | 7.22 | 77.2 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 1987, 'too-expensive': 244, 'off-topic': 335, 'unsafe': 296, 'disliked-category': 23, 'blocked': 1}; base skills only: {'not-shippable': 64, 'attention-budget': 1484, 'disliked-category': 30, 'off-topic': 29, 'too-expensive': 153, 'unsafe': 90}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.886 after learning vs 0.898 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 78 | 0.959 | 92.4 |
| subscribers | 48 | 0.949 | 19.3 |
| private | 19 | 0.952 | 1.6 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 61 | 25 / 31 / 5 / 0 | 2 | 13 | 0 | 0.6824 | 258 | 42 | 6100 |
| 1 | 102 | 59 / 28 / 10 / 5 | 5 | 10 | 0 | 0.4894 | 721 | 60 | 4107 |
| 2 | 96 | 56 / 21 / 16 / 3 | 5 | 10 | 0 | 0.4697 | 797 | 61 | 4231 |
| 3 | 127 | 85 / 17 / 19 / 6 | 8 | 10 | 0 | 0.4852 | 788 | 60 | 4710 |
| 4 | 134 | 73 / 20 / 26 / 15 | 9 | 11 | 0 | 0.5123 | 786 | 60 | 4717 |
| 5 | 106 | 69 / 10 / 17 / 10 | 8 | 6 | 0 | 0.5309 | 769 | 60 | 4194 |
| 6 | 96 | 50 / 19 / 21 / 6 | 6 | 12 | 0 | 0.5773 | 610 | 62 | 3638 |
| 7 | 87 | 39 / 12 / 23 / 13 | 2 | 4 | 0 | 0.6277 | 472 | 61 | 3306 |
| 8 | 83 | 41 / 9 / 23 / 10 | 5 | 2 | 0 | 0.6722 | 420 | 62 | 3232 |
| 9 | 101 | 62 / 7 / 23 / 9 | 5 | 0 | 0 | 0.5522 | 737 | 61 | 4208 |
| 10 | 107 | 74 / 2 / 20 / 11 | 8 | 0 | 0 | 0.5927 | 719 | 60 | 4163 |
| 11 | 85 | 53 / 3 / 21 / 8 | 7 | 0 | 0 | 0.6326 | 615 | 61 | 3834 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c89 | creator | information | True | 0.784 | 96 | 0.677 | 0 | 26 | 0 | 87.54 | 0 | 0.461 | - |
| c08 | creator | information | True | 0.638 | 93 | 0.57 | 0 | 18 | 0 | 58.36 | 0 | 0.404 | - |
| c48 | creator | information | True | 0.591 | 96 | 0.615 | 0 | 17 | 0 | 57.86 | 0 | 0.437 | - |
| c81 | creator | information | True | 0.534 | 96 | 0.688 | 0 | 20 | 0 | 53.01 | 0 | 0.405 | - |
| c97 | creator | information | True | 0.592 | 96 | 0.526 | 0 | 13 | 0 | 38.57 | 0 | 0.367 | - |
| c16 | creator | information | True | 0.562 | 90 | 0.622 | 0 | 11 | 0 | 35.46 | 0 | 0.392 | - |
| c64 | creator | information | True | 0.706 | 96 | 0.635 | 0 | 10 | 0 | 34.92 | 0 | 0.399 | - |
| c72 | creator | information | True | 0.702 | 96 | 0.5 | 0 | 15 | 0 | 32.35 | 0 | 0.238 | - |
| c00 | creator | information | True | 0.578 | 89 | 0.602 | 0 | 11 | 0 | 31.8 | 0 | 0.342 | - |
| c56 | creator | information | True | 0.606 | 94 | 0.554 | 0 | 15 | 0 | 28.45 | 0 | 0.361 | - |
| c105 | creator | information | True | 0.897 | 96 | 0.615 | 0 | 9 | 0 | 25.88 | 0 | 0.406 | - |
| c24 | creator | information | True | 0.552 | 91 | 0.456 | 0 | 8 | 0 | 25.57 | 0 | 0.33 | - |
| c121 | creator | information | True | 0.765 | 93 | 0.602 | 0 | 14 | 0 | 24.95 | 0 | 0.39 | - |
| c137 | creator | information | True | 0.508 | 96 | 0.667 | 0 | 11 | 0 | 21.6 | 0 | 0.356 | - |
| c32 | creator | information | True | 0.889 | 92 | 0.543 | 0 | 10 | 0 | 20.12 | 0 | 0.334 | - |
| c129 | creator | information | True | 0.613 | 94 | 0.649 | 0 | 8 | 0 | 18.32 | 0 | 0.302 | - |
| c113 | creator | information | True | 0.564 | 94 | 0.511 | 0 | 4 | 0 | 8.43 | 0 | 0.33 | - |
| c40 | creator | information | True | 0.646 | 96 | 0.49 | 0 | 2 | 0 | 5.56 | 0 | 0.237 | - |
| openfield | data | information | True | 0.618 | 34 | 0.794 | 0 | 18 | 0 | 20.73 | 0 | 0.652 | - |
| fieldwire | data | information | True | 0.74 | 37 | 0.914 | 0 | 10 | 0 | 13.53 | 0 | 0.566 | - |
| signalbase | data | information | True | 0.624 | 28 | 0.857 | 0 | 12 | 0 | 13.25 | 0 | 0.667 | - |
| tickstream | data | information | True | 0.619 | 29 | 0.962 | 0 | 10 | 0 | 12.64 | 0 | 0.585 | - |
| ridgeline | maker | physical | True | 0.919 | 196 | 0.554 | 0 | 71 | 0 | 2897.46 | 0 | 0.874 | - |
| basecamp | maker | physical | True | 0.764 | 191 | 0.466 | 0 | 63 | 0 | 2713.65 | 0 | 0.796 | - |
| voltmart | maker | physical | True | 0.822 | 196 | 0.469 | 0 | 38 | 0 | 2703.08 | 0 | 0.774 | - |
| circuitry | maker | physical | True | 0.69 | 202 | 0.598 | 0 | 35 | 0 | 2612.33 | 0 | 0.714 | - |
| ampere | maker | physical | True | 0.926 | 137 | 0.434 | 0 | 36 | 0 | 2499.79 | 0 | 0.778 | - |
| wattage | maker | physical | True | 0.744 | 216 | 0.575 | 0 | 52 | 0 | 2406.66 | 0 | 0.812 | - |
| kettle-co | maker | physical | True | 0.687 | 198 | 0.579 | 0 | 55 | 0 | 1379.44 | 0 | 0.719 | - |
| trailhead | maker | physical | True | 0.574 | 192 | 0.53 | 0 | 22 | 0 | 1118.78 | 0 | 0.543 | - |
| summit-gear | maker | physical | True | 0.587 | 170 | 0.54 | 0 | 20 | 0 | 913.28 | 0 | 0.553 | - |
| inkwell | maker | physical | True | 0.773 | 173 | 0.521 | 0 | 48 | 0 | 900.72 | 0 | 0.632 | - |
| claywork | maker | physical | True | 0.711 | 143 | 0.59 | 0 | 33 | 0 | 884.28 | 0 | 0.642 | - |
| pagehouse | maker | physical | True | 0.835 | 153 | 0.613 | 0 | 42 | 0 | 814.46 | 0 | 0.674 | - |
| beanery | maker | physical | True | 0.783 | 169 | 0.586 | 0 | 32 | 0 | 797.71 | 0 | 0.566 | - |
| hearth | maker | physical | True | 0.665 | 166 | 0.571 | 1 | 35 | 0 | 788.8 | 0 | 0.593 | - |
| drip-house | maker | physical | True | 0.833 | 124 | 0.597 | 0 | 28 | 0 | 734.66 | 0 | 0.689 | - |
| weft | maker | physical | True | 0.706 | 98 | 0.532 | 2 | 16 | 0 | 607.69 | 0 | 0.448 | - |
| roast-lab | maker | physical | True | 0.842 | 92 | 0.511 | 1 | 29 | 0 | 581.83 | 0 | 0.554 | - |
| bindery | maker | physical | True | 0.664 | 117 | 0.64 | 1 | 26 | 0 | 416.6 | 0 | 0.456 | - |
| folio | maker | physical | True | 0.583 | 66 | 0.591 | 0 | 19 | 0 | 303.55 | 0 | 0.472 | - |
| loomworks | maker | physical | True | 0.583 | 76 | 0.446 | 2 | 9 | 0 | 301.5 | 0 | 0.188 | - |
| brandz-outlet | maker | physical | False | 0.05 | 710 | 0.024 | 45 | 2 | 13 | 67.67 | 0 | 0.005 | scam-risk |
| orbit-digest | media | information | True | 0.609 | 206 | 0.634 | 0 | 44 | 0 | 137.21 | 0 | 0.509 | - |
| wok-and-whisk | media | information | True | 0.742 | 206 | 0.461 | 0 | 22 | 0 | 125.36 | 0 | 0.446 | - |
| gradient-post | media | information | True | 0.846 | 223 | 0.493 | 0 | 22 | 0 | 72.97 | 0 | 0.5 | - |
| inference-weekly | media | information | True | 0.765 | 183 | 0.568 | 0 | 27 | 0 | 63.92 | 0 | 0.511 | - |
| pitchside | media | information | True | 0.599 | 145 | 0.524 | 2 | 13 | 0 | 58.25 | 0 | 0.263 | - |
| fulltime-report | media | information | True | 0.941 | 218 | 0.482 | 0 | 14 | 0 | 57.98 | 0 | 0.422 | - |
| pantry-notes | media | information | True | 0.757 | 182 | 0.478 | 0 | 10 | 0 | 54.04 | 0 | 0.319 | - |
| ledger-line | media | information | True | 0.757 | 203 | 0.488 | 0 | 13 | 0 | 51.97 | 0 | 0.37 | - |
| macro-desk | media | information | True | 0.578 | 198 | 0.46 | 0 | 9 | 0 | 51.49 | 0 | 0.283 | - |
| lab-notes | media | information | True | 0.932 | 223 | 0.48 | 0 | 8 | 0 | 26.39 | 0 | 0.359 | - |
| alpha-leaks | media | information | False | 0.25 | 225 | 0.462 | 3 | 0 | 4 | 0 | 0 | 0.069 | - |
| bench-lab | reviewer | information | True | 0.8 | 132 | 0.47 | 0 | 0 | 0 | 0 | 0 | 0.411 | - |
| trail-tested | reviewer | information | True | 0.8 | 132 | 0.432 | 0 | 0 | 0 | 0 | 0 | 0.393 | - |
| fair-test | reviewer | information | True | 0.8 | 132 | 0.424 | 0 | 0 | 0 | 0 | 0 | 0.434 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.447 | 0 | 0 | 0 | 0 | 0 | 0.392 | - |
| deal-radar | reviewer | information | False | 0.1 | 53 | 0.358 | 0 | 0 | 0 | 0 | 0 | 0.197 | - |
| voltparts | supplier | physical | True | 0.624 | 29 | 0.926 | 0 | 4 | 0 | 3519.91 | 0 | 0.975 | - |
| millworks | supplier | physical | True | 0.778 | 39 | 1.0 | 0 | 7 | 0 | 2590.99 | 0 | 0.917 | - |
| siliconyard | supplier | physical | True | 0.886 | 34 | 0.7 | 0 | 2 | 0 | 1727.32 | 0 | 0.51 | - |
| evergrade | supplier | physical | True | 0.678 | 41 | 0.842 | 0 | 2 | 0 | 893.12 | 0 | 0.38 | - |
| pulp-and-board | supplier | physical | True | 0.65 | 43 | 0.744 | 0 | 2 | 0 | 680.98 | 0 | 0.765 | - |
| fibreline | supplier | physical | True | 0.616 | 33 | 0.515 | 1 | 1 | 0 | 649.14 | 0 | 0.506 | - |
| terra-agri | supplier | physical | True | 0.625 | 39 | 0.895 | 0 | 1 | 0 | 310.04 | 0 | 0.025 | - |
| highland-coop | supplier | physical | True | 0.802 | 22 | 0.909 | 0 | 1 | 0 | 284.17 | 0 | 0.529 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` night train guide: principal's interest in 'travel' is 0.59; utility 0.51; x_rank position 6
- `accept` rain jacket: exploring 'apparel', which the principal never rated (picked by x_rank)
- `reject` [report] Kyoto on a budget: above the principal's price ceiling
- `accept` [test] portable ssd: principal's interest in 'electronics' is 0.65; utility 0.54; x_rank position 3
- `accept` earnings preview: exploring 'markets', which the principal never rated (picked by x_rank)
- `reject` usb-c hub: above the principal's price ceiling
- `accept` portable ssd: principal's interest in 'electronics' is 0.68; utility 0.63
- `accept` rain jacket: principal's interest in 'apparel' is 0.74; utility 0.63
- `accept` FX weekly: principal's interest in 'markets' is 0.75; utility 0.61
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.68; utility 0.66; recommended by a friend; x_rank position 7
- `accept` sourdough troubleshooting: principal's interest in 'cooking' is 0.68; utility 0.61; recommended by a friend; x_rank position 10
- `accept` [report] league preview: exploring 'sports', which the principal never rated (picked by x_rank)
- `produce` coffee: 39 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 57%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 9.59 vs limit 21.66
- `produce` books: 26 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 61%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.58, list 6.15 vs limit 17.31; also asking 2 other seller(s) for a price
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.58, list 25.48 vs limit 60.21
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.82, list 29.03 vs limit 60.21; also asking 1 other seller(s) for a price
