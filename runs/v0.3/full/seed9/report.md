# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 102 | 7829.44 |
| buyer-pull | 45 | 1450.36 |
| friend | 9 | 265.02 |
| reviewer | 16 | 736.13 |

Sellers approached buyers 1518 times; 0.4167 of the answered proposals were let through; 14.9 proposals per deal that began with one.
Buyers went looking 276 times (local search 216, asked producers 20, asked friends 0, asked reviewers 35, broadcast 5 intents); 6.1 lookups per deal that began with one.
Persons' needs: 55 of 57 met (0.965), 0.818 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | supplier -> maker | 8 | 320 | 4868.0 |
| physical | maker -> person | 106 | 106 | 4514.39 |
| physical | maker -> reviewer | 21 | 21 | 809.41 |
| information | media -> person | 17 | 17 | 60.83 |
| information | data -> media | 17 | 17 | 22.1 |
| information | creator -> person | 3 | 3 | 6.22 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 146, 'reviewer': 51, 'creator': 57}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 9 | 209.65 | 1 | 320.8 | 21 | 0 | 71.05 |
| pagehouse | maker | 7 | 132.03 | 0 | 0 | 23 | 0 | 47.33 |
| voltmart | maker | 5 | 375.39 | 1 | 1083.6 | 15 | 0 | 127.89 |
| ridgeline | maker | 26 | 1054.24 | 2 | 1064.0 | 53 | 2 | 286.99 |
| loomworks | maker | 17 | 647.61 | 1 | 465.2 | 65 | 1 | 226.86 |
| hearth | maker | 4 | 101.18 | 0 | 0 | 23 | 0 | 28.03 |
| kettle-co | maker | 17 | 470.01 | 1 | 382 | 27 | 0 | 154.31 |
| inkwell | maker | 6 | 90.07 | 0 | 0 | 23 | 0 | 17.47 |
| circuitry | maker | 24 | 1656.15 | 1 | 959.2 | 70 | 0 | 474.19 |
| summit-gear | maker | 10 | 467.4 | 1 | 593.2 | 33 | 1 | 137.4 |
| inference-weekly | media | 2 | 5.78 | 4 | 5.42 | 15 | 3 | - |
| macro-desk | media | 7 | 24.1 | 6 | 7.6 | 44 | 5 | - |
| lab-notes | media | 3 | 15.73 | 4 | 5.2 | 47 | 4 | - |
| pitchside | media | 5 | 13.88 | 2 | 2.55 | 67 | 13 | - |
| wok-and-whisk | media | 0 | 0 | 1 | 1.33 | 54 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 9 | 366.28 | 43 | 29 | - |
| trail-tested | reviewer | 0 | 0 | 10 | 375.12 | 47 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 16 | 2 | - |
| c00 | creator | 2 | 4.25 | 2 | 81.31 | 55 | 9 | - |
| c08 | creator | 1 | 1.73 | 5 | 128.12 | 30 | 5 | - |
| c16 | creator | 0 | 0 | 7 | 297.6 | 0 | 5 | - |

## Supply chain (derived demand)

- input_orders: 25
- goods_lots: 8
- goods_units: 320
- goods_spend: 4868.0
- datasets_bought: 17
- data_spend: 22.1
- mean_discount_off_list: 0.1859
- quotes_compared_per_order: 1.5
- production_blocked: 2
- shortages_reported: 2
- input_needs_opened: 26
- orders_by_first_touch: {'seller-push': 24, 'buyer-pull': 1}
- makers_units_sold: 125
- makers_units_unsold: 472
- makers_unsold_at_cost: 12479.92
- makers_inputs_left: 503
- makers_markdowns: 131

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 9 | 366.28 | 9 | 0.03 | 35 | 4.98 | 7 | 23 | 0.696 |
| trail-tested | True | 10 | 375.12 | 10 | 0.034 | 35 | 10.76 | 10 | 17 | 0.687 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 35
- mean_true_quality_bought: 0.7927
- share_bought_with_test_results: 0.943
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 16
- evidence_requests: 35

