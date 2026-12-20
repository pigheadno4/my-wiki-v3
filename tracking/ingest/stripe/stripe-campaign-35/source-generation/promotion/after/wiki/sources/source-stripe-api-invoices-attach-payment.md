---
title: "Stripe — Attach a payment to an Invoice"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/attach_payment"
raw_files:
  - "stripe-changelog-clover-2025-10-29-invoicing-payment-records-2026-11-07.md"
  - "stripe-api-invoices-attach-payment-2026-11-07.md"
tags: [stripe, billing, invoices, invoice-payments, payment-intents, payment-records, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/attach_payment` for attaching a PaymentIntent or an out-of-band payment to the Invoice's `payments` list. Supply the required Invoice ID. The parameter table individually labels `payment_intent` and `payment_record` optional and does not specify their valid combinations. The endpoint returns the Invoice to which the payment was attached (raw lines 5–13, 26–34 and 201–214).

- [[source-stripe-api-invoices-object#May 2025 Basil attachment of invoice payments]] — 2025-05-28.basil reference. Invoice attach_payment, attached payment event and mixed Credit Note allocation.

### October 2025 Clover attaching Payment Records to invoices

The October 29, 2025 Clover changelog adds Invoice and Credit Note accounting for payments and refunds handled by external processors. The attachment example posts to `/v1/invoices/{INVOICE_ID}/attach_payment` with `payment_record={PAYMENT_RECORD_ID}` and `expand[]=payments`. The release does not establish when a Payment Record credits the Invoice or when the Invoice becomes paid. (Changelog raw lines 9–22.)

For a refund already made by the external processor, the Credit Note Create example sends the Invoice ID, `refunds[0][type]=payment_record_refund`, and `payment_record` plus `refund_group` inside `refunds[0][payment_record_refund]`. The examples show accounting requests. They do not execute the underlying payment or refund. The REST table also lists `payment_record_refund` and `type` on Credit Note Preview, Preview Lines and the response object. (Changelog raw lines 24–46.)

The table adds `payment_record` to the [[source-stripe-api-invoice-payment-list#Overview|InvoicePayment List]] `payment` filter and the InvoicePayment object’s `payment` data. The List filter’s nested `payment.type` changes from `payment_intent` alone to either `payment_intent` or `payment_record`, and the object adds `payment_record` to `payment.type`. A separate REST row labels `custom` for payment settings on Invoice and Subscription Create, Update and their objects, while its hrefs all point to Invoice Update. The direct REST upgrade specifies `Stripe-Version: 2025-10-29.clover`. (Changelog raw lines 41–55 and 160–167.)

See [[source-stripe-api-invoice-payment-object#Overview|InvoicePayment readback]], [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds|Credit Note allocation]], the [[source-stripe-subscriptions-third-party#Own processor: custom PaymentMethods and PaymentRecords (May 2026 guide)|own-processor guide]], the [[stripe-billing-third-party#Approach 1: Own processor (May 2026 guide)|May own-processor timing qualification]] and the [[source-stripe-api-changelog#2025-10-29.clover change notes|October Clover release section]].

## When a PaymentIntent is credited

An attached PaymentIntent increases the Invoice's `amount_paid` when it succeeds. If it is already `succeeded` at attachment, the reference says it is credited immediately. The Invoice itself becomes `paid` when fully paid. The capture explains this timing for PaymentIntents and does not specify the timing of a PaymentRecord attachment (raw lines 7–11 and 206–210).

> [!warning] Example and prose
> The `2026-10-28.endive` request example attaches a PaymentIntent and expands `payments`. Its non-live response shows an InvoicePayment with `status=paid` and `amount_paid=2000`, yet the enclosing Invoice is `open` with `amount_paid=0` and `amount_remaining=1299`. The example does not reconcile those values or demonstrate the fully paid transition (raw lines 26–48, 134, 145–170 and 181–187).

- [[source-stripe-invoicing-partial-payments#November 2026 Stripe invoice partial payments]] — Invoice partial payment workflow, separate payment states and overpayment remedies.

## Related

- [[source-stripe-api-invoices]] — Invoice endpoints and invoice-level events.
- [[source-stripe-api-invoice-payment]] and [[source-stripe-api-invoice-payment-object]] — allocation read routes and InvoicePayment fields.
- [[source-stripe-payment-records]] — recording external payment attempts and outcomes.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — subscription invoice status context.

- [[source-stripe-invoicing-apply-payments#November 2026 applying payments to a Stripe invoice]] — Applying and detaching invoice payments, allocation and state effects.

## Raw Sources

- [[raw/stripe-changelog-clover-2025-10-29-invoicing-payment-records-2026-11-07|October 29, 2025 Clover Invoice and Credit Note Payment Records changelog]]
- [[raw/stripe-api-invoices-attach-payment-2026-11-07|Attach a payment to an Invoice, captured 2026-11-07]]
