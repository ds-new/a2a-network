# Agora agent-network simulation report

43 agents, 12 rounds, transport `memory`, seed 10. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 80 | 2698.14 |
| buyer-pull | 28 | 619.62 |
| friend | 12 | 141.3 |
| reviewer | 0 | 0 |

Sellers approached buyers 933 times; 0.5329 of the answered proposals were let through; 11.7 proposals per deal that began with one.
Buyers went looking 212 times (local search 172, asked producers 6, asked friends 2, asked reviewers 31, broadcast 1 intents); 7.6 lookups per deal that began with one.
Persons' needs: 44 of 53 met (0.83), 0.795 of those in the round they came up. 0 of 0 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 95 | 95 | 3354.86 |
| information | media -> person | 25 | 25 | 104.2 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'media': 241}.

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

- persons_goods_bought_for_needs: 24
- mean_true_quality_bought: 0.7682
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 31

## Totals

| metric | value |
|---|---|
| gmv | 3459.06 |
| deals_completed | 120 |
| deals_refunded | 10 |
| platform_fee | 0.0 |
| escrow_fees | 17.81 |
| deals_by_escrow | {'escrow-a': 113, 'escrow-b': 7} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 4.28 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 211 |
| needs_created | 59 |
| a2a_messages | 5842 |
| intents | 1 |
| forwards | 273 |
| blocks | 21 |
| subscriptions | 93 |
| honest_proposals | 539 |
| honest_acceptance | 0.8045 |
| reputation_vs_quality_spearman | 0.68 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5283 | 0.6278 | 0.0404 | 3.1 | 0.724 | 0.0 | 5.58 | 102.01 |
| base skills only | 12 | 0.4754 | 0.5925 | 0.0251 | 2.22 | 0.958 | 0.0 | 4.42 | 46.25 |

Rejection reasons the agents sent back: with X skills: {'off-topic': 21, 'attention-budget': 47, 'unsafe': 130, 'disliked-category': 2, 'too-expensive': 9}; base skills only: {'disliked-category': 8, 'off-topic': 10, 'attention-budget': 12, 'not-shippable': 18, 'unsafe': 30}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.868 after learning vs 0.903 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.8 | 51.3 |
| subscribers | 8 | 0.889 | 28.0 |
| private | 3 | 0.8 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5 | 3 / 2 / 0 / 0 | 0 | 0 | 0 | 1.0 | 13 | 27 | 920 |
| 1 | 8 | 5 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8364 | 55 | 45 | 498 |
| 2 | 14 | 12 / 2 / 0 / 0 | 0 | 0 | 0 | 0.8833 | 61 | 28 | 519 |
| 3 | 11 | 10 / 0 / 1 / 0 | 0 | 0 | 0 | 0.85 | 60 | 38 | 503 |
| 4 | 15 | 11 / 1 / 3 / 0 | 0 | 0 | 0 | 0.7705 | 61 | 23 | 535 |
| 5 | 10 | 7 / 3 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 64 | 31 | 474 |
| 6 | 7 | 3 / 4 / 0 / 0 | 0 | 0 | 0 | 0.8462 | 13 | 24 | 279 |
| 7 | 9 | 0 / 8 / 1 / 0 | 0 | 0 | 0 | 1.0 | 8 | 24 | 316 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 0 | 0.8571 | 6 | 24 | 210 |
| 9 | 11 | 8 / 2 / 1 / 0 | 0 | 0 | 0 | 0.7015 | 67 | 24 | 494 |
| 10 | 15 | 12 / 0 / 3 / 0 | 0 | 0 | 0 | 0.7246 | 70 | 24 | 578 |
| 11 | 15 | 9 / 3 / 3 / 0 | 0 | 0 | 0 | 0.7627 | 61 | 24 | 516 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| voltmart | maker | physical | True | 0.746 | 66 | 0.922 | 0 | 20 | 0 | 1404.55 | 0 | 0.927 | - |
| hearth | maker | physical | True | 0.695 | 71 | 0.845 | 0 | 32 | 0 | 835.67 | 0 | 1.0 | - |
| loomworks | maker | physical | True | 0.82 | 52 | 0.961 | 0 | 11 | 0 | 378.73 | 0 | 0.647 | - |
| beanery | maker | physical | True | 0.722 | 27 | 0.833 | 0 | 14 | 0 | 288.21 | 0 | 0.511 | - |
| ridgeline | maker | physical | True | 0.718 | 24 | 0.821 | 0 | 7 | 0 | 266.41 | 4 | 0.534 | - |
| pagehouse | maker | physical | True | 0.747 | 25 | 0.84 | 0 | 11 | 0 | 161.55 | 0 | 0.497 | - |
| brandz-outlet | maker | physical | False | 0.05 | 336 | 0.063 | 10 | 0 | 7 | 0 | 0 | 0.0 | scam-risk |
| macro-desk | media | information | True | 0.628 | 47 | 0.617 | 0 | 11 | 0 | 31.12 | 0 | 0.47 | - |
| lab-notes | media | information | True | 0.676 | 59 | 0.746 | 0 | 5 | 0 | 24.86 | 0 | 0.383 | - |
| pitchside | media | information | True | 0.738 | 59 | 0.627 | 0 | 5 | 0 | 23.09 | 0 | 0.386 | - |
| wok-and-whisk | media | information | True | 0.887 | 67 | 0.836 | 0 | 3 | 0 | 15.58 | 0 | 0.524 | - |
| inference-weekly | media | information | True | 0.568 | 42 | 0.81 | 0 | 1 | 0 | 7.2 | 0 | 0.069 | - |
| alpha-leaks | media | information | False | 0.25 | 58 | 0.732 | 2 | 0 | 3 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` training science: principal's interest in 'sports' is 0.91; utility 0.80; x_rank position 2
- `accept` ceramic mug set: exploring 'home', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` league preview: principal's interest in 'sports' is 0.82; utility 0.79; recommended by a friend
- `accept` merino t-shirt: principal's interest in 'apparel' is 0.65; utility 0.62
- `reject` Premium usb-c hub: does not match what the principal likes
- `accept` pour-over kit: principal's interest in 'coffee' is 0.69; utility 0.62; x_rank position 1
- `accept` notes on LLM inference costs: principal's interest in 'ai' is 0.85; utility 0.62; x_rank position 3
- `accept` [report] league preview: exploring 'sports', which the principal never rated (picked by x_rank)
- `accept` rail pass hacks: principal's interest in 'travel' is 0.41; utility 0.38
- `accept` pour-over kit: principal's interest in 'coffee' is 0.38; utility 0.35; recommended by a friend
- `accept` [report] league preview: exploring 'sports', which the principal never rated
