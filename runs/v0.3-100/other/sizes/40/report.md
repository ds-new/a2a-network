# Agora agent-network simulation report

40 agents, 12 rounds, transport `memory`, seed 7. Switches: seller_push=True, buyer_pull=True, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 57 | 2379.37 |
| buyer-pull | 16 | 553.69 |
| friend | 12 | 430.99 |
| reviewer | 16 | 547.92 |

Sellers approached buyers 857 times; 0.4212 of the answered proposals were let through; 15.0 proposals per deal that began with one.
Buyers went looking 284 times (local search 159, asked producers 52, asked friends 28, asked reviewers 33, broadcast 12 intents); 17.8 lookups per deal that began with one.
Persons' needs: 38 of 48 met (0.792), 0.816 of those in the round they came up. 5 of 14 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 70 | 70 | 2642.74 |
| physical | supplier -> maker | 2 | 80 | 807.2 |
| physical | maker -> reviewer | 12 | 12 | 420.87 |
| information | media -> person | 5 | 5 | 21.28 |
| information | data -> media | 8 | 8 | 10.4 |
| information | creator -> person | 4 | 4 | 9.48 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 16, 'media': 73, 'reviewer': 25, 'creator': 37}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 7 | 159.56 | 0 | 0 | 22 | 0 | 51.76 |
| pagehouse | maker | 11 | 185.74 | 1 | 208.4 | 16 | 1 | 52.64 |
| voltmart | maker | 16 | 1052.86 | 0 | 0 | 39 | 0 | 260.86 |
| ridgeline | maker | 24 | 1008.2 | 1 | 598.8 | 52 | 1 | 306.95 |
| loomworks | maker | 3 | 98.59 | 0 | 0 | 24 | 0 | 24.34 |
| hearth | maker | 2 | 53.97 | 0 | 0 | 8 | 0 | 19.32 |
| kettle-co | maker | 17 | 400.7 | 0 | 0 | 23 | 0 | 104.25 |
| inference-weekly | media | 3 | 14.3 | 4 | 5.44 | 33 | 1 | - |
| macro-desk | media | 2 | 6.09 | 1 | 1.11 | 24 | 13 | - |
| lab-notes | media | 0 | 0 | 3 | 3.85 | 29 | 2 | - |
| bench-lab | reviewer | 0 | 0 | 10 | 352.86 | 31 | 31 | - |
| deal-radar | reviewer | 0 | 0 | 2 | 68.01 | 6 | 2 | - |
| c00 | creator | 0 | 0 | 1 | 2.12 | 20 | 3 | - |
| c08 | creator | 4 | 9.23 | 8 | 188.64 | 32 | 3 | - |

## Supply chain (derived demand)

- input_orders: 10
- goods_lots: 2
- goods_units: 80
- goods_spend: 807.2
- datasets_bought: 8
- data_spend: 10.4
- mean_discount_off_list: 0.1578
- quotes_compared_per_order: 1.5
- production_blocked: 1
- shortages_reported: 1
- input_needs_opened: 11
- orders_by_first_touch: {'seller-push': 10}
- makers_units_sold: 80
- makers_units_unsold: 285
- makers_unsold_at_cost: 6227.15
- makers_inputs_left: 315
- makers_markdowns: 110

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 10 | 352.86 | 10 | 0.02 | 33 | 11.23 | 17 | 14 | 0.691 |
| deal-radar | False | 2 | 68.01 | 2 | 0.97 | 13 | 0 | 0 | 0 | 0.097 |

- persons_goods_bought_for_needs: 31
- mean_true_quality_bought: 0.8528
- share_bought_with_test_results: 0.871
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 17
- evidence_requests: 33

## Totals

| metric | value |
|---|---|
| gmv | 3911.97 |
| deals_completed | 101 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 20.88 |
| deals_by_escrow | {'escrow-a': 85, 'escrow-b': 16} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 20.69 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 67.67 |
| money_conserved | True |
| offers_published | 288 |
| needs_created | 58 |
| a2a_messages | 5001 |
| intents | 12 |
| forwards | 154 |
| blocks | 14 |
| subscriptions | 54 |
| honest_proposals | 428 |
| honest_acceptance | 0.7629 |
| reputation_vs_quality_spearman | 0.669 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 8 | 0.5148 | 0.6455 | 0.0522 | 2.79 | 0.714 | 0.0 | 5.0 | 73.64 |
| base skills only | 8 | 0.4674 | 0.5629 | 0.0662 | 1.57 | 0.852 | 0.0 | 4.88 | 73.41 |

