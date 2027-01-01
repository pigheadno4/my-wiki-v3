---
title: "Stripe — Finalize an Invoice"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/finalize"
raw_files:
  - "stripe-api-invoices-finalize-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/finalize` for explicitly finalizing a draft Invoice. It requires an Invoice ID. The optional `auto_advance` controls automatic collection. When false, subsequent state advancement requires explicit action (raw lines 5–7, 18–24 and 123–129).

## Return status

The Returns prose describes an Invoice with `status=open` (raw lines 131–133).

> [!warning] Example and prose
> The `2026-10-28.endive` request example sets up a Customer and Invoice, then finalizes by ID. Its non-live response shows zero due, zero paid, `collection_method=send_invoice`, `auto_advance=false` and `status=paid`, with both `finalized_at` and `paid_at` populated. The capture does not explain the status discrepancy or demonstrate money collection, email delivery or a universal return status (raw lines 9–24, 34–50 and 85–115).

- [[source-stripe-invoicing-integration-workflow-transitions#Invoice actions, events and resulting states]] — Invoice action-to-state transitions, automatic timing and historical field caveats.

## Related

- [[source-stripe-api-invoices#Invoice events]] — family triggers for finalization and finalization failure.
- [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery]] — subscription webhook timing and failure handling.
- [[source-stripe-api-invoices-pay]] and [[source-stripe-api-invoices-send]] — separate payment and send operations.
- [[stripe-subscriptions-invoices#Working with the draft window]] — subscription draft guidance.

## Raw Sources

- [[raw/stripe-api-invoices-finalize-2026-11-07|Finalize an Invoice, captured 2026-11-07]]
