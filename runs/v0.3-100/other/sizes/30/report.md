# Agora agent-network simulation report

30 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 19 | 213.61 |
| buyer-pull | 14 | 393.29 |
| friend | 3 | 87.46 |
| reviewer | 5 | 143.32 |

Sellers approached buyers 435 times; 0.3279 of the answered proposals were let through; 22.9 proposals per deal that began with one.
Buyers went looking 373 times (local search 164, asked producers 101, asked friends 70, asked reviewers 22, broadcast 16 intents); 26.6 lookups per deal that began with one.
Persons' needs: 18 of 35 met (0.514), 0.944 of those in the round they came up. 2 of 9 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 19 | 19 | 533.85 |
| physical | maker -> reviewer | 7 | 7 | 272.14 |
| information | media -> person | 6 | 6 | 20.18 |
| information | data -> media | 9 | 9 | 11.51 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 13, 'media': 57, 'reviewer': 10, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 6 | 119.0 | 0 | 0 | 18 | 0 | 26.6 |
| pagehouse | maker | 5 | 95.63 | 0 | 0 | 2 | 0 | 35.13 |
| voltmart | maker | 1 | 76.34 | 0 | 0 | 1 | 0 | 26.84 |
| ridgeline | maker | 12 | 438.41 | 0 | 0 | 26 | 0 | 91.91 |
| inference-weekly | media | 4 | 13.69 | 7 | 9.07 | 27 | 3 | - |
| macro-desk | media | 2 | 6.0 | 2 | 2.44 | 17 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 5 | 204.13 | 11 | 26 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 5 | 2 | - |
| c00 | creator | 0 | 0 | 1 | 19.51 | 0 | 84 | - |

## Supply chain (derived demand)

- input_orders: 9
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 9
- data_spend: 11.51
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 9
- orders_by_first_touch: {'seller-push': 9}
- makers_units_sold: 24
- makers_units_unsold: 134
- makers_unsold_at_cost: 4055.7
- makers_inputs_left: 142
- makers_markdowns: 44

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 5 | 204.13 | 5 | 0.027 | 22 | 3.78 | 6 | 9 | 0.61 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 4 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 13
- mean_true_quality_bought: 0.7352
- share_bought_with_test_results: 0.769
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 5
- evidence_requests: 22

## Totals

