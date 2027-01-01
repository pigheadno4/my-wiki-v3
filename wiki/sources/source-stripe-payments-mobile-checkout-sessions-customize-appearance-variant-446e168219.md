---
title: "Stripe — Customize Element appearance to match your iOS, Android, or React Native app"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/customize-appearance?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app

Android developers can customize supported visual properties of Stripe Mobile Checkout Elements after building a checkout page. Each Element retains its layout and interaction patterns, and assigning its configuration also opts the integration into that Element.

- Mobile Checkout Elements is in private preview. Share your email address to request access. Appearance APIs can change before public preview.
- Set `Configuration.Appearance` only for Elements you use. Payment and Shipping Address share appearance property names. Payment supports light and dark colors and automatic or fixed color modes.
- Set default addresses through `CheckoutElementsController.Configuration.Defaults` and selectable countries through `shipping_address_collection.allowed_countries` on the Checkout Session.
- Express Checkout supports button themes, corner radius and arrangement. Wallet providers control logos, brand colors and button content. Link buttons retain required branding.
- Use Currency Selector’s `labelContent` to show a currency code, a formatted amount or Stripe’s selection for the purchase.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219-2026-12-29|Customize Element appearance to match your iOS, Android, or React Native app, December 29]] · December 29, 2026 capture, lines 5–24 for scope, opt-in and private preview, Android lines 26–29 for the appearance object, Customize Payment Element lines 31–73, Customize Shipping Address Element lines 75–113, Customize Express Checkout Element lines 115–135 and Customize Currency Selector Element lines 137–162.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219-2026-12-29|December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app]]

