---
title: "Stripe — Accept a payment with the Express Checkout Element (iOS)"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment?platform=ios"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc-2026-12-29.md"
---

## December 29, 2026 · Accept a payment with the Express Checkout Element (iOS)

When an eligible customer completes the wallet flow on iOS, the Express Checkout Element confirms the Checkout Session automatically. The app handles the result without a separate Pay button or a call to `checkout.confirm()`.

- The December 29, 2026 guide requires a Stripe account, Mobile Checkout Elements private-preview access and an explicitly configured server API version of `2026-03-25.preview` or a later preview. The example uses `2026-12-16.preview`. Payment Intents integrations must migrate to Checkout Sessions first. The iOS SDK supports apps targeting iOS 13 or later, and preview APIs can change.
- At checkout start, the server creates a Session with `ui_mode` set to `mobile_elements` and at least one `items` entry. Only `one_time_price` is supported. The Session needs a valid customer email before confirmation. The guide supplies it through a Customer with email or `customer_email`. The app loads the Session with the returned client secret.
- Configure a custom URL scheme, forward authentication callbacks to the SDK and pass the matching `returnURL` to the controller. Universal links are unsupported. Configure the Element’s completion handler before initializing the controller.
- Apple Pay requires app setup and a shared merchant identifier. Omitting it disables Apple Pay across Checkout Elements. Link appears by default when eligible and can be hidden with `linkConfiguration.display = .never`. Required shipping or automatic tax based on the billing address excludes Link. Required billing also excludes its web fallback.
- After initial Session loading, observe `checkout.session.availableExpressCheckoutPaymentMethods` for eligible Apple Pay and Link buttons. The set omits Stripe’s display order. If empty, offer another payment path or explain why express payment is unavailable.
- Display `error.localizedDescription` for initialization, update or payment failures. Keep checkout available after cancellation. Verify server webhook signatures and fulfill only after payment succeeds. Test receipt of `checkout.session.completed` and exercise success, cancellation, failure and no-wallet paths.
- Test Apple Pay with a real card in Apple Wallet and Stripe test keys. Stripe test cards cannot be added to Apple Wallet. Keep real user data out of sandbox Link accounts because they are associated with the publishable key.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc-2026-12-29|Accept a payment with the Express Checkout Element (iOS), December 29]] · December 29, 2026, lines 9–21 and 34–96 for integration scope and SDK setup, 98–181 for wallet eligibility and authentication returns, 183–244 for Session creation, 246–330 for controller configuration and display, 332–380 for results, fulfillment and testing, 382–441 for visibility controls and availability, and 444–648 for button customization.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc-2026-12-29|December 29, 2026 · Accept a payment with the Express Checkout Element (iOS)]]

