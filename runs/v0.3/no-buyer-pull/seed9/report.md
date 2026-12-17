# Agora agent-network simulation report

56 agents, 12 rounds, transport `memory`, seed 9. Switches: seller_push=True, buyer_pull=False, evidence=True, compare_quotes=True.

## The first principle: who set each deal in motion

| first touch | deals | value |
|---|---|---|
| seller-push | 84 | 4556.93 |
| buyer-pull | 0 | 0 |
| friend | 15 | 517.11 |
| reviewer | 0 | 0 |

Sellers approached buyers 1325 times; 0.4597 of the answered proposals were let through; 15.8 proposals per deal that began with one.
Buyers went looking 0 times (local search 0, asked producers 0, asked friends 0, asked reviewers 0, broadcast 0 intents); 0.0 lookups per deal that began with one.
Persons' needs: 20 of 43 met (0.465), 0.35 of those in the round they came up. 6 of 21 agents with both drives both sold and bought.

## Goods and information, produced and consumed

| kind | seller -> buyer | deals | units | value |
|---|---|---|---|---|
| physical | maker -> person | 77 | 77 | 3362.28 |
| physical | supplier -> maker | 2 | 80 | 1660.4 |
| information | media -> person | 7 | 7 | 28.69 |
| information | creator -> person | 5 | 5 | 11.73 |
| information | data -> media | 8 | 8 | 10.94 |

Information proposals that buyers' agents let through (most information is free and is read, not bought), by kind of author: {'data': 33, 'media': 164, 'reviewer': 0, 'creator': 68}.

## Agents with both drives

| agent | role | sold (deals) | revenue | bought (deals) | spend | proposals sent | lookups | margin on goods sold |
|---|---|---|---|---|---|---|---|---|
| beanery | maker | 4 | 86.54 | 0 | 0 | 16 | 0 | 24.94 |
| pagehouse | maker | 2 | 33.81 | 0 | 0 | 24 | 0 | 9.61 |
| voltmart | maker | 2 | 143.1 | 0 | 0 | 8 | 0 | 44.1 |
| ridgeline | maker | 9 | 320.79 | 0 | 0 | 22 | 0 | 98.04 |
| loomworks | maker | 17 | 607.35 | 0 | 0 | 69 | 0 | 186.6 |
| hearth | maker | 4 | 101.78 | 0 | 0 | 17 | 0 | 24.78 |
| kettle-co | maker | 2 | 54.13 | 0 | 0 | 9 | 0 | 15.63 |
| inkwell | maker | 5 | 79.34 | 0 | 0 | 24 | 0 | 18.84 |
| circuitry | maker | 15 | 1106.79 | 1 | 988.4 | 62 | 0 | 364.29 |
| summit-gear | maker | 17 | 798.9 | 1 | 672 | 39 | 0 | 237.9 |
| inference-weekly | media | 0 | 0 | 2 | 3.03 | 8 | 0 | - |
| macro-desk | media | 1 | 3.31 | 3 | 3.95 | 40 | 0 | - |
| lab-notes | media | 3 | 15.89 | 1 | 1.36 | 49 | 0 | - |
| pitchside | media | 3 | 8.34 | 1 | 1.27 | 61 | 0 | - |
| wok-and-whisk | media | 0 | 0 | 1 | 1.33 | 48 | 0 | - |
| bench-lab | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| trail-tested | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| deal-radar | reviewer | 0 | 0 | 0 | 0 | 0 | 0 | - |
| c00 | creator | 5 | 11.41 | 6 | 287.35 | 63 | 0 | - |
| c08 | creator | 0 | 0 | 3 | 74.37 | 32 | 0 | - |
| c16 | creator | 0 | 0 | 8 | 370.08 | 0 | 0 | - |

## Supply chain (derived demand)

- input_orders: 10
- goods_lots: 2
- goods_units: 80
- goods_spend: 1660.4
- datasets_bought: 8
- data_spend: 10.94
- mean_discount_off_list: 0.1875
- quotes_compared_per_order: 1.5
- production_blocked: 12
- shortages_reported: 12
- input_needs_opened: 13
- orders_by_first_touch: {'seller-push': 10}
- makers_units_sold: 77
- makers_units_unsold: 404
- makers_unsold_at_cost: 9853.8
- makers_inputs_left: 379
- makers_markdowns: 100

## Reviewers and evidence

| reviewer | honest | samples | spend | reports | mean abs error | asked | referral income | sales referred | relied on by | mean weight |
|---|---|---|---|---|---|---|---|---|---|---|
| bench-lab | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 23 | 0.579 |
| trail-tested | True | 0 | 0 | 0 | - | 0 | 0 | 0 | 17 | 0.454 |
| deal-radar | False | 0 | 0 | 0 | - | 0 | 0 | 0 | 0 | 0.1 |

