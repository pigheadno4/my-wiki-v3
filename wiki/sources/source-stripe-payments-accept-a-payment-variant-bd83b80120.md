---
title: "Stripe — Accept a Payment with React Native PaymentSheet"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment?payment-ui=mobile&platform=react-native"
raw_files:
  - "stripe-payments-accept-a-payment-variant-bd83b80120-2026-12-29.md"
  - "stripe-payments-accept-a-payment-variant-bd83b80120-2026-11-07.md"
tags: [stripe, payment-intents]
---

## December 29, 2026 · Accept a payment

Stripe’s React Native mobile PaymentSheet guide creates a `PaymentIntent` on the server before presenting the sheet. The app can collect and confirm payment together or collect details first and confirm separately in its own UI.

- For future reuse, attach the payment method to a `Customer`. Use the same Customer for the `CustomerSession` and `PaymentIntent`. Apps that never save cards can omit both customer objects. Customer-configured Accounts are unsupported.
- For delayed methods, confirm the order to the customer and normally wait for `payment_intent.succeeded` before fulfillment. The webhook table suggests possible earlier delivery of digital goods during `processing`, when payment can still fail.

> [!warning] Contradiction
> The Google Pay instructions say to set `googlePay` to true, while the example passes a configuration object containing `merchantCountryCode` and `testEnv` (lines 670–681).

On November 7, 2026, the endpoint returned a CustomerSession secret but both React Native flows used an ephemeral key (lines 127–129, 229–248, 739–743). On December 29, 2026, both use `customerSessionClientSecret`, matching the endpoint (lines 129–131, 229–248, 739–743). Recurring Apple Pay prose changed from `cardItems` to `cartItems`, matching the existing sample (both dates, lines 570–597). The public-preview Android scanner example moved from `23.25.1` to `24.2.0` (both dates, lines 448–457). December also introduces a private-preview mobile Checkout Sessions alternative (lines 23–25) and omits the November `Stripe-Account` header from both Customer creation examples (November lines 142–146, 174–178 and December lines 144–147, 175–178). The examples establish no new connected-account rule.

Evidence — [[raw/stripe-payments-accept-a-payment-variant-bd83b80120-2026-12-29|Accept a payment, December 29]] · December 29, 2026, lines 19–25, 104–139, 204–248, 283–326, 376–400, 431–457, 566–597, 668–681, 723–770.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 React Native guide describes creating a PaymentIntent on the server before presenting PaymentSheet in an iOS or Android app. The sheet can collect and confirm payment together or collect details for separate confirmation in the app. The guide covers Customer-based saving, iOS redirect handling, webhook-driven fulfillment, card scanning, Link and wallet integration. Its server and client examples disagree about the customer credential.

## Key takeaways and detail locators

