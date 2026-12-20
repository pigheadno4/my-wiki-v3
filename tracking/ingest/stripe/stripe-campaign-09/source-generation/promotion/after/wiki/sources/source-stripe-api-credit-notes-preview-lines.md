---
title: "Stripe — Retrieve Credit Note Preview Line Items"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/preview_lines"
raw_files:
  - "stripe-api-credit-notes-preview-lines-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, pagination, preview, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `GET /v1/credit_notes/preview/lines` for the full paginated line collection of a **credit note preview**. The preview's embedded `lines` property can contain only the initial subset. This endpoint takes the invoice ID and the proposed credit inputs, with one of `amount`, `lines`, or `shipping_cost` required. Use the separate existing-note lines endpoint when starting from an issued credit note ID (raw lines 5–7, 18–25, 148–155, 177–178, 210–218).

## Pagination and example boundaries

- Use `ending_before` for the previous page and `starting_after` for the next page. `limit` accepts 1–100 and defaults to 10 (raw lines 171–175, 213–214).
- The versioned `2026-10-28.endive` request example supplies only `invoice` and omits the stated credit-input requirement (raw lines 18–25, 150–154).
- The Returns section describes a list of line item objects. The example instead shows a list containing a `credit_note` with a nested `lines` list and `status: issued`. The capture does not reconcile these shapes. The example does not establish issuance or that its credit note ID is usable (raw lines 27–52, 109–122, 141–146, 216–218).

## Related

- [[stripe-subscriptions-invoices]] — invoicing context
- [[source-stripe-api-credit-notes-preview]] — preview a credit note before creating it
- [[source-stripe-api-credit-notes-lines]] — full line collection of an existing credit note
- [[source-stripe-billing-taxes-collect]] — Billing tax guide's line-item adjustment example

## Raw Sources

- [[raw/stripe-api-credit-notes-preview-lines-2026-11-07|2026-11-07 Retrieve a credit note preview’s line items API reference]]
