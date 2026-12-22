---
title: "Payment Sheet"
type: source
date_ingested: 2026-04-22
date_updated: 2026-11-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/payment-sheet"
raw_files:
  - "stripe-payments-mobile-payment-sheet-2026-11-07.md"
  - "stripe-inapp-payment-sheet-2025.md"
tags: [stripe, mobile, ios, android, react-native, payment-sheet, appearance-api, saved-payment-methods, wallets, card-brand-filtering]
---

## Summary

[[stripe]]’s April 22 and November 7, 2026 guides describe Payment Sheet as the recommended prebuilt mobile payment UI for most iOS, Android and React Native apps. The sheet displays methods, collects details and confirms in the UI. Supplementary to [[source-stripe-inapp-payments-overview]].

## Customer Identity and Scope

The November guide says that when the native Payment Sheet uses a Stripe customer identity, it accepts a `Customer` object. Customer-configured Accounts are unsupported in this route. The retained iOS StripePaymentSheet 26.11.0 snapshot declares optional customer configuration (`PaymentSheetConfiguration.swift`, lines 129-131). React Native 0.84.0 makes `customerId` optional and has a setup parameter branch with neither CustomerSession secret nor ephemeral key (`src/types/PaymentSheet.ts`, lines 19-26 and 115-132). These declarations describe optional configuration fields in the retained SDK versions. Saving methods for a customer has its own identity and access requirements.

The April iOS Embedded Payment Element [[source-stripe-inapp-save-during-payment|save-during-payment guide]] separately documents a server-side customer-configured Account or Customer and temporary scoped CustomerSession access. Accounts v2 documentation and the [[source-stripe-inapp-digital-goods-checkout|hosted iOS Checkout route]] cover their own APIs, versions and eligibility. They do not extend customer-configured Account support to native Payment Sheet.

## US Digital Goods and Android Tap to Add

Both dated overviews describe using Payment Sheet for US Android digital-goods purchases and point iOS digital-goods apps to an app-to-web Checkout example. That note describes the captured routes and leaves current storefront policy and merchant eligibility unverified.

