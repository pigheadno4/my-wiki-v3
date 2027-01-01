---
title: "Stripe — Build a checkout with Mobile Checkout Elements"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Build a checkout with Mobile Checkout Elements

Stripe’s React Native private-preview guide combines Mobile Checkout Elements on one Checkout Session for one-time purchases. Customers can use eligible express payment options or a standard payment form, with the app displaying the latest Session totals.

- Explicitly set the server SDK to `2026-03-25.preview` or a later preview version, including the suffix. The example uses `2026-12-16.preview`. Private-preview SDK names and behavior can change.
- Configure the selected Elements with one `useCheckoutElements` hook. The Currency Selector appears only when Adaptive Pricing is available. Keep the Payment Element available when no express method qualifies.
- Configure a custom return URL and forward callbacks to Stripe for methods that require one. Without it, those methods cannot appear even when enabled. Universal links are unsupported.
- A valid checkout email is required before confirmation. Server-provided email is immutable in the client SDK. For editable email, omit `customer_email` and any Customer with an email, then collect the address in your UI and call `updateEmail`.
- Display required mandate text near **Pay**. If rendering it yourself, preserve formatting, colors and tappable links. Clear local Link authentication state with `clearCheckoutLocalCustomerData()` on logout if the app supports customer accounts.

> [!warning] Contradiction
> The December 29, 2026 React Native build guide, *Build a checkout with Mobile Checkout Elements* (lines 11, 21, 551–591), includes the Shipping Address Element. The December 29, 2026 React Native appearance guide, *Customize Element appearance to match your iOS, Android, or React Native app* (line 31), explicitly excludes it. React Native support remains unresolved. Verify SDK support before relying on this Element or collect the address with your own UI as described in the build guide (line 27).

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f-2026-12-29|Build a checkout with Mobile Checkout Elements, December 29]] · React Native, lines 42–125, covers SDK setup and preview imports. Lines 127–212 cover Google Pay, payment methods and return URLs. Lines 214–343 cover Session creation and saving payment methods. Lines 345–448 cover errors, loading, Apple Pay, email and order totals. Lines 476–691 cover currency, express confirmation, shipping, payment forms, mandates and wallet visibility. Lines 693–744 cover Pay readiness, confirmation and server fulfillment. Lines 746–788 cover testing and logout.

Related December 29 guidance — [[source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f#December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app|Customize Element appearance to match your iOS, Android, or React Native app]]

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f-2026-12-29|December 29, 2026 · Build a checkout with Mobile Checkout Elements]]

