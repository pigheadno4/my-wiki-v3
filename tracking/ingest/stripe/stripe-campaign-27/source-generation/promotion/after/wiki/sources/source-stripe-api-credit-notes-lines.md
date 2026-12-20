---
title: "Stripe — Retrieve Credit Note Line Items"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/lines"
raw_files:
  - "stripe-api-credit-notes-lines-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, pagination, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `GET /v1/credit_notes/:id/lines` for the items on an **existing credit note**. Retrieving the note itself includes an initial subset in `lines` and a URL for the full paginated collection. Use the full collection when a task requires every credited line (raw lines 5–7, 20–27, 64–80).

- [[source-stripe-api-credit-notes-line-item#March 2026 Dahlia Credit Note line item metadata]] — 2026-03-25.dahlia reference. Dated Credit Note line item metadata and exact limits.

## Pagination and example boundaries

- The path takes the credit note ID. `limit` accepts 1–100 and defaults to 10. Use `starting_after` for the next page or `ending_before` for the previous page (raw lines 64–76).
- The Returns section describes a list of line item objects. The `2026-10-28.endive` fixture instead nests another list with a different credit-note URL inside the outer `data` array. The capture does not reconcile the example with the prose. See raw lines 29–62 and 78–80.
- The setup fixture creates an invoice and requests a credit note with only `invoice` (raw lines 9–18). See the separate Create API reference below for invoice finalization and credit input.

## Related

- [[stripe-subscriptions-invoices]] — invoice and credit-note context
- [[source-stripe-api-credit-notes-create]] — finalized-invoice credit note creation
- [[source-stripe-api-credit-notes-line-item]] — line item fields

## Related raw API references

- [[raw/stripe-api-credit-notes-preview-lines-2026-11-07|Retrieve a credit note preview's line items]] — separate preview collection route

## Raw Sources

- [[raw/stripe-api-credit-notes-lines-2026-11-07|2026-11-07 Retrieve a credit note’s line items API reference]]
