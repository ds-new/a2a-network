# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 14. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 101 | 2429.26 |
| buyer-pull | 0 | 0 |
| friend | 21 | 501.26 |
| reviewer | 0 | 0 |

Sellers approached buyers 1517 times; 0.4421 of the answered proposals were let through; 15.0 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 30 of 60 met (0.5), 0.467 of those in the round they came up. 7 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 69 | 69 | 2803.82 |
| information | media -> person | 14 | 14 | 63.84 |
| information | creator -> person | 24 | 24 | 43.17 |
| information | data -> media | 15 | 15 | 19.69 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 35, 'media': 185, 'reviewer': 0, 'creator': 94}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 15 | 291.35 | 0 | 0 | 45 | 0 | 60.35 |
| pagehouse | maker | 2 | 32.68 | 0 | 0 | 35 | 0 | 8.48 |
| voltmart | maker | 2 | 130.85 | 0 | 0 | 16 | 0 | 31.85 |
| ridgeline | maker | 14 | 554.85 | 0 | 0 | 76 | 0 | 150.6 |
| loomworks | maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hearth | maker | 5 | 122.23 | 0 | 0 | 45 | 0 | 25.98 |
| kettle-co | maker | 2 | 55.69 | 0 | 0 | 23 | 0 | 17.19 |
| inkwell | maker | 5 | 95.13 | 0 | 0 | 39 | 0 | 34.63 |
| circuitry | maker | 17 | 1195.9 | 0 | 0 | 47 | 0 | 354.4 |
| summit-gear | maker | 7 | 292.69 | 0 | 0 | 38 | 0 | 61.69 |
| inference-weekly | media | 3 | 11.72 | 3 | 4.23 | 79 | 0 | - |
| macro-desk | media | 0 | 0 | 3 | 3.96 | 7 | 0 | - |
| lab-notes | media | 2 | 11.68 | 4 | 5.83 | 93 | 0 | - |
| pitchside | media | 4 | 20.71 | 1 | 1.13 | 38 | 0 | - |
| wok-and-whisk | media | 5 | 17.24 | 4 | 4.54 | 50 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 13 | 18.62 | 2 | 74.49 | 65 | 0 | - |
| c08 | creator | 2 | 5.57 | 6 | 115.33 | 26 | 0 | - |
| c16 | creator | 9 | 17.73 | 5 | 160.78 | 34 | 0 | - |

## Supply chain (derived demand)