- **Set up Stripe [Server-side] [Client-side]** and **Enable payment methods** — The integration requires a Stripe account, server endpoints that communicate with Stripe, the React Native SDK and at least one enabled payment method to create a PaymentIntent. Initialize Stripe with `StripeProvider` or `initStripe` using a publishable key. Use test keys during development and live-mode keys when publishing. Install native iOS dependencies with `pod install`.
- **Accounts v2 API support** and **Add an endpoint [Server-side]** — This PaymentSheet integration supports `Customer` objects and excludes customer-configured Accounts. Future reuse requires attaching the payment method to a Customer. The server retrieves or creates the Customer, creates a CustomerSession for temporary scoped SDK access and creates a PaymentIntent with amount, currency and the same Customer. Both customer objects can be omitted when cards are never saved.
- **Add an endpoint [Server-side]** and **Collect payment details [Client-side]** — The endpoint instructions return the PaymentIntent client secret, CustomerSession client secret, Customer ID and publishable key. The client examples instead read `ephemeralKey` and supply it as `customerEphemeralKeySecret`. The capture does not explain how these credentials correspond.
- **Manage payment methods from the Dashboard** and **Listing payment methods manually** — Stripe recommends automated selection unless the integration needs code-based control. Eligibility depends on factors including amount, currency and payment flow. Manual selection uses `allowed_payment_method_types`. Each method must support the Intent currency and the country where the business is based.
- **Collect payment details [Client-side]** — Show the purchase and total, collect required shipping information and provide a checkout button. Fetch the server parameters, initialize with `initPaymentSheet` and call `presentPaymentSheet()` on checkout. Handle the optional error or show an order confirmation. With `allowsDelayedPaymentMethods: true`, the final outcome can remain unknown when the sheet closes.
- **Optional: Complete payment in your UI** — Set `customFlow: true` during initialization. Display the initial payment option, use `presentPaymentSheet` to collect the customer's selection, update the app UI and call `confirmPaymentSheetPayment` separately. Handle the confirmation result. Delayed-payment qualifications still apply.
- **Set up a return URL (iOS only) [Client-side]** — Register and configure a custom URL scheme, forward incoming URLs to the SDK through `handleURLCallback` and pass `returnURL` to `initPaymentSheet`. Universal links are unsupported. Without a return URL, methods requiring one cannot appear even when enabled. Expo apps configure the scheme in `app.json`.
- **Handle post-payment events** — Use server webhooks because a client callback can be missed or manipulated. On `payment_intent.processing`, tell the customer payment is pending. The subsequent event can be `payment_intent.succeeded` or `payment_intent.payment_failed`. Fulfill on success and offer another attempt after a transition from processing to failure.

> **Warning:** The delayed-payment instructions under **Collect payment details [Client-side]** and **Optional: Complete payment in your UI** say to fulfill only after success. The **Handle post-payment events** table separately suggests that merchants selling digital goods might fulfill while payment is still processing. This is an optional exception to the general waiting guidance. Processing does not establish payment success.

- **Test the integration** — The Cards, Bank redirects and Bank debits tables describe expected test outcomes including authentication, declines, redirect failures and delayed SEPA Direct Debit transitions from `processing` to `succeeded` or `requires_payment_method`.
- **Enable card scanning [Client-side]** — The November capture describes scanning as required for Apple's iOS app review and recommended for Android. On iOS, provide a camera-access reason through `NSCameraUsageDescription` in `Info.plist`. For Google Pay scanning on eligible Android devices, request production API access and use a signing key registered in the Google Pay and Wallet Console. Pre-release builds need the production key or a registered test-key fingerprint. For apps without Google Pay, the guide describes Stripe's Android scanner as a public preview.
- **Optional: Enable Link** and **Handle user logout** — Enable Link in payment method settings. Link authenticates by email, and Stripe recommends prefilling customer information through `defaultBillingDetails`. Call `resetPaymentSheetCustomer()` at logout to clear locally remembered PaymentSheet state.
- **Optional: Enable Apple Pay** — Register an Apple Merchant ID, obtain a certificate and enable Apple Pay in Xcode. Each CSR must issue exactly one certificate. Changing the Merchant ID requires a new CSR and certificate. Supply the merchant identifier and business country code. For recurring payments, include a recurring summary item with the intended charge amount. The prose names `cardItems`, while the sample uses `cartItems`. Merchant tokens are optional. **Order tracking** describes `setOrderTracking` on iOS 16 or later, after payment completes and before sheet dismissal.
- **Optional: Enable Google Pay** and **Add Google Pay** — Enable the Google Pay API in `AndroidManifest.xml` and supply the business country code. The prose says to set `googlePay` to true, while the example supplies a configuration object. `testEnv` selects the test environment. Testing requires a physical Android device.
- **Optional: Customize the sheet [Client-side]** — The guide covers appearance, merchant display name and light or dark mode. PaymentSheet follows the system appearance by default. The iOS override uses `style`, while Android uses the app's night-mode setting.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-variant-bd83b80120-2026-12-29|December 29, 2026 · Accept a payment]]

- [[raw/stripe-payments-accept-a-payment-variant-bd83b80120-2026-11-07|payments/accept-a-payment?payment-ui=mobile&platform=react-native · 2026-11-07]]