November adds a private-preview access request for Tap to Add. The nearby sentence about all supported platforms has an unspecified subject. The separate [Payment Sheet Tap to Add guide](https://docs.stripe.com/payments/mobile/tap-to-add.md) scopes the preview to Android, a compatible NFC-equipped device and a physical card, with a separate request for access and an existing Payment Sheet integration. The standard SDK platform list and the iOS demo are separate from preview eligibility.

## Layout Options

The April 22, 2026 guide uses the labels `.automatic`, `.vertical` and `horizontal`. The November 7 guide describes automatic layout, where Stripe selects the appropriate layout, or a vertical or horizontal layout. The change is in how the choices are documented.

![Layout options](../raw/assets/stripe-inapp-ps-layout.png)

## Appearance API

The Appearance API controls colors, fonts, borders and shadows while keeping the overall layout consistent. The broader April and November In-App Payments overviews list more than 50 appearance customizations.

![Appearance examples](../raw/assets/stripe-inapp-ps-appearance.png)

## Payment Methods

Both Payment Sheet captures describe catalog access to more than 100 payment methods, localized collection forms, dynamic ordering and display, and A/B testing. Enable methods via Dashboard or [Custom Payment Methods](https://docs.stripe.com/payments/payment-methods/custom-payment-methods.md). The [[source-stripe-inapp-payments-overview|mobile overview]] separately describes 40+ dynamically displayable methods. Method visibility depends on the checkout and account.

![Payment methods examples](../raw/assets/stripe-inapp-ps-payment-methods.png)

## Wallets

Payment Sheet can display eligible wallets such as Apple Pay and Link with express buttons.

![Wallets example](../raw/assets/stripe-inapp-ps-wallets.png)

## Saved Payment Methods

The sheet can save, display and manage eligible cards, US bank accounts and SEPA Debit. CustomerSessions API controls whether the save-consent checkbox appears, whether saved methods appear, whether the customer may remove saved methods, and whether removal of the last saved method is prevented.

The guides describe automatic consent collection in the UI. The separate April iOS [[source-stripe-inapp-save-during-payment|save-during-payment guide]] assigns the merchant responsibility for the applicable requirements and consent for the intended use. Customer identity, scoped SDK access via CustomerSession, payment via PaymentIntent, and no-charge setup via SetupIntent each have a separate purpose. A UI result, displayed method or setup does not establish completed payment, fulfillment or settlement.

![Saved payment methods](../raw/assets/stripe-inapp-saved-payment-methods.png)

## Address Collection

Payment Sheet can collect name, email, phone and a full or partial billing address regardless of payment method. The November guide adds Stripe-provided autocomplete for full address collection in supported countries with no additional setup. The Google Maps Platform Acceptable Use Policy applies, and Stripe may disable autocomplete or take other action for violations. See November raw lines 93-99.

![Address collection example](../raw/assets/stripe-inapp-ps-address-collection.png)

## Additional Features

- **CVC recollection:** Both Payment Sheet guides use “saved payment method” for this optional setting. The separately documented April Mobile Payment Element server-confirmation implementation collects details before creating a PaymentIntent and uses the card-specific `payment_method_options.card.require_cvc_recollection` for a saved card. See [[source-stripe-inapp-finalize-payments-server]] and its April raw lines 774-791, 808-819 and 2875-2894.
- **Card brand filtering**: Configure which card brands you accept

## Dated Navigation

November links [Payment Sheet address collection](https://docs.stripe.com/payments/mobile/save-during-payment.md?mobile-ui=payment-sheet#collect-payment-details), [accept a payment and enable saved cards](https://docs.stripe.com/payments/mobile/accept-payment.md?type=payment#enable-saved-cards), and [set up a payment method without a charge](https://docs.stripe.com/payments/mobile/accept-payment.md?type=setup). See November raw lines 38-46.

April linked [iOS Payment Element address collection](https://docs.stripe.com/payments/mobile/save-during-payment.md?platform=ios&mobile-ui=payment-element#collect-payment-details), [iOS saved payment methods](https://docs.stripe.com/payments/mobile/accept-payment.md?platform=ios&type=payment#enable-saved-cards), and [the standalone setup guide](https://docs.stripe.com/payments/mobile/set-up-future-payments.md). The April demo was an [App Store download](https://apps.apple.com/us/app/stripe-payments-showcase/id6450683352). November provides an [iOS App Clip](https://apps.apple.com/demo/id6450683352?app-clip-bundle-id=com.stripe.PaymentSheetDemo.Clip). The guide links and local or CDN images are dated presentation and navigation.

## Related Pages

- [[stripe-inapp-payments]] — concept page
- [[source-stripe-inapp-payments-overview]] — overview source
- [[stripe]] — company page

- [[source-stripe-build-subscriptions#November 2026 React Native Mobile Payment Element]] — Subscription integration variant using React Native PaymentSheet.

- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element#Payment completion and access]] — November Android subscription flow with delayed-payment and signed webhook access checks.

## Raw Sources

- [[raw/stripe-payments-mobile-payment-sheet-2026-11-07|Stripe’s November 7, 2026 Payment Sheet reference]]
- [[raw/stripe-inapp-payment-sheet-2025|Stripe’s April 22, 2026 Payment Sheet reference]] — verbatim Payment Sheet reference (92 lines, 8 images).

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-mobile-accept-payment-variant-446e168219-2026-11-07|payments/mobile/accept-payment?platform=android · 2026-11-07]] — Payment Sheet guides for iOS, Android and React Native — accept a payment, set up a payment method, or accept and set up a payment.
  - Accept a payment `?platform=ios&type=payment` (uncollected)
  - Set up a payment method `?platform=ios&type=setup` (uncollected)
  - Accept and set up a payment `?platform=ios&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=android&type=payment` (uncollected)
  - Set up a payment method `?platform=android&type=setup` (uncollected)
  - Accept and set up a payment `?platform=android&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=react-native&type=payment` (uncollected)
  - Set up a payment method `?platform=react-native&type=setup` (uncollected)
  - Accept and set up a payment `?platform=react-native&type=paymentsfu` (uncollected)

- [[raw/stripe-payments-mobile-accept-payment-variant-32408288dc-2026-11-07|payments/mobile/accept-payment?platform=ios · 2026-11-07]] — Payment Sheet guides for iOS, Android and React Native covering payment acceptance, payment method setup, and combined payment acceptance and setup.
  - Accept a payment `?platform=ios&type=payment` (uncollected)
  - Set up a payment method `?platform=ios&type=setup` (uncollected)
  - Accept and set up a payment `?platform=ios&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=android&type=payment` (uncollected)
  - Set up a payment method `?platform=android&type=setup` (uncollected)
  - Accept and set up a payment `?platform=android&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=react-native&type=payment` (uncollected)
  - Set up a payment method `?platform=react-native&type=setup` (uncollected)
  - Accept and set up a payment `?platform=react-native&type=paymentsfu` (uncollected)

- [[raw/stripe-payments-mobile-accept-payment-variant-59bf2e349f-2026-11-07|payments/mobile/accept-payment?platform=react-native · 2026-11-07]] — Payment Sheet guides for iOS, Android and React Native to accept a payment, set up a payment method, or accept and set up a payment.
  - Accept a payment `?platform=ios&type=payment` (uncollected)
  - Set up a payment method `?platform=ios&type=setup` (uncollected)
  - Accept and set up a payment `?platform=ios&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=android&type=payment` (uncollected)
  - Set up a payment method `?platform=android&type=setup` (uncollected)
  - Accept and set up a payment `?platform=android&type=paymentsfu` (uncollected)
  - Accept a payment `?platform=react-native&type=payment` (uncollected)
  - Set up a payment method `?platform=react-native&type=setup` (uncollected)
  - Accept and set up a payment `?platform=react-native&type=paymentsfu` (uncollected)

- [[raw/stripe-payments-mobile-tap-to-add-2026-11-07|Payment Sheet Tap to Add guide]] — November 7, 2026 capture, access request and Android scope, lines 5-35.
