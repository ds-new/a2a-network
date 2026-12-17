# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 285 | 14136.01 |
| buyer-pull | 128 | 4473.64 |
| friend | 54 | 1132.3 |
| reviewer | 36 | 1084.47 |

Sellers approached buyers 4280 times; 0.402 of the answered proposals were let through; 15.0 proposals per deal that began with one.
Buyers went looking 549 times (local search 438, asked producers 30, asked friends 0, asked reviewers 73, broadcast 8 intents); 4.3 lookups per deal that began with one.
Persons' needs: 118 of 128 met (0.922), 0.831 of those in the round they came up. 27 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 273 | 273 | 9638.15 |
| physical | supplier -> maker | 13 | 520 | 7450.8 |
| physical | maker -> reviewer | 94 | 94 | 3361.44 |
| information | media -> person | 50 | 50 | 236.29 |
| information | creator -> person | 34 | 34 | 91.2 |
| information | data -> media | 39 | 39 | 48.54 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 117, 'media': 278, 'reviewer': 242, 'creator': 175}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 87.99 | 0 | 0 | 24 | 0 | 26.39 |
| pagehouse | maker | 26 | 398.65 | 1 | 219.6 | 70 | 1 | 84.05 |
| voltmart | maker | 8 | 563.39 | 2 | 2268.0 | 57 | 0 | 167.39 |
| ridgeline | maker | 36 | 1546.63 | 0 | 0 | 125 | 0 | 548.38 |
| loomworks | maker | 27 | 897.41 | 1 | 561.6 | 85 | 0 | 229.16 |
| hearth | maker | 29 | 691.01 | 1 | 393.2 | 91 | 0 | 171.26 |
| kettle-co | maker | 40 | 1127.76 | 2 | 780.4 | 83 | 1 | 410.68 |
| inkwell | maker | 7 | 113.79 | 0 | 0 | 54 | 0 | 29.09 |
| circuitry | maker | 10 | 707.04 | 0 | 0 | 84 | 0 | 212.04 |
| summit-gear | maker | 24 | 1312.94 | 1 | 633.6 | 65 | 0 | 520.94 |
| roast-lab | maker | 10 | 229.62 | 1 | 324.8 | 29 | 0 | 75.62 |
| bindery | maker | 13 | 208.53 | 0 | 0 | 34 | 0 | 51.23 |
| ampere | maker | 7 | 498.41 | 0 | 0 | 80 | 0 | 151.91 |
| trailhead | maker | 30 | 1369.63 | 1 | 617.2 | 85 | 0 | 387.34 |
| weft | maker | 13 | 454.93 | 0 | 0 | 78 | 0 | 133.18 |
| claywork | maker | 16 | 444.01 | 1 | 405.2 | 82 | 0 | 136.01 |
| drip-house | maker | 27 | 654.96 | 1 | 337.2 | 70 | 0 | 166.01 |
| folio | maker | 17 | 269.96 | 0 | 0 | 69 | 0 | 64.26 |
| wattage | maker | 21 | 1180.03 | 1 | 910 | 92 | 1 | 322.03 |
| inference-weekly | media | 1 | 5.78 | 3 | 3.92 | 36 | 1 | - |
| macro-desk | media | 2 | 4.81 | 1 | 1.26 | 73 | 0 | - |
| lab-notes | media | 6 | 31.31 | 6 | 7.35 | 64 | 2 | - |
| pitchside | media | 8 | 28.98 | 5 | 5.39 | 79 | 4 | - |
| wok-and-whisk | media | 2 | 10.8 | 4 | 5.83 | 70 | 1 | - |
| gradient-post | media | 4 | 13.54 | 2 | 2.43 | 86 | 0 | - |
| ledger-line | media | 1 | 5.27 | 2 | 2.52 | 101 | 2 | - |
| orbit-digest | media | 3 | 16.64 | 4 | 4.86 | 60 | 0 | - |
| fulltime-report | media | 17 | 85.16 | 7 | 7.92 | 111 | 4 | - |
| pantry-notes | media | 6 | 27.59 | 5 | 7.06 | 78 | 1 | - |
| bench-lab | reviewer | 0 | 0 | 22 | 781.64 | 130 | 48 | - |
| trail-tested | reviewer | 0 | 0 | 24 | 878.32 | 121 | 44 | - |
| fair-test | reviewer | 0 | 0 | 22 | 777.29 | 120 | 43 | - |
| north-bench | reviewer | 0 | 0 | 24 | 856.18 | 132 | 46 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 19 | 2 | - |
| c00 | creator | 2 | 3.68 | 9 | 221.0 | 66 | 2 | - |
| c08 | creator | 17 | 52.41 | 13 | 308.97 | 76 | 10 | - |
| c15 | creator | 6 | 9.06 | 11 | 318.13 | 72 | 4 | - |
| c23 | creator | 5 | 11.35 | 2 | 38.73 | 79 | 16 | - |
| c31 | creator | 2 | 4.27 | 13 | 315.72 | 72 | 7 | - |
| c38 | creator | 2 | 6.16 | 8 | 270.07 | 42 | 5 | - |

