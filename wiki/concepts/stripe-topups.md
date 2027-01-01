---
title: "Stripe Balance Top-ups"
type: concept
category: technology
tags: [stripe, stripe-balance, top-ups, connect, api-v1]
---

## Overview

Create a Top-up to add funds to the Stripe balance. Top-ups can be retrieved by ID or listed. See [[source-stripe-api-topups|the November 2026 Top-ups API family]].

## Top-up operations

- [[source-stripe-api-topups-cancel|Cancel a Top-up]] — pending-only cancellation and repeated or ineligible cancellation errors.
- [[source-stripe-api-topups-create|Create a Top-up]] — amount and currency, optional funding inputs, and the Dashboard bank-account default.
- [[source-stripe-api-topups-update|Update a Top-up]] — metadata updates and the unresolved optional description field.

- [[raw/stripe-api-topups-list-2026-11-07]] — List Balance Top-ups, including the optional status selector and v1 cursors.

- [[raw/stripe-api-topups-retrieve-2026-11-07]] — Top-ups Retrieve endpoint.

- [[source-stripe-connect-top-ups-with-payment-method#November 2026 Connect top-ups with bank account PaymentMethods]] — US bank account PaymentMethod balance top-ups and settlement.

## Status and reconciliation

- [[source-stripe-api-topups#Operations and events|Top-up lifecycle events]] — the separate creation, success, failure, cancellation, and reversal triggers.
- [[source-stripe-api-topups-object|November 2026 Top-up object]] — status, conditional Balance Transaction and expected availability fields, and deprecated response `source`.

- [[raw/stripe-changelog-dahlia-2026-07-29-top-up-initiated-by-property-2026-11-07]] — 2026-07-29.dahlia reference. Dated Top-up initiated_by readback.

## Related routes

- [[source-stripe-api-balance]] — Balance API availability and payout timing.

- [[stripe-issuing#Funding]] — Issuing Balance funding and its separate simulation route.

- [[raw/stripe-connect-legacy-add-and-pay-out-guide-2026-11-07]] — Exact deprecated Connect fund and payout flow guide.

- [[source-stripe-connect-top-ups#November 2026 Connect balance top-ups]] — Connect balance top-up setup, routing and credit availability.

## December 2026 documentation

- [[source-stripe-connect-top-ups-with-payment-method#December 29, 2026 · Adding funds to your platform balance with payment method|Adding funds to your platform balance with payment method]] — Stripe Connect guide to funding a merchant balance with an external US bank account `PaymentMethod`
