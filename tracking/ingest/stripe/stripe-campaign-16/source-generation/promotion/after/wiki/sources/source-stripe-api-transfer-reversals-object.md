---
title: "November 2026 Transfer Reversal Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfer_reversals/object"
raw_files:
  - "stripe-api-transfer-reversals-object-2026-11-07.md"
tags: [stripe, connect, transfers, transfer-reversals, api-reference]
---

## Transfer Reversal fields

A `transfer_reversal` records the amount in the currency's smallest unit, a lowercase ISO currency code, a creation timestamp in Unix seconds, and nullable metadata. The expandable `transfer` identifies the reversed Connect Transfer. The nullable, expandable `balance_transaction` describes the impact on the account balance. (Raw lines 24–42, 47–48 and 53–54.)

| Field | Documented relationship |
| --- | --- |
| `destination_payment_refund` | Linked payment refund for the reversal. Nullable and expandable. |
| `source_refund` | Refund responsible for the reversal. Nullable and expandable. |

The object example shows a destination payment refund and a null `source_refund`. The field descriptions distinguish their roles and supply no universal population rule or settlement outcome. (Raw lines 9–21 and 44–54.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfer Reversals|Connect Transfer Reversals]]
- [[source-stripe-api-transfer-reversals#Related Pages|Transfer Reversals operation map]]
- [[source-stripe-api-transfers-object|Connect Transfer Object]]
- [[stripe-refunds#Connect|Refunds for Connect charges]]

- [[raw/stripe-api-transfer-reversals-retrieve-2026-11-07]] — Transfer Reversals Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-transfer-reversals-object-2026-11-07|November 2026 Transfer Reversal Object reference]]
