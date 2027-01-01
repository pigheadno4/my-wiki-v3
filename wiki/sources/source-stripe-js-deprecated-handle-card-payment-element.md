---
title: "Stripe — Handle card payment with an Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/handle_card_payment_element"
raw_files:
  - "stripe-js-deprecated-handle-card-payment-element-2026-12-29.md"
  - "stripe-js-deprecated-handle-card-payment-element-2026-11-07.md"
---

## December 29, 2026 · Handle card payment with an Element

Starting in Stripe.js `dahlia`, calling `stripe.handleCardPayment(clientSecret, element, data?)` throws an error. Web integrations using this legacy Element overload should migrate to `confirmCardPayment` and adjust the arguments.

In the historical flow, the browser supplied the `PaymentIntent` client secret, a `card` or `cardNumber` Element and optional data when the customer submitted the form. Stripe.js confirmed the `PaymentIntent` and handled required 3DS or other next actions. With Dynamic 3D Secure, Radar rules ran and an authentication dialog could open (lines 14–18 and 28–37).

Stripe advised preventing resubmission and showing a waiting indicator while the call ran. On an error result, show the error, re-enable the form and hide the indicator. A 3DS modal could confuse screen reader users, so ensure assistive technologies announce success or error messages after completion (lines 20–26).

On November 7, 2026, the reference said Stripe had no plans to remove `handleCardPayment` support (lines 9–12). On December 29, 2026, it replaced that assurance with an explicit warning that calls throw starting in Stripe.js `dahlia` (lines 9–12). Both captures describe the rename to `confirmCardPayment` and modified arguments as preserving the payment behavior. The December warning resolves whether integrations can keep calling the old name on `dahlia`. The capture date does not establish when the change went live. The Dynamic 3D Secure and off-session payment links also changed destinations without changing the surrounding guidance (both dates, lines 18 and 49–55).

Evidence — [[raw/stripe-js-deprecated-handle-card-payment-element-2026-12-29|Handle card payment with an Element, December 29]] · December 29, 2026, lines 7–12 cover the positional signature, rename and `dahlia` error. Lines 14–26 cover confirmation, authentication and form handling. Lines 28–55 cover arguments and future payment use.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-handle-card-payment-element-2026-12-29|December 29, 2026 · Handle card payment with an Element]]

- [[raw/stripe-js-deprecated-handle-card-payment-element-2026-11-07|Previous November 7 capture for comparison]]

