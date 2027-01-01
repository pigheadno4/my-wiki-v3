---
title: "Stripe — Save and retrieve customer payment methods"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/payments/checkout/save-customer-payment-methods"
raw_files:
  - "stripe-payments-checkout-save-customer-payment-methods-2026-12-29.md"
---

## December 29, 2026 · Save and retrieve customer payment methods

Businesses using the Payment Element with the Checkout Sessions API can collect consent to save payment methods, display them for future purchases and control whether customers can remove them. Removing a reusable method from **Saved** also removes it from an ongoing subscription that uses it.

- The Payment Element redisplays only methods with `allow_redisplay` set to `always` by default. Methods attached through the Card Element or direct API use with `unspecified` remain hidden. With proper consent collected when saving, update the method to `always` through the Payment Method update API. Alternatively, set `saved_payment_method_options.allow_redisplay_filters` when creating the Checkout Session. Filters replace the default, so include `always` to retain those methods. (L36–43)
- Set `saved_payment_method_options.payment_method_remove` when creating the Checkout Session to control removal. Stripe recommends managing payment methods on an account page showing existing subscriptions to avoid removing a method from an active subscription. (L32–34)
- If collecting consent outside the Payment Element, build a saved payment method UI and pass `savePaymentMethod` to `confirm` to indicate customer consent. (L45–47)
- Link works with saved payment methods without additional configuration. New customers can save with the business, Link or both. Customers with both see their business-saved method after the page loads. (L19–24)

Evidence — [[raw/stripe-payments-checkout-save-customer-payment-methods-2026-12-29|Save and retrieve customer payment methods, December 29]] · L7–17 for Checkout Sessions scope and the separate Payment Intents guide, L19–24 for Link, L32–34 for subscription removal, L36–43 for redisplay defaults and overrides, and L45–47 for external consent.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-save-customer-payment-methods-2026-12-29|December 29, 2026 · Save and retrieve customer payment methods]]

