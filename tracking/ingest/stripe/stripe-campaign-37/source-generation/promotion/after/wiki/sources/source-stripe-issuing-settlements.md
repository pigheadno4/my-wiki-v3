---
title: "Stripe Issuing — Direct network settlement and reconciliation"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/settlements"
raw_files:
  - "stripe-issuing-settlements-2026-11-07.md"
tags: [stripe, issuing, settlements, reconciliation, disputes]
---

## Availability and direct settlement

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Authorizations and transactions|Issuing]] guide says Stripe normally reconciles and settles for platforms, except where the network requires direct settlement, such as when the issuer uses its own BIN. The network moves funds each business day for cleared transactions since the last cycle. Eligible Issuing platforms can request access through their Stripe account manager or Stripe Support. Stripe provides settlement amounts, constituent transactions and disputes, and fees for the direct-settlement flow. [November guide, lines 9–26](../../raw/stripe-issuing-settlements-2026-11-07.md#L9-L26)

## Settlement lifecycle

After receiving the network’s settlement report, Stripe creates a `pending` Settlement and sends `issuing_settlement.created`. Stripe reconciles the file, links the settlement ID on each constituent Transaction with `issuing_transaction.updated`, and sets `transactions_reconciled=true` once it reconciles all transactions in the file. Stripe sends `issuing_settlement.updated` when status changes from `pending` to `complete`. The Dashboard **Settlements** tab shows records and their constituent activity. The guide gives these record, flag and event triggers without a webhook delivery order or funds-movement proof. [November guide, lines 55–63](../../raw/stripe-issuing-settlements-2026-11-07.md#L55-L63)

## List and reconcile components

Use the `settlement` filter on the Issuing Transactions and Dispute Settlement Details list APIs. Stripe gives these relationships for the signed fields:

- `transaction_amount` equals the sum of Issuing Transaction amounts plus the sum of Dispute Settlement Detail amounts for the settlement.
- `net_total_amount` equals `transaction_amount + other_fees_amount + interchange_fees_amount + network_fees_amount`.

See [[source-stripe-issuing-dispute-settlement-details#Settlement reconciliation and availability|dispute settlement detail reconciliation]] for the separate detail workflow, and [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|the separately scoped Mastercard preview]]. [List filters and calculations, lines 113–119 and 163–197](../../raw/stripe-issuing-settlements-2026-11-07.md#L113-L197)

## Visa example limits

The guide maps a sample Visa VSS-110 report into a Settlement. Its Settlement fields satisfy the documented net total relationship, but the displayed transaction and dispute amounts sum to −347,647,577 versus the Settlement’s `transaction_amount` of −347,649,577. The Settlement fixture says `livemode=false`, while the displayed constituent entries say `livemode=true`. The dispute example uses the object label `issuing.dispute_financial`. The capture leaves those differences unresolved. Use the sample for field mapping rather than as a complete reconciled ledger or object schema. [VSS-110 mapping and examples, lines 65–193](../../raw/stripe-issuing-settlements-2026-11-07.md#L65-L193)

## Raw Sources

- [[raw/stripe-issuing-settlements-2026-11-07|November 7, 2026 Issuing settlements guide]]
