---
title: "November 2026 Connect Transfer Reversals API Family"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfer_reversals"
raw_files:
  - "stripe-api-transfer-reversals-2026-11-07.md"
tags: [stripe, connect, transfers, api]
---

## Scope and balance effects

The November 7, 2026 [[stripe|Stripe]] reference describes reversing a transfer to a connected account in full or in part. The platform can choose whether to refund a related application fee. The reversal increases the platform balance and decreases the destination account’s balance (raw line 25).

The reference caps reversal of a destination-charge transfer at the charge amount. For a transfer associated with a `transfer_group`, the destination account must have enough balance to cover the reversal (raw line 27).

## Operation map

The v1 family maps Create and List under `/v1/transfers/{transfer_id}/reversals`, with Update and Retrieve taking a reversal ID under that path. The family lists methods and paths, leaving exact operation contracts to the individual references (raw lines 7–23).

- [[raw/stripe-api-transfer-reversals-retrieve-2026-11-07]] — Retrieve an individual reversal using the Transfer and Reversal IDs.

## Related Pages

- [[stripe-connect-transfers#Transfer Reversals]] — Connect transfer reversal scope.
- [[source-stripe-api-transfer-reversals-create]], [[source-stripe-api-transfer-reversals-update]], and [[source-stripe-api-transfer-reversals-list]] — individual endpoint contracts.
- [[source-stripe-api-transfer-reversals-object]] — reversal fields and linked objects.
- [[source-stripe-api-transfers]] — original Connect transfers.
- [[stripe-refunds#Connect]] — separate related charge-refund paths.

## Raw Sources

- [[raw/stripe-api-transfer-reversals-2026-11-07|Connect Transfer Reversals API family, captured 2026-11-07]]
