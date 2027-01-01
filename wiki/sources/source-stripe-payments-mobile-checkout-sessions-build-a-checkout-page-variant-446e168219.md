---
title: "Stripe — Build a checkout with Mobile Checkout Elements"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-mobile-checkout-elements]
canonical_url: "https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page?platform=android"
raw_files:
  - "stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219-2026-12-29.md"
---

## December 29, 2026 · Build a checkout with Mobile Checkout Elements

Stripe’s Android private-preview guide shows how to build a native one-time checkout with Jetpack Compose and the Checkout Sessions API. The app configures its chosen Elements on one controller so they share Session updates and coordinate payment confirmation.

- Enable at least one payment method. Explicitly set the server SDK to `2026-03-25.preview` or a later preview version, including the `.preview` suffix. Create the Session with `ui_mode=mobile_elements` and at least one `items` entry of type `one_time_price`. The guide illustrates Android SDK `24.2.0` and server API `2026-12-16.preview`. Preview APIs and behavior can change.
- Opt in to `CheckoutSessionPreview` and initialize `PaymentConfiguration` with the publishable key before configuring the controller with the client secret. When starting another checkout, match the expected Session ID before displaying or confirming it. Failed reconfiguration leaves the previous Session in place. Skip reconfiguration for a Session restored after process recreation.
- Provide a valid checkout email before confirmation. A server-provided email is immutable in the client SDK. For editable email, omit the server-provided email and use your own UI and `updateEmail`. If you set `shipping_address_collection`, specify allowed countries and require an address before payment.
- Render totals from the latest Session. The Currency Selector appears only when Adaptive Pricing is available. Google Pay requires a manifest entry. Keep the Payment Element available when no express method qualifies. Disable changes and confirmation during updates and show the localized `displayMessage` on failure.
- `Result.Completed` means the customer completed checkout, but `paymentStatus` can still be `Unpaid`. Check the Session’s payment status on your server before fulfillment and wait for delayed payments to succeed. Verify webhook signatures and make fulfillment safe to repeat.
- If the app supports customer accounts, clear local Link authentication state with `CheckoutElementsController.clearLocalCustomerData` at logout.

Evidence — [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219-2026-12-29|Build a checkout with Mobile Checkout Elements, December 29]] · December 29, 2026 Android capture, lines 5–32 for shared Elements and preview access, 42–133 for setup and enabled payment methods, 137–139 for the minimum preview API version and Session requirements, 149 for the example server API version, 194–198 for the client secret and one-time restriction, 200–264 for saving and redisplaying payment methods, 266–280 and 448–529 for errors and controller lifecycle, 531–584 for email and totals, 609–721 for optional Elements, 723–827 for payment selection and confirmation, 911–925 for results and fulfillment, 927–954 for testing and 956–971 for logout.

## Related

[[stripe]] · [[stripe-mobile-checkout-elements]]

## Raw Sources

- [[raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219-2026-12-29|December 29, 2026 · Build a checkout with Mobile Checkout Elements]]