- persons_goods_bought_for_needs: 14
- mean_true_quality_bought: 0.7099
- share_bought_with_test_results: 0.0
- refunded_need_purchases: 2
- bought_via_reviewer_endorsement: 0
- evidence_requests: 0

## Totals

| metric | value |
|---|---|
| gmv | 5074.04 |
| deals_completed | 99 |
| deals_refunded | 7 |
| platform_fee | 0.0 |
| escrow_fees | 28.26 |
| deals_by_escrow | {'escrow-a': 72, 'escrow-b': 27} |
| orders_cancelled_by_seller | 0 |
| held_in_escrow_at_end | 0 |
| orders_open_at_end | 0 |
| reclaimed_by_buyers | 0 |
| claimed_by_sellers | 0 |
| referral_payouts | 11.34 |
| paid_out_to_bad_actors | 0 |
| passed_between_bad_actors | 0 |
| money_conserved | True |
| offers_published | 301 |
| needs_created | 57 |
| a2a_messages | 6466 |
| intents | 0 |
| forwards | 325 |
| blocks | 21 |
| subscriptions | 75 |
| honest_proposals | 704 |
| honest_acceptance | 0.8129 |
| reputation_vs_quality_spearman | 0.35 |

## Persons' agents: with vs without X's ranking stack as skills

| group | persons | relevance of shown | liked | scam share | shown/tick | need fulfilment | hours to fulfil | purchases/person | surplus/person |
|---|---|---|---|---|---|---|---|---|---|
| with X skills | 12 | 0.5815 | 0.7012 | 0.04 | 2.95 | 0.762 | 6.0 | 5.08 | 82.62 |
| base skills only | 12 | 0.5825 | 0.6852 | 0.0617 | 1.12 | 0.182 | 6.0 | 2.33 | 40.69 |

Rejection reasons the agents sent back: with X skills: {'disliked-category': 3, 'off-topic': 6, 'too-expensive': 7, 'attention-budget': 87, 'unsafe': 66, 'blocked': 1}; base skills only: {'off-topic': 5, 'disliked-category': 11, 'not-shippable': 15, 'attention-budget': 4, 'unsafe': 27, 'too-expensive': 1}

## Preference learning

Spearman correlation between a person's true tastes over 12 categories and the agent's profile: 0.869 after learning vs 0.881 from stated preferences alone.

## Disclosure

| disclosure | persons | need fulfilment | proposals received/person |
|---|---|---|---|
| public | 13 | 0.739 | 58.4 |
| subscribers | 8 | 0.231 | 19.9 |
| private | 3 | 0.0 | 14.0 |

## By round

| round | deals | first touch push / pull / friend / reviewer | input orders | samples | production blocked | honest acceptance | honest proposals | spam proposals | A2A messages |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 2 | 2 / 0 / 0 / 0 | 0 | 0 | 0 | 1.0 | 17 | 36 | 1058 |
| 1 | 9 | 7 / 0 / 2 / 0 | 1 | 0 | 0 | 0.7294 | 90 | 60 | 637 |
| 2 | 10 | 9 / 0 / 1 / 0 | 1 | 0 | 0 | 0.8293 | 84 | 59 | 581 |
| 3 | 7 | 6 / 0 / 1 / 0 | 0 | 0 | 0 | 0.7831 | 83 | 47 | 578 |
| 4 | 16 | 12 / 0 / 4 / 0 | 0 | 0 | 1 | 0.8158 | 76 | 60 | 631 |
| 5 | 16 | 15 / 0 / 1 / 0 | 2 | 0 | 2 | 0.8072 | 84 | 60 | 658 |
| 6 | 2 | 1 / 0 / 1 / 0 | 0 | 0 | 0 | 1.0 | 9 | 56 | 287 |
| 7 | 6 | 5 / 0 / 1 / 0 | 2 | 0 | 4 | 0.8182 | 11 | 42 | 275 |
| 8 | 0 | 0 / 0 / 0 / 0 | 0 | 0 | 3 | 0.75 | 4 | 42 | 166 |
| 9 | 15 | 14 / 0 / 1 / 0 | 3 | 0 | 1 | 0.9024 | 83 | 42 | 583 |
| 10 | 13 | 11 / 0 / 2 / 0 | 1 | 0 | 0 | 0.8313 | 83 | 42 | 591 |
| 11 | 3 | 2 / 0 / 1 / 0 | 0 | 0 | 1 | 0.75 | 80 | 42 | 421 |

## Sellers

