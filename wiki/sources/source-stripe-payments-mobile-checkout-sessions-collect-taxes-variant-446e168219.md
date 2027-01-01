---
title: "Stripe — Collect taxes (Android)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/collect-taxes?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Collect taxes (Android)

Stripe Tax calculates tax automatically for Android Mobile Checkout Elements purchases and collects tax only in jurisdictions where you have an active registration. The Android app collects the customer’s location and displays updated totals whenever the Checkout Session changes.

- Mobile Checkout Elements was in private preview. Share your email address to request access. Add a registration once per required jurisdiction through the Dashboard or API.
- On the server, create the Checkout Session with `automatic_tax[enabled]=true`. Set a tax code for each product and tax behavior for each price, or use Dashboard defaults. Exclusive prices exclude tax and inclusive prices include it. The one-time purchase example uses `ui_mode=mobile_elements` and API `2026-12-16.preview`, without establishing a minimum version.
- For shipping-based tax, set `shipping_address_collection.allowed_countries`. If you use the Shipping Address Element, configure it before use. If you use a custom UI, call `CheckoutElementsController.updateShippingAddress()` when the customer saves the address, use `Session.shippingAddress` as the source of truth for the UI and show the customer any update error.
- For billing-based tax, set `billing_address_collection=auto` for the Payment Element to collect the minimum details or `billing_address_collection=required` if you need the full billing address.
- Render totals from the latest Session whenever it changes. Check the calculated tax in `total_details.amount_tax` on the Checkout Session or in the Dashboard.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219-2026-12-29|Collect taxes (Android), December 29]] · Lines 9–21 cover automatic tax and private-preview access, 26–39 registrations, 41–73 server configuration and pricing, 75–105 Android address collection and error handling, and 107–130 rendering and checking tax amounts.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219-2026-12-29|December 29, 2026 · Collect taxes (Android)]]

