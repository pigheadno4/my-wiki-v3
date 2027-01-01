---
title: "Stripe — Build a checkout with Mobile Checkout Elements"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Build a checkout with Mobile Checkout Elements

Stripe’s iOS private-preview guide shows how to build a native checkout for one-time purchases with Mobile Checkout Elements and the Checkout Sessions API. The chosen Elements share a controller and Session, and the Element used for payment determines how the app handles confirmation.

- Obtain private-preview access, enable at least one payment method and explicitly configure the server SDK for `2026-03-25.preview` or a later preview version. Create a Session with `ui_mode=mobile_elements` and at least one `items` entry of type `one_time_price`, the only supported type. The example uses `2026-12-16.preview`.
- The Stripe iOS SDK supports iOS 13 or later. Import the `CheckoutSessionPreview` API from `StripePaymentSheet`. Preview API names and behavior can change. Configure a custom URL scheme for authentication returns, forward callbacks to the SDK and use the same return URL in the controller configuration. Universal links are unsupported.
- Supply a valid checkout email before confirmation. The client SDK cannot override a server-provided email. For editable email, omit the server-provided email, collect it in your UI and call `updateEmail` when the customer enters or changes it.
- Render totals from the latest Session and disable changes and confirmation during updates. If `shipping_address_collection` is set, require a shipping address before payment. Omit the Currency Selector when Adaptive Pricing is unavailable.
- Apple Pay and Link can appear in either payment Element when eligible. The Express Checkout Element confirms during the wallet flow. Handle its completion result without another Pay action or `checkout.confirm()` call. Keep the Payment Element available when no express method qualifies and use the app’s Pay button to call `confirm` for that Element.
- Show errors to the customer, restore checkout on cancellation and show an order confirmation on completion. Verify webhook signatures and check the Session’s payment status on the server before fulfillment. Make fulfillment safe to repeat and wait for payment success on delayed methods.
- In apps with customer accounts, clear local Link authentication state on logout with `CheckoutElementsController.clearLocalCustomerData()`.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc-2026-12-29|Build a checkout with Mobile Checkout Elements, December 29]] · December 29, 2026 capture, lines 5–32 for Element coordination and preview access, 42–117 and 176 for iOS setup and authentication returns, 178–241 for Session creation and version limits, 243–307 for saving and redisplaying payment methods, 309–419 for errors, controller setup and Apple Pay, 421–449 for email and Session state, 500–544 for currency eligibility, 546–603 for express eligibility and confirmation, 605–625 for shipping requirements, 657–793 for Payment Element presentation, 795–810 for wallet visibility, 812–871 for Pay controls and confirmation results, 873–877 for server fulfillment, 879–906 for testing and 908–925 for logout.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc-2026-12-29|December 29, 2026 · Build a checkout with Mobile Checkout Elements]]

