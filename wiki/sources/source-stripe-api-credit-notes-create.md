---
title: "Stripe — Create a Credit Note"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/credit_notes/create"
raw_files:
  - "stripe-api-credit-notes-create-2026-12-29.md"
  - "stripe-api-credit-notes-create-2026-11-07.md"
tags: [stripe, billing, invoicing, credit-notes, refunds, api]
---

## December 29, 2026 · Create a credit note

`POST /v1/credit_notes` issues a credit note against a finalized invoice. Supply the invoice ID and one of `amount`, `lines`, or `shipping_cost`.

- The credit first reduces `amount_remaining` and `amount_due` to no less than zero. Allocate the excess `post_payment_amount` in full across new or linked refunds, customer balance credit, or credit outside Stripe. Customer balance credit applies when the next invoice is finalized.
- Multiple notes are allowed. Stripe subtracts separate Refund API refunds from the maximum creditable amount. If using both paths, keep the combined total within the invoice’s paid amount.

On 2026-11-07, the `2026-10-28.endive` curl example sent only `invoice` (lines 28–35). On 2026-12-29, the `2026-12-16.endive` example adds a trailing colon to the curl credential and supplies an `invoice_line_item` ID and quantity of 1 through `lines` (lines 28–38). This fills the earlier example’s missing credit input. The documented alternatives and success result are unchanged (2026-11-07 lines 97–103, 156–158 and 2026-12-29 lines 100–106, 159–161).

Evidence — [[raw/stripe-api-credit-notes-create-2026-12-29|Create a credit note, December 29]] · 2026-12-29 lines 7–17 cover allocation and refund limits, 19–38 show setup and the request, 40–98 show the test-mode response, and 100–161 cover parameters and the success result.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The 2026-11-07 [[stripe|Stripe]] REST reference documents `POST /v1/credit_notes` to adjust a **finalized invoice**. Pass the invoice ID and provide one of `amount`, `lines`, or `shipping_cost`. Monetary integers are in the smallest currency unit. When `shipping_cost` contains the invoice's shipping rate, it is included in the credit note (raw lines 5–7, 28–35, 97–106, 120–127, 129–130, 147–154).

## Credit allocation and existing refunds

- **Pre-payment**: The credit note first reduces `amount_remaining` and `amount_due` down to zero at most. The reduction is recorded as `pre_payment_amount`.
- **Post-payment**: Allocate any excess to new or linked refunds (`refund_amount` or `refunds`), customer balance credit (`credit_amount`), or credit recorded outside Stripe (`out_of_band_amount`). The allocations must sum to `post_payment_amount`. Customer balance credit applies automatically when the customer's next invoice is finalized.
- **Multiple credit notes and separate refunds**: Each note can increase the pre-payment total, post-payment total, or both, based on the invoice's remaining amount at creation. The API subtracts separately created Refund API amounts from the maximum creditable amount to keep their combined total within the invoice amount. For integrations that use both paths, Stripe specifically says to keep the combined total within the invoice's **paid amount** (raw lines 7–17).

- [[raw/stripe-changelog-2019-12-03-post-payment-credit-note-requirement-2026-11-07]] — 2019-12-03 archived Stripe API reference. Historical post-payment Credit Note allocation rules.

- [[source-stripe-api-invoices-attach-payment#October 2025 Clover attaching Payment Records to invoices]] — 2025-10-29.clover reference. Dated Payment Record attachment and related Credit Note and InvoicePayment changes.

- [[source-stripe-invoicing-dashboard-credit-notes#November 2026 Dashboard invoice credit notes]] — Dashboard credit note creation, refunds and customer credit scope.

- [[source-stripe-invoicing-integration-programmatic-credit-notes#Credit basis and invoice status]] — Programmatic credit allocation, voiding and distinct negative invoice adjustments.

- [[source-stripe-invoicing-partial-payments#November 2026 Stripe invoice partial payments]] — Invoice partial payment workflow, separate payment states and overpayment remedies.

## Request and response locators

- Raw lines 19–35 create a Customer and Invoice for the versioned `2026-10-28.endive` example, then send only `invoice`. The example omits invoice finalization and the documented credit input. Raw lines 37–95 illustrate an issued test-mode pre-payment credit note.
- Raw lines 97–154 cover credit amounts, effective date and PDF memo, email selection, refund links, and the conditional credit-basis fields. Raw lines 156–158 document the credit note response on success.

- [[raw/stripe-changelog-acacia-2024-09-30-credit-note-email-type-2026-11-07]] — Acacia Credit Note email type scope.

- [[source-stripe-api-credit-notes-line-item#March 2026 Dahlia Credit Note line item metadata]] — 2026-03-25.dahlia reference. Dated Credit Note line item metadata and exact limits.

- [[source-stripe-invoicing-taxes-manual-tax-amounts]] — November 2026 Stripe guide — Use tax amounts from unsupported systems with Stripe Billing.

## Related

- [[stripe-subscriptions-invoices]] — finalized invoice and billing lifecycle context
- [[stripe-refunds]] — refund lifecycle and payment-method context

## Raw Sources

- [[raw/stripe-api-credit-notes-create-2026-12-29|December 29, 2026 · Create a credit note]]

- [[raw/stripe-api-credit-notes-create-2026-11-07|2026-11-07 Create a credit note API reference]]
