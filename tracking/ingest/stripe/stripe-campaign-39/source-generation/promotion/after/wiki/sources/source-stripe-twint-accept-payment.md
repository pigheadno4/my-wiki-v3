---
title: "Stripe: Accept a TWINT Payment"
type: source
date_ingested: 2026-05-03
date_updated: 2026-11-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/twint/accept-a-payment"
raw_files:
  - "stripe-twint-accept-payment-2025.md"
tags: [stripe, twint, switzerland, chf, checkout, direct-api]
---

## Overview

The May 3, 2026 guide describes accepting a one-time TWINT payment through Checkout or a legacy Direct API integration. The customer approves with an approved TWINT app, and Stripe documents immediate notification of payment success or failure. The November 7, 2026 capture indexes Checkout, Direct API, iOS and Android without supplying their instructions.

## May Checkout

The one-time guide lists Europe and the UK for business locations and CHF for supported and presentment currency. All line items use CHF. Its compatibility table marks payment mode supported and setup and subscription modes unsupported for this guide. With Dynamic Payment Methods, Stripe evaluates currency and payment method restrictions before display. For manual configuration add `twint` to `payment_method_types`. Both May examples include `['card', 'twint']`. The hosted example uses `success_url`. The embedded example uses `ui_mode: 'embedded_page'` and `return_url`. In the Checkout test, select TWINT and click **Pay**. See May lines 12–110.

The separate May setup guide illustrates Checkout's `setup` mode, and the May 13 billing guide illustrates hosted `subscription` mode with card and TWINT. The November cross-method matrix gives a three-mode Checkout default and lists TWINT without a mode exception. Its broader product coverage and the separate November billing selector, which links Stripe-hosted Checkout, Setup Intents API and Subscriptions API, leave the May one-time example's scope intact. See [[source-stripe-twint-set-up-future-payments]], [[source-stripe-subscriptions-twint]] and [[source-stripe-payment-method-support]].

- [[source-stripe-twint-save-during-payment#October 2025 Clover TWINT Checkout reuse override]] — 2025-10-29.clover reference. Dated TWINT Checkout reuse option and separately scoped one-time flow.

## May legacy Direct API

May labels this route legacy and no longer recommends it for new integration. Create a PaymentIntent on the server with amount, CHF and TWINT. Provide its client secret only to the customer, such as through a server endpoint or a server-rendered checkout form. The legacy Stripe.js example calls `stripe.confirmTwintPayment()` with the client secret and required `return_url`. Billing details such as name and email are optional. Stripe.js handles the redirect and the example checks `result.error`. See May lines 121–162 and 195–278.

For the optional manual route, create and confirm the PaymentIntent on the server with `payment_method_data.type: 'twint'` and `return_url`. When status is `requires_action` and `next_action.type` is `redirect_to_url`, redirect the customer to `next_action.redirect_to_url.url`. The one-time server example omits `mandate_data`. The separate setup and payment-saving examples use `mandate_data` for future use. See May lines 291–351 and [[source-stripe-twint-save-during-payment]].

### Return, testing and fulfillment

Keep the client secret out of logs and merchant-built URLs. Stripe appends `payment_intent` and `payment_intent_client_secret` to the configured return URL for status verification. Verify PaymentIntent status to display the result. On the test redirect page, authenticating moves `requires_action` to `succeeded`. Selecting **Fail test payment** moves it to `requires_payment_method`. Use server-side webhook confirmation such as `payment_intent.succeeded` for fulfillment independently of the browser return. See May lines 250–254, 280–289 and 347–357.

## Related Pages

- [[stripe-twint]] — TWINT payment, setup and subscription routes
- [[source-stripe-twint]] — TWINT method overview
- [[source-stripe-twint-set-up-future-payments]] — Setup-only guide
- [[source-stripe-twint-save-during-payment]] — Saving a method during payment
- [[source-stripe-subscriptions-twint]] — Dated TWINT subscription guides
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-twint-accept-payment-2025|May 3, 2026 full TWINT acceptance guide]] — 369 lines covering Checkout and legacy Direct API

## Related raw API references

- [[raw/stripe-payments-twint-accept-a-payment-2026-11-07|November 7, 2026 TWINT acceptance variant index]] — Checkout, Direct API, iOS and Android navigation

- [[raw/stripe-js-payment-intents-confirm-twint-payment-2026-11-07]] — November 2026 raw reference — Confirm a TWINT payment.

