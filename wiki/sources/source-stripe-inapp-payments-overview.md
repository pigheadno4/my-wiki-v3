---
title: "Build an In-App Payments Integration"
type: source
date_ingested: 2026-04-22
date_updated: 2026-11-22
original_format: notes
canonical_url: "https://docs.stripe.com/payments/mobile"
raw_files:
  - "stripe-payments-mobile-2026-11-07.md"
  - "stripe-inapp-payments-overview-2025.md"
tags: [stripe, mobile, ios, android, react-native, payment-sheet, flow-controller, payment-element, in-app-payments, setup-future-usage]
---

## Summary

[[stripe]]’s April 22 and November 7, 2026 overviews cover native [[stripe-inapp-payments]] on iOS, Android and React Native. They describe dynamic display of 40+ payment methods alongside eligible saved methods, collection of payment and billing details, and handling 3DS2 authentication or a banking-app redirect where applicable. Authentication and app or browser return are steps in the flow. A successful payment is a separate server-side outcome.

Both overviews include a dated US digital-goods note. Android apps in the US can use the in-app route described by Stripe. For iOS, Stripe points to an app-to-web Checkout example with US storefront and device checks. See [[source-stripe-inapp-digital-goods-checkout]]. The captured note describes these routes within its scope and leaves current store policy and merchant eligibility unverified.

## Three UI Options

| UI | November integration effort | Integration choice |
| --- | --- | --- |
| **Payment Sheet** | 2/5 | Recommended for most integrations. The all-in-one sheet displays methods, collects details and confirms payment. |
| **Flow Controller** | 3/5 | The prebuilt sheet handles selection and collection. Your app controls confirmation, such as after updating a total or applying a discount. |
| **Payment Element** | 3/5 | Place customizable payment method rows inline or on a dedicated screen. Stripe shows a detail sheet when the method needs more information. |

Payment Sheet and Flow Controller use the same Appearance API controls, with more than 50 customizable aspects. The November overview describes merchant-controlled confirmation for the Payment Element’s standard pattern. The April native iOS embedded guide documents a default **Continue** action and optional in-sheet confirmation through `formSheetAction`. See [[source-stripe-inapp-accept-payment-embedded]].

November’s UI sections are at lines 25-82. Its nine **Get started** links cover accept, setup, and accept-and-setup for each UI. See lines 86-127 for Payment Sheet, 131-172 for Flow Controller, and 176-217 for Payment Element. November adds selection guidance, numeric complexity, images and App Clip demos. The three UI choices were already present in April.

## November 2026 Private Preview — Tap to Add Your Card

