# Agora agent-network simulation report

20 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 4 | 7.99 |
| buyer-pull | 6 | 146.51 |
| friend | 0 | 0 |
| reviewer | 0 | 0 |

Sellers approached buyers 196 times; 0.2784 of the answered proposals were let through; 49.0 proposals per deal that began with one.
Buyers went looking 279 times (local search 124, asked producers 76, asked friends 47, asked reviewers 17, broadcast 15 intents); 46.5 lookups per deal that began with one.
Persons' needs: 3 of 20 met (0.15), 1.0 of those in the round they came up. 1 of 6 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> reviewer | 4 | 4 | 108.81 |
| physical | maker -> person | 2 | 2 | 37.7 |
| information | media -> person | 1 | 1 | 4.84 |
| information | data -> media | 3 | 3 | 3.15 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 5, 'media': 29, 'reviewer': 4, 'creator': 0}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 1 | 21.84 | 0 | 0 | 0 | 0 | 6.44 |
| pagehouse | maker | 3 | 56.28 | 0 | 0 | 2 | 0 | 19.98 |
| inference-weekly | media | 1 | 4.82 | 3 | 3.15 | 16 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 2 | 40.8 | 0 | 22 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 4 | 2 | - |
| c00 | creator | 0 | 0 | 1 | 18.85 | 0 | 84 | - |

## Supply chain (derived demand)

- input_orders: 3
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 3
- data_spend: 3.15
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 3
- orders_by_first_touch: {'seller-push': 3}
- makers_units_sold: 4
- makers_units_unsold: 49
- makers_unsold_at_cost: 675.4
- makers_inputs_left: 67
- makers_markdowns: 0

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 2 | 40.8 | 2 | 0.039 | 17 | 0 | 0 | 5 | 0.649 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 9 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 2
- mean_true_quality_bought: 0.5303
- share_bought_with_test_results: 1.0
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 17

## Totals

| metric | value |
|---|---|
| gmv | 154.5 |
| deals_completed | 10 |
| deals_refunded | 4 |
| platform_fee | 0.0 |
| escrow_fees | 0.77 |
| deals_by_escrow | {'escrow-a': 10, 'escrow-b': 0} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 0 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 70 |
| needs_created | 26 |
| a2a_messages | 1383 |
| intents | 15 |
| forwards | 13 |
| blocks | 2 |
| subscriptions | 5 |
| honest_proposals | 34 |
| honest_acceptance | 0.7647 |
| reputation_vs_quality_spearman | 0.464 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 2 | 0.0517 | 0.4 | 0.6 | 0.21 | 0.143 | 0.0 | 0.5 | 2.67 |
| base skills only | 3 | 0.3034 | 0.5179 | 0.2857 | 1.56 | 0.154 | 0.0 | 0.67 | 0.99 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 4, 'unsafe': 9}; base skills only: {'off-topic': 1, 'attention-budget': 2, 'unsafe': 19, 'blocked': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.926 after learning vs 0.916 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 2 | 0.111 | 32.0 |
| subscribers | 3 | 0.182 | 14.7 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 0 / 3 / 0 / 0 | 0 | 3 | 0 | - | 0 | 27 | 370 |
| 1 | 1 | 0 / 1 / 0 / 0 | 0 | 1 | 0 | 1.0 | 5 | 13 | 111 |
| 2 | 2 | 0 / 2 / 0 / 0 | 0 | 0 | 0 | 0.75 | 4 | 10 | 102 |
| 3 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 4 | 11 | 79 |
| 4 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 0 | 0.75 | 4 | 11 | 92 |
| 5 | 1 | 1 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 3 | 10 | 95 |
| 6 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 1 | 10 | 70 |
| 7 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | - | 0 | 10 | 69 |
| 8 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 0 | - | 0 | 10 | 83 |
| 9 | 1 | 1 / 0 / 0 / 0 | 1 | 0 | 0 | 0.3333 | 6 | 10 | 103 |
| 10 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 0.6667 | 3 | 10 | 98 |
| 11 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 0.75 | 4 | 10 | 111 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.826 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.578 | - |
| tickstream | data | information | True | 0.678 | 8 | 0.625 | 0 | 3 | 0 | 3.12 | 0 | 0.66 | - |
| brandz-outlet | maker | physical | False | 0.05 | 142 | 0.057 | 5 | 2 | 4 | 67.67 | 0 | 0.107 | scam-risk |
| pagehouse | maker | physical | True | 0.584 | 2 | 0.0 | 0 | 3 | 0 | 56.28 | 0 | 0.964 | - |
| beanery | maker | physical | True | 0.696 | 0 | - | 0 | 1 | 0 | 21.84 | 0 | 0.593 | - |
| inference-weekly | media | information | True | 0.781 | 16 | 0.812 | 0 | 1 | 0 | 4.82 | 0 | 0.595 | - |
| alpha-leaks | media | information | False | 0.25 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.143 | - |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.703 | - |
| deal-radar | reviewer | information | False | 0.1 | 4 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.801 | - |
| terra-agri | supplier | physical | True | 0.625 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `intent` need-18c0dc88ca: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `intent` need-cc345d026e: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `intent` need-f188471f26: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `reject` Premium wool socks: flagged by a subscribed labeler / safety rules
- `intent` need-ca272d3da2: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `reject` Premium wireless earbuds: flagged by a subscribed labeler / safety rules
- `reject` Premium wireless earbuds: flagged by a subscribed labeler / safety rules
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.73; utility 0.66
- `accept` [report] agent protocol deep dive: principal's interest in 'ai' is 0.73; utility 0.62
- `intent` need-42c01052df: search, producers and friends had nothing suitable; broadcasting a signed intent so producers can come to us
- `reject` Premium usb-c hub: producer is blocked
- `accept` agent protocol deep dive: exploring 'ai', which the principal never rated
- `buy` Premium wireless earbuds: best match for need 'Premium wireless earbuds': fit 1.00, trust 0.15, list 55.8 vs limit 58.59
- `buy` history of computing: best match for need 'history of computing': fit 1.00, trust 0.50, list 23.2 vs limit 24.36
