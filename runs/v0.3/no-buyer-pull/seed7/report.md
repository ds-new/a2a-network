# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 104 | 3825.44 |
| buyer-pull | 0 | 0 |
| friend | 16 | 400.11 |
| reviewer | 0 | 0 |

Sellers approached buyers 1456 times; 0.483 of the answered proposals were let through; 14.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 40 of 71 met (0.563), 0.375 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 91 | 91 | 3222.15 |
| physical | supplier -> maker | 1 | 40 | 933.2 |
| information | creator -> person | 15 | 15 | 36.8 |
| information | media -> person | 6 | 6 | 25.12 |
| information | data -> media | 7 | 7 | 8.28 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 37, 'media': 221, 'reviewer': 0, 'creator': 74}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 23.75 | 0 | 0 | 8 | 0 | 8.35 |
| pagehouse | maker | 16 | 257.28 | 0 | 0 | 39 | 0 | 63.68 |
| voltmart | maker | 20 | 1386.2 | 1 | 933.2 | 52 | 0 | 399.87 |
| ridgeline | maker | 17 | 609.89 | 0 | 0 | 70 | 0 | 147.89 |
| loomworks | maker | 3 | 93.74 | 0 | 0 | 15 | 0 | 19.49 |
| hearth | maker | 8 | 179.77 | 0 | 0 | 39 | 0 | 48.87 |
| kettle-co | maker | 9 | 212.51 | 0 | 0 | 39 | 0 | 54.66 |
| inkwell | maker | 12 | 211.55 | 0 | 0 | 39 | 0 | 66.35 |
| circuitry | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| summit-gear | maker | 5 | 210.6 | 0 | 0 | 32 | 0 | 45.6 |
| inference-weekly | media | 1 | 5.06 | 4 | 4.83 | 46 | 0 | - |
| macro-desk | media | 1 | 5.08 | 0 | 0 | 41 | 0 | - |
| lab-notes | media | 0 | 0 | 1 | 1.05 | 56 | 0 | - |
| pitchside | media | 2 | 7.44 | 2 | 2.4 | 39 | 0 | - |
| wok-and-whisk | media | 2 | 6.64 | 0 | 0 | 73 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 2 | 4.59 | 3 | 8.72 | 17 | 0 | - |
| c08 | creator | 12 | 29.06 | 3 | 66.7 | 65 | 0 | - |
| c16 | creator | 1 | 1.97 | 5 | 246.63 | 23 | 0 | - |

## Supply chain (derived demand)

