---
title: "Stripe — Preview a Credit Note"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/preview"
raw_files:
  - "stripe-api-credit-notes-preview-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, preview, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `GET /v1/credit_notes/preview` to preview a credit note without creating one. Pass the required invoice ID and provide one of `amount`, `lines`, or `shipping_cost`. The integer `amount` is in the smallest currency unit (raw lines 5–7, 18–25, 87–96, 110–111, 143–148).

## Example and parameter boundaries

- The `2026-10-28.endive` request example passes only `invoice`, omitting the stated credit-input requirement. Its test-mode response is shaped like a credit note, with an ID, an embedded line list and `status: issued`. The endpoint's purpose is a preview. The fixture does not establish issuance or a usable ID for the existing-note lines endpoint (raw lines 7, 9–85, 89–93).
- Preview parameters include customer-balance and out-of-band amounts and refund fields. The `refund_amount` parameter prose describes refund creation, and `email_type` describes sending a credit note email. Those field descriptions do not establish refund creation or email delivery by the preview call (raw lines 7, 95–108, 119–120, 137–141).

## Related

- [[stripe-subscriptions-invoices]] — invoicing context
- [[source-stripe-api-credit-notes-create]] — issue a credit note for a finalized invoice
- [[source-stripe-billing-taxes-collect]] — Billing tax guide's line-item credit note example

## Related raw API references

- [[raw/stripe-api-credit-notes-preview-lines-2026-11-07|Retrieve a credit note preview’s line items]] — separate preview line collection

## Raw Sources

- [[raw/stripe-api-credit-notes-preview-2026-11-07|2026-11-07 Preview a credit note API reference]]
