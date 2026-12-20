---
title: "November 2026 Update a Transfer Reversal API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfer_reversals/update"
raw_files:
  - "stripe-api-transfer-reversals-update-2026-11-07.md"
tags: [stripe, connect, transfers, transfer-reversals, api-reference]
---

## Update an existing reversal

`POST /v1/transfers/{transfer_id}/reversals/{id}` identifies an existing reversal and its parent Transfer. The overview says omitted parameters remain unchanged. The parameter table documents setting metadata, clearing a single key with an empty value, and clearing all keys with an empty `metadata` value. Success returns the reversal object, and invalid update parameters raise an error. (Raw lines 7–9, 13–17 and 39–50.)

> [!warning] Contradiction
> The overview says the request accepts metadata and description, but the parameter table lists metadata as the sole optional field. The Endive request sets only `metadata[order_id]`, and the response illustrates that update. The capture leaves description support unresolved. (Raw line 9 and lines 13–37 and 39–46.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfer Reversals|Connect Transfer Reversals]]
- [[source-stripe-api-transfer-reversals-create|Create a Transfer Reversal]]
- [[source-stripe-api-transfer-reversals-object|Transfer Reversal Object]]
- [[stripe-refunds#Connect|Refunds for Connect charges]]

## Raw Sources

- [[raw/stripe-api-transfer-reversals-update-2026-11-07|November 2026 Update a Transfer Reversal API reference]]
