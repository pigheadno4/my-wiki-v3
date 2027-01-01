---
title: "Stripe — Handle an FPX payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/handle_fpx_payment"
raw_files:
  - "stripe-js-deprecated-handle-fpx-payment-2026-12-29.md"
  - "stripe-js-deprecated-handle-fpx-payment-2026-11-07.md"
---

## December 29, 2026 · Handle an FPX payment

Starting in Stripe.js `dahlia`, calling `stripe.handleFpxPayment` throws an error. Browser integrations using the legacy positional `fpxBank` Element method should migrate to `confirmFpxPayment` and account for its revised arguments.

In the legacy flow, the customer selects a bank from the dropdown. The integration supplies the `PaymentIntent` client secret, an `fpxBank` Element and optional `data`. Stripe.js collects the bank code and supplied data to create an FPX payment method and confirm the `PaymentIntent` (lines 7–11 and 17–24). `data.return_url` identifies the destination after customer authentication (lines 25–26).

Stripe advises preventing resubmission and showing a waiting indicator while the legacy operation runs. If it returns an error result, show the customer the error, re-enable the form and hide the indicator (lines 13–15). The separate `dahlia` warning concerns an error thrown when calling the old method (line 9).

On November 7, 2026, Stripe promised continued support for `handleFpxPayment` for the duration of the beta (line 9). On December 29, 2026, Stripe replaced that assurance with an explicit warning that the call throws starting in Stripe.js `dahlia` (line 9). Both captures describe the rename to `confirmFpxPayment` and slightly revised arguments as preserving the intended behavior, and retain the legacy positional signature and FPX flow (both dates, lines 7–11). The December edit clarifies version compatibility without establishing a rollout date. The payment confirmation page link now targets the Elements-specific FPX requirements, while the purpose of `return_url` remains unchanged (both dates, lines 25–26).

Evidence — [[raw/stripe-js-deprecated-handle-fpx-payment-2026-12-29|Handle an FPX payment, December 29]] · December 29, 2026, Handle an FPX payment, lines 7–11 for the positional signature, migration and `dahlia` warning, lines 13–15 for form and error handling, and lines 17–26 for arguments and the authentication return URL.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-handle-fpx-payment-2026-12-29|December 29, 2026 · Handle an FPX payment]]

- [[raw/stripe-js-deprecated-handle-fpx-payment-2026-11-07|Previous November 7 capture for comparison]]

