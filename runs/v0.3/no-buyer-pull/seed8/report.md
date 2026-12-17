# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 118 | 2747.29 |
| buyer-pull | 0 | 0 |
| friend | 18 | 369.8 |
| reviewer | 0 | 0 |

Sellers approached buyers 1536 times; 0.4534 of the answered proposals were let through; 13.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 35 of 66 met (0.53), 0.429 of those in the round they came up. 9 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 93 | 93 | 2717.13 |
| physical | supplier -> maker | 1 | 40 | 296.8 |
| information | media -> person | 16 | 16 | 58.84 |
| information | creator -> person | 12 | 12 | 27.0 |
| information | data -> media | 14 | 14 | 17.32 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 200, 'reviewer': 0, 'creator': 80}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 16 | 329.89 | 1 | 296.8 | 64 | 0 | 83.49 |
| pagehouse | maker | 5 | 85.1 | 0 | 0 | 15 | 0 | 24.6 |
| voltmart | maker | 1 | 74.37 | 0 | 0 | 16 | 0 | 24.87 |
| ridgeline | maker | 20 | 855.35 | 0 | 0 | 54 | 0 | 253.1 |
| loomworks | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hearth | maker | 10 | 211.66 | 0 | 0 | 73 | 0 | 46.11 |
| kettle-co | maker | 26 | 621.93 | 0 | 0 | 75 | 0 | 179.18 |
| inkwell | maker | 8 | 125.54 | 0 | 0 | 31 | 0 | 28.74 |
| circuitry | maker | 3 | 197.39 | 0 | 0 | 16 | 0 | 48.89 |
| summit-gear | maker | 4 | 187.17 | 0 | 0 | 16 | 0 | 55.17 |
| inference-weekly | media | 2 | 6.57 | 4 | 4.96 | 80 | 0 | - |
| macro-desk | media | 4 | 11.29 | 3 | 4.18 | 41 | 0 | - |
| lab-notes | media | 7 | 25.52 | 5 | 5.94 | 87 | 0 | - |
| pitchside | media | 1 | 4.43 | 1 | 1.08 | 8 | 0 | - |
| wok-and-whisk | media | 2 | 9.64 | 1 | 1.16 | 38 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 8 | 16.18 | 5 | 229.78 | 47 | 0 | - |
| c08 | creator | 2 | 4.49 | 6 | 183.98 | 63 | 0 | - |
| c16 | creator | 2 | 5.77 | 10 | 149.88 | 24 | 0 | - |

## Supply chain (derived demand)

