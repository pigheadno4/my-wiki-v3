---
title: "Stripe — PayTo Subscriptions with Hosted Checkout"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/payto?api-integration=checkout"
raw_files:
  - "stripe-billing-subscriptions-payto-variant-ea8a39ffa2-2026-11-07.md"
tags: [stripe, billing, subscriptions, payto, checkout, australia]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide uses a Stripe-hosted Checkout page to collect bank authorization for future PayTo subscription payments. The example Product is a stock-photo service with a monthly flat-rate **15 AUD** recurring Price (raw lines 7–32).

## Checkout and mandate amount

The customer must authorize future use of their bank account through Checkout. The server creates a Checkout Session in `subscription` mode with the recurring Price, quantity and `success_url`, then sends the customer to Stripe’s returned Session URL. The guide says to set an amount limit on the mandate because several banks always reject mandates without an amount. Its request sets `payment_method_options[payto][mandate_options][amount]=1500` for the illustrated plan (raw lines 34–63).

The fixture supplies neither an explicit payment-method type list nor a Stripe API-version header. Merchant enablement, method selection, a Billing `collection_method`, standalone off-session API handling and later renewal outcomes remain outside this variant (raw lines 34–63).

## Sandbox PaymentIntent and mandate outcomes

The same scenarios appear in the PayID and account-plus-BSB fixtures using test API keys. The PaymentIntent begins at `requires_action`. The timings and errors below belong to the documented tests (raw lines 65–89).

| Scenario | PaymentIntent outcome | Mandate |
| --- | --- | --- |
| Success | Moves to `processing` within 35 seconds, then to `succeeded` after another 5 seconds. | `active` |
| Decline | Moves to `requires_payment_method` within 35 seconds with `payment_method_provider_decline` and decline code `invalid_authorization`. | `inactive` |
| Expiry | Moves to `requires_payment_method` within 35 seconds with `payment_method_provider_decline` and decline code `generic_decline`. | `inactive` |
| Insufficient funds | Moves to `processing` within 35 seconds, then to `requires_payment_method` after another 5 seconds with `payment_method_provider_decline` and decline code `insufficient_funds`. | `inactive` |
| Revocation | Goes through `processing` to `succeeded` with the same timing as success. | Starts `active`, then becomes `inactive` after one minute. |
| Unsupported agreement | Moves to `requires_payment_method` within 35 seconds with `payment_method_provider_decline`. | `inactive` |

## Related Pages

- [[source-stripe-payto#Product support and off-session qualification]] — PayTo product and integration scope.
- [[source-stripe-payto#Transaction and bank limits]] — bank and mandate amount context.
- [[stripe-real-time-payments#PayTo Details]] — method overview.
- [[stripe-subscriptions#Integration Paths]] — subscription checkout and direct integration choices.

- [[source-stripe-billing-subscriptions-payto-setup-intents#Subscription payment and the off-session boundary]] — Separate November PayTo Setup Intents subscription fixture and off-session support question.

## Raw Sources

- [[raw/stripe-billing-subscriptions-payto-variant-ea8a39ffa2-2026-11-07|Stripe guide captured November 7, 2026]]
