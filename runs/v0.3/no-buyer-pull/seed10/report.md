# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 118 | 4263.41 |
| buyer-pull | 0 | 0 |
| friend | 23 | 347.39 |
| reviewer | 0 | 0 |

Sellers approached buyers 1510 times; 0.4695 of the answered proposals were let through; 12.8 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 36 of 52 met (0.692), 0.611 of those in the round they came up. 9 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 95 | 95 | 3341.31 |
| physical | supplier -> maker | 1 | 40 | 1138.4 |
| information | media -> person | 23 | 23 | 93.32 |
| information | creator -> person | 8 | 8 | 21.6 |
| information | data -> media | 14 | 14 | 16.17 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 37, 'media': 215, 'reviewer': 0, 'creator': 62}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 157.76 | 0 | 0 | 21 | 0 | 49.96 |
| pagehouse | maker | 3 | 47.06 | 0 | 0 | 15 | 0 | 10.76 |
| voltmart | maker | 2 | 128.95 | 0 | 0 | 16 | 0 | 29.95 |
| ridgeline | maker | 8 | 261.56 | 0 | 0 | 41 | 0 | 63.56 |
| loomworks | maker | 13 | 431.1 | 0 | 0 | 40 | 0 | 109.35 |
| hearth | maker | 24 | 608.24 | 0 | 0 | 68 | 0 | 177.04 |
| kettle-co | maker | 9 | 209.16 | 0 | 0 | 43 | 0 | 39.76 |
| inkwell | maker | 5 | 79.0 | 0 | 0 | 23 | 0 | 18.5 |
| circuitry | maker | 12 | 819.97 | 1 | 1138.4 | 55 | 0 | 225.97 |
| summit-gear | maker | 12 | 564.25 | 0 | 0 | 46 | 0 | 168.25 |
| inference-weekly | media | 4 | 11.93 | 2 | 2.23 | 52 | 0 | - |
| macro-desk | media | 3 | 13.08 | 2 | 2.12 | 51 | 0 | - |
| lab-notes | media | 6 | 28.24 | 4 | 4.85 | 68 | 0 | - |
| pitchside | media | 7 | 26.22 | 4 | 4.65 | 49 | 0 | - |
| wok-and-whisk | media | 3 | 9.74 | 2 | 2.32 | 52 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 5 | 12.72 | 1 | 3.84 | 48 | 0 | - |
| c08 | creator | 1 | 2.6 | 7 | 256.37 | 22 | 0 | - |
| c16 | creator | 2 | 5.09 | 6 | 116.75 | 41 | 0 | - |

## Supply chain (derived demand)

