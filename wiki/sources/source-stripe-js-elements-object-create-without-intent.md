---
title: "Stripe — Create an Elements instance without an intent"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/elements_object/create_without_intent"
raw_files:
  - "stripe-js-elements-object-create-without-intent-2026-12-29.md"
  - "stripe-js-elements-object-create-without-intent-2026-11-07.md"
---

## December 29, 2026 · Create an Elements instance without an intent

When creating an Elements group without an Intent, omit `amount` in `setup` mode for the Payment and Express Checkout Elements. The December 29, 2026 Stripe.js reference retains top-level `captureMethod` but no longer lists `paymentMethodOptions.paypal.capture_method`.

- Browser code calls `stripe.elements(options)` to create a group for the deferred Payment Element, Express Checkout Element or Card Elements. The Payment and Express Checkout Elements require `mode` and a supported lowercase three-letter ISO `currency`.
- In `payment` and `subscription` modes, supply the amount due now as an integer of up to eight digits in the smallest currency unit. The minimum is 0.50 USD or equivalent. Subscriptions also allow zero for coupons or free trials.
- Top-level `captureMethod` influences which payment methods appear and should match the confirming Intent’s `capture_method`. The PayPal subsection still lists `setup_future_usage`. The omission of the nested capture option establishes no runtime removal or equivalent replacement.
- For Express Checkout with Amazon Pay or Klarna, use `stripe.createConfirmationToken()` instead of `stripe.createPaymentMethod()`. Manual PaymentMethod creation is incompatible with card installments. Outside Dashboard payment method management, enabling installments requires `mode='payment'` and explicit `allowedPaymentMethodTypes` or returns an error. Plan selection depends on issuer and country support.
- Payment Element card brand and funding exclusions provide only client-side validation. Neither list can exclude every supported value.

On November 7, 2026, `amount` was required for `payment` and `subscription`, with no statement about `setup` (lines 26–41). On December 29, 2026, the same requirements and subscription zero exception remain, and line 35 explicitly excludes `amount` in `setup` (lines 26–41). November listed `paymentMethodOptions.paypal.capture_method` for capture timing alongside `setup_future_usage` (lines 319–328). December lists only `setup_future_usage` under PayPal (lines 319–326). Both retain top-level `captureMethod` and its Intent matching guidance (lines 48–51). The edits do not establish a runtime change, a new default or a Stripe.js release boundary.

Evidence — [[raw/stripe-js-elements-object-create-without-intent-2026-12-29|Create an Elements instance without an intent, December 29]] · December 29, 2026, lines 5–11, 26–63, 146–156, 319–327, 457–466 and 490–507.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-elements-object-create-without-intent-2026-12-29|December 29, 2026 · Create an Elements instance without an intent]]

- [[raw/stripe-js-elements-object-create-without-intent-2026-11-07|Previous November 7 capture for comparison]]

