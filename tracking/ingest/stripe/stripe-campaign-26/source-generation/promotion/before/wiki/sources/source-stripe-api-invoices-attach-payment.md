---
title: "Stripe — Attach a payment to an Invoice"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/attach_payment"
raw_files:
  - "stripe-api-invoices-attach-payment-2026-11-07.md"
tags: [stripe, billing, invoices, invoice-payments, payment-intents, payment-records, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/attach_payment` for attaching a PaymentIntent or an out-of-band payment to the Invoice's `payments` list. Supply the required Invoice ID. The parameter table individually labels `payment_intent` and `payment_record` optional and does not specify their valid combinations. The endpoint returns the Invoice to which the payment was attached (raw lines 5–13, 26–34 and 201–214).

- [[source-stripe-api-invoices-object#May 2025 Basil attachment of invoice payments]] — 2025-05-28.basil reference. Invoice attach_payment, attached payment event and mixed Credit Note allocation.

## When a PaymentIntent is credited

An attached PaymentIntent increases the Invoice's `amount_paid` when it succeeds. If it is already `succeeded` at attachment, the reference says it is credited immediately. The Invoice itself becomes `paid` when fully paid. The capture explains this timing for PaymentIntents and does not specify the timing of a PaymentRecord attachment (raw lines 7–11 and 206–210).

> [!warning] Example and prose
> The `2026-10-28.endive` request example attaches a PaymentIntent and expands `payments`. Its non-live response shows an InvoicePayment with `status=paid` and `amount_paid=2000`, yet the enclosing Invoice is `open` with `amount_paid=0` and `amount_remaining=1299`. The example does not reconcile those values or demonstrate the fully paid transition (raw lines 26–48, 134, 145–170 and 181–187).

## Related

- [[source-stripe-api-invoices]] — Invoice endpoints and invoice-level events.
- [[source-stripe-api-invoice-payment]] and [[source-stripe-api-invoice-payment-object]] — allocation read routes and InvoicePayment fields.
- [[source-stripe-payment-records]] — recording external payment attempts and outcomes.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — subscription invoice status context.

## Raw Sources

- [[raw/stripe-api-invoices-attach-payment-2026-11-07|Attach a payment to an Invoice, captured 2026-11-07]]
