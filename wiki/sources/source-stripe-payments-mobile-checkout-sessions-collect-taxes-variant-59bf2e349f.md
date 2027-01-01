---
title: "Stripe — Collect taxes (React Native)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/collect-taxes?platform=react-native"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f-2026-12-29.md"
---

## December 29, 2026 · Collect taxes (React Native)

Stripe Tax automatically calculates tax for React Native Mobile Checkout Elements purchases in jurisdictions where you have an active registration. Enable automatic tax when creating the Checkout Session and refresh the displayed totals whenever the Session changes.

- Mobile Checkout Elements was in private preview in the December 29, 2026 guide. Request access by email. The one-time purchase example uses `2026-12-16.preview` and `ui_mode=mobile_elements`.
- Add each required jurisdiction once through the Dashboard or API. Set `automatic_tax[enabled]=true`, supply a product tax code and price tax behavior or use Dashboard defaults, and collect the customer’s location. Exclusive prices have tax added separately. Inclusive prices already include tax.
- For shipping-based tax, set `shipping_address_collection.allowed_countries`. With a custom UI, call `checkout.updateShippingAddress({ name, address })` on the object returned by `useCheckoutElements`, display `checkout.session?.shippingAddress` and show the customer any update error.
- For billing-based tax, set `billing_address_collection=auto` so the Payment Element collects the minimum required address details. Use `required` for a full billing address.
- The client example displays `session.totals.taxExclusive.amount` for exclusive tax. Check the calculated tax in the Checkout Session’s `total_details.amount_tax` or the Dashboard.

> [!warning] Contradiction
> The December 29, 2026 React Native tax guide describes configuring the Shipping Address Element before use. The same-date appearance guide excludes that Element while the build guide includes it. React Native support remains unresolved. The tax guide also documents collecting shipping addresses through your own UI.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f-2026-12-29|Collect taxes (React Native), December 29]] · Lines 5–23 cover purpose, preview access and platform. Lines 26–39 cover registrations, 41–73 cover Checkout Session configuration and pricing, 75–87 cover address collection and errors, and 89–116 cover rendering and checking tax.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f-2026-12-29|December 29, 2026 · Collect taxes (React Native)]]

