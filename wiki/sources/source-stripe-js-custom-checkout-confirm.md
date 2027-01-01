---
title: "Stripe.js Confirm the Checkout Session"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout/confirm"
raw_files:
  - "stripe-js-custom-checkout-confirm-2026-12-29.md"
  - "stripe-js-custom-checkout-confirm-2026-11-07.md"
tags: [stripe, stripe-js, checkout-sessions, elements, checkout-form]
---

## December 29, 2026 · Confirm the Checkout Session

Stripe.js `actions.confirm()` confirms the Checkout Session. Pass `phoneNumber` only when the Session enables phone collection and no mounted Address Element collects a phone number. Otherwise, omit it.

- Read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` from the checkout object. Omitting this step causes an error.
- Supply `returnUrl` if Session creation omitted `return_url`. Successful confirmation redirects by default. With `redirect: "if_required"`, only redirect-based payment methods trigger a redirect.

On November 7, 2026, the reference said a supplied `phoneNumber` overrides `updatePhoneNumber` (lines 31–34). On December 29, 2026, it requires `phone_number_collection.enabled` to be `true` and limits the override to cases where no mounted Address Element collects a phone number. Otherwise, omit `phoneNumber` because Checkout uses the Element’s value automatically (lines 31–36). Both captures retain the amount-display and redirect rules (lines 11, 15–16 and 25–26).

Evidence — [[raw/stripe-js-custom-checkout-confirm-2026-12-29|Confirm the Checkout Session, December 29]] · December 29, 2026, lines 7–11 for confirmation and amount display, 15–26 for return and payment method options, 27–76 for contact and address overrides, and 77–80 for Express Checkout Element and Embedded form events.

Related — [[stripe]] · [[stripe-checkout]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-js-custom-checkout-confirm-2026-12-29|December 29, 2026 · Confirm the Checkout Session]]

- [[raw/stripe-js-custom-checkout-confirm-2026-11-07|Stripe.js Confirm the Checkout Session (2026-11-07)]]