Rejection reasons the agents sent back: with X skills: {'attention-budget': 98, 'off-topic': 15, 'too-expensive': 7, 'disliked-category': 3, 'unsafe': 87}; base skills only: {'off-topic': 10, 'not-shippable': 1, 'unsafe': 32, 'blocked': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.876 after learning vs 0.904 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 8 | 0.682 | 55.4 |
| subscribers | 6 | 0.882 | 23.0 |
| private | 2 | 0.889 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 7 | 1 / 6 / 0 / 0 | 0 | 5 | 0 | 0.8667 | 15 | 36 | 803 |
| 1 | 6 | 4 / 1 / 0 / 1 | 0 | 1 | 0 | 0.7 | 50 | 48 | 395 |
| 2 | 7 | 2 / 5 / 0 / 0 | 1 | 3 | 0 | 0.7872 | 48 | 26 | 421 |
| 3 | 12 | 8 / 3 / 0 / 1 | 1 | 3 | 0 | 0.7234 | 48 | 52 | 475 |
| 4 | 10 | 6 / 0 / 2 / 2 | 0 | 0 | 0 | 0.7547 | 52 | 35 | 463 |
| 5 | 10 | 6 / 0 / 1 / 3 | 1 | 0 | 0 | 0.7755 | 49 | 28 | 421 |
| 6 | 6 | 3 / 0 / 1 / 2 | 1 | 0 | 0 | 0.5714 | 7 | 28 | 259 |
| 7 | 4 | 3 / 0 / 0 / 1 | 1 | 0 | 1 | 0.7143 | 7 | 29 | 207 |
| 8 | 6 | 2 / 1 / 0 / 3 | 1 | 0 | 0 | 1.0 | 4 | 28 | 232 |
| 9 | 7 | 5 / 0 / 1 / 1 | 1 | 0 | 0 | 0.8 | 50 | 28 | 389 |
| 10 | 13 | 8 / 0 / 3 / 2 | 2 | 0 | 0 | 0.7551 | 50 | 28 | 458 |
| 11 | 13 | 9 / 0 / 4 / 0 | 1 | 0 | 0 | 0.7917 | 48 | 28 | 478 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c08 | creator | information | True | 0.555 | 32 | 0.625 | 0 | 4 | 0 | 9.23 | 0 | 0.536 | - |
| c00 | creator | information | True | 0.528 | 20 | 0.85 | 0 | 0 | 0 | 0 | 0 | 0.138 | - |
| tickstream | data | information | True | 0.906 | 19 | 0.842 | 0 | 8 | 0 | 10.32 | 0 | 0.629 | - |
| voltmart | maker | physical | True | 0.893 | 39 | 0.897 | 0 | 16 | 0 | 1052.86 | 0 | 0.821 | - |
| ridgeline | maker | physical | True | 0.778 | 52 | 0.808 | 0 | 24 | 0 | 1008.2 | 0 | 0.951 | - |
| kettle-co | maker | physical | True | 0.919 | 23 | 0.739 | 1 | 17 | 0 | 400.7 | 0 | 0.792 | - |
| pagehouse | maker | physical | True | 0.781 | 16 | 0.889 | 0 | 11 | 0 | 185.74 | 2 | 0.598 | - |
| beanery | maker | physical | True | 0.72 | 22 | 0.773 | 0 | 7 | 0 | 159.56 | 0 | 0.51 | - |
| loomworks | maker | physical | True | 0.806 | 24 | 0.476 | 1 | 3 | 0 | 98.59 | 0 | 0.229 | - |
| brandz-outlet | maker | physical | False | 0.05 | 394 | 0.031 | 11 | 2 | 5 | 67.67 | 0 | 0.031 | scam-risk |
| hearth | maker | physical | True | 0.798 | 8 | 0.25 | 0 | 2 | 0 | 53.97 | 0 | 0.2 | - |
| inference-weekly | media | information | True | 0.794 | 33 | 0.576 | 0 | 3 | 0 | 14.3 | 0 | 0.293 | - |
| macro-desk | media | information | True | 0.616 | 24 | 0.75 | 0 | 2 | 0 | 6.09 | 0 | 0.201 | - |
| lab-notes | media | information | True | 0.566 | 29 | 0.643 | 0 | 0 | 0 | 0 | 0 | 0.177 | - |
| alpha-leaks | media | information | False | 0.25 | 29 | 0.643 | 1 | 0 | 2 | 0 | 0 | 0.0 | fraud |
| bench-lab | reviewer | information | True | 0.8 | 31 | 0.71 | 0 | 0 | 0 | 0 | 0 | 0.513 | - |
| deal-radar | reviewer | information | False | 0.1 | 6 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0.281 | - |
| millworks | supplier | physical | True | 0.778 | 15 | 1.0 | 0 | 2 | 0 | 803.17 | 0 | 0.984 | - |
| terra-agri | supplier | physical | True | 0.625 | 23 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.624 | 18 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` Patagonia trek log: principal's interest in 'travel' is 0.80; utility 0.70; x_rank position 4
- `accept` [test] Premium portable ssd: exploring 'electronics', which the principal never rated (picked by x_rank)
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` portable ssd: principal's interest in 'electronics' is 0.92; utility 0.87
- `accept` ultralight tent: principal's interest in 'outdoor' is 0.90; utility 0.87; recommended by a friend
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `accept` RL fine-tuning tricks: principal's interest in 'ai' is 0.79; utility 0.63; x_rank position 2
- `accept` wool socks: principal's interest in 'apparel' is 0.75; utility 0.72; x_rank position 3
- `accept` [report] night train guide: exploring 'travel', which the principal never rated (picked by x_rank)
- `accept` portable ssd: principal's interest in 'electronics' is 0.67; utility 0.64
- `accept` exoplanet roundup: principal's interest in 'science' is 0.69; utility 0.59
- `accept` RL fine-tuning tricks: exploring 'ai', which the principal never rated
- `produce` coffee: 1 agents interested in coffee, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 1 not reached yet, 1 open intents, acceptance so far 83%
- `buy` paper stock (lot): best match for need 'paper stock': fit 0.96, trust 0.67, list 6.15 vs limit 19.93; also asking 1 other seller(s) for a price
- `produce` electronics: 1 agents interested in electronics, 1 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 4 agents interested in electronics, 0 not reached yet, 0 open intents, acceptance so far 86%