- input_orders: 15
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 15
- data_spend: 19.69
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 8
- shortages_reported: 8
- input_needs_opened: 17
- orders_by_first_touch: {'seller-push': 15}
- makers_units_sold: 69
- makers_units_unsold: 368
- makers_unsold_at_cost: 9499.6
- makers_inputs_left: 343
- makers_markdowns: 140

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 18 | 0.475 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 14 | 0.392 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 10
- mean_true_quality_bought: 0.6297
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 1
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 2930.52 |
| deals_completed | 122 |
| deals_refunded | 8 |
| platform_fee | 0.0 |
| escrow_fees | 18.43 |
| deals_by_escrow | {'escrow-a': 79, 'escrow-b': 43} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 17.91 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 360 |
| needs_created | 72 |
| a2a_messages | 7159 |
| intents | 0 |
| forwards | 358 |
| blocks | 24 |
| subscriptions | 86 |
| honest_proposals | 874 |
| honest_acceptance | 0.7273 |
| reputation_vs_quality_spearman | 0.393 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5636 | 0.6818 | 0.0431 | 2.9 | 0.615 | 4.0 | 6.0 | 90.75 |
| base skills only | 12 | 0.53 | 0.6575 | 0.059 | 1.76 | 0.412 | 2.0 | 2.92 | 24.29 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 7, 'disliked-category': 3, 'too-expensive': 15, 'attention-budget': 148, 'unsafe': 77, 'blocked': 1}; base skills only: {'off-topic': 6, 'disliked-category': 6, 'too-expensive': 19, 'attention-budget': 49, 'unsafe': 38}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.897 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 70.2 |
| subscribers | 8 | 0.357 | 24.1 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.875 | 24 | 36 | 1060 |
| 1 | 13 | 12 / 0 / 1 / 0 | 3 | 0 | 0 | 0.7935 | 93 | 60 | 643 |
| 2 | 10 | 9 / 0 / 1 / 0 | 1 | 0 | 0 | 0.75 | 106 | 59 | 643 |
| 3 | 10 | 7 / 0 / 3 / 0 | 1 | 0 | 1 | 0.6699 | 103 | 55 | 652 |
| 4 | 22 | 17 / 0 / 5 / 0 | 1 | 0 | 0 | 0.7115 | 104 | 60 | 810 |
| 5 | 17 | 13 / 0 / 4 / 0 | 3 | 0 | 0 | 0.6415 | 107 | 60 | 726 |
| 6 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 12 | 48 | 218 |
| 7 | 3 | 1 / 0 / 2 / 0 | 0 | 0 | 1 | 0.6667 | 6 | 42 | 223 |
| 8 | 2 | 1 / 0 / 1 / 0 | 0 | 0 | 1 | 1.0 | 5 | 42 | 195 |
| 9 | 14 | 14 / 0 / 0 / 0 | 1 | 0 | 2 | 0.7981 | 105 | 42 | 625 |
| 10 | 15 | 14 / 0 / 1 / 0 | 3 | 0 | 2 | 0.7333 | 105 | 42 | 712 |
| 11 | 14 | 11 / 0 / 3 / 0 | 2 | 0 | 1 | 0.6538 | 104 | 42 | 652 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.703 | 65 | 0.6 | 0 | 13 | 0 | 18.62 | 0 | 0.6 | - |
| c16 | creator | information | True | 0.507 | 34 | 0.912 | 0 | 9 | 0 | 17.73 | 0 | 0.59 | - |
| c08 | creator | information | True | 0.721 | 26 | 0.923 | 0 | 2 | 0 | 5.57 | 0 | 0.433 | - |
| tickstream | data | information | True | 0.761 | 19 | 1.0 | 0 | 8 | 0 | 11.11 | 0 | 0.802 | - |
| fieldwire | data | information | True | 0.815 | 17 | 1.0 | 0 | 7 | 0 | 8.43 | 0 | 0.503 | - |
| circuitry | maker | physical | True | 0.597 | 47 | 0.915 | 0 | 17 | 0 | 1195.9 | 0 | 0.817 | - |
| ridgeline | maker | physical | True | 0.941 | 76 | 0.763 | 1 | 14 | 0 | 554.85 | 0 | 1.0 | - |
| summit-gear | maker | physical | True | 0.76 | 38 | 0.865 | 0 | 7 | 0 | 292.69 | 0 | 0.605 | - |
| beanery | maker | physical | True | 0.872 | 45 | 0.778 | 0 | 15 | 0 | 291.35 | 0 | 0.68 | - |
| voltmart | maker | physical | True | 0.788 | 16 | 0.938 | 0 | 2 | 0 | 130.85 | 0 | 0.38 | - |
| hearth | maker | physical | True | 0.805 | 45 | 0.378 | 2 | 5 | 0 | 122.23 | 0 | 0.385 | - |
| inkwell | maker | physical | True | 0.591 | 39 | 0.59 | 0 | 5 | 0 | 95.13 | 0 | 0.244 | - |
| kettle-co | maker | physical | True | 0.658 | 23 | 0.435 | 0 | 2 | 0 | 55.69 | 0 | 0.175 | - |
| pagehouse | maker | physical | True | 0.816 | 35 | 0.576 | 0 | 2 | 0 | 32.68 | 0 | 0.326 | - |
| loomworks | maker | physical | True | 0.899 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.037 | 17 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.926 | 38 | 0.895 | 0 | 4 | 0 | 20.71 | 0 | 0.469 | - |
| wok-and-whisk | media | information | True | 0.567 | 50 | 0.86 | 0 | 5 | 0 | 17.24 | 0 | 0.325 | - |
| inference-weekly | media | information | True | 0.746 | 79 | 0.449 | 0 | 3 | 0 | 11.72 | 0 | 0.4 | - |
| lab-notes | media | information | True | 0.558 | 93 | 0.591 | 0 | 2 | 0 | 11.68 | 0 | 0.454 | - |
| macro-desk | media | information | True | 0.558 | 7 | 0.571 | 0 | 0 | 0 | 0 | 0 | 0.09 | - |
| alpha-leaks | media | information | False | 0.25 | 55 | 0.255 | 2 | 0 | 3 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| terra-agri | supplier | physical | True | 0.929 | 24 | 0.917 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.83 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.739 | 20 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.725 | 22 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] GPU market weekly: principal's interest in 'ai' is 0.86; utility 0.79; recommended by a friend
- `accept` training science: principal's interest in 'sports' is 0.80; utility 0.74; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `reject` Premium usb-c hub: flagged by a subscribed labeler / safety rules
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.68; utility 0.70; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` match analysis: principal's interest in 'sports' is 0.70; utility 0.62; x_rank position 3
- `reject` [report] agent protocol deep dive: relevant, but attention for this tick is used up
- `reject` [report] notes on LLM inference costs: relevant, but attention for this tick is used up
- `accept` ceramic mug set: principal's interest in 'home' is 0.68; utility 0.64; recommended by a friend
- `accept` rail pass hacks: principal's interest in 'travel' is 0.60; utility 0.55
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 5 agents interested in books, 5 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 6 agents interested in electronics, 6 not reached yet, 0 open intents, acceptance so far 33%