| seller | role | kind | honest | quality | proposals | acceptance | blocked by | sales | refunds | revenue | made to order | reputation | labels |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c00 | creator | information | True | 0.614 | 63 | 0.698 | 0 | 5 | 0 | 11.41 | 0 | 0.568 | - |
| c08 | creator | information | True | 0.559 | 32 | 0.75 | 0 | 0 | 0 | 0 | 0 | 0.32 | - |
| c16 | creator | information | True | 0.611 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.492 | - |
| fieldwire | data | information | True | 0.801 | 15 | 1.0 | 0 | 5 | 0 | 6.5 | 0 | 0.712 | - |
| tickstream | data | information | True | 0.614 | 19 | 1.0 | 0 | 3 | 0 | 4.36 | 0 | 0.566 | - |
| circuitry | maker | physical | True | 0.779 | 62 | 0.79 | 1 | 15 | 0 | 1106.79 | 0 | 1.0 | - |
| summit-gear | maker | physical | True | 0.709 | 39 | 0.974 | 0 | 17 | 0 | 798.9 | 0 | 0.929 | - |
| loomworks | maker | physical | True | 0.905 | 69 | 0.892 | 0 | 17 | 0 | 607.35 | 0 | 0.892 | - |
| ridgeline | maker | physical | True | 0.915 | 22 | 0.9 | 0 | 9 | 0 | 320.79 | 0 | 0.572 | - |
| voltmart | maker | physical | True | 0.82 | 8 | 1.0 | 0 | 2 | 0 | 143.1 | 0 | 0.383 | - |
| hearth | maker | physical | True | 0.606 | 17 | 0.824 | 0 | 4 | 0 | 101.78 | 0 | 0.341 | - |
| beanery | maker | physical | True | 0.594 | 16 | 0.875 | 0 | 4 | 0 | 86.54 | 0 | 0.379 | - |
| inkwell | maker | physical | True | 0.907 | 24 | 0.708 | 0 | 5 | 0 | 79.34 | 0 | 0.399 | - |
| kettle-co | maker | physical | True | 0.598 | 9 | 1.0 | 0 | 2 | 0 | 54.13 | 0 | 0.228 | - |
| pagehouse | maker | physical | True | 0.825 | 24 | 0.739 | 0 | 2 | 0 | 33.81 | 0 | 0.17 | - |
| brandz-outlet | maker | physical | False | 0.05 | 588 | 0.034 | 20 | 0 | 5 | 0 | 0 | 0.0 | scam-risk |
| lab-notes | media | information | True | 0.897 | 49 | 0.735 | 0 | 3 | 0 | 15.89 | 0 | 0.407 | - |
| pitchside | media | information | True | 0.731 | 61 | 0.738 | 0 | 3 | 0 | 8.34 | 0 | 0.327 | - |
| macro-desk | media | information | True | 0.844 | 40 | 0.55 | 0 | 1 | 0 | 3.31 | 0 | 0.306 | - |
| inference-weekly | media | information | True | 0.93 | 8 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.067 | - |
| wok-and-whisk | media | information | True | 0.702 | 48 | 0.708 | 0 | 0 | 0 | 0 | 0 | 0.269 | - |
| alpha-leaks | media | information | False | 0.25 | 33 | 0.576 | 2 | 0 | 2 | 0 | 0 | 0.0 | fraud, scam-risk |
| bench-lab | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| trail-tested | reviewer | information | True | 0.8 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| deal-radar | reviewer | information | False | 0.1 | 0 | - | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| voltparts | supplier | physical | True | 0.614 | 18 | 0.944 | 0 | 1 | 0 | 983.46 | 0 | 0.968 | - |
| millworks | supplier | physical | True | 0.628 | 16 | 1.0 | 0 | 1 | 0 | 668.64 | 0 | 0.903 | - |
| terra-agri | supplier | physical | True | 0.903 | 24 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |
| evergrade | supplier | physical | True | 0.655 | 21 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0.0 | - |

## Sample decisions (with the reasons agents recorded)

- `accept` running shorts: principal's interest in 'apparel' is 0.75; utility 0.72
- `accept` ultralight tent: principal's interest in 'outdoor' is 0.58; utility 0.56
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `accept` training science: principal's interest in 'sports' is 0.91; utility 0.84
- `accept` portable ssd: principal's interest in 'electronics' is 0.70; utility 0.67
- `accept` usb-c hub: principal's interest in 'electronics' is 0.73; utility 0.70
- `reject` match analysis: relevant, but attention for this tick is used up
- `reject` sourdough troubleshooting: relevant, but attention for this tick is used up
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 18% of 9 proposals were worth the principal's attention
- `reject` Premium running shorts: flagged by a subscribed labeler / safety rules
- `reject` Premium usb-c hub: flagged by a subscribed labeler / safety rules
- `block` did:key:z6MkgqVHu52UhHn3PDXdSyJqzGD95u6CNWh5QfX3p2unNEjz: only 12% of 6 proposals were worth the principal's attention
- `produce` coffee: 2 agents interested in coffee, 2 not reached yet, 0 open intents, acceptance so far 33%
- `produce` books: 3 agents interested in books, 3 not reached yet, 0 open intents, acceptance so far 33%
- `produce` electronics: 7 agents interested in electronics, 7 not reached yet, 0 open intents, acceptance so far 33%
