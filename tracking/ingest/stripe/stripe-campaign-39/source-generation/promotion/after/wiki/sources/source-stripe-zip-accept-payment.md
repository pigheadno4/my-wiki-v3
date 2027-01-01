---
title: "Stripe: Accept a Zip Payment"
type: source
date_ingested: 2026-05-06
date_updated: 2026-11-22
original_format: webpage
canonical_url: https://docs.stripe.com/payments/zip/accept-a-payment
raw_files:
  - "stripe-zip-accept-payment-2025.md"
tags: [stripe, bnpl, zip, buy-now-pay-later, consumer, australia, us, checkout, payment-intents]
---

## Summary

[[stripe]] documents two Zip acceptance paths in the May 6, 2026 guide. Checkout is the recommended path. The May notice labels Direct API Legacy and says Stripe still supported it at that date, with support potentially ending if the product is later deprecated. The November 7, 2026 capture indexes both paths. It contains no variant body from which to determine a support change, deprecation date, account eligibility, or a payment outcome.

## Checkout (May 6, 2026)

The compatibility table lists Australian and US business locations and AUD or USD prices and presentment. It supports Checkout Sessions in `payment` mode. Setup and subscription modes are unsupported. Dynamic payment methods let Stripe select eligible methods based on currency and other restrictions. With manual configuration, add `zip` to the Session's `payment_method_types` and price all items in AUD or USD.

The Stripe-hosted Session example sets `success_url`. The full embedded Session example sets `return_url`. The customer authenticates on Zip's site, and the guide describes immediate notification of success or failure.

## Legacy Direct API (May 6, 2026)

The guide addresses Australian and US Stripe users and specifies AUD in its server-side PaymentIntent examples. Create the Intent with the amount, `aud`, and `zip`, then pass its client secret to the customer client for confirmation. In the Stripe.js path, call `stripe.confirmZipPayment()` with the client secret and the Intent confirmation `return_url`. Billing details are optional in the May example. Stripe.js handles the redirect, and the customer chooses from available payment options on Zip and authenticates there.

For the optional server-managed redirect, create and confirm a `zip` PaymentIntent with `payment_method_data` and `return_url`. When the PaymentIntent is `requires_action` and `next_action.type` is `redirect_to_url`, redirect the browser to `next_action.redirect_to_url.url`. The return page can use Stripe's `payment_intent` and `payment_intent_client_secret` query parameters to retrieve the Intent and display status. The May test flow moves from `requires_action` to `succeeded` on authentication or to `requires_payment_method` on simulated failure. Confirm completion with the `payment_intent.succeeded` event rather than a browser callback.

The separate [November 7, 2026 Stripe.js reference](https://docs.stripe.com/js/payment_intents/confirm_zip_payment) documents `confirmZipPayment` and permits omitting additional data when the Intent already has both a `return_url` and a PaymentMethod. The reference documents the method interface and does not establish tested runtime support.

## Market and capture scope

The separate November [[source-stripe-zip|Zip overview]] lists domestic-only acceptance for Australian and US accounts and customers, with AUD and USD presentment. Its general market scope is distinct from the May Direct API examples using AUD. The November overview excludes manual capture, partial capture, multicapture, and overcapture, as well as recurring payments, SetupIntents, future usage, and off-session payments. The [November BNPL API matrix](https://docs.stripe.com/payments/buy-now-pay-later#api-support) also excludes manual capture, SetupIntents, and future usage for Zip. The May return-parameter table's generic Invoice `confirmation_secret` note does not establish Zip subscription support. See the overview for refunds and disputes and [[stripe-bnpl]] for the payment method comparison.

## Raw Sources

- [[raw/stripe-zip-accept-payment-2025|May 6, 2026 Zip acceptance guide]] — verbatim webpage content (385 lines), with Markdown emphasis normalized for Prices, Legacy, client secret, PaymentMethod, and webhook

## Related raw API references

- [[raw/stripe-payments-zip-accept-a-payment-2026-11-07|November 7, 2026 Zip acceptance variant index]] — navigation to Checkout and Direct API

- [[raw/stripe-js-payment-intents-confirm-zip-payment-2026-11-07]] — November 2026 raw reference — Confirm an Zip payment.

