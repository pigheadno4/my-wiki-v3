---
title: "Stripe — Confirm an iDEAL payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-ideal]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_ideal_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-ideal-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-ideal-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm an iDEAL payment

The December 29, 2026 Stripe.js reference explicitly directs developers to collect self-collected iDEAL bank data without an `Element`. When the customer submits the payment form, `stripe.confirmIdealPayment` confirms the `PaymentIntent` and by default redirects the customer for authorization.

- Pass the `PaymentIntent` client secret. Confirmation requires an attached `PaymentMethod`. Supply an existing ID or creation data so Stripe.js can create and attach a method, or omit additional data if one is already attached (lines 7–16, 22–30).
- `options.handleActions` defaults to `true`. Set it to `false` to handle the authorization redirect manually. After authorization, the customer returns to `return_url` (lines 9–11, 31–32, 39–43).
- For self-collected data, specify the bank in `payment_method.ideal.bank`. To set up SEPA Direct Debit from the iDEAL bank details, set `setup_future_usage` to `off_session` and set `customer` on the `PaymentIntent`. The self-collected object then requires `payment_method.billing_details`. The new SEPA Direct Debit `PaymentMethod` attaches to that customer (lines 67–92).
- Confirmation may take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator. On an error result, display the error to the customer, re-enable the form and hide the indicator (lines 18–20).

On November 7, 2026, the reference documented a separate `idealBank` Element path and also told developers to use an `idealBank` Element in the self-collected path despite describing a bank object there (lines 45–74, 98–114). On December 29, 2026, the separate Element section is absent and the self-collected path explicitly says to collect data without an `Element`, retaining `payment_method.ideal.bank` (lines 39–50, 67–83). Both captures require `billing_details` for self-collected data when `setup_future_usage` is `off_session` and require a `customer` on the `PaymentIntent` for that SEPA setup (November lines 108–123, December lines 77–92). The edit clarifies the documented input without establishing runtime removal or deprecation of `idealBank`.

Evidence — [[raw/stripe-js-payment-intents-confirm-ideal-payment-2026-12-29|Confirm an iDEAL payment, December 29]] · December 29, 2026, lines 7–43 for confirmation, error handling and redirect options, 45–65 for an existing method, 67–92 for self-collected data and SEPA setup, and 100–106 for an attached method.

## Related

[[stripe]] · [[stripe-ideal]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-ideal-payment-2026-12-29|December 29, 2026 · Confirm an iDEAL payment]]

- [[raw/stripe-js-payment-intents-confirm-ideal-payment-2026-11-07|Previous November 7 capture for comparison]]

