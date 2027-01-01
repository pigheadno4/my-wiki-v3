---
title: "Stripe — Confirm a BLIK payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-blik]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_blik_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-blik-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-blik-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm a BLIK payment

Pass the customer’s six-digit BLIK code in `data.payment_method_options.blik.code` when calling `stripe.confirmBlikPayment` on payment form submission. Stripe.js confirms the `PaymentIntent` with the supplied data and automatically prompts the customer to authorize the transaction.

- Supply the `PaymentIntent` client secret and request data. Set `options.handleActions` to `false` if you want to determine confirmation success or failure manually.
- The call may take several seconds. Prevent repeat submissions and show a waiting indicator while it runs. On an error result, show the customer the error, re-enable the form and hide the indicator.
- The authorization prompt alone does not establish payment success.

November 7, 2026 lines 19–25 placed `code` directly under `payment_method_options`. December 29, 2026 lines 19–27 add the `blik` object, making the documented request path `data.payment_method_options.blik.code`. The six-digit code and confirmation instructions remain unchanged. The edit clarifies request structure without establishing an SDK release or a change in runtime acceptance of the earlier path.

Evidence — [[raw/stripe-js-payment-intents-confirm-blik-payment-2026-12-29|Confirm a BLIK payment, December 29]] · Confirm a BLIK payment, lines 7–17 for invocation and form handling, 19–31 for request data and 33–36 for `handleActions`.

## Related

[[stripe]] · [[stripe-blik]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-blik-payment-2026-12-29|December 29, 2026 · Confirm a BLIK payment]]

- [[raw/stripe-js-payment-intents-confirm-blik-payment-2026-11-07|Previous November 7 capture for comparison]]

