# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 15. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 62 | 1477.2 |
| buyer-pull | 38 | 977.2 |
| friend | 16 | 332.87 |
| reviewer | 0 | 0 |

Sellers approached buyers 865 times; 0.4727 of the answered proposals were let through; 14.0 proposals per deal that began with one.
Buyers went looking 250 times (local search 199, asked producers 6, asked friends 3, asked reviewers 41, broadcast 1 intents); 6.6 lookups per deal that began with one.
Persons' needs: 58 of 66 met (0.879), 0.793 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 96 | 96 | 2665.46 |
| information | media -> person | 20 | 20 | 121.81 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 218}.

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

- persons_goods_bought_for_needs: 36
- mean_true_quality_bought: 0.7276
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 5
- bought_via_reviewer_endorsement: 0
- evidence_requests: 41

## Totals

| metric | value |
|---|---|
| gmv | 2787.27 |
| deals_completed | 116 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 16.66 |
| deals_by_escrow | {'escrow-a': 79, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 16.04 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 199 |
| needs_created | 77 |
| a2a_messages | 5602 |
| intents | 1 |
| forwards | 334 |
| blocks | 18 |
| subscriptions | 82 |
| honest_proposals | 479 |
| honest_acceptance | 0.7678 |
| reputation_vs_quality_spearman | 0.559 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5222 | 0.6263 | 0.0368 | 2.64 | 0.844 | 0.0 | 4.25 | 37.76 |
| base skills only | 12 | 0.5403 | 0.6443 | 0.0336 | 2.48 | 0.912 | 0.0 | 5.42 | 63.02 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 21, 'too-expensive': 6, 'attention-budget': 36, 'unsafe': 150, 'disliked-category': 4}; base skills only: {'off-topic': 16, 'disliked-category': 13, 'attention-budget': 10, 'too-expensive': 13, 'not-shippable': 18, 'unsafe': 31}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.895 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.853 | 46.5 |
| subscribers | 8 | 0.9 | 27.2 |
| private | 3 | 0.917 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 0 / 5 / 0 / 0 | 0 | 0 | 0 | 0.7273 | 11 | 24 | 895 |
| 1 | 7 | 4 / 2 / 1 / 0 | 0 | 0 | 0 | 0.8936 | 48 | 48 | 491 |
| 2 | 14 | 9 / 3 / 2 / 0 | 0 | 0 | 0 | 0.7255 | 51 | 43 | 539 |
| 3 | 10 | 5 / 1 / 4 / 0 | 0 | 0 | 0 | 0.8235 | 51 | 29 | 464 |
| 4 | 12 | 7 / 3 / 2 / 0 | 0 | 0 | 0 | 0.7818 | 55 | 24 | 489 |
| 5 | 13 | 8 / 3 / 2 / 0 | 0 | 0 | 0 | 0.7797 | 59 | 24 | 505 |
| 6 | 4 | 1 / 3 / 0 / 0 | 0 | 0 | 0 | 0.9091 | 11 | 24 | 240 |
| 7 | 7 | 1 / 5 / 1 / 0 | 0 | 0 | 0 | 1.0 | 7 | 25 | 292 |
| 8 | 8 | 0 / 5 / 3 / 0 | 0 | 0 | 0 | 1.0 | 1 | 24 | 257 |
| 9 | 14 | 11 / 3 / 0 / 0 | 0 | 0 | 0 | 0.7742 | 61 | 24 | 482 |
| 10 | 8 | 7 / 0 / 1 / 0 | 0 | 0 | 0 | 0.6557 | 61 | 24 | 426 |
| 11 | 14 | 9 / 5 / 0 / 0 | 0 | 0 | 0 | 0.6935 | 63 | 24 | 522 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hearth | maker | physical | True | 0.732 | 67 | 0.821 | 0 | 34 | 0 | 941.78 | 0 | 1.0 | - |
| ridgeline | maker | physical | True | 0.655 | 72 | 0.873 | 0 | 23 | 0 | 895.85 | 0 | 0.885 | - |
| pagehouse | maker | physical | True | 0.902 | 34 | 0.882 | 0 | 29 | 0 | 533.88 | 0 | 0.895 | - |
| beanery | maker | physical | True | 0.759 | 7 | 1.0 | 0 | 8 | 0 | 156.41 | 0 | 0.569 | - |
| voltmart | maker | physical | True | 0.597 | 6 | 0.75 | 0 | 1 | 0 | 71.39 | 2 | 0.18 | - |
| loomworks | maker | physical | True | 0.672 | 9 | 1.0 | 0 | 1 | 0 | 37.06 | 0 | 0.119 | - |
| brandz-outlet | maker | physical | False | 0.05 | 337 | 0.066 | 12 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| pitchside | media | information | True | 0.606 | 59 | 0.746 | 0 | 6 | 0 | 32.46 | 0 | 0.546 | - |
| inference-weekly | media | information | True | 0.778 | 52 | 0.654 | 0 | 5 | 0 | 27.17 | 0 | 0.444 | - |
| wok-and-whisk | media | information | True | 0.665 | 54 | 0.778 | 0 | 4 | 0 | 26.14 | 0 | 0.376 | - |
| macro-desk | media | information | True | 0.712 | 63 | 0.73 | 0 | 3 | 0 | 19.81 | 0 | 0.487 | - |
| lab-notes | media | information | True | 0.934 | 56 | 0.607 | 0 | 2 | 0 | 12.62 | 0 | 0.381 | - |
| alpha-leaks | media | information | False | 0.25 | 49 | 0.367 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |

## Sample decisions (with the reasons agents recorded)

- `accept` [report] Kyoto on a budget: principal's interest in 'travel' is 0.54; utility 0.47
- `reject` Premium mechanical keyboard: flagged by a subscribed labeler / safety rules
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` training science: principal's interest in 'sports' is 0.80; utility 0.75
- `accept` headlamp: principal's interest in 'outdoor' is 0.72; utility 0.69
- `reject` Premium mechanical keyboard: does not match what the principal likes
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.82; utility 0.79; x_rank position 0
- `accept` [report] match analysis: principal's interest in 'sports' is 0.50; utility 0.29; x_rank position 2
- `accept` fusion progress recap: exploring 'science', which the principal never rated (picked by x_rank)
- `accept` usb-c hub: principal's interest in 'electronics' is 0.60; utility 0.54
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.38; utility 0.38; recommended by a friend
- `reject` league preview: does not match what the principal likes
