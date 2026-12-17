# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=False.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 122 | 5998.55 |
| buyer-pull | 41 | 1279.99 |
| friend | 22 | 507.99 |
| reviewer | 12 | 382.3 |

Sellers approached buyers 1654 times; 0.4505 of the answered proposals were let through; 13.6 proposals per deal that began with one.
Buyers went looking 273 times (local search 216, asked producers 20, asked friends 0, asked reviewers 32, broadcast 5 intents); 6.7 lookups per deal that began with one.
Persons' needs: 59 of 62 met (0.952), 0.644 of those in the round they came up. 13 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 121 | 121 | 3901.6 |
| physical | supplier -> maker | 6 | 240 | 3262.0 |
| physical | maker -> reviewer | 24 | 24 | 880.71 |
| information | media -> person | 19 | 19 | 83.71 |
| information | data -> media | 18 | 18 | 20.96 |
| information | creator -> person | 9 | 9 | 19.85 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 166, 'reviewer': 90, 'creator': 83}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 2 | 41.7 | 0 | 0 | 7 | 0 | 10.9 |
| pagehouse | maker | 23 | 398.86 | 1 | 225.2 | 47 | 1 | 120.56 |
| voltmart | maker | 17 | 1185.37 | 1 | 933.2 | 55 | 0 | 343.87 |
| ridgeline | maker | 25 | 991.83 | 1 | 452.8 | 81 | 1 | 282.33 |
| loomworks | maker | 5 | 178.64 | 1 | 454 | 18 | 1 | 54.89 |
| hearth | maker | 17 | 435.2 | 0 | 0 | 46 | 0 | 138.75 |
| kettle-co | maker | 11 | 271.3 | 0 | 0 | 39 | 0 | 78.8 |
| inkwell | maker | 30 | 547.14 | 1 | 225.2 | 55 | 1 | 186.08 |
| circuitry | maker | 1 | 70.6 | 1 | 971.6 | 1 | 0 | 21.1 |
| summit-gear | maker | 12 | 517.73 | 0 | 0 | 34 | 0 | 121.73 |
| inference-weekly | media | 0 | 0 | 5 | 5.85 | 41 | 1 | - |
| macro-desk | media | 6 | 29.54 | 3 | 3.32 | 47 | 3 | - |
| lab-notes | media | 7 | 29.73 | 5 | 5.84 | 71 | 4 | - |
| pitchside | media | 5 | 19.51 | 4 | 4.91 | 32 | 4 | - |
| wok-and-whisk | media | 1 | 3.53 | 1 | 1.04 | 69 | 15 | - |
| bench-lab | reviewer | 0 | 0 | 13 | 478.6 | 78 | 30 | - |
| trail-tested | reviewer | 0 | 0 | 9 | 334.1 | 46 | 38 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 11 | 2 | - |
| c00 | creator | 3 | 6.25 | 11 | 273.81 | 26 | 6 | - |
| c08 | creator | 3 | 7.57 | 5 | 109.6 | 53 | 7 | - |
| c16 | creator | 3 | 5.19 | 8 | 340.3 | 35 | 18 | - |

## Supply chain (derived demand)

- input_orders: 24
- goods_lots: 6
- goods_units: 240
- goods_spend: 3262.0
- datasets_bought: 18
- data_spend: 20.96
- mean_discount_off_list: 0.186
- quotes_compared_per_order: 1.0
- production_blocked: 3
- shortages_reported: 3
- input_needs_opened: 25
- orders_by_first_touch: {'buyer-pull': 1, 'seller-push': 23}
- makers_units_sold: 143
- makers_units_unsold: 448
- makers_unsold_at_cost: 11315.4
- makers_inputs_left: 429
- makers_markdowns: 133

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 13 | 478.6 | 13 | 0.024 | 32 | 16.64 | 11 | 20 | 0.678 |
| trail-tested | True | 9 | 334.1 | 9 | 0.04 | 32 | 11.49 | 7 | 17 | 0.611 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 32
- mean_true_quality_bought: 0.7719
- share_bought_with_test_results: 0.688
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 16
- evidence_requests: 32

## Totals

