---
title: "Stripe — Pay an Invoice"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/invoices/pay"
raw_files:
  - "stripe-changelog-2017-12-14-invoice-payment-failures-return-card-error-2026-11-07.md"
  - "stripe-api-invoices-pay-2026-11-07.md"
tags: [stripe, billing, invoices, api, payment-collection, managed-payments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/invoices/{id}/pay` to attempt payment outside the normal collection schedule. The Invoice ID is required and the operation returns an Invoice. `off_session` defaults to true. An explicit `payment_method` or `source` must belong to the customer associated with the invoice. A supplied `mandate` must correspond to the payment instrument used, including an applicable invoice default (raw lines 5–7, 18–24 and 123–150).

- [[raw/stripe-changelog-2013-02-11-failed-invoice-payments-return-http-error-2026-11-07]] — 2013-02-11 historical Stripe API change. Failed invoice payments now return an HTTP error.

## December 2017 declined Invoice payment behavior

The [December 14, 2017 change note](https://docs.stripe.com/changelog/2017-12-14/invoice-payment-failures-return-card-error), captured November 7, 2026, records that `/v1/invoices/{INVOICE_ID}/pay` returns `card_error` when the charge is declined. Stripe aligned that case with `/v1/charges` (raw lines 9–13). The historical REST upgrade section specifies `Stripe-Version: 2017-12-14` (raw line 21).

The earlier 2013 entry above concerns HTTP errors generally. The 2017 note leaves the HTTP status, any more specific decline code and webhook behavior unspecified. See [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive]] for release navigation and [[source-stripe-api-errors#HTTP status and error type|Stripe API Errors]] for general error categories.

## Insufficient funds and out-of-band payment

- When the source has insufficient funds, `forgive=true` attempts to charge the available amount, capped at the amount required to pay the invoice, and forgives the shortfall. `forgive=false` is the default and fails the charge if the source has not been funded with the required amount. The capture uses ACH Credit Transfers and wires to illustrate this condition (raw lines 128–131).
- `paid_out_of_band=true` records that the invoice was paid outside Stripe and makes no charge. It defaults to false. See [[source-stripe-api-invoices-attach-payment]] for the separate payment attachment operation (raw lines 139–140).

## Managed Payments and example

The October 5 entry in the November [[source-stripe-managed-payments-changelog#October 5, 2026 — Pay an invoice|Managed Payments changelog]] scopes the same endpoint to finalizing and attempting payment with the invoice's existing payment method. Managed Payments does not accept a different payment method or other payment-related request parameters, so the generic overrides and out-of-band option do not apply on that path (Managed Payments changelog capture lines 9–13).

The `2026-10-28.endive` example calls Pay with only the Invoice ID and shows a non-live `send_invoice` result with `status=paid`, `attempted=true` and zero amounts due and paid. It does not demonstrate funds collection, use of any optional fields, or a full lifecycle eligibility rule (raw lines 9–24, 29–50 and 85–115).

## Related

- [[source-stripe-api-invoices#Invoice events]] — invoice-level payment events.
- [[stripe-subscriptions-invoices#Invoice lifecycle — renewals]] — subscription collection context.

- [[source-stripe-subscriptions-pause#November 2026 Subscription Resume API]] — Subscription Resume flow when the default branch creates an invoice and leaves payment to a separate attempt.

## Raw Sources

- [[raw/stripe-changelog-2017-12-14-invoice-payment-failures-return-card-error-2026-11-07|December 14, 2017 declined Invoice payment change note, captured November 7, 2026]]
- [[raw/stripe-api-invoices-pay-2026-11-07|Pay an Invoice, captured 2026-11-07]]