| metric | value |
|---|---|
| gmv | 837.68 |
| deals_completed | 41 |
| deals_refunded | 4 |
| platform_fee | 0.0 |
| escrow_fees | 4.61 |
| deals_by_escrow | {'escrow-a': 36, 'escrow-b': 5} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 4.91 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 147 |
| needs_created | 39 |
| a2a_messages | 2758 |
| intents | 16 |
| forwards | 54 |
| blocks | 9 |
| subscriptions | 22 |
| honest_proposals | 132 |
| honest_acceptance | 0.8409 |
| reputation_vs_quality_spearman | 0.611 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 6 | 0.4641 | 0.6333 | 0.1333 | 1.25 | 0.545 | 0.0 | 2.83 | 43.8 |
| base skills only | 5 | 0.4557 | 0.5618 | 0.1011 | 1.48 | 0.462 | 0.0 | 1.6 | 14.46 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 19, 'unsafe': 24, 'attention-budget': 8, 'too-expensive': 1, 'blocked': 1}; base skills only: {'off-topic': 6, 'disliked-category': 4, 'attention-budget': 5, 'unsafe': 15, 'blocked': 1, 'not-shippable': 10}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.89 after learning vs 0.899 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 5 | 0.588 | 38.6 |
| subscribers | 5 | 0.467 | 16.4 |
| private | 1 | 0.333 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 5 | 0 | 1.0 | 6 | 36 | 573 |
| 1 | 3 | 1 / 2 / 0 / 0 | 0 | 1 | 0 | 0.9048 | 21 | 32 | 255 |
| 2 | 5 | 2 / 3 / 0 / 0 | 1 | 1 | 0 | 0.8125 | 16 | 27 | 241 |
| 3 | 6 | 5 / 0 / 1 / 0 | 1 | 0 | 0 | 0.8571 | 14 | 19 | 249 |
| 4 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7143 | 14 | 20 | 170 |
| 5 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 0 | 1.0 | 14 | 19 | 169 |
| 6 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 1 | 19 | 115 |
| 7 | 5 | 2 / 1 / 0 / 2 | 2 | 0 | 0 | 0.5 | 2 | 19 | 174 |
| 8 | 3 | 2 / 1 / 0 / 0 | 2 | 0 | 0 | 0.5 | 2 | 20 | 151 |
| 9 | 3 | 2 / 0 / 0 / 1 | 1 | 0 | 0 | 0.7857 | 14 | 19 | 195 |
| 10 | 3 | 1 / 1 / 1 / 0 | 1 | 0 | 0 | 0.7857 | 14 | 19 | 200 |
| 11 | 6 | 2 / 1 / 1 / 2 | 0 | 0 | 0 | 0.8571 | 14 | 19 | 266 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.572 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.386 | - |
| tickstream | data | information | True | 0.8 | 13 | 1.0 | 0 | 9 | 0 | 11.42 | 0 | 0.88 | - |
| ridgeline | maker | physical | True | 0.893 | 26 | 0.846 | 0 | 12 | 0 | 438.41 | 0 | 1.0 | - |
| beanery | maker | physical | True | 0.723 | 18 | 1.0 | 0 | 6 | 0 | 119.0 | 0 | 0.748 | - |
| pagehouse | maker | physical | True | 0.574 | 2 | 0.0 | 0 | 5 | 0 | 95.63 | 0 | 0.782 | - |
| voltmart | maker | physical | True | 0.781 | 1 | 0.0 | 0 | 1 | 0 | 76.34 | 0 | 0.178 | - |
| brandz-outlet | maker | physical | False | 0.05 | 268 | 0.019 | 14 | 2 | 4 | 67.67 | 0 | 0.065 | scam-risk |
| inference-weekly | media | information | True | 0.769 | 27 | 0.741 | 0 | 4 | 0 | 13.69 | 0 | 0.702 | - |
| macro-desk | media | information | True | 0.798 | 17 | 0.765 | 0 | 2 | 0 | 6.0 | 0 | 0.455 | - |
| alpha-leaks | media | information | False | 0.25 | 30 | 0.8 | 0 | 0 | 0 | 0 | 0 | 0.133 | - |
| bench-lab | reviewer | information | True | 0.8 | 11 | 0.727 | 0 | 0 | 0 | 0 | 0 | 0.719 | - |
| deal-radar | reviewer | information | False | 0.1 | 5 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0.525 | - |
| terra-agri | supplier | physical | True | 0.625 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.778 | 9 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `intent` need-a09745ec20: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `intent` need-f529f2f6cc: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `accept` CRISPR explainer: principal's interest in 'science' is 0.80; utility 0.68; recommended by a friend
- `reject` Premium mechanical keyboard: flagged by a subscribed labeler / safety rules
- `accept` [test] mechanical keyboard: principal's interest in 'electronics' is 0.60; utility 0.52
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.85; utility 0.67; x_rank position 3
- `accept` wool socks: principal's interest in 'apparel' is 0.58; utility 0.55; x_rank position 5
- `accept` water filter: exploring 'outdoor', which the principal never rated (picked by x_rank)
- `accept` [test] Premium usb-c hub: principal's interest in 'electronics' is 0.48; utility 0.43; recommended by a friend
- `accept` CRISPR explainer: free and matches need 'need a good read on battery chemistry (science)' (fit 0.70)
- `intent` need-4d88e2f0c0: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 3 agents interested in electronics, 3 not reached yet, 0 open intents, acceptance so far 33%
