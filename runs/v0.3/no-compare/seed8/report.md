# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 112 | 4454.77 |
| buyer-pull | 43 | 1334.61 |
| friend | 20 | 388.24 |
| reviewer | 20 | 499.93 |

Sellers approached buyers 1696 times; 0.4102 of the answered proposals were let through; 15.1 proposals per deal that began with one.
Buyers went looking 269 times (local search 205, asked producers 20, asked friends 0, asked reviewers 39, broadcast 5 intents); 6.3 lookups per deal that began with one.
Persons' needs: 63 of 67 met (0.94), 0.794 of those in the round they came up. 11 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 120 | 120 | 3711.33 |
| physical | supplier -> maker | 4 | 160 | 2059.2 |
| physical | maker -> reviewer | 22 | 22 | 782.78 |
| information | media -> person | 29 | 29 | 97.55 |
| information | data -> media | 18 | 18 | 21.62 |
| information | creator -> person | 2 | 2 | 5.07 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 30, 'media': 153, 'reviewer': 56, 'creator': 67}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 23 | 465.82 | 1 | 296.8 | 68 | 0 | 111.62 |
| pagehouse | maker | 4 | 70.74 | 0 | 0 | 15 | 0 | 22.34 |
| voltmart | maker | 5 | 334.62 | 1 | 1012 | 23 | 0 | 87.12 |
| ridgeline | maker | 21 | 846.4 | 0 | 0 | 61 | 0 | 227.65 |
| loomworks | maker | 3 | 90.38 | 1 | 435.6 | 1 | 1 | 16.13 |
| hearth | maker | 22 | 500.67 | 1 | 314.8 | 77 | 0 | 138.77 |
| kettle-co | maker | 27 | 599.94 | 0 | 0 | 74 | 0 | 145.64 |
| inkwell | maker | 14 | 237.63 | 0 | 0 | 31 | 0 | 68.23 |
| circuitry | maker | 9 | 598.82 | 0 | 0 | 22 | 0 | 153.32 |
| summit-gear | maker | 12 | 619.49 | 0 | 0 | 20 | 0 | 223.49 |
| inference-weekly | media | 7 | 21.65 | 5 | 5.8 | 79 | 3 | - |
| macro-desk | media | 9 | 23.59 | 6 | 7.92 | 48 | 2 | - |
| lab-notes | media | 3 | 10.11 | 2 | 2.34 | 64 | 2 | - |
| pitchside | media | 4 | 17.87 | 2 | 2.24 | 15 | 15 | - |
| wok-and-whisk | media | 6 | 21.57 | 3 | 3.32 | 43 | 3 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 316.76 | 58 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 11 | 398.01 | 62 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 5 | 2 | - |
| c00 | creator | 0 | 0 | 4 | 99.23 | 44 | 3 | - |
| c08 | creator | 1 | 2.24 | 8 | 201.35 | 68 | 4 | - |
| c16 | creator | 1 | 2.8 | 8 | 158.76 | 25 | 8 | - |

## Supply chain (derived demand)

- input_orders: 22
- goods_lots: 4
- goods_units: 160
- goods_spend: 2059.2
- datasets_bought: 18
- data_spend: 21.62
- mean_discount_off_list: 0.1801
- quotes_compared_per_order: 1.0
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 23
- orders_by_first_touch: {'seller-push': 20, 'buyer-pull': 2}
- makers_units_sold: 140
- makers_units_unsold: 430
- makers_unsold_at_cost: 11319.58
- makers_inputs_left: 370
- makers_markdowns: 147

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 316.76 | 9 | 0.042 | 38 | 8.61 | 11 | 14 | 0.568 |
| trail-tested | True | 11 | 398.01 | 11 | 0.031 | 39 | 12.68 | 16 | 12 | 0.599 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 1 | 0 | 0 | 0 | 0.097 |

- persons_goods_bought_for_needs: 39
- mean_true_quality_bought: 0.7927
- share_bought_with_test_results: 0.795
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 17
- evidence_requests: 39

## Totals