- input_orders: 8
- goods_lots: 1
- goods_units: 40
- goods_spend: 933.2
- datasets_bought: 7
- data_spend: 8.28
- mean_discount_off_list: 0.1874
- quotes_compared_per_order: 1.0
- production_blocked: 7
- shortages_reported: 7
- input_needs_opened: 13
- orders_by_first_touch: {'seller-push': 8}
- makers_units_sold: 91
- makers_units_unsold: 388
- makers_unsold_at_cost: 9966.69
- makers_inputs_left: 341
- makers_markdowns: 132

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 20 | 0.517 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 17 | 0.454 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7684
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 4225.55 |
| deals_completed | 120 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 24.41 |
| deals_by_escrow | {'escrow-a': 82, 'escrow-b': 38} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.27 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 357 |
| needs_created | 87 |
| a2a_messages | 6902 |
| intents | 0 |
| forwards | 187 |
| blocks | 21 |
| subscriptions | 90 |
| honest_proposals | 806 |
| honest_acceptance | 0.8159 |
| reputation_vs_quality_spearman | 0.5 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5552 | 0.7178 | 0.0384 | 3.08 | 0.73 | 4.0 | 5.92 | 77.24 |
| base skills only | 12 | 0.5739 | 0.6794 | 0.0239 | 1.45 | 0.382 | 4.0 | 3.42 | 36.76 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 88, 'off-topic': 1, 'unsafe': 70, 'too-expensive': 8}; base skills only: {'off-topic': 7, 'disliked-category': 4, 'attention-budget': 24, 'too-expensive': 7, 'unsafe': 38, 'not-shippable': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.901 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 67.2 |
| subscribers | 8 | 0.444 | 22.0 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.963 | 27 | 36 | 1104 |
| 1 | 8 | 8 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8137 | 102 | 52 | 567 |
| 2 | 11 | 11 / 0 / 0 / 0 | 1 | 0 | 0 | 0.7753 | 91 | 60 | 614 |
| 3 | 16 | 14 / 0 / 2 / 0 | 1 | 0 | 1 | 0.7701 | 87 | 60 | 688 |
| 4 | 20 | 19 / 0 / 1 / 0 | 1 | 0 | 2 | 0.8295 | 90 | 60 | 719 |
| 5 | 10 | 6 / 0 / 4 / 0 | 0 | 0 | 1 | 0.7674 | 86 | 60 | 553 |
| 6 | 5 | 4 / 0 / 1 / 0 | 2 | 0 | 0 | 0.8333 | 18 | 41 | 332 |
| 7 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 2 | 0.7778 | 9 | 51 | 212 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 1 | 0.8889 | 9 | 42 | 187 |
| 9 | 20 | 19 / 0 / 1 / 0 | 2 | 0 | 0 | 0.9072 | 98 | 42 | 673 |
| 10 | 17 | 15 / 0 / 2 / 0 | 1 | 0 | 0 | 0.7753 | 95 | 42 | 669 |
| 11 | 12 | 7 / 0 / 5 / 0 | 0 | 0 | 0 | 0.8261 | 94 | 42 | 584 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.66 | 65 | 0.662 | 0 | 12 | 0 | 29.06 | 0 | 0.572 | - |
| c00 | creator | information | True | 0.666 | 17 | 0.765 | 0 | 2 | 0 | 4.59 | 0 | 0.196 | - |
| c16 | creator | information | True | 0.541 | 23 | 0.783 | 0 | 1 | 0 | 1.97 | 0 | 0.527 | - |
| tickstream | data | information | True | 0.719 | 20 | 1.0 | 0 | 5 | 0 | 5.83 | 0 | 0.511 | - |
| fieldwire | data | information | True | 0.694 | 17 | 1.0 | 0 | 2 | 0 | 2.38 | 0 | 0.373 | - |
| voltmart | maker | physical | True | 0.778 | 52 | 0.808 | 0 | 20 | 0 | 1386.2 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.783 | 70 | 0.894 | 0 | 17 | 0 | 609.89 | 0 | 0.701 | - |
| pagehouse | maker | physical | True | 0.893 | 39 | 0.923 | 0 | 16 | 0 | 257.28 | 0 | 0.635 | - |
| kettle-co | maker | physical | True | 0.622 | 39 | 0.889 | 0 | 9 | 0 | 212.51 | 0 | 0.317 | - |
| inkwell | maker | physical | True | 0.9 | 39 | 0.892 | 0 | 12 | 0 | 211.55 | 0 | 0.558 | - |
| summit-gear | maker | physical | True | 0.746 | 32 | 0.9 | 0 | 5 | 0 | 210.6 | 0 | 0.397 | - |
| hearth | maker | physical | True | 0.676 | 39 | 0.872 | 0 | 8 | 0 | 179.77 | 0 | 0.534 | - |
| loomworks | maker | physical | True | 0.798 | 15 | 0.923 | 0 | 3 | 0 | 93.74 | 0 | 0.369 | - |
| beanery | maker | physical | True | 0.781 | 8 | 0.375 | 0 | 1 | 0 | 23.75 | 0 | 0.137 | - |
| circuitry | maker | physical | True | 0.597 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.02 | 23 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.747 | 39 | 0.949 | 0 | 2 | 0 | 7.44 | 0 | 0.291 | - |
| wok-and-whisk | media | information | True | 0.709 | 73 | 0.699 | 0 | 2 | 0 | 6.64 | 0 | 0.6 | - |
| macro-desk | media | information | True | 0.664 | 41 | 0.732 | 0 | 1 | 0 | 5.08 | 0 | 0.191 | - |
| inference-weekly | media | information | True | 0.574 | 46 | 0.587 | 0 | 1 | 0 | 5.06 | 0 | 0.218 | - |
| lab-notes | media | information | True | 0.926 | 56 | 0.696 | 0 | 0 | 0 | 0 | 0 | 0.275 | - |
| alpha-leaks | media | information | False | 0.25 | 62 | 0.597 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.678 | 19 | 0.947 | 0 | 1 | 0 | 928.53 | 0 | 0.965 | - |
| terra-agri | supplier | physical | True | 0.625 | 23 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 18 | 0.944 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Patagonia trek log: principal's interest in 'travel' is 0.57; utility 0.50
- `accept` [report] Patagonia trek log: principal's interest in 'travel' is 0.61; utility 0.56
- `accept` night train guide: principal's interest in 'travel' is 0.61; utility 0.55
- `accept` mechanical keyboard: principal's interest in 'electronics' is 0.80; utility 0.73; recommended by a friend
- `accept` rail pass hacks: principal's interest in 'travel' is 0.78; utility 0.72
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` portable ssd: principal's interest in 'electronics' is 0.75; utility 0.73; x_rank position 3
- `reject` [report] notes on LLM inference costs: relevant, but attention for this tick is used up
- `reject` commodities note: relevant, but attention for this tick is used up
- `accept` spice blending: principal's interest in 'cooking' is 0.80; utility 0.68; recommended by a friend
- `buy` [report] exoplanet roundup: best match for need 'need a good read on battery chemistry (science)': fit 0.74, trust 0.58, list 2.32 vs limit 5.69
- `buy` sci-fi novel: best match for need 'need history of computing (books)': fit 0.75, trust 0.80, list 16.42 vs limit 24.52
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 5 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 90%
- `produce` electronics: 7 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 75%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 28.71 vs limit 58.34
