# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 11. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 98 | 5075.13 |
| buyer-pull | 42 | 1154.58 |
| friend | 12 | 183.55 |
| reviewer | 6 | 252.63 |

Sellers approached buyers 1503 times; 0.4311 of the answered proposals were let through; 15.3 proposals per deal that began with one.
Buyers went looking 304 times (local search 244, asked producers 20, asked friends 2, asked reviewers 30, broadcast 8 intents); 7.2 lookups per deal that began with one.
Persons' needs: 41 of 53 met (0.774), 0.902 of those in the round they came up. 9 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 90 | 90 | 3401.61 |
| physical | supplier -> maker | 4 | 160 | 2376.8 |
| physical | maker -> reviewer | 18 | 18 | 769.98 |
| information | media -> person | 13 | 13 | 53.44 |
| information | creator -> person | 15 | 15 | 44.49 |
| information | data -> media | 18 | 18 | 19.57 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 32, 'media': 158, 'reviewer': 63, 'creator': 45}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 8 | 178.63 | 1 | 279.6 | 37 | 1 | 55.43 |
| pagehouse | maker | 10 | 149.57 | 0 | 0 | 14 | 0 | 28.57 |
| voltmart | maker | 9 | 632.54 | 0 | 0 | 42 | 0 | 187.04 |
| ridgeline | maker | 12 | 498.9 | 1 | 451.6 | 23 | 1 | 152.4 |
| loomworks | maker | 11 | 455.54 | 1 | 448 | 24 | 1 | 185.59 |
| hearth | maker | 12 | 264.97 | 0 | 0 | 44 | 0 | 64.77 |
| kettle-co | maker | 17 | 389.82 | 0 | 0 | 50 | 0 | 104.92 |
| inkwell | maker | 1 | 19.8 | 0 | 0 | 0 | 0 | 7.7 |
| circuitry | maker | 11 | 744.32 | 1 | 1197.6 | 48 | 0 | 199.82 |
| summit-gear | maker | 15 | 727.5 | 0 | 0 | 57 | 0 | 232.5 |
| inference-weekly | media | 0 | 0 | 6 | 6.73 | 24 | 3 | - |
| macro-desk | media | 5 | 26.91 | 3 | 3.36 | 69 | 7 | - |
| lab-notes | media | 0 | 0 | 3 | 3.18 | 32 | 2 | - |
| pitchside | media | 0 | 0 | 3 | 3.18 | 41 | 1 | - |
| wok-and-whisk | media | 8 | 22.05 | 3 | 3.12 | 67 | 7 | - |
| bench-lab | reviewer | 0 | 0 | 7 | 335.05 | 43 | 26 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 366.92 | 65 | 29 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 8 | 2 | - |
| c00 | creator | 2 | 4.16 | 5 | 164.59 | 17 | 25 | - |
| c08 | creator | 12 | 36.86 | 6 | 312.28 | 34 | 10 | - |
| c16 | creator | 1 | 2.21 | 7 | 323.7 | 17 | 17 | - |

## Supply chain (derived demand)

- input_orders: 22
- goods_lots: 4
- goods_units: 160
- goods_spend: 2376.8
- datasets_bought: 18
- data_spend: 19.57
- mean_discount_off_list: 0.1833
- quotes_compared_per_order: 2.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 24
- orders_by_first_touch: {'seller-push': 19, 'buyer-pull': 3}
- makers_units_sold: 106
- makers_units_unsold: 435
- makers_unsold_at_cost: 10853.35
- makers_inputs_left: 399
- makers_markdowns: 157

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 7 | 335.05 | 7 | 0.059 | 29 | 4.5 | 4 | 21 | 0.62 |
| trail-tested | True | 9 | 366.92 | 9 | 0.043 | 30 | 8.72 | 4 | 19 | 0.613 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.098 |

- persons_goods_bought_for_needs: 23
- mean_true_quality_bought: 0.719
- share_bought_with_test_results: 0.826
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 8
- evidence_requests: 30

## Totals

