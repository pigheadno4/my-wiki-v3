---
title: "Stripe — List InvoicePayments"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoice-payment/list"
raw_files:
  - "stripe-api-invoice-payment-list-2026-11-07.md"
tags: [stripe, api-v1, invoices, invoice-payments, billing, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference says an Invoice's includable `payments` field contains an initial subset. To read the full collection, follow the paginated `GET /v1/invoice_payments` route. The request can filter by optional `invoice`, `created`, `payment` details or `status` (raw lines 5–7, 20–25 and 59–80).

## Status and pagination

The documented status filters apply to the InvoicePayment allocation. `canceled` is canceled and will not be credited to the invoice. `open` is incomplete and has not been credited. `paid` is complete and has been credited. This status does not by itself establish that the whole Invoice is paid (raw lines 79–89).

Use object-ID cursors `ending_before` and `starting_after`. `limit` ranges from 1 to 100, defaulting to 10. The response includes separate InvoicePayment objects in `data`, with an empty array when none remain (raw lines 64–77 and 91–93).

## Example and related routes

The request fixture sets `Stripe-Version: 2026-10-28.endive` and filters by Invoice ID. It illustrates one non-live `paid` entry whose payment is a PaymentIntent. The example supplies no exact included-subset size or runtime payment evidence (raw lines 20–57).

- [[source-stripe-api-invoice-payment]] — InvoicePayments family and access routes.
- [[source-stripe-api-invoice-payment-object]] — allocation amounts, payment references and status.
- [[source-stripe-subscriptions-webhooks#Key takeaways]] — separate versioned risk-event lookup by PaymentIntent.
- [[source-stripe-billing-apis#Billing object chain]] — Invoice payment tracking in the Billing API object chain.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — overall Invoice state.

- [[raw/stripe-changelog-clover-2025-11-17-invoice-payments-list-created-2026-11-07]] — 2025-11-17.clover reference. Dated InvoicePayment List exact and range created filters.

## Raw Sources

- [[raw/stripe-api-invoice-payment-list-2026-11-07|List all payments for an invoice, captured 2026-11-07]]
