---
title: "Stripe — Bulk remove invoice line items"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-line-item/invoices/remove-lines/bulk"
raw_files:
  - "stripe-api-invoice-line-item-invoices-remove-lines-bulk-2026-11-07.md"
tags: [stripe, api-v1, billing, invoices, line-items, draft-invoice]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/remove_lines` to remove multiple line items from a draft invoice. The invoice ID and `lines` array are required. `invoice_metadata` is optional. Success returns the updated Invoice without the removed line items. Other outcomes raise an error (raw lines 5–7 and 206–219).

- [[raw/stripe-changelog-acacia-2024-09-30-invoicing-bulk-line-item-operations-2026-11-07]] — Acacia archived bulk Invoice Line Item operations.

## Request example and response discrepancy

The `2026-10-28.endive` example supplies two line IDs, using `behavior=delete` for one and `behavior=unassign` for the other. The visible capture does not define each behavior's downstream effect or batch atomicity (raw lines 20–28 and 206–219).

Both submitted line IDs reappear in the non-live draft response. It also shows an upcoming-lines URL in the nested list, although the request targets the draft Invoice's `remove_lines` action. The fixture does not illustrate the stated successful removal (raw lines 24–27, 83–89, 124–126, 163–166 and 188–194).

- [[source-stripe-subscriptions-invoices#November 2026 managing bulk invoice line items]] — Bulk draft invoice-line operations, mapping and fixture scope.

## Related

- [[stripe-subscriptions-invoices#Working with the draft window]] — draft invoice context.
- [[source-stripe-subscriptions-invoices#Bulk add invoice line items]] — separate multi-line addition.
- [[source-stripe-subscriptions-invoices#Finalized-invoice editing preview (2026-11-07)]] — separately scoped preview. The bulk remove reference applies to drafts.

## Raw Sources

- [[raw/stripe-api-invoice-line-item-invoices-remove-lines-bulk-2026-11-07|Bulk remove invoice line items, captured 2026-11-07]]
