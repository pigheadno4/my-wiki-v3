---
title: "Stripe — Naira Card Subscriptions with Hosted Checkout"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/ng-card?api-integration=checkout"
raw_files:
  - "stripe-billing-subscriptions-ng-card-variant-ea8a39ffa2-2026-11-07.md"
tags: [stripe, billing, subscriptions, checkout, nigeria, ng-card]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a Stripe-hosted Checkout subscription for **Naira card**. Its stock-photo service example uses a Product with a **100,000 NGN** flat-rate monthly recurring Price. The amount and currency describe the sample catalog (raw lines 7–32).

## Hosted Checkout Session and authorization

The customer must authorize future use of their Nigerian credit card through Stripe Checkout. The server sends `POST /v1/checkout/sessions` with `mode=subscription`, a recurring Price and quantity, and `success_url`. Redirect the customer to the Checkout Session URL returned in the response (raw lines 34–60).

The command shows no explicit `payment_method_types` list or Stripe API-version header. This leaves Naira card enablement, account eligibility, method selection and the required API version unspecified. The separate acceptance and save guides route to other request contexts.

## Test payment outcome

The guide’s successful test has the customer choose Naira card and Subscribe, then authenticate on the redirect page. The PaymentIntent moves from `requires_action` to `succeeded` in that documented test. The capture provides no failure scenario, executed live payment, settlement or later renewal result (raw lines 62–64).

## Related Pages

- [[stripe-nigeria-payment-methods#Naira Card — Save / Recurring (`ng_card`)]] — Naira card recurring integration.
- [[stripe-subscriptions#Integration Paths]] — subscription integration choices.
- [[source-stripe-ng-card-accept-payment#May 8, 2026 — Checkout]] — separate Naira card acceptance route.
- [[source-stripe-ng-card-set-up-future-payments#Consent and customer identity]] — distinct standalone setup and saving route.

- [[source-stripe-ng-card-set-up-future-payments#November 2026 Nigerian cards with Setup Intents]] — Exact November Billing Setup Intents variant for Nigerian cards.

## Raw Sources

- [[raw/stripe-billing-subscriptions-ng-card-variant-ea8a39ffa2-2026-11-07|Stripe guide captured November 7, 2026]]
