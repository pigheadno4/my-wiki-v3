---
title: "Stripe — Accept a Payment with PaymentSheet on iOS"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment?payment-ui=mobile&platform=ios"
raw_files:
  - "stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-12-29.md"
  - "stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-11-07.md"
tags: [stripe, payment-intents]
---

## December 29, 2026 · Accept a payment

Accept a payment in a native iOS app by creating a `PaymentIntent` on the server and presenting `PaymentSheet` in UIKit or SwiftUI. For a custom checkout, use `PaymentSheet.FlowController` to collect payment details and confirm later in the app.

- The guide describes iOS 13 or later and requires a Stripe account, server endpoints and at least one enabled payment method compatible with the currency and business country. For saved cards, use the same `Customer` for the Intent and `CustomerSession`. Customer-configured Accounts are unsupported. Both customer objects can be omitted if cards are never saved.
- With `allowsDelayedPaymentMethods` enabled, sheet completion can precede success or failure. Use server events for fulfillment. Generally wait for `payment_intent.succeeded`, although the event table allows considering earlier delivery of digital goods during `payment_intent.processing`. Offer another attempt if processing ends in failure.

On November 7, 2026, the optional SwiftUI `PaymentSheet.FlowController` confirmation instruction named `PaymentOptionsButton` even though the code used `ConfirmButton`. On December 29, 2026, the instruction matches the code. Selection still uses `PaymentOptionsButton` (both captures, lines 891–894 and 910–913). December adds a native Checkout Sessions private preview alternative (November lines 23–27, December lines 21–29) and revises the Swift examples to use ordinary imports, main-queue setup and SwiftUI `@MainActor` models (both captures, lines 201–240, 275–325 and 349–384). The saved-card CVC example updates the ephemeral key’s `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` and drops the `Stripe-Account` header (November lines 948–969, December lines 948–967).

Evidence — [[raw/stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-12-29|Accept a payment, December 29]] · December 29, 2026, lines 21–35, 51–59, 83–118, 183–195, 346–402, 424–430, 489–508, 822–855, 891–933 and 935–969.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 iOS guide describes accepting payments with a server-created PaymentIntent and Stripe’s native PaymentSheet in UIKit or SwiftUI. It covers optional CustomerSession access for saved cards, payment method eligibility, authentication redirects, separate collection and confirmation, and server-side fulfillment decisions when payment outcomes arrive later.

## Key takeaways and detail locators