## Supply chain (derived demand)

- input_orders: 52
- goods_lots: 13
- goods_units: 520
- goods_spend: 7450.8
- datasets_bought: 39
- data_spend: 48.54
- mean_discount_off_list: 0.1793
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 52
- orders_by_first_touch: {'seller-push': 51, 'buyer-pull': 1}
- makers_units_sold: 365
- makers_units_unsold: 736
- makers_unsold_at_cost: 19818.95
- makers_inputs_left: 859
- makers_markdowns: 193

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 22 | 781.64 | 22 | 0.042 | 46 | 16.27 | 15 | 41 | 0.663 |
| trail-tested | True | 24 | 878.32 | 24 | 0.033 | 52 | 31.5 | 17 | 30 | 0.616 |
| fair-test | True | 22 | 777.29 | 22 | 0.049 | 17 | 2.23 | 4 | 30 | 0.609 |
| north-bench | True | 24 | 856.18 | 24 | 0.051 | 31 | 12.04 | 12 | 30 | 0.595 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 67
- mean_true_quality_bought: 0.7941
- share_bought_with_test_results: 0.776
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 41
- evidence_requests: 73

## Totals

| metric | value |
|---|---|
| gmv | 20826.42 |
| deals_completed | 503 |
| deals_refunded | 13 |
| platform_fee | 0.0 |
| escrow_fees | 112.75 |
| deals_by_escrow | {'escrow-a': 402, 'escrow-b': 101} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 110.82 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 741 |
| needs_created | 150 |
| a2a_messages | 21777 |
| intents | 8 |
| forwards | 1268 |
| blocks | 76 |
| subscriptions | 386 |
| honest_proposals | 3452 |
| honest_acceptance | 0.4871 |
| reputation_vs_quality_spearman | 0.239 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6048 | 0.7089 | 0.0133 | 4.34 | 0.917 | 0.0 | 8.17 | 112.58 |
| base skills only | 23 | 0.591 | 0.6911 | 0.0139 | 3.66 | 0.926 | 0.0 | 7.35 | 92.47 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'attention-budget': 1082, 'off-topic': 67, 'unsafe': 128, 'too-expensive': 76, 'blocked': 7}; base skills only: {'off-topic': 23, 'attention-budget': 599, 'disliked-category': 23, 'too-expensive': 28, 'unsafe': 49, 'blocked': 5}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.903 after learning vs 0.89 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.935 | 128.0 |
| subscribers | 19 | 0.927 | 37.3 |
| private | 5 | 0.818 | 10.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 29 | 12 / 15 / 2 / 0 | 2 | 9 | 0 | 0.7742 | 62 | 57 | 2548 |
| 1 | 52 | 24 / 20 / 6 / 2 | 4 | 11 | 0 | 0.4141 | 384 | 60 | 2060 |
| 2 | 54 | 29 / 17 / 5 / 3 | 5 | 11 | 0 | 0.4035 | 399 | 60 | 2086 |
| 3 | 54 | 30 / 15 / 6 / 3 | 5 | 12 | 0 | 0.4097 | 371 | 63 | 2080 |
| 4 | 51 | 27 / 13 / 5 / 6 | 4 | 11 | 0 | 0.4238 | 361 | 62 | 2000 |
| 5 | 47 | 29 / 13 / 3 / 2 | 6 | 12 | 0 | 0.4716 | 353 | 62 | 1895 |
| 6 | 39 | 16 / 14 / 7 / 2 | 6 | 12 | 0 | 0.719 | 153 | 60 | 1295 |
| 7 | 31 | 17 / 10 / 1 / 3 | 7 | 10 | 0 | 0.7986 | 140 | 60 | 1272 |
| 8 | 26 | 10 / 8 / 5 / 3 | 3 | 5 | 0 | 0.7317 | 83 | 61 | 975 |
| 9 | 42 | 35 / 1 / 0 / 6 | 0 | 0 | 0 | 0.4819 | 389 | 60 | 1931 |
| 10 | 40 | 27 / 2 / 8 / 3 | 3 | 1 | 0 | 0.448 | 407 | 60 | 1848 |
| 11 | 38 | 29 / 0 / 6 / 3 | 7 | 0 | 0 | 0.5436 | 350 | 60 | 1787 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.592 | 76 | 0.5 | 0 | 17 | 0 | 52.41 | 0 | 0.564 | - |
| c23 | creator | information | True | 0.878 | 79 | 0.392 | 0 | 5 | 0 | 11.35 | 0 | 0.355 | - |
| c15 | creator | information | True | 0.882 | 72 | 0.556 | 0 | 6 | 0 | 9.06 | 0 | 0.493 | - |
| c38 | creator | information | True | 0.793 | 42 | 0.381 | 0 | 2 | 0 | 6.16 | 0 | 0.363 | - |
| c31 | creator | information | True | 0.835 | 72 | 0.542 | 0 | 2 | 0 | 4.27 | 0 | 0.467 | - |
| c00 | creator | information | True | 0.693 | 66 | 0.167 | 3 | 2 | 0 | 3.68 | 0 | 0.323 | - |
| openfield | data | information | True | 0.66 | 29 | 0.862 | 0 | 15 | 0 | 17.85 | 0 | 0.694 | - |
| fieldwire | data | information | True | 0.901 | 38 | 0.842 | 0 | 8 | 0 | 10.47 | 0 | 0.501 | - |
| tickstream | data | information | True | 0.858 | 31 | 0.968 | 0 | 8 | 0 | 9.98 | 0 | 0.539 | - |
| signalbase | data | information | True | 0.895 | 33 | 0.909 | 0 | 8 | 0 | 9.85 | 0 | 0.684 | - |
| ridgeline | maker | physical | True | 0.645 | 125 | 0.667 | 0 | 36 | 0 | 1546.63 | 0 | 0.775 | - |
| trailhead | maker | physical | True | 0.86 | 85 | 0.659 | 0 | 30 | 0 | 1369.63 | 0 | 0.897 | - |
| summit-gear | maker | physical | True | 0.823 | 65 | 0.615 | 0 | 24 | 0 | 1312.94 | 0 | 0.816 | - |
| wattage | maker | physical | True | 0.757 | 92 | 0.304 | 0 | 21 | 0 | 1180.03 | 0 | 0.795 | - |
| kettle-co | maker | physical | True | 0.749 | 83 | 0.566 | 0 | 40 | 0 | 1127.76 | 0 | 0.869 | - |
| loomworks | maker | physical | True | 0.856 | 85 | 0.53 | 0 | 27 | 0 | 897.41 | 0 | 0.659 | - |
| circuitry | maker | physical | True | 0.794 | 84 | 0.298 | 2 | 10 | 0 | 707.04 | 0 | 0.465 | - |
| hearth | maker | physical | True | 0.907 | 91 | 0.418 | 3 | 29 | 0 | 691.01 | 0 | 0.723 | - |
| drip-house | maker | physical | True | 0.793 | 70 | 0.543 | 1 | 27 | 0 | 654.96 | 0 | 0.714 | - |
| voltmart | maker | physical | True | 0.572 | 57 | 0.389 | 1 | 8 | 0 | 563.39 | 0 | 0.658 | - |
| ampere | maker | physical | True | 0.844 | 80 | 0.177 | 5 | 7 | 0 | 498.41 | 0 | 0.346 | - |
| weft | maker | physical | True | 0.903 | 78 | 0.39 | 1 | 13 | 0 | 454.93 | 0 | 0.503 | - |
| claywork | maker | physical | True | 0.944 | 82 | 0.598 | 0 | 16 | 0 | 444.01 | 0 | 0.688 | - |
| pagehouse | maker | physical | True | 0.687 | 70 | 0.643 | 0 | 26 | 0 | 398.65 | 0 | 0.708 | - |
| folio | maker | physical | True | 0.68 | 69 | 0.449 | 0 | 17 | 0 | 269.96 | 0 | 0.608 | - |
| roast-lab | maker | physical | True | 0.948 | 29 | 0.429 | 0 | 10 | 0 | 229.62 | 0 | 0.43 | - |
| bindery | maker | physical | True | 0.93 | 34 | 0.5 | 1 | 13 | 0 | 208.53 | 0 | 0.428 | - |
| inkwell | maker | physical | True | 0.856 | 54 | 0.241 | 2 | 7 | 0 | 113.79 | 0 | 0.203 | - |
| beanery | maker | physical | True | 0.585 | 24 | 0.375 | 1 | 4 | 0 | 87.99 | 0 | 0.133 | - |
| brandz-outlet | maker | physical | False | 0.05 | 725 | 0.026 | 28 | 2 | 12 | 67.67 | 0 | 0.007 | scam-risk |
| fulltime-report | media | information | True | 0.619 | 111 | 0.423 | 0 | 17 | 0 | 85.16 | 0 | 0.427 | - |
| lab-notes | media | information | True | 0.937 | 64 | 0.344 | 0 | 6 | 0 | 31.31 | 0 | 0.299 | - |
| pitchside | media | information | True | 0.742 | 79 | 0.405 | 0 | 8 | 0 | 28.98 | 0 | 0.341 | - |
| pantry-notes | media | information | True | 0.615 | 78 | 0.295 | 3 | 6 | 0 | 27.59 | 0 | 0.298 | - |
| orbit-digest | media | information | True | 0.69 | 60 | 0.25 | 4 | 3 | 0 | 16.64 | 0 | 0.175 | - |
| gradient-post | media | information | True | 0.785 | 86 | 0.43 | 0 | 4 | 0 | 13.54 | 0 | 0.244 | - |
| wok-and-whisk | media | information | True | 0.828 | 70 | 0.309 | 0 | 2 | 0 | 10.8 | 0 | 0.38 | - |
| inference-weekly | media | information | True | 0.793 | 36 | 0.306 | 3 | 1 | 0 | 5.78 | 0 | 0.137 | - |
| ledger-line | media | information | True | 0.859 | 101 | 0.337 | 4 | 1 | 0 | 5.27 | 0 | 0.258 | - |
| macro-desk | media | information | True | 0.73 | 73 | 0.301 | 1 | 2 | 0 | 4.81 | 0 | 0.258 | - |
| alpha-leaks | media | information | False | 0.25 | 84 | 0.167 | 6 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 130 | 0.485 | 0 | 0 | 0 | 0 | 0 | 0.533 | - |
| trail-tested | reviewer | information | True | 0.8 | 121 | 0.463 | 0 | 0 | 0 | 0 | 0 | 0.549 | - |
| fair-test | reviewer | information | True | 0.8 | 120 | 0.425 | 0 | 0 | 0 | 0 | 0 | 0.555 | - |
| north-bench | reviewer | information | True | 0.8 | 132 | 0.508 | 0 | 0 | 0 | 0 | 0 | 0.569 | - |
| deal-radar | reviewer | information | False | 0.1 | 19 | 0.263 | 0 | 0 | 0 | 0 | 0 | 0.22 | - |
| voltparts | supplier | physical | True | 0.614 | 34 | 0.941 | 0 | 2 | 0 | 1948.61 | 0 | 0.939 | - |
| terra-agri | supplier | physical | True | 0.903 | 50 | 0.98 | 0 | 3 | 0 | 1234.99 | 0 | 0.908 | - |
| evergrade | supplier | physical | True | 0.655 | 42 | 0.833 | 0 | 1 | 0 | 1213.5 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.777 | 44 | 0.818 | 0 | 3 | 0 | 994.6 | 0 | 0.989 | - |
| millworks | supplier | physical | True | 0.628 | 28 | 1.0 | 0 | 1 | 0 | 630.43 | 0 | 0.765 | - |
| siliconyard | supplier | physical | True | 0.854 | 32 | 0.531 | 0 | 1 | 0 | 614.11 | 0 | 0.87 | - |
| fibreline | supplier | physical | True | 0.871 | 28 | 0.643 | 0 | 1 | 0 | 558.79 | 0 | 0.0 | - |
| pulp-and-board | supplier | physical | True | 0.636 | 38 | 0.763 | 0 | 1 | 0 | 218.5 | 0 | 0.7 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [report] transfer rumours: relevant, but attention for this tick is used up
- `reject` cold brew concentrate: does not match what the principal likes
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` ceramic mug set: principal's interest in 'home' is 0.80; utility 0.73
- `reject` FX weekly: relevant, but attention for this tick is used up
- `reject` [test] usb-c hub: relevant, but attention for this tick is used up
- `reject` sourdough troubleshooting: relevant, but attention for this tick is used up
- `reject` [report] transfer rumours: relevant, but attention for this tick is used up
- `block` did:key:z6MkuQtCBtyG2mPpNUncGHGDiinoXJcy1PYdotPuvNFL2Kff: only 18% of 9 proposals were worth the principal's attention
- `accept` [report] spice blending: principal's interest in 'cooking' is 0.82; utility 0.81; recommended by a friend
- `accept` linen sheets: principal's interest in 'home' is 0.65; utility 0.62
- `accept` linen sheets: principal's interest in 'home' is 0.65; utility 0.61
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 11 agents interested in books, 4 not reached yet, 0 open intents, acceptance so far 62%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.67, list 6.58 vs limit 14.0
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.65, list 32.26 vs limit 59.26
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.69, list 37.53 vs limit 59.26