The November overview introduces access requests for two preview variants, [Payment Sheet](https://docs.stripe.com/payments/mobile/tap-to-add) and [Payment Element](https://docs.stripe.com/payments/mobile/embedded-tap-to-add). Each separately captured guide requires requesting preview access, an existing integration for the named UI, a physical card and a compatible NFC-equipped Android device. The server retrieves the Customer, creates a Customer-bound SetupIntent for `card_present` and returns its client secret to the app. The overview’s nearby all-supported-platforms sentence has an unspecified subject. The linked preview guides explicitly scope tap to add to Android.

Both November child examples send writable `payment_method_types` with `card_present`. The separate API changelog’s `2026-09-30.endive` REST endpoints and change table document HTTP 400 for using that writable field on SetupIntent create and keep the computed object property readable. The Impact paragraph names `2026-08-26.preview`. Another Endive entry lists `card_present` under SetupIntent create’s `allowed_payment_method_types`. Use the capture’s endpoint version when interpreting the request example. The enum change establishes request syntax for that version and leaves private-preview enrollment unverified.

## Intent and Outcome Boundaries

- **Accept a payment.** A PaymentIntent targets an immediate charge, with single-use and reusable methods available where eligible. Saving via a checkbox depends on configuration. For example, the April embedded guide enables `payment_method_save` on a CustomerSession for the save-card checkbox.
- **Save without charging.** A SetupIntent targets reusable methods without an immediate charge. The April setup guide creates it on the server with the Customer ID and returns its client secret. The example also passes an optional Customer Ephemeral Key for temporary SDK access. The guide routes customer-configured Accounts to the equivalent Accounts v2 references.
- **Accept a payment and set future usage.** The April pay-and-save guide creates a PaymentIntent with `setup_future_usage` for a customer-configured Account or Customer, creates a CustomerSession for temporary scoped access, and returns both client secrets. The overviews describe top-level `setup_future_usage` as excluding one-time methods such as most BNPLs. Method-specific settings such as `payment_method_options[card][setup_future_usage]` can mix one-time and reusable methods. The April mobile Payment Element pay-and-save guide scopes its `setup_future_usage` route to cards and US bank accounts. A distinct April embedded SDK preview leaves both future-usage fields unset on the server PaymentIntent and derives them from SDK `IntentConfiguration`.

For delayed methods, the April embedded guide can return client `.completed` while payment is pending. Stripe’s server-side guides use `payment_intent.processing`, `payment_intent.succeeded`, and `payment_intent.payment_failed` to distinguish pending, successful and failed outcomes for fulfillment. See [[source-stripe-inapp-save-during-payment]], [[source-stripe-inapp-set-up-future-payments]] and [[source-stripe-inapp-accept-payment-embedded]].

## Saved Methods, Consent and Wallets

The overview lists cards, US bank accounts and SEPA Debit for eligible saved-method presentation and management. CustomerSession controls whether the save-consent checkbox and saved methods appear and whether customers can remove saved methods, including the last one. Both dated overviews describe automatic consent collection. The April save-during-payment guide assigns the merchant responsibility for applicable requirements, consent for the specific future use, consent records and eligible redisplay via `allow_redisplay`. A configured checkbox or SDK session alone leaves actual attachment and redisplay dependent on the flow and the method.

Both captures separately list a 100+ payment-method feature/catalog figure, including wallets and custom methods. The figure is broader than the 40+ dynamic display statement and the choices shown depend on eligibility. The overview’s wallet footnote points to web domain registration for Elements and embeddable Checkout. The April native guide separately covers Apple Merchant ID, certificate and Xcode capability and Android Google Pay API and SDK configuration. See [[source-stripe-inapp-save-during-payment]].

![April 2026 Payment Sheet overview](../raw/assets/stripe-inapp-payment-sheet-overview.png)
![April 2026 saved payment methods](../raw/assets/stripe-inapp-saved-payment-methods.png)

## Related Pages

- [[stripe-inapp-payments]] — UI patterns, Intent boundaries and mobile implementation routes.
- [[stripe-saved-payment-methods]] — saved-method patterns and consent.
- [[source-stripe-inapp-payment-sheet]] — native Payment Sheet configuration.

## Raw Sources

- [[raw/stripe-payments-mobile-2026-11-07|Stripe’s November 7, 2026 In-App Payments overview]]
- [[raw/stripe-inapp-payments-overview-2025|Stripe’s April 22, 2026 In-App Payments overview]]

## Related raw API references

- [[raw/stripe-sdks-android-2026-11-07|sdks/android · 2026-11-07]] — Android SDK payment UI guides for recommended PaymentSheet, custom PaymentSheet FlowController UI, Mobile Payment Element, Address Element, Appearance API, Customer Sheet, Google Pay and legacy Card Element.

- [[raw/stripe-payments-mobile-tap-to-add-2026-11-07|Payment Sheet tap-to-add preview guide]] — November 7, 2026 capture, lines 9-35 and 71-105.
- [[raw/stripe-payments-mobile-embedded-tap-to-add-2026-11-07|Payment Element tap-to-add preview guide]] — November 7, 2026 capture, lines 9-35 and 71-105.
- [[raw/stripe-changelog-endive-2026-09-30-removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents-2026-11-07|Endive removal of writable payment method types]] — November 7, 2026 capture, lines 5-36.
- [[raw/stripe-changelog-endive-2026-09-30-card-present-and-interac-present-enum-values-for-allowed-payment-method-types-2026-11-07|Endive card-present enum changes]] — November 7, 2026 capture, lines 5-28.
