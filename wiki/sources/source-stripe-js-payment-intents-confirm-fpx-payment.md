---
title: "Stripe — Confirm an FPX payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-fpx]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_fpx_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-fpx-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-fpx-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm an FPX payment

For self-collected FPX data, pass the customer's bank code in `data.payment_method.fpx.bank` to `stripe.confirmFpxPayment`. The December 29, 2026 Stripe.js reference distinguishes this input from the separate `fpxBank` Element path.

- Call `stripe.confirmFpxPayment` with the PaymentIntent's client secret when the customer submits the payment form. Confirmation requires an attached PaymentMethod. The method can create and attach one from supplied data, accept an existing PaymentMethod ID or omit additional data when a PaymentMethod is already attached.
- `options.handleActions` defaults to `true`. Stripe.js redirects the customer for authorization automatically unless the integration sets it to `false` to handle the redirect manually. After authorization, the customer returns to the specified `return_url`. The return alone does not establish payment success.
- Confirmation may take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator. On an error result, show the customer the error, re-enable the form and hide the indicator.

On November 7, 2026, the self-collected data section described an `fpxBank` Element even though it already listed the nested `payment_method.fpx.bank` field (lines 74–83). On December 29, 2026, the introductory instruction explicitly calls for the customer's bank code (lines 74–83). Both captures retain the separate Element path (lines 40–50) and automatic redirect default with a manual opt-out (lines 34–38). The edit clarifies the input without establishing a new SDK release or a change in availability.

Evidence — [[raw/stripe-js-payment-intents-confirm-fpx-payment-2026-12-29|Confirm an FPX payment, December 29]] · December 29, 2026, lines 7–20 for confirmation and error handling, 22–38 for arguments and redirect control, 40–50 for Element data, 58–66 for an existing PaymentMethod ID, 74–86 for self-collected bank data and 94–100 for the attached PaymentMethod example.

## Related

[[stripe]] · [[stripe-fpx]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-fpx-payment-2026-12-29|December 29, 2026 · Confirm an FPX payment]]

- [[raw/stripe-js-payment-intents-confirm-fpx-payment-2026-11-07|Previous November 7 capture for comparison]]

