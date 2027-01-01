---
title: "Stripe — Customize Element appearance to match your iOS, Android, or React Native app"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/customize-appearance?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app

The React Native guide explains how to customize Stripe Mobile Checkout Elements on iOS and Android after building a checkout page. Developers can adjust supported visual properties while Elements retain their layouts and interaction patterns.

- Mobile Checkout Elements is in private preview. Request access by sharing your email address. Appearance APIs can change before public preview.
- Set each intended Element’s `appearance` and return its configuration from `getConfiguration` passed to `useCheckoutElements`. Assigning a configuration opts the integration into that Element. The React Native appearance guide lists Payment, Express Checkout and Currency Selector as supported on iOS and Android.
- For Payment, set light and dark colors and use `style` to follow the system theme or fix one mode. For Express Checkout, adjust button theme, corner radius and arrangement within wallet providers’ branding restrictions. Link retains its required styling.
- For Currency Selector, choose `labelContent` and supply light and dark palettes for automatic theme matching. A fixed palette uses the same colors in both modes. On Android, bundle any specified custom font as a licensed resource, reference its filename without the extension and rebuild. A missing resource prevents Checkout initialization. Omit `font.family` to use the default font.

> [!warning] Contradiction
> The December 29, 2026 React Native appearance guide excludes the Shipping Address Element (line 31), while the December 29, 2026 React Native build guide, Build a checkout with Mobile Checkout Elements, includes it as optional (lines 11, 21 and 551). Support remains unresolved. Limit appearance configuration to the three Elements the appearance guide explicitly supports until Shipping Address support is verified.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f-2026-12-29|Customize Element appearance to match your iOS, Android, or React Native app, December 29]] · The December 29, 2026 appearance guide covers configuration opt-in and private preview at lines 9–24. React Native scope and configuration are at lines 26–31. Payment styling and Android property support are at lines 33–85, Express Checkout branding and layout at lines 87–109, and Currency Selector palettes, labels and platform-specific fonts at lines 111–154, especially lines 113–115 and 145–149. Compare line 31 with the December 29, 2026 React Native build guide, Build a checkout with Mobile Checkout Elements, lines 11, 21 and 551, for the Shipping Address conflict.

Related December 29 guidance — [[source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f#December 29, 2026 · Build a checkout with Mobile Checkout Elements|Build a checkout with Mobile Checkout Elements]]

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f-2026-12-29|December 29, 2026 · Customize Element appearance to match your iOS, Android, or React Native app]]

