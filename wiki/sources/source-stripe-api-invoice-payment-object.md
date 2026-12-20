---
title: "Stripe — InvoicePayment object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-payment/object"
raw_files:
  - "stripe-api-invoice-payment-object-2026-11-07.md"
tags: [stripe, api-v1, invoices, invoice-payments, billing]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `invoice_payment`. Its expandable `invoice` identifies the Invoice and `payment` contains details on the payment. Status can be `open`, `paid` or `canceled`. The object records timestamps for status changes (raw lines 32–38, 52–53 and 61–68).

- [[source-stripe-api-invoices-attach-payment#October 2025 Clover attaching Payment Records to invoices]] — 2025-10-29.clover reference. Dated Payment Record attachment and related Credit Note and InvoicePayment changes.

## Requested and paid amounts

`amount_requested` is the amount intended for this Invoice. `amount_paid` is the amount actually applied, in the smallest currency unit, and remains null until the InvoicePayment is `paid`. The paid amount can be less than requested if the associated PaymentIntent's `amount_received` is insufficient to pay all Invoices to which that PaymentIntent is attached (raw lines 40–44).

## Default InvoicePayment

Stripe automatically creates a default InvoicePayment when an Invoice is finalized and keeps it synchronized with the Invoice's `amount_remaining`. The default payment's associated PaymentIntent cannot be edited or canceled directly (raw lines 55–56).

The non-live example shows a paid default InvoicePayment with a PaymentIntent and equal requested and paid amounts. The capture does not establish how funds are prioritized among attached Invoices or prove full Invoice payment or live settlement (raw lines 9–30 and 40–56).

- [[source-stripe-invoicing-partial-payments#November 2026 Stripe invoice partial payments]] — Invoice partial payment workflow, separate payment states and overpayment remedies.

## Related

- [[source-stripe-api-invoice-payment]] and [[source-stripe-api-invoice-payment-list]] — allocation resource and read routes.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — finalization and overall Invoice state.
- [[source-stripe-subscriptions-webhooks#Key takeaways]] — versioned risk-event lookup by InvoicePayment.

## Raw Sources

- [[raw/stripe-api-invoice-payment-object-2026-11-07|Invoice Payment object, captured 2026-11-07]]
