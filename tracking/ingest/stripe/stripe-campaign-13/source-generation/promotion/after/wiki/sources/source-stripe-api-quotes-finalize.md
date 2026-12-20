---
title: "Stripe — Finalize a Billing Quote"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/finalize"
raw_files:
  - "stripe-api-quotes-finalize-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/quotes/{id}/finalize` takes a required string [[stripe-billing-quotes|Billing Quote]] ID. It returns an open Quote on success and raises an error otherwise. The optional `expires_at` is a future Unix timestamp in seconds. It specifies when the Quote will be canceled if still `open` or `draft` (lines 22–26 and 101–111).

## Example scope

The `2026-10-28.endive` example uses a monthly recurring Price prerequisite. The non-live response shows `open`, a number, a populated `finalized_at`, and null values for `accepted_at`, `invoice`, and `computed.recurring`. This illustrates a finalized Quote awaiting acceptance and does not establish the handling of recurring items or a payment outcome (lines 13–25, 44–55 and 67–91).

## Related Pages

- [[source-stripe-api-quotes]] and [[source-stripe-api-quotes-object]] — Billing Quote routes and states.
- [[source-stripe-api-quotes-accept]] — Quote acceptance and resulting billing objects.
- [[source-stripe-api-invoices-finalize]] — separate Invoice Finalize operation.

## Raw Sources

- [[raw/stripe-api-quotes-finalize-2026-11-07|Finalize a quote, captured 2026-11-07]]
