---
title: "Stripe Issuing — UK and EU dispute provisional credits"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/disputes/provisional-credits"
raw_files:
  - "stripe-issuing-purchases-disputes-provisional-credits-2026-11-07.md"
tags: [stripe, issuing, disputes, provisional-credit, connect]
---

## Eligibility, credit and timing

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Disputes|Issuing]] guide describes eligible UK and EU unauthorized or fraud disputes. Stripe says it automatically credits the full disputed amount by the next business day, unless it reasonably suspects fraud by its account user. The platform path credits the connected account and the Direct path credits the user’s own account. The account holder can spend the Issuing balance credit immediately while the dispute continues. The prose describes a reimbursement deadline at the end of the next business day after the account holder notifies Stripe. The diagram labels a provisional credit within one business day from submission, along with separate investigation and network-stage clocks. The guide does not reconcile those timestamps for every flow. [November guide, lines 9–43](../../raw/stripe-issuing-purchases-disputes-provisional-credits-2026-11-07.md#L9-L43)

## Resolution and clawback

Stripe claws back the provisional credit from its recipient when the dispute resolves. For a win it makes a separate new credit for the amount recovered. The balance owner must top up a negative Issuing balance after clawback. For a connected-account balance, the guide separately says Stripe relies on [Connect Reserves](https://docs.stripe.com/connect/account-balances.md#understanding-connected-reserve-balances). If network submission is unavailable, Stripe still determines whether the transaction was unauthorized and says it reimburses by the end of the next business day when the determination is affirmative. See the separate [[source-stripe-issuing-purchases-disputes-fraud-liability|platform fraud liability debit workflow]] for regional platform debits. [November guide, lines 39–49](../../raw/stripe-issuing-purchases-disputes-provisional-credits-2026-11-07.md#L39-L49)

## Trace the balance movements

| Surface | Provisional credit | Clawback |
| --- | --- | --- |
| Webhook | `issuing_dispute.funds_reinstated` | `issuing_dispute.funds_rescinded` |
| Balance Transaction `type` | `issuing_dispute_provisional_credit` | `issuing_dispute_provisional_credit_reversal` |
| Balance report `reporting_category` | `issuing_dispute_provisional_credit` | `issuing_dispute_provisional_credit_reversal` |

The guide directs platforms to Connect webhook setup and Direct users to the general webhook setup. The named webhooks report funds movement in the broader [[source-stripe-api-issuing-disputes#Event triggers|Issuing Disputes event taxonomy]]. Use the transaction or report field to distinguish these provisional entries from the final won-dispute credit. See the separate [[source-stripe-api-balance-transactions-object#September 2026 Endive Issuing dispute provisional credit transaction types|Endive Balance Transaction type change]]. [November guide, lines 51–59](../../raw/stripe-issuing-purchases-disputes-provisional-credits-2026-11-07.md#L51-L59)

## Raw Sources

- [[raw/stripe-issuing-purchases-disputes-provisional-credits-2026-11-07|November 7, 2026 provisional credits guide]]
