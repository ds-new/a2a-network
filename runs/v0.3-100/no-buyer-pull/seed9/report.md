# Agora agent-network simulation report

100 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 239 | 6377.12 |
| buyer-pull | 0 | 0 |
| friend | 60 | 1581.67 |
| reviewer | 0 | 0 |

Sellers approached buyers 3608 times; 0.4291 of the answered proposals were let through; 15.1 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 60 of 104 met (0.577), 0.55 of those in the round they came up. 16 of 40 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 212 | 212 | 7044.05 |
| physical | supplier -> maker | 2 | 80 | 656.0 |
| information | media -> person | 34 | 34 | 161.45 |
| information | creator -> person | 30 | 30 | 71.61 |
| information | data -> media | 21 | 21 | 25.68 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 97, 'media': 306, 'reviewer': 0, 'creator': 199}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 38.01 | 0 | 0 | 24 | 0 | 7.21 |
| pagehouse | maker | 10 | 149.38 | 0 | 0 | 64 | 0 | 28.38 |
| voltmart | maker | 3 | 196.8 | 0 | 0 | 49 | 0 | 48.3 |
| ridgeline | maker | 20 | 814.56 | 0 | 0 | 108 | 0 | 278.31 |
| loomworks | maker | 16 | 527.45 | 0 | 0 | 67 | 0 | 131.45 |
| hearth | maker | 15 | 363.1 | 1 | 393.2 | 87 | 0 | 93.6 |
| kettle-co | maker | 10 | 256.9 | 0 | 0 | 85 | 0 | 79.8 |
| inkwell | maker | 14 | 245.37 | 0 | 0 | 63 | 0 | 75.97 |
| circuitry | maker | 6 | 436.6 | 0 | 0 | 78 | 0 | 139.6 |
| summit-gear | maker | 16 | 812.82 | 0 | 0 | 79 | 0 | 284.82 |
| roast-lab | maker | 6 | 129.55 | 0 | 0 | 29 | 0 | 37.15 |
| bindery | maker | 7 | 108.25 | 0 | 0 | 33 | 0 | 23.55 |
| ampere | maker | 4 | 279.26 | 0 | 0 | 77 | 0 | 81.26 |
| trailhead | maker | 16 | 706.39 | 0 | 0 | 73 | 0 | 178.39 |
| weft | maker | 13 | 434.18 | 0 | 0 | 64 | 0 | 112.43 |
| claywork | maker | 12 | 326.36 | 0 | 0 | 78 | 0 | 95.36 |
| drip-house | maker | 19 | 456.45 | 0 | 0 | 92 | 0 | 94.55 |
| folio | maker | 17 | 263.33 | 1 | 262.8 | 74 | 0 | 57.63 |
| wattage | maker | 6 | 405.22 | 0 | 0 | 86 | 0 | 108.22 |
| inference-weekly | media | 1 | 5.78 | 3 | 4.13 | 31 | 0 | - |
| macro-desk | media | 1 | 2.53 | 1 | 1.26 | 65 | 0 | - |
| lab-notes | media | 6 | 30.78 | 3 | 3.78 | 66 | 0 | - |
| pitchside | media | 4 | 14.86 | 2 | 2.14 | 68 | 0 | - |
| wok-and-whisk | media | 2 | 6.9 | 1 | 1.37 | 94 | 0 | - |
| gradient-post | media | 5 | 17.59 | 3 | 3.56 | 69 | 0 | - |
| ledger-line | media | 0 | 0 | 0 | 0 | 61 | 0 | - |
| orbit-digest | media | 8 | 44.04 | 4 | 4.85 | 61 | 0 | - |
| fulltime-report | media | 2 | 11.36 | 2 | 2.14 | 88 | 0 | - |
| pantry-notes | media | 5 | 23.36 | 2 | 2.45 | 87 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| fair-test | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| north-bench | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 2 | 3.68 | 4 | 161.42 | 68 | 0 | - |
| c08 | creator | 1 | 3.24 | 13 | 290.07 | 55 | 0 | - |
| c15 | creator | 8 | 11.63 | 14 | 326.23 | 59 | 0 | - |
| c23 | creator | 11 | 25.55 | 0 | 0 | 74 | 0 | - |
| c31 | creator | 1 | 2.17 | 5 | 86.98 | 76 | 0 | - |
| c38 | creator | 7 | 23.56 | 10 | 238.41 | 68 | 0 | - |

