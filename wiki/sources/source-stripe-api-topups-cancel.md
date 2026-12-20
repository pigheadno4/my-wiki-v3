---
title: "November 2026 Cancel Balance Top-up API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/topups/cancel"
raw_files:
  - "stripe-api-topups-cancel-2026-11-07.md"
tags: [stripe, stripe-balance, top-ups, api]
---

## Cancel a pending Top-up

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/topups/{id}/cancel`. Supply the required Top-up ID. Only `pending` Top-ups can be canceled. The API returns the canceled Top-up and errors if it is already canceled or cannot be canceled (raw lines 5–7, 18–22, and 46–53).

The `2026-10-28.endive` example first creates a Top-up. The non-live cancellation response illustrates `status=canceled` and `balance_transaction=null`, without a demonstrated settlement or balance outcome (raw lines 9–44).

## Related Pages

- [[stripe-topups#Top-up operations]] — Stripe balance Top-ups.
- [[source-stripe-api-topups#Operations and events]] — the separate event map.
- [[source-stripe-api-topups-object]] — status and reconciliation fields.
- [[source-stripe-api-balance]] — separate Balance API.

## Raw Sources

- [[raw/stripe-api-topups-cancel-2026-11-07|Cancel Balance Top-up API, captured 2026-11-07]]