| metric | value |
|---|---|
| gmv | 6665.89 |
| deals_completed | 158 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 36.12 |
| deals_by_escrow | {'escrow-a': 129, 'escrow-b': 29} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 24.02 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 411 |
| needs_created | 65 |
| a2a_messages | 8116 |
| intents | 8 |
| forwards | 472 |
| blocks | 20 |
| subscriptions | 101 |
| honest_proposals | 857 |
| honest_acceptance | 0.7069 |
| reputation_vs_quality_spearman | 0.406 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5315 | 0.6667 | 0.0286 | 3.65 | 0.708 | 0.0 | 5.92 | 79.37 |
| base skills only | 12 | 0.4968 | 0.6006 | 0.0391 | 2.49 | 0.828 | 0.0 | 3.92 | 42.66 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 40, 'disliked-category': 1, 'unsafe': 144, 'attention-budget': 155, 'too-expensive': 12}; base skills only: {'off-topic': 16, 'not-shippable': 81, 'attention-budget': 36, 'too-expensive': 10, 'disliked-category': 2, 'unsafe': 22}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.878 after learning vs 0.884 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 67.7 |
| subscribers | 8 | 0.778 | 26.4 |
| private | 3 | 0.6 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 2 / 5 / 0 / 0 | 0 | 4 | 0 | 0.8889 | 18 | 30 | 1216 |
| 1 | 23 | 11 / 12 / 0 / 0 | 3 | 6 | 0 | 0.7196 | 107 | 60 | 885 |
| 2 | 18 | 8 / 9 / 1 / 0 | 1 | 6 | 0 | 0.7157 | 104 | 61 | 786 |
| 3 | 16 | 13 / 2 / 1 / 0 | 2 | 2 | 0 | 0.6636 | 108 | 61 | 761 |
| 4 | 16 | 12 / 3 / 0 / 1 | 1 | 0 | 0 | 0.6907 | 98 | 60 | 744 |
| 5 | 10 | 6 / 1 / 3 / 0 | 4 | 0 | 0 | 0.7065 | 92 | 60 | 649 |
| 6 | 4 | 1 / 2 / 0 / 1 | 0 | 0 | 0 | 0.6875 | 16 | 47 | 286 |
| 7 | 12 | 8 / 1 / 2 / 1 | 4 | 0 | 0 | 0.5 | 16 | 42 | 408 |
| 8 | 7 | 5 / 1 / 0 / 1 | 3 | 0 | 0 | 0.7333 | 15 | 44 | 339 |
| 9 | 16 | 13 / 1 / 1 / 1 | 2 | 0 | 0 | 0.7021 | 94 | 42 | 703 |
| 10 | 17 | 11 / 4 / 2 / 0 | 1 | 0 | 0 | 0.7551 | 96 | 42 | 695 |
| 11 | 12 | 8 / 1 / 2 / 1 | 1 | 0 | 0 | 0.7033 | 93 | 42 | 644 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.657 | 34 | 0.647 | 0 | 12 | 0 | 36.86 | 0 | 0.583 | - |
| c00 | creator | information | True | 0.755 | 17 | 0.588 | 0 | 2 | 0 | 4.16 | 0 | 0.373 | - |
| c16 | creator | information | True | 0.793 | 17 | 0.765 | 0 | 1 | 0 | 2.21 | 0 | 0.395 | - |
| tickstream | data | information | True | 0.641 | 20 | 0.85 | 0 | 11 | 0 | 12.08 | 0 | 0.603 | - |
| fieldwire | data | information | True | 0.796 | 18 | 0.882 | 0 | 7 | 0 | 7.31 | 0 | 0.663 | - |
| circuitry | maker | physical | True | 0.942 | 48 | 0.771 | 0 | 11 | 0 | 744.32 | 0 | 0.674 | - |
| summit-gear | maker | physical | True | 0.629 | 57 | 0.946 | 0 | 15 | 0 | 727.5 | 0 | 0.605 | - |
| voltmart | maker | physical | True | 0.861 | 42 | 0.619 | 0 | 9 | 0 | 632.54 | 0 | 0.719 | - |
| ridgeline | maker | physical | True | 0.806 | 23 | 0.87 | 0 | 12 | 0 | 498.9 | 0 | 0.837 | - |
| loomworks | maker | physical | True | 0.949 | 24 | 0.958 | 0 | 11 | 0 | 455.54 | 0 | 0.769 | - |
| kettle-co | maker | physical | True | 0.593 | 50 | 0.74 | 0 | 17 | 0 | 389.82 | 0 | 0.583 | - |
| hearth | maker | physical | True | 0.853 | 44 | 0.643 | 1 | 12 | 0 | 264.97 | 0 | 0.568 | - |
| beanery | maker | physical | True | 0.812 | 37 | 0.694 | 0 | 8 | 0 | 178.63 | 0 | 0.54 | - |
| pagehouse | maker | physical | True | 0.574 | 14 | 0.933 | 0 | 10 | 0 | 149.57 | 1 | 0.458 | - |
| brandz-outlet | maker | physical | False | 0.05 | 591 | 0.029 | 26 | 2 | 11 | 67.67 | 0 | 0.008 | scam-risk |
| inkwell | maker | physical | True | 0.635 | 0 | 0.0 | 0 | 1 | 0 | 19.8 | 1 | 0.06 | - |
| macro-desk | media | information | True | 0.807 | 69 | 0.551 | 0 | 5 | 0 | 26.91 | 0 | 0.455 | - |
| wok-and-whisk | media | information | True | 0.567 | 67 | 0.612 | 0 | 8 | 0 | 22.05 | 0 | 0.444 | - |
| inference-weekly | media | information | True | 0.944 | 24 | 0.667 | 0 | 0 | 0 | 0 | 0 | 0.101 | - |
| lab-notes | media | information | True | 0.55 | 32 | 0.625 | 0 | 0 | 0 | 0 | 0 | 0.265 | - |
| pitchside | media | information | True | 0.949 | 41 | 0.512 | 0 | 0 | 0 | 0 | 0 | 0.242 | - |
| alpha-leaks | media | information | False | 0.25 | 47 | 0.468 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 43 | 0.558 | 0 | 0 | 0 | 0 | 0 | 0.475 | - |
| trail-tested | reviewer | information | True | 0.8 | 65 | 0.554 | 0 | 0 | 0 | 0 | 0 | 0.555 | - |
| deal-radar | reviewer | information | False | 0.1 | 8 | 0.375 | 0 | 0 | 0 | 0 | 0 | 0.253 | - |
| voltparts | supplier | physical | True | 0.633 | 16 | 1.0 | 0 | 1 | 0 | 1191.61 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.779 | 16 | 1.0 | 0 | 2 | 0 | 895.1 | 0 | 1.0 | - |
| terra-agri | supplier | physical | True | 0.763 | 20 | 1.0 | 0 | 1 | 0 | 278.2 | 0 | 0.556 | - |
| evergrade | supplier | physical | True | 0.615 | 19 | 0.889 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] commodities note: principal's interest in 'markets' is 0.77; utility 0.73; recommended by a friend; x_rank position 3
- `accept` rain jacket: principal's interest in 'apparel' is 0.24; utility 0.24; recommended by a friend; x_rank position 2
- `accept` linen sheets: exploring 'home', which the principal never rated (picked by x_rank)
- `accept` rates outlook: principal's interest in 'markets' is 0.79; utility 0.73
- `accept` sci-fi novel: principal's interest in 'books' is 0.68; utility 0.64
- `accept` [report] weeknight noodle recipes: principal's interest in 'cooking' is 0.60; utility 0.56
- `accept` [report] rates outlook: principal's interest in 'markets' is 0.75; utility 0.67; recommended by a friend; x_rank position 2
- `accept` single-origin beans: principal's interest in 'coffee' is 0.63; utility 0.55; x_rank position 3
- `reject` cold brew concentrate: relevant, but attention for this tick is used up
- `reject` single-origin beans: does not ship to the principal
- `accept` weeknight noodle recipes: principal's interest in 'cooking' is 0.58; utility 0.54
- `accept` poetry collection: principal's interest in 'books' is 0.55; utility 0.52
- `produce` coffee: 5 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 50%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 8.49 vs limit 19.88; also asking 1 other seller(s) for a price
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
