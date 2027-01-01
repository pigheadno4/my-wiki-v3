---
title: "Stripe — Credit Note Line Item object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/line_item"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-adds-metadata-field-to-credit-note-line-items-2026-11-07.md"
  - "stripe-api-credit-notes-line-item-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, line-items, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference defines `credit_note_line_item`, one line on a credit note. The `type` is `custom_line_item` or `invoice_line_item`. For the invoice-linked type, the `invoice_line_item` property identifies the credited invoice line. The schema lists that property as nullable on the shared object (raw lines 30–34, 48–49, 69–73).

### March 2026 Dahlia Credit Note line item metadata

The March 25, 2026 Dahlia changelog adds `metadata` to individual Credit Note Line Items. The REST table lists `lines[].metadata` on [[source-stripe-api-credit-notes-create#Request and response locators|Credit Note Create]], Preview and [[source-stripe-api-credit-notes-preview-lines#Overview|Preview Lines]], and the `metadata` field on the returned `CreditNoteLineItem`. For an issued credit note, Stripe describes storing the line metadata and returning it when retrieving the note or its lines. Preview inputs describe proposed lines and establish no issued credit note or durable storage (changelog raw lines 9–25).

Each line can have up to 50 keys. Key names can be up to 40 characters and values up to 500. The direct REST upgrade specifies `Stripe-Version: 2026-03-25.dahlia`. The release leaves later update and unset behavior unspecified (changelog raw lines 13 and 71–78).

## Amounts and tax

- `amount` is the gross amount being credited for that line, in the smallest currency unit, excluding tax and discounts. The separately reported `discount_amount` is in the smallest currency unit, and `discount_amounts` breaks it down by discount (raw lines 36–46).
- `pretax_credit_amounts` can describe discounts or credit grants. Tax rates and tax information have separate fields. The object description does not establish when a credit grant balance is reinstated (raw lines 57–67).
- `quantity`, `unit_amount`, and `unit_amount_decimal` are nullable. The decimal-string representation permits up to 12 decimal places. The test-mode invoice-linked fixture has a gross amount and a quantity but no unit values (raw lines 9–26, 60–61, 75–79).

- [[source-stripe-api-credit-notes-object#October 2024 Acacia Credit Note pre-tax credits]] — 2024-10-28.acacia reference. CreditNote and CreditNoteLineItem pretax_credit_amounts reporting.

- [[source-stripe-api-invoices-object#March 2025 Basil invoice and credit note tax migration]] — 2025-03-31.basil reference. Invoice and Credit Note aggregate totals and line tax migration.

## Related

- [[stripe-subscriptions-invoices]] — invoice lifecycle and credited line context
- [[source-stripe-api-credit-notes-create]] — credit note creation and allocation
- [[source-stripe-usage-based-billing-credits-overview]] — separate Credit Grant lifecycle reference

## Related raw API references

- [[raw/stripe-api-credit-notes-lines-2026-11-07|Retrieve a credit note's line items]] — endpoint and pagination reference

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-adds-metadata-field-to-credit-note-line-items-2026-11-07|March 25, 2026 Dahlia Credit Note Line Item metadata changelog]]
- [[raw/stripe-api-credit-notes-line-item-2026-11-07|2026-11-07 Credit Note Line Item object reference]]
