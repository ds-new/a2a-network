# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 8. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 76 | 2048.06 |
| buyer-pull | 42 | 1262.86 |
| friend | 26 | 587.48 |
| reviewer | 0 | 0 |

Sellers approached buyers 963 times; 0.4709 of the answered proposals were let through; 12.7 proposals per deal that began with one.
Buyers went looking 212 times (local search 179, asked producers 0, asked friends 0, asked reviewers 33, broadcast 0 intents); 5.0 lookups per deal that began with one.
Persons' needs: 54 of 63 met (0.857), 0.796 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 120 | 120 | 3764.37 |
| information | media -> person | 24 | 24 | 134.03 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 206}.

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

- persons_goods_bought_for_needs: 33
- mean_true_quality_bought: 0.7628
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 3898.4 |
| deals_completed | 144 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 23.12 |
| deals_by_escrow | {'escrow-a': 107, 'escrow-b': 37} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 21.74 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 175 |
| needs_created | 70 |
| a2a_messages | 6250 |
| intents | 0 |
| forwards | 486 |
| blocks | 22 |
| subscriptions | 91 |
| honest_proposals | 552 |
| honest_acceptance | 0.721 |
| reputation_vs_quality_spearman | 0.725 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5461 | 0.6545 | 0.0229 | 3.03 | 0.75 | 0.0 | 6.67 | 88.05 |
| base skills only | 12 | 0.5699 | 0.6471 | 0.0364 | 2.48 | 0.943 | 0.0 | 5.33 | 62.59 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 5, 'off-topic': 24, 'attention-budget': 76, 'too-expensive': 24, 'unsafe': 66}; base skills only: {'off-topic': 7, 'attention-budget': 15, 'disliked-category': 4, 'unsafe': 51, 'too-expensive': 4}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.868 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.812 | 55.5 |
| subscribers | 8 | 0.85 | 24.9 |
| private | 3 | 1.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 2 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8889 | 18 | 36 | 1000 |
| 1 | 10 | 7 / 0 / 3 / 0 | 0 | 0 | 0 | 0.7931 | 58 | 28 | 509 |
| 2 | 14 | 11 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7969 | 64 | 25 | 565 |
| 3 | 11 | 7 / 3 / 1 / 0 | 0 | 0 | 0 | 0.6769 | 65 | 47 | 519 |
| 4 | 16 | 10 / 3 / 3 / 0 | 0 | 0 | 0 | 0.7879 | 66 | 29 | 583 |
| 5 | 12 | 8 / 1 / 3 / 0 | 0 | 0 | 0 | 0.6923 | 65 | 23 | 512 |
| 6 | 7 | 3 / 2 / 2 / 0 | 0 | 0 | 0 | 0.8333 | 6 | 23 | 301 |
| 7 | 18 | 3 / 12 / 3 / 0 | 0 | 0 | 0 | 1.0 | 5 | 29 | 428 |
| 8 | 11 | 3 / 6 / 2 / 0 | 0 | 0 | 0 | 0.5 | 4 | 24 | 302 |
| 9 | 22 | 11 / 7 / 4 / 0 | 0 | 0 | 0 | 0.75 | 68 | 24 | 668 |
| 10 | 13 | 8 / 2 / 3 / 0 | 0 | 0 | 0 | 0.5143 | 70 | 24 | 477 |
| 11 | 5 | 3 / 1 / 1 / 0 | 0 | 0 | 0 | 0.7143 | 63 | 24 | 386 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hearth | maker | physical | True | 0.914 | 80 | 0.713 | 0 | 34 | 0 | 881.34 | 0 | 1.0 | - |
| voltmart | maker | physical | True | 0.807 | 21 | 0.762 | 0 | 11 | 0 | 751.96 | 0 | 0.666 | - |
| ridgeline | maker | physical | True | 0.779 | 45 | 0.844 | 0 | 15 | 0 | 731.36 | 0 | 0.704 | - |
| beanery | maker | physical | True | 0.935 | 66 | 0.803 | 0 | 31 | 0 | 637.26 | 0 | 0.862 | - |
| loomworks | maker | physical | True | 0.558 | 26 | 0.962 | 0 | 15 | 0 | 475.24 | 0 | 0.534 | - |
| pagehouse | maker | physical | True | 0.605 | 44 | 0.932 | 0 | 14 | 0 | 247.56 | 0 | 0.574 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.051 | 11 | 0 | 6 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.911 | 91 | 0.582 | 0 | 11 | 0 | 53.2 | 0 | 0.626 | - |
| inference-weekly | media | information | True | 0.705 | 82 | 0.634 | 0 | 6 | 0 | 40.44 | 0 | 0.378 | - |
| macro-desk | media | information | True | 0.814 | 35 | 0.4 | 0 | 5 | 0 | 27.09 | 0 | 0.393 | - |
| pitchside | media | information | True | 0.783 | 15 | 1.0 | 0 | 1 | 0 | 4.83 | 0 | 0.178 | - |
| wok-and-whisk | media | information | True | 0.745 | 47 | 0.723 | 0 | 1 | 0 | 3.26 | 0 | 0.225 | - |
| alpha-leaks | media | information | False | 0.25 | 75 | 0.507 | 0 | 0 | 1 | 0 | 0 | 0.0 | fraud |

## Sample decisions (with the reasons agents recorded)

- `accept` history of computing: exploring 'books', which the principal never rated (picked by x_rank)
- `accept` history of computing: exploring 'books', which the principal never rated (picked by x_rank)
- `reject` espresso blend: does not match what the principal likes
- `accept` wool socks: principal's interest in 'apparel' is 0.65; utility 0.43; recommended by a friend
- `accept` Patagonia trek log: exploring 'travel', which the principal never rated
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.75; utility 0.69; recommended by a friend
- `accept` [report] GPU market weekly: principal's interest in 'ai' is 0.75; utility 0.43
- `reject` match analysis: does not match what the principal likes
- `accept` usb-c hub: principal's interest in 'electronics' is 0.70; utility 0.62
- `reject` [report] commodities note: above the principal's price ceiling
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