- **Set up Stripe [Server-side] [Client-side]** and **Enable payment methods** — The integration requires a Stripe account, server endpoints that communicate with Stripe, and at least one enabled payment method to create a PaymentIntent. The guide describes the iOS SDK as compatible with apps supporting iOS 13 or above. Installation instructions cover Swift Package Manager, Carthage and manual frameworks.
- **Accounts v2 API support** and **Add an endpoint [Server-side]** — PaymentSheet supports `Customer` objects and excludes customer-configured Accounts. A payment method intended for future use must be attached to a Customer. Integrations that never save cards can omit both `Customer` and `CustomerSession`.
- **Add an endpoint [Server-side]** — The server creates the PaymentIntent with amount and currency and returns its client secret and the publishable key to the app. For saved cards, the server retrieves or creates a Customer, creates a CustomerSession for temporary scoped SDK access, and assigns the same Customer to the PaymentIntent. It also returns the Customer ID and CustomerSession client secret. The guide directs developers to a separate resource for displaying PaymentSheet before creating the Intent.
- **Manage payment methods from the Dashboard** and **Listing payment methods manually** — Stripe recommends automated selection unless the integration needs code-based control. Dashboard selection considers the transaction amount, currency and payment flow. Manual selection uses `allowed_payment_method_types`. In either case, each method must support the Intent currency and the country where the business is based.
- **Collect payment details [Client-side]** — Display the purchase and total, collect required shipping information, set the publishable key through `STPAPIClient.shared`, and initialize PaymentSheet with the PaymentIntent client secret and configuration. UIKit uses `present` and SwiftUI uses `PaymentSheet.PaymentButton`. Handle `.completed`, `.canceled` and `.failed` results.
- **Optional: Complete payment in your UI** — `PaymentSheet.FlowController` lets the app collect payment details, display the selected `paymentOption`, and confirm later after any additional checkout steps. UIKit uses `presentPaymentOptions` followed by `confirm`. The SwiftUI example uses `PaymentOptionsButton` for selection and `ConfirmButton` for confirmation.
- **Set up a return URL [Client-side]** — For automatic return after external authentication, configure a custom URL scheme, forward incoming URLs to `StripeAPI.handleURLCallback(with:)`, and set `PaymentSheet.Configuration.returnURL`. Universal links are unsupported. Examples cover SceneDelegate, AppDelegate and SwiftUI.
- **Collect payment details [Client-side]** and **Handle post-payment events [Server-side]** — Set `allowsDelayedPaymentMethods` to `true` to accept delayed notification methods. A completed sheet can precede either payment success or failure. Inform the customer about the order and use server events for fulfillment because client callbacks can be interrupted or manipulated. On `payment_intent.processing`, communicate that payment is pending. On `payment_intent.succeeded`, confirm and fulfill the order. If processing is followed by `payment_intent.payment_failed`, offer another payment attempt.
- **Test the integration** — The card, bank redirect and bank debit tables provide test scenarios for authentication, declines, delayed outcomes and failures. The SEPA Direct Debit tests distinguish a successful processing sequence from a transition to `requires_payment_method`.
- **Optional: Enable Link** and **Handle user logout** — Enable Link in payment method settings. The guide recommends prefilling customer details and directs apps to call `PaymentSheet.resetCustomer()` on logout to clear locally remembered PaymentSheet state.
- **Optional: Enable Apple Pay**, **Create a new Apple Pay certificate** and **Integrate with Xcode** — Register an Apple Merchant ID, obtain an encryption certificate, enable Apple Pay in Xcode and select the merchant ID. Use each certificate signing request for exactly one certificate. Changing the merchant ID requires a new request and certificate. A dedicated Apple Pay button uses `ApplePayContext`.
- **One-time payment**, **Recurring payments** and **Order tracking** — Configure PaymentSheet with the Apple merchant ID and business country code. Recurring payments additionally require a handler that configures `PKPaymentRequest.paymentSummaryItems` with the intended charge. Merchant tokens are optional. The sample uses `PKRecurringPaymentSummaryItem` on iOS 15 or later and `recurringPaymentRequest` on iOS 16 or later. Order tracking on iOS 16 or later uses an authorization result handler after payment completes and before the Apple Pay sheet closes.
- **Enable card scanning** and **Optional: Enable ACH payments** — Card scanning requires `NSCameraUsageDescription` in `Info.plist` with a reason for camera access. ACH debit requires the `StripeFinancialConnections` dependency.
- **Optional: Customize the sheet** and **Billing details collection** — `PaymentSheet.Configuration` controls appearance, payment method layout, merchant name, billing defaults and collection. The guide describes `attachDefaultsToPaymentMethod` as selecting supplied defaults when true and UI-collected billing details when false. Full-address autocomplete in supported countries is subject to the Google Maps Platform Acceptable Use Policy. Stripe may disable autocomplete for violations. Collect phone numbers only when needed for the transaction.
- **Optional: Enable CVC recollection on confirmation** and **Update parameters of the intent creation** — The saved-card CVC instructions assume the PaymentIntent is created before payment details are collected. Set `payment_method_options[card][require_cvc_recollection]` to `true` during Intent creation to request CVC recollection at confirmation.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-12-29|December 29, 2026 · Accept a payment]]

- [[raw/stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-11-07|payments/accept-a-payment?payment-ui=mobile&platform=ios · 2026-11-07]]