## Supply chain (derived demand)

- input_orders: 23
- goods_lots: 2
- goods_units: 80
- goods_spend: 656.0
- datasets_bought: 21
- data_spend: 25.68
- mean_discount_off_list: 0.1877
- quotes_compared_per_order: 1.0
- production_blocked: 7
- shortages_reported: 7
- input_needs_opened: 26
- orders_by_first_touch: {'seller-push': 23}
- makers_units_sold: 212
- makers_units_unsold: 626
- makers_unsold_at_cost: 15144.25
- makers_inputs_left: 682
- makers_markdowns: 238

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 41 | 0.546 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 30 | 0.426 |
| fair-test | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 30 | 0.426 |
| north-bench | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 30 | 0.426 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.7812
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 7958.79 |
| deals_completed | 299 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 46.48 |
| deals_by_escrow | {'escrow-a': 208, 'escrow-b': 91} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 57.11 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 667 |
| needs_created | 135 |
| a2a_messages | 16563 |
| intents | 0 |
| forwards | 801 |
| blocks | 76 |
| subscriptions | 248 |
| honest_proposals | 2820 |
| honest_acceptance | 0.5384 |
| reputation_vs_quality_spearman | 0.36 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 23 | 0.6403 | 0.7251 | 0.0166 | 3.06 | 0.76 | 0.0 | 6.3 | 90.74 |
| base skills only | 23 | 0.6615 | 0.7713 | 0.0168 | 2.38 | 0.407 | 2.0 | 5.7 | 84.99 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 7, 'unsafe': 115, 'attention-budget': 722, 'too-expensive': 40, 'blocked': 5}; base skills only: {'off-topic': 12, 'attention-budget': 417, 'disliked-category': 16, 'too-expensive': 10, 'unsafe': 41, 'not-shippable': 3, 'blocked': 2}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.887 after learning vs 0.89 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 22 | 0.833 | 110.5 |
| subscribers | 19 | 0.465 | 22.1 |
| private | 5 | 0.0 | 11.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 8 / 0 / 0 / 0 | 2 | 0 | 0 | 0.8065 | 62 | 57 | 2130 |
| 1 | 27 | 24 / 0 / 3 / 0 | 4 | 0 | 0 | 0.4748 | 348 | 60 | 1599 |
| 2 | 32 | 22 / 0 / 10 / 0 | 1 | 0 | 0 | 0.4527 | 341 | 60 | 1589 |
| 3 | 39 | 34 / 0 / 5 / 0 | 5 | 0 | 0 | 0.5062 | 326 | 60 | 1636 |
| 4 | 30 | 26 / 0 / 4 / 0 | 3 | 0 | 0 | 0.5243 | 316 | 60 | 1532 |
| 5 | 27 | 17 / 0 / 10 / 0 | 1 | 0 | 0 | 0.4917 | 306 | 60 | 1465 |
| 6 | 20 | 13 / 0 / 7 / 0 | 1 | 0 | 0 | 0.9067 | 75 | 60 | 857 |
| 7 | 11 | 6 / 0 / 5 / 0 | 0 | 0 | 1 | 0.8947 | 38 | 60 | 531 |
| 8 | 3 | 1 / 0 / 2 / 0 | 0 | 0 | 1 | 0.75 | 16 | 60 | 375 |
| 9 | 41 | 38 / 0 / 3 / 0 | 2 | 0 | 2 | 0.5631 | 338 | 60 | 1759 |
| 10 | 31 | 25 / 0 / 6 / 0 | 3 | 0 | 2 | 0.5102 | 351 | 60 | 1597 |
| 11 | 30 | 25 / 0 / 5 / 0 | 1 | 0 | 1 | 0.604 | 303 | 60 | 1493 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c23 | creator | information | True | 0.878 | 74 | 0.541 | 0 | 11 | 0 | 25.55 | 0 | 0.521 | - |
| c38 | creator | information | True | 0.793 | 68 | 0.735 | 0 | 7 | 0 | 23.56 | 0 | 0.766 | - |
| c15 | creator | information | True | 0.882 | 59 | 0.407 | 1 | 8 | 0 | 11.63 | 0 | 0.769 | - |
| c00 | creator | information | True | 0.693 | 68 | 0.441 | 0 | 2 | 0 | 3.68 | 0 | 0.534 | - |
| c08 | creator | information | True | 0.592 | 55 | 0.236 | 3 | 1 | 0 | 3.24 | 0 | 0.526 | - |
| c31 | creator | information | True | 0.835 | 76 | 0.553 | 0 | 1 | 0 | 2.17 | 0 | 0.552 | - |
| fieldwire | data | information | True | 0.901 | 33 | 0.967 | 0 | 10 | 0 | 12.57 | 0 | 1.0 | - |
| signalbase | data | information | True | 0.895 | 33 | 0.97 | 0 | 6 | 0 | 7.56 | 0 | 0.683 | - |
| openfield | data | information | True | 0.66 | 25 | 0.875 | 0 | 5 | 0 | 5.34 | 0 | 0.731 | - |
| tickstream | data | information | True | 0.858 | 33 | 0.652 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| ridgeline | maker | physical | True | 0.645 | 108 | 0.515 | 3 | 20 | 0 | 814.56 | 0 | 0.92 | - |
| summit-gear | maker | physical | True | 0.823 | 79 | 0.622 | 0 | 16 | 0 | 812.82 | 0 | 0.9 | - |
| trailhead | maker | physical | True | 0.86 | 73 | 0.6 | 0 | 16 | 0 | 706.39 | 0 | 0.86 | - |
| loomworks | maker | physical | True | 0.856 | 67 | 0.625 | 0 | 16 | 0 | 527.45 | 0 | 0.879 | - |
| drip-house | maker | physical | True | 0.793 | 92 | 0.418 | 2 | 19 | 0 | 456.45 | 0 | 0.722 | - |
| circuitry | maker | physical | True | 0.794 | 78 | 0.493 | 2 | 6 | 0 | 436.6 | 0 | 0.554 | - |
| weft | maker | physical | True | 0.903 | 64 | 0.567 | 0 | 13 | 0 | 434.18 | 0 | 0.663 | - |
| wattage | maker | physical | True | 0.757 | 86 | 0.314 | 2 | 6 | 0 | 405.22 | 0 | 0.606 | - |
| hearth | maker | physical | True | 0.907 | 87 | 0.512 | 1 | 15 | 0 | 363.1 | 0 | 0.921 | - |
| claywork | maker | physical | True | 0.944 | 78 | 0.403 | 3 | 12 | 0 | 326.36 | 0 | 0.619 | - |
| ampere | maker | physical | True | 0.844 | 77 | 0.356 | 3 | 4 | 0 | 279.26 | 0 | 0.45 | - |
| folio | maker | physical | True | 0.68 | 74 | 0.625 | 0 | 17 | 0 | 263.33 | 0 | 0.869 | - |
| kettle-co | maker | physical | True | 0.749 | 85 | 0.494 | 3 | 10 | 0 | 256.9 | 0 | 0.669 | - |
| inkwell | maker | physical | True | 0.856 | 63 | 0.683 | 1 | 14 | 0 | 245.37 | 0 | 0.76 | - |
| voltmart | maker | physical | True | 0.572 | 49 | 0.438 | 0 | 3 | 0 | 196.8 | 0 | 0.322 | - |
| pagehouse | maker | physical | True | 0.687 | 64 | 0.677 | 1 | 10 | 0 | 149.38 | 0 | 0.538 | - |
| roast-lab | maker | physical | True | 0.948 | 29 | 0.593 | 0 | 6 | 0 | 129.55 | 0 | 0.432 | - |
| bindery | maker | physical | True | 0.93 | 33 | 0.697 | 1 | 7 | 0 | 108.25 | 0 | 0.446 | - |
| beanery | maker | physical | True | 0.585 | 24 | 0.458 | 0 | 2 | 0 | 38.01 | 0 | 0.106 | - |
| brandz-outlet | maker | physical | False | 0.05 | 717 | 0.028 | 32 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| orbit-digest | media | information | True | 0.69 | 61 | 0.639 | 0 | 8 | 0 | 44.04 | 0 | 0.612 | - |
| lab-notes | media | information | True | 0.937 | 66 | 0.545 | 0 | 6 | 0 | 30.78 | 0 | 0.519 | - |
| pantry-notes | media | information | True | 0.615 | 87 | 0.437 | 3 | 5 | 0 | 23.36 | 0 | 0.39 | - |
| gradient-post | media | information | True | 0.785 | 69 | 0.493 | 1 | 5 | 0 | 17.59 | 0 | 0.393 | - |
| pitchside | media | information | True | 0.742 | 68 | 0.324 | 0 | 4 | 0 | 14.86 | 0 | 0.406 | - |
| fulltime-report | media | information | True | 0.619 | 88 | 0.409 | 0 | 2 | 0 | 11.36 | 0 | 0.361 | - |
| wok-and-whisk | media | information | True | 0.828 | 94 | 0.372 | 2 | 2 | 0 | 6.9 | 0 | 0.351 | - |
| inference-weekly | media | information | True | 0.793 | 31 | 0.419 | 1 | 1 | 0 | 5.78 | 0 | 0.165 | - |
| macro-desk | media | information | True | 0.73 | 65 | 0.415 | 2 | 1 | 0 | 2.53 | 0 | 0.204 | - |
| ledger-line | media | information | True | 0.859 | 61 | 0.164 | 4 | 0 | 0 | 0 | 0 | 0.115 | - |
| alpha-leaks | media | information | False | 0.25 | 71 | 0.225 | 3 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fair-test | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| north-bench | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.903 | 50 | 0.98 | 0 | 1 | 0 | 391.23 | 0 | 0.901 | - |
| pulp-and-board | supplier | physical | True | 0.636 | 38 | 0.763 | 0 | 1 | 0 | 261.49 | 0 | 0.205 | - |
| millworks | supplier | physical | True | 0.628 | 28 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.614 | 34 | 0.941 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.655 | 42 | 0.833 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| highland-coop | supplier | physical | True | 0.777 | 44 | 0.818 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| fibreline | supplier | physical | True | 0.871 | 28 | 0.75 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| siliconyard | supplier | physical | True | 0.854 | 32 | 0.438 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` league preview: principal's interest in 'sports' is 0.64; utility 0.57; recommended by a friend
- `accept` transfer rumours: principal's interest in 'sports' is 0.64; utility 0.55
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` ceramic mug set: principal's interest in 'home' is 0.76; utility 0.73
- `accept` [report] training science: principal's interest in 'sports' is 0.86; utility 0.72
- `accept` ceramic mug set: principal's interest in 'home' is 0.76; utility 0.72
- `reject` match analysis: relevant, but attention for this tick is used up
- `reject` weeknight noodle recipes: relevant, but attention for this tick is used up
- `reject` league preview: relevant, but attention for this tick is used up
- `accept` desk lamp: principal's interest in 'home' is 0.65; utility 0.58; recommended by a friend
- `accept` linen sheets: principal's interest in 'home' is 0.65; utility 0.58; recommended by a friend
- `accept` ceramic mug set: principal's interest in 'home' is 0.65; utility 0.57; recommended by a friend
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 1 agents interested in electronics, 1 not reached yet, 0 open intents, acceptance so far 33%
