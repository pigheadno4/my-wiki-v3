---
title: "November 2026 Update Balance Top-up API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/topups/update"
raw_files:
  - "stripe-api-topups-update-2026-11-07.md"
tags: [stripe, stripe-balance, top-ups, api]
---

## Update a Top-up

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/topups/{id}`, with a required Top-up ID and optional metadata. An empty value clears an individual key or the whole map depending on where it is supplied. Success returns the updated Top-up and failure raises an error (raw lines 18–23 and 50–63).

> [!warning] Contradiction
> The introduction says Update changes metadata and that other details are deliberately non-editable. The parameter table separately lists optional `description`. The setup creates a Top-up with a description, but the `2026-10-28.endive` update request changes only metadata. The pending, non-live response repeats the existing description. Description editability remains unresolved (raw line 7 and raw lines 9–23, 25–48, and 55–59).

## Related Pages

- [[stripe-topups#Top-up operations]] — Balance Top-up operations.
- [[source-stripe-api-topups-create]] — separate creation inputs.
- [[source-stripe-api-topups-object]] — status and balance links.
- [[source-stripe-api-balance]] — separate current Stripe balance read.

## Raw Sources

- [[raw/stripe-api-topups-update-2026-11-07|Update Balance Top-up API, captured 2026-11-07]]