| metric | value |
|---|---|
| gmv | 8168.83 |
| deals_completed | 197 |
| deals_refunded | 12 |
| platform_fee | 0.0 |
| escrow_fees | 45.31 |
| deals_by_escrow | {'escrow-a': 131, 'escrow-b': 66} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 49.7 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 397 |
| needs_created | 73 |
| a2a_messages | 8777 |
| intents | 5 |
| forwards | 335 |
| blocks | 22 |
| subscriptions | 127 |
| honest_proposals | 995 |
| honest_acceptance | 0.7095 |
| reputation_vs_quality_spearman | 0.675 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5331 | 0.6328 | 0.0332 | 3.76 | 0.938 | 0.0 | 6.0 | 68.85 |
| base skills only | 12 | 0.5286 | 0.6494 | 0.0197 | 2.81 | 0.967 | 0.0 | 6.42 | 59.18 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 181, 'off-topic': 45, 'unsafe': 88, 'too-expensive': 31}; base skills only: {'off-topic': 10, 'disliked-category': 4, 'not-shippable': 10, 'attention-budget': 61, 'too-expensive': 9, 'unsafe': 38}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.891 after learning vs 0.905 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.938 | 75.2 |
| subscribers | 8 | 0.955 | 32.4 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 | 0 / 6 / 0 / 0 | 0 | 3 | 0 | 0.963 | 27 | 36 | 1204 |
| 1 | 22 | 10 / 12 / 0 / 0 | 2 | 4 | 0 | 0.717 | 106 | 52 | 864 |
| 2 | 18 | 6 / 6 / 5 / 1 | 2 | 6 | 0 | 0.6636 | 110 | 60 | 799 |
| 3 | 27 | 15 / 6 / 6 / 0 | 1 | 6 | 0 | 0.6579 | 114 | 61 | 913 |
| 4 | 27 | 18 / 6 / 1 / 2 | 1 | 5 | 0 | 0.7016 | 124 | 61 | 952 |
| 5 | 15 | 14 / 0 / 1 / 0 | 5 | 0 | 0 | 0.6639 | 119 | 52 | 761 |
| 6 | 12 | 8 / 2 / 0 / 2 | 3 | 0 | 0 | 0.7879 | 33 | 40 | 501 |
| 7 | 11 | 6 / 0 / 3 / 2 | 3 | 0 | 1 | 0.6087 | 23 | 62 | 405 |
| 8 | 6 | 3 / 1 / 0 / 2 | 2 | 0 | 0 | 0.3636 | 11 | 42 | 263 |
| 9 | 20 | 18 / 0 / 1 / 1 | 0 | 0 | 1 | 0.7712 | 118 | 42 | 747 |
| 10 | 19 | 13 / 2 / 3 / 1 | 4 | 0 | 0 | 0.7222 | 108 | 42 | 689 |
| 11 | 14 | 11 / 0 / 2 / 1 | 1 | 0 | 1 | 0.7549 | 102 | 42 | 679 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.66 | 53 | 0.717 | 0 | 3 | 0 | 7.57 | 0 | 0.357 | - |
| c00 | creator | information | True | 0.666 | 26 | 0.885 | 0 | 3 | 0 | 6.25 | 0 | 0.428 | - |
| c16 | creator | information | True | 0.541 | 35 | 0.629 | 0 | 3 | 0 | 5.19 | 0 | 0.448 | - |
| tickstream | data | information | True | 0.719 | 20 | 0.95 | 0 | 11 | 0 | 12.96 | 0 | 0.63 | - |
| fieldwire | data | information | True | 0.694 | 18 | 0.889 | 0 | 7 | 0 | 7.82 | 0 | 0.723 | - |
| voltmart | maker | physical | True | 0.778 | 55 | 0.673 | 0 | 17 | 0 | 1185.37 | 0 | 0.886 | - |
| ridgeline | maker | physical | True | 0.783 | 81 | 0.765 | 0 | 25 | 0 | 991.83 | 0 | 0.867 | - |
| inkwell | maker | physical | True | 0.9 | 55 | 0.727 | 0 | 30 | 0 | 547.14 | 0 | 0.854 | - |
| summit-gear | maker | physical | True | 0.746 | 34 | 0.824 | 0 | 12 | 0 | 517.73 | 0 | 0.621 | - |
| hearth | maker | physical | True | 0.676 | 46 | 0.761 | 0 | 17 | 0 | 435.2 | 0 | 0.66 | - |
| pagehouse | maker | physical | True | 0.893 | 47 | 0.766 | 0 | 23 | 0 | 398.86 | 0 | 0.712 | - |
| kettle-co | maker | physical | True | 0.622 | 39 | 0.769 | 0 | 11 | 0 | 271.3 | 0 | 0.336 | - |
| loomworks | maker | physical | True | 0.798 | 18 | 0.667 | 0 | 5 | 0 | 178.64 | 0 | 0.574 | - |
| circuitry | maker | physical | True | 0.597 | 1 | 0.0 | 0 | 1 | 0 | 70.6 | 0 | 0.258 | - |
| brandz-outlet | maker | physical | False | 0.05 | 592 | 0.024 | 20 | 2 | 10 | 67.67 | 0 | 0.01 | scam-risk |
| beanery | maker | physical | True | 0.781 | 7 | 0.0 | 1 | 2 | 0 | 41.7 | 0 | 0.075 | - |
| lab-notes | media | information | True | 0.926 | 71 | 0.549 | 1 | 7 | 0 | 29.73 | 0 | 0.447 | - |
| macro-desk | media | information | True | 0.664 | 47 | 0.617 | 0 | 6 | 0 | 29.54 | 0 | 0.296 | - |
| pitchside | media | information | True | 0.747 | 32 | 0.688 | 0 | 5 | 0 | 19.51 | 0 | 0.401 | - |
| wok-and-whisk | media | information | True | 0.709 | 69 | 0.623 | 0 | 1 | 0 | 3.53 | 0 | 0.394 | - |
| inference-weekly | media | information | True | 0.574 | 41 | 0.39 | 0 | 0 | 0 | 0 | 0 | 0.184 | - |
| alpha-leaks | media | information | False | 0.25 | 56 | 0.309 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 78 | 0.679 | 0 | 0 | 0 | 0 | 0 | 0.546 | - |
| trail-tested | reviewer | information | True | 0.8 | 46 | 0.696 | 0 | 0 | 0 | 0 | 0 | 0.448 | - |
| deal-radar | reviewer | information | False | 0.1 | 11 | 0.455 | 0 | 0 | 0 | 0 | 0 | 0.236 | - |
| voltparts | supplier | physical | True | 0.624 | 18 | 0.944 | 0 | 1 | 0 | 966.74 | 0 | 0.233 | - |
| evergrade | supplier | physical | True | 0.678 | 19 | 0.947 | 0 | 1 | 0 | 928.53 | 0 | 0.861 | - |
| millworks | supplier | physical | True | 0.778 | 16 | 1.0 | 0 | 2 | 0 | 902.27 | 0 | 0.962 | - |
| terra-agri | supplier | physical | True | 0.625 | 23 | 1.0 | 0 | 2 | 0 | 448.14 | 0 | 1.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` rail pass hacks: principal's interest in 'travel' is 0.58; utility 0.53; recommended by a friend
- `accept` night train guide: principal's interest in 'travel' is 0.58; utility 0.50
- `accept` wool socks: principal's interest in 'apparel' is 0.29; utility 0.30; recommended by a friend
- `accept` trail running shoes: principal's interest in 'outdoor' is 0.82; utility 0.79
- `accept` spice blending: principal's interest in 'cooking' is 0.70; utility 0.64
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` running shorts: principal's interest in 'apparel' is 0.71; utility 0.68; x_rank position 5
- `accept` training science: exploring 'sports', which the principal never rated (picked by x_rank)
- `reject` [report] agent protocol deep dive: relevant, but attention for this tick is used up
- `accept` sci-fi novel: principal's interest in 'books' is 0.80; utility 0.77; recommended by a friend
- `accept` economics primer: principal's interest in 'books' is 0.80; utility 0.60
- `accept` usb-c hub: principal's interest in 'electronics' is 0.54; utility 0.49
- `produce` coffee: 4 agents interested in coffee, 4 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 6 agents interested in books, 0 not reached yet, 0 open intents, acceptance so far 73%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.71, list 6.93 vs limit 16.51
- `produce` electronics: 6 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 58%
- `buy` electronic components (lot): best match for need 'electronic components': fit 0.96, trust 0.62, list 28.71 vs limit 62.81
