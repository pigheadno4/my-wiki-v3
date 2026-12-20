---
title: "November 2026 Update a Connect Transfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfers/update"
raw_files:
  - "stripe-api-transfers-update-2026-11-07.md"
tags: [stripe, connect, transfers, api-reference]
---

## Update a transfer

`POST /v1/transfers/{id}` requires the existing Connect Transfer ID. Omitted fields stay unchanged. The documented metadata edit supports unsetting individual keys by sending an empty value, or all keys by sending an empty `metadata` value. A successful update returns the Transfer. Invalid update parameters raise an error, with no specific error code shown. (Raw lines 5–17 and 52–65.)

> [!warning] Contradiction
> The endpoint overview says only metadata is accepted, and the parameter table also lists optional `description`. The Endive request only edits `metadata[order_id]` and the non-live response shows the stored string. The Transfer family describes `transfer.updated` for description or metadata changes at event scope, leaving description support on this endpoint unresolved. (Raw lines 7–17, 22–48 and 52–65. Transfer family [raw lines 13–15 and 33–36](../../raw/stripe-api-transfers-2026-11-07.md).)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfers|Connect Transfers]]
- [[source-stripe-api-transfers#Operations and events|Connect Transfer operations and event scope]]
- [[source-stripe-api-transfers-object|Connect Transfer Object]]
- [[source-stripe-api-metadata|Stripe API metadata]]

## Raw Sources

- [[raw/stripe-api-transfers-update-2026-11-07|November 2026 Update a Connect Transfer API reference]]