## Totals

| metric | value |
|---|---|
| gmv | 10280.95 |
| deals_completed | 172 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 55.42 |
| deals_by_escrow | {'escrow-a': 136, 'escrow-b': 36} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 23.08 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 376 |
| needs_created | 68 |
| a2a_messages | 8352 |
| intents | 5 |
| forwards | 387 |
| blocks | 21 |
| subscriptions | 108 |
| honest_proposals | 870 |
| honest_acceptance | 0.6775 |
| reputation_vs_quality_spearman | 0.338 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5462 | 0.6541 | 0.0457 | 3.49 | 0.923 | 0.0 | 5.92 | 105.08 |
| base skills only | 12 | 0.5383 | 0.6443 | 0.0379 | 2.38 | 1.0 | 0.0 | 4.58 | 72.46 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 26, 'too-expensive': 12, 'attention-budget': 211, 'unsafe': 68, 'blocked': 1}; base skills only: {'off-topic': 6, 'disliked-category': 10, 'attention-budget': 30, 'not-shippable': 21, 'unsafe': 29, 'too-expensive': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.962 | 69.4 |
| subscribers | 8 | 0.952 | 24.6 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1 / 7 / 0 / 0 | 0 | 6 | 0 | 1.0 | 17 | 36 | 1149 |
| 1 | 14 | 5 / 6 / 1 / 2 | 1 | 4 | 0 | 0.5648 | 113 | 60 | 832 |
| 2 | 25 | 14 / 11 / 0 / 0 | 2 | 6 | 0 | 0.6863 | 102 | 59 | 897 |
| 3 | 13 | 7 / 6 / 0 / 0 | 2 | 5 | 0 | 0.6095 | 105 | 60 | 716 |
| 4 | 14 | 9 / 3 / 1 / 1 | 2 | 0 | 0 | 0.6415 | 106 | 63 | 726 |
| 5 | 18 | 13 / 3 / 1 / 1 | 1 | 0 | 0 | 0.7391 | 92 | 53 | 701 |
| 6 | 8 | 4 / 2 / 1 / 1 | 3 | 0 | 0 | 0.8462 | 13 | 50 | 385 |
| 7 | 10 | 6 / 1 / 0 / 3 | 4 | 0 | 0 | 0.7143 | 14 | 42 | 407 |
| 8 | 9 | 4 / 0 / 0 / 5 | 2 | 0 | 0 | 0.7 | 10 | 43 | 368 |
| 9 | 15 | 10 / 3 / 0 / 2 | 2 | 0 | 2 | 0.6939 | 98 | 42 | 665 |
| 10 | 19 | 15 / 0 / 3 / 1 | 2 | 0 | 0 | 0.7273 | 99 | 42 | 746 |
| 11 | 19 | 14 / 3 / 2 / 0 | 4 | 0 | 0 | 0.6931 | 101 | 42 | 760 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.614 | 55 | 0.618 | 0 | 2 | 0 | 4.25 | 0 | 0.28 | - |
| c08 | creator | information | True | 0.559 | 30 | 0.767 | 0 | 1 | 0 | 1.73 | 0 | 0.31 | - |
| c16 | creator | information | True | 0.611 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.331 | - |
| tickstream | data | information | True | 0.614 | 20 | 0.947 | 0 | 9 | 0 | 11.76 | 0 | 0.543 | - |
| fieldwire | data | information | True | 0.801 | 16 | 0.938 | 0 | 8 | 0 | 10.17 | 0 | 0.611 | - |
| circuitry | maker | physical | True | 0.779 | 70 | 0.7 | 0 | 24 | 0 | 1656.15 | 0 | 0.834 | - |
| ridgeline | maker | physical | True | 0.915 | 53 | 0.784 | 0 | 26 | 0 | 1054.24 | 0 | 0.912 | - |
| loomworks | maker | physical | True | 0.905 | 65 | 0.683 | 0 | 17 | 0 | 647.61 | 0 | 0.619 | - |
| kettle-co | maker | physical | True | 0.598 | 27 | 1.0 | 0 | 17 | 0 | 470.01 | 0 | 0.739 | - |
| summit-gear | maker | physical | True | 0.709 | 33 | 0.636 | 0 | 10 | 0 | 467.4 | 0 | 0.378 | - |
| voltmart | maker | physical | True | 0.82 | 15 | 0.733 | 0 | 5 | 0 | 375.39 | 0 | 0.655 | - |
| beanery | maker | physical | True | 0.594 | 21 | 0.905 | 0 | 9 | 0 | 209.65 | 0 | 0.571 | - |
| pagehouse | maker | physical | True | 0.825 | 23 | 0.435 | 1 | 7 | 0 | 132.03 | 0 | 0.36 | - |
| hearth | maker | physical | True | 0.606 | 23 | 0.565 | 0 | 4 | 0 | 101.18 | 0 | 0.184 | - |
| inkwell | maker | physical | True | 0.907 | 23 | 0.696 | 0 | 6 | 0 | 90.07 | 0 | 0.32 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 21 | 2 | 10 | 67.67 | 0 | 0.009 | scam-risk |
| macro-desk | media | information | True | 0.844 | 44 | 0.659 | 0 | 7 | 0 | 24.1 | 0 | 0.433 | - |
| lab-notes | media | information | True | 0.897 | 47 | 0.468 | 0 | 3 | 0 | 15.73 | 0 | 0.305 | - |
| pitchside | media | information | True | 0.731 | 67 | 0.493 | 0 | 5 | 0 | 13.88 | 0 | 0.357 | - |
| inference-weekly | media | information | True | 0.93 | 15 | 0.8 | 0 | 2 | 0 | 5.78 | 0 | 0.135 | - |
| wok-and-whisk | media | information | True | 0.702 | 54 | 0.611 | 0 | 0 | 0 | 0 | 0 | 0.263 | - |
| alpha-leaks | media | information | False | 0.25 | 40 | 0.425 | 0 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 43 | 0.395 | 0 | 0 | 0 | 0 | 0 | 0.419 | - |
| trail-tested | reviewer | information | True | 0.8 | 47 | 0.489 | 0 | 0 | 0 | 0 | 0 | 0.391 | - |
| deal-radar | reviewer | information | False | 0.1 | 16 | 0.688 | 0 | 0 | 0 | 0 | 0 | 0.24 | - |
| evergrade | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 5 | 0 | 3189.96 | 0 | 1.0 | - |
| voltparts | supplier | physical | True | 0.614 | 18 | 0.944 | 0 | 1 | 0 | 954.4 | 0 | 0.81 | - |
| terra-agri | supplier | physical | True | 0.903 | 24 | 1.0 | 0 | 2 | 0 | 699.29 | 0 | 0.866 | - |
| millworks | supplier | physical | True | 0.628 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `reject` [report] battery chemistry: does not match what the principal likes
- `reject` battery chemistry: does not match what the principal likes
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` linen sheets: principal's interest in 'home' is 0.80; utility 0.76
- `accept` transfer rumours: principal's interest in 'sports' is 0.74; utility 0.68
- `accept` portable ssd: principal's interest in 'electronics' is 0.67; utility 0.61
- `accept` ceramic mug set: principal's interest in 'home' is 0.58; utility 0.49; x_rank position 1
- `accept` league preview: principal's interest in 'sports' is 0.61; utility 0.51; x_rank position 2
- `accept` battery chemistry: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` linen sheets: principal's interest in 'home' is 0.80; utility 0.76
- `accept` espresso blend: principal's interest in 'coffee' is 0.76; utility 0.72
- `accept` GPU market weekly: exploring 'ai', which the principal never rated
- `produce` coffee: 3 agents interested in coffee, 3 not reached yet, 0 open intents, acceptance so far 77%
- `buy` green coffee beans (lot): best match for need 'green coffee beans': fit 1.00, trust 0.71, list 9.87 vs limit 23.38
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 9 agents interested in electronics, 9 not reached yet, 1 open intents, acceptance so far 58%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.75, list 33.34 vs limit 66.05
