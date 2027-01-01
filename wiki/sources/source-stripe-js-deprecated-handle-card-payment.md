---
title: "Stripe — Handle card payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/handle_card_payment"
raw_files:
  - "stripe-js-deprecated-handle-card-payment-2026-12-29.md"
  - "stripe-js-deprecated-handle-card-payment-2026-11-07.md"
---

## December 29, 2026 · Handle card payment

Starting in Stripe.js `dahlia`, calling `stripe.handleCardPayment` throws an error. Browser integrations using the existing-card variation should migrate to `confirmCardPayment` and account for its revised arguments.

The legacy `stripe.handleCardPayment(clientSecret, data?)` variation advanced a `PaymentIntent` using its client secret when the integration collected no payment method information from an Element. The card was already attached to the Intent or the integration wanted to attach an existing card. The reference says only one of `payment_method_data` and `payment_method` is required (lines 7–13 and 23–37).

The legacy flow could trigger a 3D Secure modal. Stripe advised preventing resubmission while waiting, restoring the form and hiding the waiting indicator on an error result, and making success or error messages accessible to screen readers (lines 15–21). For future reuse, `setup_future_usage=on_session` covers customer-present use only. Use `off_session` if the customer might be absent (lines 42–52).

On November 7, 2026, Stripe said it had no plans to remove support for `handleCardPayment` (line 9). On December 29, 2026, it replaced that assurance with an explicit warning that the call throws starting in Stripe.js `dahlia` (line 9). Both versions describe the rename to `confirmCardPayment` and slightly revised arguments as behavior-preserving. The December warning resolves the earlier uncertainty about using the old name on `dahlia` without establishing a December rollout date. The off-session payments link also changed destination while the reuse guidance stayed the same (both dates, lines 42–53).

Evidence — [[raw/stripe-js-deprecated-handle-card-payment-2026-12-29|Handle card payment, December 29]] · Handle card payment, lines 7–13 for the signature, Stripe.js version warning and existing-card scope, lines 15–21 for form handling and 3D Secure, lines 23–41 for payment inputs and lines 42–53 for future reuse.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-handle-card-payment-2026-12-29|December 29, 2026 · Handle card payment]]

- [[raw/stripe-js-deprecated-handle-card-payment-2026-11-07|Previous November 7 capture for comparison]]

