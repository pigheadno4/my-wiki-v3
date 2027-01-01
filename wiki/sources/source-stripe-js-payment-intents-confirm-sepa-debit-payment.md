---
title: "Stripe — Confirm a SEPA Debit payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-sepa-debit]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_sepa_debit_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-sepa-debit-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-sepa-debit-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm a SEPA Debit payment

When the customer submits a SEPA Direct Debit payment form, the browser integration calls `stripe.confirmSepaDebitPayment` with the PaymentIntent’s client secret to confirm it. For future payments without the customer present, the December 29, 2026 reference instructs developers to set `data.setup_future_usage` to `off_session`.

- Confirmation requires a PaymentMethod attached to the PaymentIntent. Stripe.js can create and attach one from an `iban` Element or a self-collected IBAN. Both paths require the customer’s billing `name` and `email`. Alternatively, pass an existing PaymentMethod ID or omit `data` if the method is already attached.
- For reuse with a `customer` on the PaymentIntent, Stripe attaches the PaymentMethod to that Customer when the Intent enters `processing`. This transition does not establish payment success.
- The call can take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator. On an error result, display the error to the customer, re-enable the form and hide the indicator. The reference directs developers to the integration guide for additional flow requirements.

November 7, 2026 explicitly stated that SEPA Direct Debit accepted only `off_session` for `setup_future_usage` (lines 32–35). December 29, 2026 retains `off_session` and explains that it enables future payments without the customer present, omitting the exclusivity statement (lines 32–35). Both captures retain Customer attachment when the PaymentIntent enters `processing` if a `customer` was supplied (lines 35–40 in each). The edit does not establish support for `on_session` or a change in runtime validation.

Evidence — [[raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-12-29|Confirm a SEPA Debit payment, December 29]] · December 29, 2026, lines 7–24 for confirmation and error handling, 26–40 for request data and reuse, 42–56 and 64–79 for collected payment data, and 87–106 for existing and attached PaymentMethods.

## Related

[[stripe]] · [[stripe-sepa-debit]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-12-29|December 29, 2026 · Confirm a SEPA Debit payment]]

- [[raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-11-07|Previous November 7 capture for comparison]]

