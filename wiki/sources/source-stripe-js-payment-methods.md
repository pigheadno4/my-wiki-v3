---
title: "Stripe — Payment Methods"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-methods]
canonical_url: "https://docs.stripe.com/js/payment_methods"
raw_files:
  - "stripe-js-payment-methods-2026-12-29.md"
  - "stripe-js-payment-methods-2026-11-07.md"
---

## December 29, 2026 · Payment Methods

The December 29, 2026 Stripe.js reference retains `fpx[bank]` and `ideal[bank]` but no longer lists the separate FPX and iDEAL Element inputs for `stripe.createPaymentMethod(paymentMethodData)`. Developers can use `stripe.createPaymentMethod` to convert customer payment information collected by Elements into a PaymentMethod for a server API call.

- The `paymentMethodData` form lists type-specific inputs and `billing_details`. The `options` form reads payment and billing address data from the `elements` instance used to create the Payment Element and passes `params` to the Stripe API. Particular payment methods may require billing details.
- Most integrations can skip explicit creation. Stripe gives `stripe.confirmCardPayment` for the first form and `stripe.confirmPayment` for the Payment Element form as examples that automatically create a PaymentMethod during PaymentIntent confirmation.

On November 7, 2026, `paymentMethodData` listed `fpx` for an `fpx` Element and `ideal` for an `idealBank` Element alongside `fpx[bank]` and `ideal[bank]` (lines 28–37). On December 29, 2026, the two Element entries are absent and both customer bank fields remain (lines 26–35). The separate Payment Element form is unchanged (November 7, lines 53–67 and December 29, lines 49–63). The omissions establish no SDK removal, deprecation or requirement to switch to bank fields.

Evidence — [[raw/stripe-js-payment-methods-2026-12-29|Payment Methods, December 29]] · December 29, 2026 · Payment Methods, lines 5–9. Create a PaymentMethod, lines 11–41, especially 26–35. Create a PaymentMethod with Elements, lines 49–63.

## Related

[[stripe]] · [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-js-payment-methods-2026-12-29|December 29, 2026 · Payment Methods]]

- [[raw/stripe-js-payment-methods-2026-11-07|Previous November 7 capture for comparison]]

