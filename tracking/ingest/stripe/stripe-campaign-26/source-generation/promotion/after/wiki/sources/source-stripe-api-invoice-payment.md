---
title: "Stripe — Invoice Payments API overview"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-payment"
raw_files:
  - "stripe-api-invoice-payment-2026-11-07.md"
tags: [stripe, api-v1, invoices, invoice-payments, billing, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines InvoicePayments as payments made against invoices. An InvoicePayment maps a payment object, such as a PaymentIntent, to an Invoice. This lets callers track whether a payment is associated with an Invoice and how payments are allocated (raw lines 22–27).

## Read routes

Expand the Invoice's `payments` field or use the standalone InvoicePayment endpoints. The family maps `GET /v1/invoice_payments/{id}` to retrieval and `GET /v1/invoice_payments` to listing (raw lines 7–15 and 22–26). See [[source-stripe-api-invoice-payment-list]] for the exact list filters and [[source-stripe-api-invoice-payment-object]] for allocation fields and states.

- [[source-stripe-api-invoices-attach-payment]] — Attach an eligible payment. See the separate credit timing and response status qualification.

- [[source-stripe-api-invoices-object#March 2025 Basil multiple partial payments on invoices]] — 2025-03-31.basil reference. InvoicePayment resource and migration from single-payment assumptions.

## Event scope

The reference says `invoice_payment.paid` occurs when an InvoicePayment is successfully paid. The trigger concerns the InvoicePayment. It does not establish the overall Invoice status or justify granting subscription access by itself (raw lines 17–20).

- [[source-stripe-api-invoices-object#May 2025 Basil attachment of invoice payments]] — 2025-05-28.basil reference. Invoice attach_payment, attached payment event and mixed Credit Note allocation.

- [[source-stripe-api-invoices-object#January 2026 preview Invoice payment detachment]] — 2026-01-28.preview reference. Dated Invoice payment detachment, events and separate consequences.

## Related

- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — overall Invoice lifecycle.
- [[source-stripe-subscriptions-webhooks#Key takeaways]] — version-qualified list lookup from risk events and separate invoice-based access decisions.
- [[source-stripe-api-events-types]] — v1 event taxonomy, including invoice and InvoicePayment events.

## Related raw API references

- [[raw/stripe-api-invoice-payment-retrieve-2026-11-07|Retrieve an InvoicePayment]]

## Raw Sources

- [[raw/stripe-api-invoice-payment-2026-11-07|Invoice Payments, captured 2026-11-07]]
