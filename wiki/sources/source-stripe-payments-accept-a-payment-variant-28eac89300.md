---
title: "Stripe — Accept a Payment with PaymentSheet for Android"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment?payment-ui=mobile&platform=android"
raw_files:
  - "stripe-payments-accept-a-payment-variant-28eac89300-2026-11-07.md"
tags: [stripe, payment-intents]
---

## Overview

The 2026-11-07 Android guide shows how to create a PaymentIntent on the server before collecting payment details, present PaymentSheet in Jetpack Compose or classic Views, and use server events to track the outcome. The main saved-card flow grants temporary access through a CustomerSession. For delayed payment methods, PaymentSheet can complete while payment is still pending.

## Key takeaways and detail locators

- **Set up Stripe [Server-side] [Client-side]** and **Enable payment methods** — The Android integration requires a Stripe account and server endpoints that call Stripe’s API. At least one payment method must be enabled to create a PaymentIntent. The Gradle example uses `stripe-android:23.25.1`.
- **Accounts v2 API support** and **Add an endpoint [Server-side]** — PaymentSheet supports `Customer` objects and excludes customer-configured Accounts. Integrations that never save cards can omit both `Customer` and `CustomerSession`. Setting up a payment method for future payments requires attaching it to a customer.
- **Add an endpoint [Server-side]** — The server creates a PaymentIntent with the amount and currency and returns its client secret and the publishable key to the app. For the main saved-card flow, the server retrieves or creates a Customer, creates a CustomerSession for temporary scoped SDK access, and uses the same Customer on the PaymentIntent. It also returns the Customer ID and CustomerSession client secret.
- **Manage payment methods from the Dashboard** and **Listing payment methods manually** — Stripe recommends automatic selection unless the integration needs code-based control. The manual option uses `allowed_payment_method_types`. Each method must support the Intent’s currency and the country where the business is based. Automatic selection also considers the amount and payment flow.
- **Collect payment details [Client-side]** — Show the items and total, collect required shipping information, and provide a checkout button. The Jetpack Compose and Views examples initialize `PaymentConfiguration` with the publishable key, use `createWithCustomerSession` for customer access, call `presentWithPaymentIntent`, and handle `Canceled`, `Failed`, and `Completed` results.
- **Handle post-payment events [Server-side]** — Use server events because the app can close before a callback runs and clients can manipulate responses. On `payment_intent.processing`, tell the customer payment is pending. On `payment_intent.succeeded`, confirm and fulfill the order. If processing ends in `payment_intent.payment_failed`, offer another payment attempt.

> [!WARNING]
> **Collect payment details [Client-side]** and **Handle post-payment events [Server-side]** — With `allowsDelayedPaymentMethods` enabled, `Completed` can precede either success or failure for delayed methods. The guide generally directs merchants to wait for success before fulfillment. Its `processing` event guidance separately suggests considering earlier fulfillment for digital goods while payment is still pending.

- **Test the integration** — The Cards, Bank redirects, and Bank debits tables give test scenarios for authentication, declines, redirect outcomes, and delayed SEPA Direct Debit status changes.
- **Optional: Enable Link** and **Handle user logout** — Enable Link in payment method settings. Link authenticates by email. Call `PaymentSheet.resetCustomer()` on logout to clear the sheet’s locally remembered customer state.
- **Optional: Enable Google Pay** and **Test Google Pay** — Enable the Google Pay API in `AndroidManifest.xml` and configure the environment and business country code. Testing requires a physical Android device in a supported country, signed in to a Google account with a real card saved to Google Wallet.
- **Optional: Enable card scanning** — For Google Pay scanning, request production API access. Scanning appears automatically on eligible devices with Google Pay enabled only when the build’s signing key is registered in the Google Pay and Wallet Console. For pre-release testing, use the production signing key or register the test key fingerprint. Apps without Google Pay can use the public-preview Stripe scanner, shown as `stripecardscan:23.25.1`.
- **Optional: Enable ACH payments** — ACH debit requires the Financial Connections dependency. The example uses `financial-connections:23.25.1`.
- **Optional: Customize the sheet** and **Configure collection of billing details** — `PaymentSheet.Configuration` controls appearance, layout, and billing details. Set `attachDefaultsToPaymentMethod` to `true` to attach defaults for fields omitted from the UI. Address autocomplete is subject to the Google Maps Platform Acceptable Use Policy. The guide advises collecting phone numbers only when needed for the transaction.
- **Optional: Complete payment in your UI** — `PaymentSheet.FlowController` separates payment method selection from confirmation in the app. Configure it with `configureWithPaymentIntent`, display the selected option, call `presentPaymentOptions` to collect details, then call `confirmPayment()` from the app’s UI. This example uses a Customer ephemeral key.
- **Optional: Enable CVC recollection on confirmation** and **Update parameters of the intent creation** — For a saved card, the guide assumes the server creates the PaymentIntent before collecting payment details. Set `payment_method_options[card][require_cvc_recollection]` to `true` at creation to collect the CVC again during confirmation. This example also uses an ephemeral key.

> [!WARNING]
> **Update parameters of the intent creation** — The ephemeral-key example puts `2026-10-28.endive` in both `Stripe-Version` and `Stripe-Account`, although the Customer request uses a connected-account ID placeholder for `Stripe-Account`. The example leaves the intended connected-account header unresolved.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-variant-28eac89300-2026-11-07|payments/accept-a-payment?payment-ui=mobile&platform=android · 2026-11-07]]
