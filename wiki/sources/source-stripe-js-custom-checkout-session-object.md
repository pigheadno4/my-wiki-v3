---
title: "Stripe.js Custom Checkout Session object"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout/session_object"
raw_files:
  - "stripe-js-custom-checkout-session-object-2026-12-29.md"
  - "stripe-js-custom-checkout-session-object-2026-11-07.md"
tags: [stripe, stripe-js, checkout-sessions, elements, adaptive-pricing]
---

## December 29, 2026 · The Session object

Use `getSession` or subscribe to the `change` event to keep the Stripe.js checkout page in sync with the customer's Session. Use `canConfirm` to indicate readiness and check `status.paymentStatus` separately because payment processing can continue after Session completion.

- At both Session and line-item level, `amountOff` gives the configured fixed discount in minor units for the active currency when available. It is omitted otherwise. Use `amount` or `minorUnitsAmount` for the applied discount, which can be zero during a free trial.
- Read `lineItems[].isRemovable` separately from `adjustableQuantity`, which is `null` when the customer cannot adjust quantity. Saved bank details depend on the payment method type, and `cardArt` requires a card with available artwork.

On 2026-11-07, both discount descriptions referred to `duration` and specified `null` outside repeating discounts. On 2026-12-29, `recurring.durationInMonths` depends on `type=repeating` and is omitted otherwise. December also documents `amountOff`, line-item `priceId` and `isRemovable`, the `adjustableQuantity` null case and additional saved payment method details. Compare November lines 62–81, 91–96, 148–169, 194–200 and 276–315 with December lines 62–83, 93–99, 152–177, 202–207 and 283–374. Current-state retrieval and confirmation readiness remain unchanged on both dates at lines 7–13 and 40–41.

Evidence — [[raw/stripe-js-custom-checkout-session-object-2026-12-29|The Session object, December 29]] · The Session object, 2026-12-29, lines 7–13, 40–41, 62–83, 88–98, 152–177, 202–207, 283–374 and 463–474.

Related — [[stripe]] · [[stripe-checkout]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Read the current browser Session

This [[stripe|Stripe]] reference describes the buyer's mutable Session view in the [[source-stripe-js-custom-checkout|Checkout Sessions browser SDK]]. Get the current state with [[raw/stripe-js-custom-checkout-session-2026-11-07|getSession]] or subscribe to the [[raw/stripe-js-custom-checkout-change-event-2026-11-07|Checkout Session change event]] instead of retaining an old object reference (2026-11-07 raw lines 5–13). See the [[source-stripe-api-checkout-sessions-object|REST Checkout Session object]] for server-side fields, and [[source-github-stripe-js|Stripe.js package declarations]] and [[source-stripe-react-stripejs|React Stripe.js]] for their distinct interfaces.

## Confirmation readiness and payment status

`canConfirm` is false while Checkout or any mounted Elements are missing required data or have invalid data. Stripe.js Endive and later also set it false during confirmation or while an asynchronous update is pending. `lastPaymentError.message` describes the previous confirmation error (2026-11-07 raw lines 40–41, 86–89). See the [[source-stripe-checkout-elements-quickstart#September 2026 Endive Stripe.js Checkout canConfirm during updates|Endive readiness note]] and [[source-stripe-js-custom-checkout-confirm|confirm method]].

`status.type` is `open`, `expired`, or `complete`. An expired Session stops further processing. A complete Session can still have payment processing in progress, and only a complete Session contains `status.paymentStatus`. The documented values are `paid` for funds available in the account, `unpaid` for funds not yet available, and `no_payment_required` for a payment deferred to a future date or a setup-mode Session without payment currently due (2026-11-07 raw lines 404–415). Use the browser fields as status readback for the checkout UI.

## Display amounts, taxes and shipping

| Fields | What to read and where |
| --- | --- |
| Lowercase `currency`, `currencyOptions`, `minorUnitsAmountDivisor` | Adaptive Pricing conversion information is only present for the customer's currency. The divisor is the number of minor units per major unit. See raw lines 43–60 and 202–208. |
| `discountAmounts` and `lineItems` | Discounts, inclusive and exclusive taxes, quantities, and formatted and minor-unit values. For sub-cent pricing, `unitAmountDecimal` preserves exact decimal minor units where `unitAmount.minorUnitsAmount` rounds to zero. See raw lines 62–81 and 91–200. |
| `recurring` and `savedPaymentMethods` | Next recurring amounts, billing-cycle anchor, trial and proration. Saved methods are represented with display and billing details. See raw lines 220–315. |
| `shipping`, `shippingAddress` and `shippingOptions` | Selected option, address, list of choices, cost and delivery estimates. See raw lines 317–402. |
| `tax`, `taxAmounts` and `taxIdInfo` | Tax readiness can require a shipping or billing address. The automatic tax data includes the address source when applicable. See raw lines 417–469. |
| `total` | Formatted and minor-unit amounts for a customer-facing summary including tax, shipping, discounts and signed `appliedBalance`. A positive applied balance increases the amount due and a negative balance reduces it. With `balanceAppliedToNextInvoice: true`, the amount is added to the next invoice without immediate collection, for example when the amount is below the minimum chargeable amount. See raw lines 471–518. |

- [[raw/stripe-js-react-stripe-js-checkout-update-shipping-option-2026-11-07]] — November 2026 React Checkout Elements raw reference — update shipping option.

## Raw Sources

- [[raw/stripe-js-custom-checkout-session-object-2026-12-29|December 29, 2026 · The Session object]]

- [[raw/stripe-js-custom-checkout-session-object-2026-11-07|Stripe.js Custom Checkout Session object (2026-11-07)]]
