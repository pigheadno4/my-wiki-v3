---
title: "Stripe — Stripe Balance Debit Agreements"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/stripe_balance_debit_agreements"
raw_files:
  - "stripe-api-stripe-balance-debit-agreements-2026-11-07.md"
tags: [stripe, api-v1, stripe-balance, debit-agreements, mandates]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API family defines a [[stripe-balance-debit-agreements|Stripe Balance Debit Agreement]] as permission for one Stripe account to debit another Stripe account's balance. An agreement token can be passed in `payment_method_options` through the SetupIntent or PaymentIntent API to create a Stripe Balance PaymentMethod and mandate. The family describes authorization and the token handoff. Payment execution and outcome belong to the payment flow (raw line 21).

## Related Pages

- [[source-stripe-api-stripe-balance-debit-agreements-create]] — Create API.
- [Retrieve a Stripe Balance Debit Agreement](https://docs.stripe.com/api/stripe_balance_debit_agreements/retrieve.md) — Retrieve endpoint linked by this family (raw line 15).
- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Revoke API.
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Agreement object and lifecycle.
- [[source-stripe-api-balance]] — Current-account Balance API read.
- [[stripe-balance-pay]] — Separate Pay with Stripe Balance subscription integration.
- [[source-stripe-api-mandates-object]] — General Mandate object.

- [[raw/stripe-api-stripe-balance-debit-agreements-retrieve-2026-11-07]] — Retrieve a Stripe Balance Debit Agreement by Agreement ID.

## Raw Sources

- [[raw/stripe-api-stripe-balance-debit-agreements-2026-11-07|Stripe Balance Debit Agreements API family, captured 2026-11-07]]
