---
title: "Stripe — Confirm an Affirm payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_affirm_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-affirm-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-affirm-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm an Affirm payment

For accounts that require shipping details, Stripe.js `stripe.confirmAffirmPayment` fails with `missing_required_parameter` if the integration omits `shipping`. The method confirms a PaymentIntent when the customer submits the Affirm payment form and handles the authorization redirect by default.

- Pass the PaymentIntent’s `clientSecret`. Supply an existing PaymentMethod ID or billing details to create and attach a new PaymentMethod. An already attached PaymentMethod generally allows confirmation without additional data, subject to the account’s shipping requirement.
- `options.handleActions` defaults to `true`. Set it to `false` to handle the authorization redirect manually. After authorization, the customer returns to the specified `return_url`.
- Confirmation can take several seconds. Disable resubmission and show a waiting indicator while it runs. On an error result, display the error to the customer, re-enable the form and hide the indicator.

On November 7, 2026, the general `shipping` description and both the new and existing PaymentMethod branches described shipping details without specifying an account requirement or omission error (lines 30–33, 55–58 and 76–79). On December 29, 2026, all three passages say some accounts must provide `shipping` or confirmation fails with `missing_required_parameter` (lines 30–33, 55–58 and 76–79). The general guidance for an already attached PaymentMethod remains unchanged (both dates, lines 12–14). The edit does not identify affected accounts or establish when enforcement began.

Evidence — [[raw/stripe-js-payment-intents-confirm-affirm-payment-2026-12-29|Confirm an Affirm payment, December 29]] · December 29, 2026, lines 7–19 for confirmation and error handling, 21–41 for arguments and redirect control, 43–61 and 69–82 for new and existing PaymentMethods, and 90–96 for the attached PaymentMethod example title.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-affirm-payment-2026-12-29|December 29, 2026 · Confirm an Affirm payment]]

- [[raw/stripe-js-payment-intents-confirm-affirm-payment-2026-11-07|Previous November 7 capture for comparison]]

