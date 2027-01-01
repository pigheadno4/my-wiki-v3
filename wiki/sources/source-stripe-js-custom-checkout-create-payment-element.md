---
title: "Stripe.js Create a Payment Element with Checkout Sessions"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout/create_payment_element"
raw_files:
  - "stripe-js-custom-checkout-create-payment-element-2026-12-29.md"
  - "stripe-js-custom-checkout-create-payment-element-2026-11-07.md"
tags: [stripe, stripe-js, checkout-sessions, payment-element, billing-details, wallets]
---

## December 29, 2026 · Create a Payment Element

In Stripe.js Checkout Elements, `checkout.createPaymentElement(options?: object)` creates a Payment Element instance. Set `layout` to `'auto'` to let Stripe choose, or specify `'accordion'` or `'tabs'`.

- The Element collects necessary billing details by default. Supported payment methods can override global `fields.billingDetails` settings. If you set a field to `never`, supply it through the corresponding Checkout update method or at confirmation if a payment method requires it. Address `if_required` allows omitted optional fields to stay omitted at confirmation. Disabling address collection can hurt authorization rates and network fees on network cost plus pricing.
- `paymentMethodOrder` overrides dynamic ordering. Unlisted Checkout Session methods follow the specified methods. Stripe ignores listed types absent from the Session.

On November 7, 2026, the layout description listed `'accordion'` and `'tabs'`, and the ordering rule referred to the Checkout Session for appended methods but the PaymentIntent for ignored types (lines 90–93, 119–125). On December 29, 2026, the reference also documents `'auto'` for Stripe-selected layout and uses the Checkout Session for both ordering rules (lines 90–93, 119–125). Both captures retain layout-specific defaults when only a type is supplied. The example title is unchanged (both lines 177–181).

Evidence — [[raw/stripe-js-custom-checkout-create-payment-element-2026-12-29|Create a Payment Element, December 29]] · December 29, 2026, Create a Payment Element, lines 7–26, 37–43, 55–78, 90–125 and 147–175.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Checkout Elements factory

`checkout.createPaymentElement(options?: object)` creates a Payment Element on [[stripe|Stripe]]'s [[source-stripe-js-custom-checkout|Checkout Elements SDK]]. Use the [[stripe-checkout#Checkout Sessions vs Payment Intents (for Elements)|Checkout Sessions and Payment Intents comparison]] to choose the path. [[source-stripe-payment-element|Payment Element product options]] and the [[source-stripe-js#Ordinary Elements|ordinary Elements factory]] are related references (2026-11-07 raw lines 5–12).

## Billing information and wallet collection

The default Payment Element collects necessary billing details. Global `fields.billingDetails` settings apply across methods, and a supported payment method's `billingDetails` can override them. For a field set to `never`, supply the data through the corresponding Checkout update action or [[source-stripe-js-custom-checkout-confirm|confirm]] whenever the selected payment method requires it. Address `if_required` can omit optional fields without requiring those omitted values at confirm. The capture flags possible authorization and fee effects for reduced address collection on network cost plus pricing (2026-11-07 raw lines 13–89). See the separately dated [[source-stripe-payment-element-billing-details#September 2026 Endive Stripe.js required billing details|Endive required billing details error]].

Wallet collection settings are independent. Apple Pay and Google Pay in the documented `auto` case depend on a Session with `card`, a supported platform and an active customer card. `wallets` can disable individual wallets. `walletOptions.emailRequired` and `walletOptions.phoneNumberRequired` control contact collection from wallets even if the ordinary field is disabled. PayPal does not return a phone number. Google Pay and Link return one on a best-effort basis (2026-11-07 raw lines 29–36 and 147–175).

## Display and agreement options

- Layout supports tabs and accordion. Accordion options include radio display, spacing, visible count and logo position. The visible count defaults to five, with zero disabling the “More” control (2026-11-07 raw lines 90–118).
- `paymentMethodOrder` overrides the default dynamic order. The captured description names the associated Checkout Session for methods appended after the specified list, then names the associated PaymentIntent in its ignored-method sentence. Both statements appear under the Checkout SDK factory (2026-11-07 raw lines 119–125).
- `readOnly` disables changes to payment details without changing appearance. `terms` controls presentation of mandates and agreements under the applicable obligations specified by Stripe (2026-11-07 raw lines 126–146).

## Raw Sources

- [[raw/stripe-js-custom-checkout-create-payment-element-2026-12-29|December 29, 2026 · Create a Payment Element]]

- [[raw/stripe-js-custom-checkout-create-payment-element-2026-11-07|Stripe.js Checkout Payment Element factory (2026-11-07)]]
