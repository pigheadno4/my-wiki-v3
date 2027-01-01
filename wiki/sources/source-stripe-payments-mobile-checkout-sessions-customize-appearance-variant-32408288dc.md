---
title: "Stripe — Customize Element appearance to match your iOS, Android, or React Native app"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/customize-appearance?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app

The iOS guide shows developers how to style Stripe Mobile Checkout Elements after building a checkout page. Developers can customize supported colors, fonts and shapes while Elements retain their layouts and interaction patterns.

- Mobile Checkout Elements is in private preview. Share an email address to request access. Appearance APIs can change before public preview.
- Set each Element’s `Configuration.Appearance` properties and assign its configuration only if you use that Element. Assignment also opts the integration into the Element.
- Payment and Shipping Address Elements use equivalent appearance property names. Address defaults come from `CheckoutElementsController.Configuration.Defaults`, and selectable countries come from the Checkout Session’s `shipping_address_collection.allowed_countries`.
- Express Checkout supports button theme, corner radius and arrangement. Wallet providers control logos, brand colors and button content. Link buttons retain required brand styling.
- Currency Selector’s `labelContent` can show a currency code, a formatted amount or Stripe’s selection for the purchase.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc-2026-12-29|Customize Element appearance to match your iOS, Android, or React Native app, December 29]] · December 29, 2026 capture, lines 5–24 for scope, opt-in and preview access, lines 26–58 for iOS appearance and Payment Element, lines 60–90 for Shipping Address, lines 92–109 for Express Checkout and lines 111–137 for Currency Selector.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc-2026-12-29|December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app]]

