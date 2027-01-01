---
title: "Stripe — Collect taxes (iOS)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/collect-taxes?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Collect taxes (iOS)

Stripe Tax calculates tax automatically for iOS Mobile Checkout Elements purchases and collects it only in jurisdictions where the merchant has an active registration. The December 29, 2026 private-preview guide shows how to configure the Checkout Session, collect the customer’s location and refresh displayed totals whenever the Session changes.

- Add each required jurisdiction’s registration once through the Dashboard or API. On the server, create the Checkout Session with `automatic_tax[enabled]=true`, a tax code for each product and a tax behavior for each price, using Dashboard presets or defaults where appropriate. Exclusive prices add tax separately and inclusive prices already include it. The one-time payment example uses `ui_mode=mobile_elements` and API `2026-12-16.preview`.
- For shipping-based tax, set `shipping_address_collection.allowed_countries` on the Checkout Session for both collection methods. Configure the Shipping Address Element before using it. If you use a custom UI instead, call `CheckoutElementsController.updateShippingAddress()` and always use `Session.shippingAddress` as the UI’s source of truth. Show the customer the error if the update fails.
- For billing-based tax, set `billing_address_collection=auto` for the Payment Element to collect the minimum required details or `billing_address_collection=required` for the full billing address.
- Refresh totals from the latest Session whenever it changes. The UIKit and SwiftUI examples display `totals.taxExclusive.amount`. Check the calculated tax in `total_details.amount_tax` on the Checkout Session or review the payment’s tax outcome in the Dashboard.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc-2026-12-29|Collect taxes (iOS), December 29]] · Lines 5–23 cover purpose and private-preview access, 26–39 registrations, 41–73 server configuration and pricing, 75–87 iOS address collection and errors, 89–131 UIKit and SwiftUI totals, and 133–138 tax readback.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc-2026-12-29|December 29, 2026 · Collect taxes (iOS)]]

