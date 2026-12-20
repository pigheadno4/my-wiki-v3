---
title: "November 2026 Create Balance Top-up API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/topups/create"
raw_files:
  - "stripe-api-topups-create-2026-11-07.md"
tags: [stripe, stripe-balance, top-ups, api]
---

## Create a Top-up

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/topups` to fund an account balance. It requires a positive integer `amount` and a supported lowercase currency code (raw lines 5–19 and 43–49).

An optional `payment_method` can identify a `us_bank_account` PaymentMethod, with an optional method-specific configuration. The reference says most users should omit `source` to use the bank account configured in the Dashboard for that currency. A test bank token can be supplied when testing. The capture does not specify precedence between `source` and `payment_method`. The optional `statement_descriptor` is limited to 15 ASCII characters (raw lines 57–69).

The `2026-10-28.endive` example illustrates a non-live, pending Top-up with no balance transaction. The endpoint returns the Top-up object. The example gives no actual funds availability (raw lines 11–41 and 74–76).

- [[raw/stripe-changelog-dahlia-2026-06-24-top-ups-payment-method-support-for-us-bank-accounts-2026-11-07]] — 2026-06-24.dahlia reference. Dated US bank account PaymentMethod funding on Top-up Create.

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-payment-method-support-to-top-ups-2026-11-07]] — 2026-07-29.dahlia reference. Dated PaymentMethod funding scope for top-ups.

- [[source-stripe-issuing-adding-funds-to-your-card-program]] — November 2026 Stripe guide — Add funds to your card program.

## Related Pages

- [[stripe-topups#Top-up operations]] — balance funding operations.
- [[source-stripe-api-topups-object]] — status, expected availability, and associated balance transaction.
- [[source-stripe-api-balance]] — separate current Stripe balance read.
- [[source-stripe-api-issuing-funding-instructions-fund]] — separate Issuing simulation.

- [[source-stripe-connect-top-ups-with-payment-method#November 2026 Connect top-ups with bank account PaymentMethods]] — US bank account PaymentMethod balance top-ups and settlement.

## Raw Sources

- [[raw/stripe-api-topups-create-2026-11-07|Create Balance Top-up API, captured 2026-11-07]]
