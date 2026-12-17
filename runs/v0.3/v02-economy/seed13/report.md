# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 13. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 71 | 1923.31 |
| buyer-pull | 27 | 1085.39 |
| friend | 18 | 350.24 |
| reviewer | 0 | 0 |

Sellers approached buyers 900 times; 0.4649 of the answered proposals were let through; 12.7 proposals per deal that began with one.
Buyers went looking 222 times (local search 172, asked producers 7, asked friends 0, asked reviewers 41, broadcast 2 intents); 8.2 lookups per deal that began with one.
Persons' needs: 61 of 69 met (0.884), 0.902 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 101 | 101 | 3289.13 |
| information | media -> person | 15 | 15 | 69.81 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 186}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|

## Supply chain (derived demand)

- input_orders: 0
- goods_lots: 0
- goods_units: 0
- goods_spend: 0
- datasets_bought: 0
- data_spend: 0
- mean_discount_off_list: None
- quotes_compared_per_order: None
- production_blocked: 0
- shortages_reported: 0
- input_needs_opened: 0
- orders_by_first_touch: {}
- makers_units_sold: 0
- makers_units_unsold: 0
- makers_unsold_at_cost: 0
- makers_inputs_left: 0
- makers_markdowns: 0

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|

- persons_goods_bought_for_needs: 37
- mean_true_quality_bought: 0.7192
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 3358.94 |
| deals_completed | 116 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 18.94 |
| deals_by_escrow | {'escrow-a': 91, 'escrow-b': 25} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 10.42 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 169 |
| needs_created | 81 |
| a2a_messages | 5733 |
| intents | 2 |
| forwards | 405 |
| blocks | 21 |
| subscriptions | 84 |
| honest_proposals | 527 |
| honest_acceptance | 0.729 |
| reputation_vs_quality_spearman | 0.471 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5495 | 0.6473 | 0.0371 | 2.99 | 0.884 | 0.0 | 6.25 | 62.73 |
| base skills only | 12 | 0.521 | 0.633 | 0.0337 | 2.06 | 0.885 | 0.0 | 3.42 | 30.76 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 11, 'disliked-category': 5, 'attention-budget': 65, 'too-expensive': 29, 'unsafe': 135}; base skills only: {'disliked-category': 6, 'off-topic': 16, 'not-shippable': 25, 'attention-budget': 3, 'too-expensive': 4, 'unsafe': 38}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.853 after learning vs 0.902 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.851 | 48.5 |
| subscribers | 8 | 0.929 | 28.5 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 0.875 | 8 | 36 | 876 |
| 1 | 9 | 7 / 2 / 0 / 0 | 0 | 0 | 0 | 0.7059 | 51 | 52 | 485 |
| 2 | 10 | 9 / 1 / 0 / 0 | 0 | 0 | 0 | 0.7736 | 53 | 22 | 513 |
| 3 | 15 | 6 / 5 / 4 / 0 | 0 | 0 | 0 | 0.7368 | 57 | 28 | 588 |
| 4 | 9 | 5 / 1 / 3 / 0 | 0 | 0 | 0 | 0.7742 | 63 | 30 | 463 |
| 5 | 16 | 14 / 2 / 0 / 0 | 0 | 0 | 0 | 0.7377 | 63 | 24 | 519 |
| 6 | 7 | 3 / 4 / 0 / 0 | 0 | 0 | 0 | 0.7333 | 15 | 24 | 291 |
| 7 | 8 | 1 / 4 / 3 / 0 | 0 | 0 | 0 | 0.75 | 4 | 24 | 259 |
| 8 | 5 | 0 / 5 / 0 / 0 | 0 | 0 | 0 | 0.75 | 4 | 24 | 208 |
| 9 | 10 | 7 / 2 / 1 / 0 | 0 | 0 | 0 | 0.8116 | 70 | 24 | 469 |
| 10 | 20 | 15 / 1 / 4 / 0 | 0 | 0 | 0 | 0.7059 | 68 | 24 | 629 |
| 11 | 7 | 4 / 0 / 3 / 0 | 0 | 0 | 0 | 0.5833 | 71 | 24 | 433 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ridgeline | maker | physical | True | 0.601 | 61 | 0.836 | 0 | 23 | 0 | 952.98 | 0 | 0.942 | - |
| voltmart | maker | physical | True | 0.763 | 17 | 0.882 | 0 | 13 | 0 | 846.48 | 0 | 0.858 | - |
| beanery | maker | physical | True | 0.824 | 80 | 0.775 | 0 | 32 | 0 | 759.34 | 0 | 0.998 | - |
| hearth | maker | physical | True | 0.93 | 64 | 0.8 | 0 | 21 | 0 | 459.82 | 0 | 0.945 | - |
| pagehouse | maker | physical | True | 0.898 | 25 | 0.962 | 0 | 11 | 0 | 206.03 | 1 | 0.605 | - |
| loomworks | maker | physical | True | 0.899 | 16 | 0.812 | 0 | 1 | 0 | 38.57 | 0 | 0.296 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.051 | 8 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| inference-weekly | media | information | True | 0.818 | 48 | 0.417 | 0 | 5 | 0 | 18.38 | 0 | 0.531 | - |
| wok-and-whisk | media | information | True | 0.631 | 76 | 0.75 | 0 | 3 | 0 | 17.13 | 0 | 0.405 | - |
| lab-notes | media | information | True | 0.826 | 66 | 0.576 | 0 | 4 | 0 | 16.42 | 0 | 0.515 | - |
| pitchside | media | information | True | 0.726 | 43 | 0.837 | 0 | 3 | 0 | 14.43 | 0 | 0.432 | - |
| macro-desk | media | information | True | 0.812 | 31 | 0.548 | 0 | 0 | 0 | 0 | 0 | 0.491 | - |
| alpha-leaks | media | information | False | 0.25 | 37 | 0.486 | 1 | 0 | 1 | 0 | 0 | 0.0 | fraud |

## Sample decisions (with the reasons agents recorded)

- `accept` FX weekly: free and matches need 'need a good read on commodities note (markets)' (fit 0.77)
- `accept` cold brew concentrate: principal's interest in 'coffee' is 0.79; utility 0.76
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` transfer rumours: principal's interest in 'sports' is 0.78; utility 0.71
- `accept` FX weekly: exploring 'markets', which the principal never rated
- `reject` rain jacket: above the principal's price ceiling
- `reject` [report] RL fine-tuning tricks: above the principal's price ceiling
- `reject` GPU market weekly: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` agent protocol deep dive: principal's interest in 'ai' is 0.71; utility 0.65
- `accept` [report] notes on LLM inference costs: principal's interest in 'ai' is 0.71; utility 0.64
- `accept` fusion progress recap: exploring 'science', which the principal never rated