| metric | value |
|---|---|
| gmv | 6677.55 |
| deals_completed | 195 |
| deals_refunded | 16 |
| platform_fee | 0.0 |
| escrow_fees | 38.1 |
| deals_by_escrow | {'escrow-a': 137, 'escrow-b': 58} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 37.09 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 416 |
| needs_created | 79 |
| a2a_messages | 8931 |
| intents | 5 |
| forwards | 418 |
| blocks | 29 |
| subscriptions | 128 |
| honest_proposals | 1024 |
| honest_acceptance | 0.6387 |
| reputation_vs_quality_spearman | 0.735 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5317 | 0.7002 | 0.0266 | 3.66 | 0.889 | 0.0 | 7.42 | 115.96 |
| base skills only | 12 | 0.4925 | 0.6351 | 0.0541 | 2.57 | 1.0 | 0.0 | 5.17 | 50.32 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 7, 'off-topic': 58, 'unsafe': 77, 'attention-budget': 289, 'too-expensive': 19, 'blocked': 1}; base skills only: {'off-topic': 13, 'disliked-category': 4, 'attention-budget': 84, 'too-expensive': 4, 'not-shippable': 28, 'unsafe': 31}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.869 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.902 | 81.2 |
| subscribers | 8 | 1.0 | 26.4 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 12 | 3 / 8 / 1 / 0 | 0 | 6 | 0 | 0.9688 | 32 | 30 | 1235 |
| 1 | 14 | 9 / 5 / 0 / 0 | 2 | 4 | 0 | 0.5794 | 126 | 58 | 788 |
| 2 | 21 | 13 / 8 / 0 / 0 | 2 | 6 | 0 | 0.5814 | 129 | 52 | 849 |
| 3 | 26 | 14 / 8 / 4 / 0 | 2 | 5 | 0 | 0.6017 | 118 | 60 | 996 |
| 4 | 13 | 11 / 1 / 1 / 0 | 1 | 1 | 0 | 0.6016 | 123 | 62 | 764 |
| 5 | 13 | 10 / 1 / 1 / 1 | 2 | 0 | 0 | 0.5752 | 113 | 60 | 737 |
| 6 | 18 | 5 / 3 / 1 / 9 | 3 | 0 | 0 | 0.8 | 25 | 58 | 552 |
| 7 | 13 | 2 / 4 / 5 / 2 | 2 | 0 | 0 | 0.6429 | 14 | 43 | 424 |
| 8 | 10 | 3 / 1 / 2 / 4 | 2 | 0 | 0 | 0.7059 | 17 | 43 | 366 |
| 9 | 20 | 14 / 2 / 1 / 3 | 2 | 0 | 0 | 0.6637 | 113 | 42 | 754 |
| 10 | 14 | 12 / 0 / 1 / 1 | 2 | 0 | 1 | 0.6607 | 112 | 42 | 674 |
| 11 | 21 | 16 / 2 / 3 / 0 | 2 | 0 | 0 | 0.7353 | 102 | 42 | 792 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c16 | creator | information | True | 0.63 | 25 | 0.6 | 0 | 1 | 0 | 2.8 | 0 | 0.39 | - |
| c08 | creator | information | True | 0.543 | 68 | 0.368 | 2 | 1 | 0 | 2.24 | 0 | 0.39 | - |
| c00 | creator | information | True | 0.742 | 44 | 0.614 | 0 | 0 | 0 | 0 | 0 | 0.388 | - |
| fieldwire | data | information | True | 0.941 | 16 | 0.75 | 0 | 10 | 0 | 12.22 | 0 | 0.809 | - |
| tickstream | data | information | True | 0.892 | 20 | 0.9 | 0 | 8 | 0 | 9.22 | 0 | 0.722 | - |
| ridgeline | maker | physical | True | 0.911 | 61 | 0.77 | 0 | 21 | 0 | 846.4 | 0 | 0.871 | - |
| summit-gear | maker | physical | True | 0.688 | 20 | 0.8 | 0 | 12 | 0 | 619.49 | 0 | 0.692 | - |
| kettle-co | maker | physical | True | 0.856 | 74 | 0.635 | 1 | 27 | 0 | 599.94 | 0 | 0.97 | - |
| circuitry | maker | physical | True | 0.61 | 22 | 0.727 | 0 | 9 | 0 | 598.82 | 0 | 0.575 | - |
| hearth | maker | physical | True | 0.784 | 77 | 0.623 | 1 | 22 | 0 | 500.67 | 0 | 0.808 | - |
| beanery | maker | physical | True | 0.657 | 68 | 0.765 | 0 | 23 | 0 | 465.82 | 0 | 0.794 | - |
| voltmart | maker | physical | True | 0.593 | 23 | 0.826 | 0 | 5 | 0 | 334.62 | 0 | 0.529 | - |
| inkwell | maker | physical | True | 0.808 | 31 | 0.839 | 0 | 14 | 0 | 237.63 | 0 | 0.751 | - |
| loomworks | maker | physical | True | 0.745 | 1 | 0.0 | 0 | 3 | 0 | 90.38 | 0 | 0.606 | - |
| pagehouse | maker | physical | True | 0.589 | 15 | 0.667 | 0 | 4 | 0 | 70.74 | 0 | 0.115 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.032 | 20 | 2 | 14 | 67.67 | 0 | 0.007 | scam-risk |
| macro-desk | media | information | True | 0.687 | 48 | 0.688 | 0 | 9 | 0 | 23.59 | 0 | 0.533 | - |
| inference-weekly | media | information | True | 0.67 | 79 | 0.418 | 1 | 7 | 0 | 21.65 | 0 | 0.402 | - |
| wok-and-whisk | media | information | True | 0.564 | 43 | 0.628 | 0 | 6 | 0 | 21.57 | 0 | 0.437 | - |
| pitchside | media | information | True | 0.717 | 15 | 0.8 | 0 | 4 | 0 | 17.87 | 0 | 0.348 | - |
| lab-notes | media | information | True | 0.606 | 64 | 0.484 | 0 | 3 | 0 | 10.11 | 0 | 0.318 | - |
| alpha-leaks | media | information | False | 0.25 | 75 | 0.227 | 4 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 58 | 0.414 | 0 | 0 | 0 | 0 | 0 | 0.55 | - |
| trail-tested | reviewer | information | True | 0.8 | 62 | 0.452 | 0 | 0 | 0 | 0 | 0 | 0.573 | - |
| deal-radar | reviewer | information | False | 0.1 | 5 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.305 | - |
| evergrade | supplier | physical | True | 0.682 | 23 | 1.0 | 0 | 2 | 0 | 1440.36 | 0 | 0.709 | - |
| terra-agri | supplier | physical | True | 0.847 | 27 | 0.963 | 0 | 2 | 0 | 608.55 | 0 | 0.876 | - |
| millworks | supplier | physical | True | 0.673 | 18 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.759 | 22 | 0.955 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` headlamp: principal's interest in 'outdoor' is 0.75; utility 0.71
- `accept` Patagonia trek log: principal's interest in 'travel' is 0.68; utility 0.63; recommended by a friend
- `accept` exoplanet roundup: principal's interest in 'science' is 0.47; utility 0.40; recommended by a friend
- `accept` [report] commodities note: principal's interest in 'markets' is 0.72; utility 0.69
- `accept` pour-over kit: principal's interest in 'coffee' is 0.73; utility 0.67
- `accept` single-origin beans: principal's interest in 'coffee' is 0.73; utility 0.62; recommended by a friend
- `reject` single-origin beans: relevant, but attention for this tick is used up
- `reject` RL fine-tuning tricks: relevant, but attention for this tick is used up
- `reject` sourdough troubleshooting: relevant, but attention for this tick is used up
- `accept` [report] rates outlook: principal's interest in 'markets' is 0.73; utility 0.69
- `accept` portable ssd: principal's interest in 'electronics' is 0.52; utility 0.48
- `accept` knife skills guide: exploring 'cooking', which the principal never rated
- `produce` coffee: 9 agents interested in coffee, 0 not reached yet, 0 open intents, acceptance so far 68%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.65, list 9.13 vs limit 19.37
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 4 agents interested in electronics, 1 not reached yet, 1 open intents, acceptance so far 78%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.73, list 31.14 vs limit 70.34
