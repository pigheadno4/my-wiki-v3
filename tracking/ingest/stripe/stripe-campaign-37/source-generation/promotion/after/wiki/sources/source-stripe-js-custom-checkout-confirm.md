---
title: "Stripe.js Confirm the Checkout Session"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout/confirm"
raw_files:
  - "stripe-js-custom-checkout-confirm-2026-11-07.md"
tags: [stripe, stripe-js, checkout-sessions, elements, checkout-form]
---

## Amount display is required

In the [[source-stripe-js-custom-checkout|Stripe.js Checkout Sessions browser SDK]], `actions.confirm(options?: object)` confirms a [[stripe-checkout|Stripe Checkout Session]]. Read and display either `total.total.amount` or the combination of `total.total.minorUnitsAmount`, `currency`, and `minorUnitsAmountDivisor` from the checkout object. The method throws if the required read and display are omitted. See the [[source-stripe-js-custom-checkout-session-object|client Session fields]] for those values (2026-11-07 raw lines 5–11).

## Return, payment method and overrides

| Option | Dated browser contract |
| --- | --- |
| `returnUrl` and `redirect` | Supply `returnUrl` if Session creation omitted `return_url`. The URL brings the customer back after external authentication or cancellation. Successful confirmation redirects by default. With `redirect: "if_required"`, only redirect-based payment methods trigger the redirect. See raw lines 15–16 and 25–26. |
| `paymentMethod` and `savePaymentMethod` | Passing a previously collected PaymentMethod ID substitutes it for the Payment Element's selection. `savePaymentMethod` records whether the customer gave consent to save the method. See raw lines 17–24. |
| `email`, `phoneNumber`, `billingAddress`, `shippingAddress` | When supplied at confirm time, each overrides its earlier corresponding update action. The billing and shipping objects include a name and structured address. See raw lines 27–74. |

## Component event inputs

Pass the event from an Express Checkout Element confirm handler as `expressCheckoutConfirmEvent`. Pass the event from a prebuilt Form confirm handler as `formConfirmEvent` (2026-11-07 raw lines 75–78). Use the [[source-stripe-checkout-elements-quickstart|Checkout Elements quickstart]], [[source-stripe-checkout-form-quickstart|Checkout Form quickstart]], and [[source-stripe-express-checkout-element-accept-payment|Express Checkout payment guide]] for their integration paths. The archived method example contains a title without a response fixture (raw lines 80–84).

## Raw Sources

- [[raw/stripe-js-custom-checkout-confirm-2026-11-07|Stripe.js Confirm the Checkout Session (2026-11-07)]]