- input_orders: 15
- goods_lots: 1
- goods_units: 40
- goods_spend: 296.8
- datasets_bought: 14
- data_spend: 17.32
- mean_discount_off_list: 0.1873
- quotes_compared_per_order: 1.0
- production_blocked: 7
- shortages_reported: 7
- input_needs_opened: 18
- orders_by_first_touch: {'seller-push': 15}
- makers_units_sold: 93
- makers_units_unsold: 396
- makers_unsold_at_cost: 10391.15
- makers_inputs_left: 331
- makers_markdowns: 127

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 14 | 0.392 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 12 | 0.35 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 21
- mean_true_quality_bought: 0.8033
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 3117.09 |
| deals_completed | 136 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 18.5 |
| deals_by_escrow | {'escrow-a': 91, 'escrow-b': 45} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 13.8 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 359 |
| needs_created | 78 |
| a2a_messages | 7314 |
| intents | 0 |
| forwards | 293 |
| blocks | 24 |
| subscriptions | 96 |
| honest_proposals | 873 |
| honest_acceptance | 0.7303 |
| reputation_vs_quality_spearman | 0.536 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5517 | 0.7105 | 0.0245 | 3.12 | 0.757 | 4.0 | 7.25 | 105.57 |
| base skills only | 12 | 0.5462 | 0.7463 | 0.0796 | 1.4 | 0.241 | 4.0 | 2.83 | 22.07 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 7, 'off-topic': 18, 'attention-budget': 185, 'too-expensive': 9, 'unsafe': 56, 'blocked': 4}; base skills only: {'off-topic': 9, 'disliked-category': 8, 'attention-budget': 63, 'too-expensive': 3, 'not-shippable': 6, 'unsafe': 27}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.893 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.711 | 74.0 |
| subscribers | 8 | 0.444 | 19.4 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 2 / 0 / 1 / 0 | 0 | 0 | 0 | 1.0 | 32 | 30 | 1079 |
| 1 | 5 | 5 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7327 | 105 | 58 | 585 |
| 2 | 20 | 18 / 0 / 2 / 0 | 3 | 0 | 0 | 0.6952 | 105 | 57 | 745 |
| 3 | 17 | 13 / 0 / 4 / 0 | 1 | 0 | 1 | 0.6837 | 98 | 60 | 738 |
| 4 | 14 | 13 / 0 / 1 / 0 | 1 | 0 | 0 | 0.6667 | 102 | 60 | 669 |
| 5 | 10 | 9 / 0 / 1 / 0 | 1 | 0 | 2 | 0.7129 | 101 | 60 | 616 |
| 6 | 5 | 4 / 0 / 1 / 0 | 2 | 0 | 1 | 1.0 | 19 | 53 | 318 |
| 7 | 3 | 2 / 0 / 1 / 0 | 1 | 0 | 1 | 1.0 | 8 | 42 | 216 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | 1.0 | 2 | 42 | 163 |
| 9 | 20 | 19 / 0 / 1 / 0 | 2 | 0 | 0 | 0.7579 | 98 | 42 | 758 |
| 10 | 21 | 18 / 0 / 3 / 0 | 3 | 0 | 1 | 0.6733 | 101 | 42 | 713 |
| 11 | 18 | 15 / 0 / 3 / 0 | 0 | 0 | 0 | 0.7624 | 102 | 42 | 714 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.742 | 47 | 0.872 | 0 | 8 | 0 | 16.18 | 0 | 0.64 | - |
| c16 | creator | information | True | 0.63 | 24 | 0.708 | 1 | 2 | 0 | 5.77 | 0 | 0.508 | - |
| c08 | creator | information | True | 0.543 | 63 | 0.349 | 2 | 2 | 0 | 4.49 | 0 | 0.533 | - |
| tickstream | data | information | True | 0.892 | 19 | 1.0 | 0 | 9 | 0 | 10.81 | 0 | 0.732 | - |
| fieldwire | data | information | True | 0.941 | 16 | 1.0 | 0 | 5 | 0 | 6.37 | 0 | 0.815 | - |
| ridgeline | maker | physical | True | 0.911 | 54 | 0.981 | 0 | 20 | 0 | 855.35 | 0 | 0.984 | - |
| kettle-co | maker | physical | True | 0.856 | 75 | 0.849 | 0 | 26 | 0 | 621.93 | 0 | 0.999 | - |
| beanery | maker | physical | True | 0.657 | 64 | 0.619 | 0 | 16 | 0 | 329.89 | 0 | 0.822 | - |
| hearth | maker | physical | True | 0.784 | 73 | 0.648 | 1 | 10 | 0 | 211.66 | 0 | 0.552 | - |
| circuitry | maker | physical | True | 0.61 | 16 | 0.75 | 0 | 3 | 0 | 197.39 | 0 | 0.376 | - |
| summit-gear | maker | physical | True | 0.688 | 16 | 0.812 | 0 | 4 | 0 | 187.17 | 0 | 0.436 | - |
| inkwell | maker | physical | True | 0.808 | 31 | 0.833 | 0 | 8 | 0 | 125.54 | 0 | 0.45 | - |
| pagehouse | maker | physical | True | 0.589 | 15 | 0.714 | 0 | 5 | 0 | 85.1 | 0 | 0.278 | - |
| voltmart | maker | physical | True | 0.593 | 16 | 0.625 | 0 | 1 | 0 | 74.37 | 0 | 0.139 | - |
| loomworks | maker | physical | True | 0.745 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.033 | 18 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.606 | 87 | 0.586 | 0 | 7 | 0 | 25.52 | 0 | 0.47 | - |
| macro-desk | media | information | True | 0.687 | 41 | 0.805 | 0 | 4 | 0 | 11.29 | 0 | 0.603 | - |
| wok-and-whisk | media | information | True | 0.564 | 38 | 0.711 | 0 | 2 | 0 | 9.64 | 0 | 0.344 | - |
| inference-weekly | media | information | True | 0.67 | 80 | 0.512 | 0 | 2 | 0 | 6.57 | 0 | 0.472 | - |
| pitchside | media | information | True | 0.717 | 8 | 1.0 | 0 | 1 | 0 | 4.43 | 0 | 0.16 | - |
| alpha-leaks | media | information | False | 0.25 | 75 | 0.533 | 2 | 0 | 2 | 0 | 0 | 0.0 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.847 | 27 | 0.963 | 0 | 1 | 0 | 295.32 | 0 | 0.808 | - |
| millworks | supplier | physical | True | 0.673 | 18 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 22 | 0.955 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.682 | 23 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] exoplanet roundup: principal's interest in 'science' is 0.67; utility 0.65; recommended by a friend
- `accept` CRISPR explainer: principal's interest in 'science' is 0.67; utility 0.64; recommended by a friend
- `accept` exoplanet roundup: principal's interest in 'science' is 0.67; utility 0.59
- `accept` earnings preview: principal's interest in 'markets' is 0.95; utility 0.85
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.80; utility 0.51; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` cold brew concentrate: relevant, but attention for this tick is used up
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` [report] GPU market weekly: relevant, but attention for this tick is used up
- `buy` linen sheets: best match for need 'need linen sheets (home)': fit 1.00, trust 0.67, list 24.48 vs limit 33.97
- `accept` commodities note: principal's interest in 'markets' is 0.76; utility 0.72; recommended by a friend
- `accept` ceramic mug set: principal's interest in 'home' is 0.93; utility 0.61
- `produce` coffee: 8 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 62%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 9.13 vs limit 20.17
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 2 agents interested in electronics, 2 not reached yet, 0 open intents, acceptance so far 33%