- input_orders: 15
- goods_lots: 1
- goods_units: 40
- goods_spend: 1138.4
- datasets_bought: 14
- data_spend: 16.17
- mean_discount_off_list: 0.1876
- quotes_compared_per_order: 1.0
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 15
- orders_by_first_touch: {'seller-push': 15}
- makers_units_sold: 95
- makers_units_unsold: 323
- makers_unsold_at_cost: 8782.95
- makers_inputs_left: 402
- makers_markdowns: 110

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 17 | 0.454 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 11 | 0.329 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 26
- mean_true_quality_bought: 0.7695
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 0
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 4610.8 |
| deals_completed | 141 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 26.28 |
| deals_by_escrow | {'escrow-a': 106, 'escrow-b': 35} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 19.11 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 338 |
| needs_created | 66 |
| a2a_messages | 7445 |
| intents | 0 |
| forwards | 395 |
| blocks | 22 |
| subscriptions | 105 |
| honest_proposals | 863 |
| honest_acceptance | 0.7736 |
| reputation_vs_quality_spearman | 0.49 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.6013 | 0.7287 | 0.0359 | 3.1 | 0.711 | 0.0 | 7.17 | 129.01 |
| base skills only | 12 | 0.5949 | 0.7106 | 0.0386 | 2.16 | 0.643 | 0.0 | 3.33 | 35.57 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 7, 'disliked-category': 3, 'attention-budget': 112, 'too-expensive': 6, 'unsafe': 62}; base skills only: {'off-topic': 11, 'attention-budget': 41, 'unsafe': 38, 'too-expensive': 2, 'disliked-category': 3}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.898 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.71 | 66.1 |
| subscribers | 8 | 0.824 | 30.6 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 3 / 0 / 0 / 0 | 0 | 0 | 0 | 0.7917 | 24 | 45 | 1151 |
| 1 | 12 | 11 / 0 / 1 / 0 | 1 | 0 | 0 | 0.8542 | 97 | 51 | 677 |
| 2 | 14 | 13 / 0 / 1 / 0 | 2 | 0 | 0 | 0.7475 | 100 | 60 | 701 |
| 3 | 13 | 12 / 0 / 1 / 0 | 2 | 0 | 0 | 0.7212 | 105 | 60 | 707 |
| 4 | 21 | 19 / 0 / 2 / 0 | 2 | 0 | 0 | 0.7723 | 103 | 60 | 782 |
| 5 | 17 | 14 / 0 / 3 / 0 | 2 | 0 | 0 | 0.7526 | 99 | 60 | 714 |
| 6 | 7 | 3 / 0 / 4 / 0 | 0 | 0 | 0 | 0.8889 | 18 | 42 | 340 |
| 7 | 3 | 2 / 0 / 1 / 0 | 1 | 0 | 0 | 0.75 | 12 | 42 | 219 |
| 8 | 2 | 1 / 0 / 1 / 0 | 1 | 0 | 0 | 0.75 | 8 | 42 | 197 |
| 9 | 19 | 17 / 0 / 2 / 0 | 2 | 0 | 0 | 0.8058 | 108 | 42 | 727 |
| 10 | 15 | 14 / 0 / 1 / 0 | 1 | 0 | 0 | 0.7525 | 103 | 42 | 652 |
| 11 | 15 | 9 / 0 / 6 / 0 | 1 | 0 | 0 | 0.7647 | 86 | 42 | 578 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.685 | 48 | 0.646 | 0 | 5 | 0 | 12.72 | 0 | 0.433 | - |
| c16 | creator | information | True | 0.868 | 41 | 0.488 | 0 | 2 | 0 | 5.09 | 0 | 0.519 | - |
| c08 | creator | information | True | 0.669 | 22 | 0.5 | 0 | 1 | 0 | 2.6 | 0 | 0.568 | - |
| fieldwire | data | information | True | 0.76 | 17 | 1.0 | 0 | 8 | 0 | 9.01 | 0 | 0.971 | - |
| tickstream | data | information | True | 0.745 | 20 | 1.0 | 0 | 6 | 0 | 7.02 | 0 | 0.811 | - |
| circuitry | maker | physical | True | 0.777 | 55 | 0.833 | 0 | 12 | 0 | 819.97 | 0 | 0.82 | - |
| hearth | maker | physical | True | 0.738 | 68 | 0.806 | 0 | 24 | 0 | 608.24 | 0 | 0.996 | - |
| summit-gear | maker | physical | True | 0.936 | 46 | 0.826 | 0 | 12 | 0 | 564.25 | 0 | 0.797 | - |
| loomworks | maker | physical | True | 0.909 | 40 | 0.865 | 0 | 13 | 0 | 431.1 | 0 | 0.757 | - |
| ridgeline | maker | physical | True | 0.644 | 41 | 0.743 | 0 | 8 | 0 | 261.56 | 0 | 0.248 | - |
| kettle-co | maker | physical | True | 0.64 | 43 | 0.905 | 0 | 9 | 0 | 209.16 | 0 | 0.498 | - |
| beanery | maker | physical | True | 0.663 | 21 | 0.85 | 0 | 7 | 0 | 157.76 | 0 | 0.452 | - |
| voltmart | maker | physical | True | 0.938 | 16 | 0.533 | 1 | 2 | 0 | 128.95 | 0 | 0.289 | - |
| inkwell | maker | physical | True | 0.793 | 23 | 0.957 | 0 | 5 | 0 | 79.0 | 0 | 0.528 | - |
| pagehouse | maker | physical | True | 0.671 | 15 | 0.933 | 0 | 3 | 0 | 47.06 | 0 | 0.226 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.034 | 23 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.683 | 68 | 0.657 | 0 | 6 | 0 | 28.24 | 0 | 0.582 | - |
| pitchside | media | information | True | 0.655 | 49 | 0.694 | 0 | 7 | 0 | 26.22 | 0 | 0.627 | - |
| macro-desk | media | information | True | 0.681 | 51 | 0.686 | 0 | 3 | 0 | 13.08 | 0 | 0.499 | - |
| inference-weekly | media | information | True | 0.861 | 52 | 0.596 | 0 | 4 | 0 | 11.93 | 0 | 0.5 | - |
| wok-and-whisk | media | information | True | 0.819 | 52 | 0.885 | 0 | 3 | 0 | 9.74 | 0 | 0.545 | - |
| alpha-leaks | media | information | False | 0.25 | 59 | 0.439 | 3 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.687 | 16 | 1.0 | 0 | 1 | 0 | 1132.71 | 0 | 0.321 | - |
| terra-agri | supplier | physical | True | 0.672 | 19 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| millworks | supplier | physical | True | 0.656 | 16 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.811 | 24 | 0.917 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` transfer rumours: free and matches need 'need a good read on transfer rumours (sports)' (fit 1.00)
- `accept` [report] training science: principal's interest in 'sports' is 0.65; utility 0.63; recommended by a friend
- `accept` training science: principal's interest in 'sports' is 0.65; utility 0.59; recommended by a friend
- `accept` FX weekly: principal's interest in 'markets' is 0.95; utility 0.89; recommended by a friend
- `accept` match analysis: principal's interest in 'sports' is 0.93; utility 0.87
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.81; utility 0.74; x_rank position 3
- `reject` agent protocol deep dive: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `reject` Premium wireless earbuds: flagged by a subscribed labeler / safety rules
- `accept` water filter: principal's interest in 'outdoor' is 0.80; utility 0.76
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 1 agents interested in books, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 5 agents interested in electronics, 5 not reached yet, 0 open intents, acceptance so far 33%
