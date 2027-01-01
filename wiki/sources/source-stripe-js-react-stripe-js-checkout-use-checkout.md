---
title: "Stripe — useCheckout"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/js/react_stripe_js/checkout/use_checkout"
raw_files:
  - "stripe-js-react-stripe-js-checkout-use-checkout-2026-12-29.md"
  - "stripe-js-react-stripe-js-checkout-use-checkout-2026-11-07.md"
---

## December 29, 2026 · useCheckout

React components using the deprecated `useCheckout()` hook can access the Checkout Session and its update actions only when the hook returns `success`. Handle `loading` and read `error.message` on `error` before accessing `checkout`.

- Use `useCheckoutElements()` inside `CheckoutElementsProvider` or `useCheckoutForm()` inside `CheckoutFormProvider` for compile-time checks of the actions available under that provider.
- Use `canConfirm` to indicate readiness. It is false when required data from Checkout or mounted Elements is missing or invalid. Stripe.js `endive` and later also set it false during confirmation or a pending asynchronous update.
- Hook success means the Session loaded. Even a Session with `status.type` set to `complete` can still be processing payment. Only complete Sessions expose `status.paymentStatus`.

On November 7, 2026, both Session and line-item discount descriptions referred to `duration` and specified `null` for `durationInMonths` outside repeating discounts. On December 29, 2026, both use `recurring.type` and omit `durationInMonths` unless the type is `repeating`. December adds `amountOff` for a configured fixed discount in minor units when available for the active currency. The applied discount in `amount` or `minorUnitsAmount` can still be zero during a free trial (November lines 66–85 and 154–173, December lines 66–87 and 160–181).

December adds line-item `priceId` and `isRemovable` and explicitly makes `adjustableQuantity` null when the customer cannot adjust quantity. It also documents type-specific saved bank details and card art when available for a card (November lines 95–100, 152–155, 198–204 and 280–319, December lines 97–103, 156–161, 206–211 and 287–378). Both dates retain the same deprecation, provider guidance, hook return states and confirmation readiness rules (lines 7–15 and 44–45). These documentation edits establish neither hook removal nor a runtime rollout date.

Evidence — [[raw/stripe-js-react-stripe-js-checkout-use-checkout-2026-12-29|useCheckout, December 29]] · `useCheckout` lines 7–15 and `Object properties` lines 44–45, 66–93, 97–103, 156–181, 206–211, 287–378 and 467–478.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-js-react-stripe-js-checkout-use-checkout-2026-12-29|December 29, 2026 · useCheckout]]

- [[raw/stripe-js-react-stripe-js-checkout-use-checkout-2026-11-07|Previous November 7 capture for comparison]]

