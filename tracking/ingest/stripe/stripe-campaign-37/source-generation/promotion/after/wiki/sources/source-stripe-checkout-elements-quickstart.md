---
title: "Stripe Checkout Elements: Build a Checkout Page (Quickstart)"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-17
original_format: notes
raw_files:
  - "stripe-js-custom-checkout-init-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-block-custom-checkout-confirmation-pending-updates-2026-11-07.md"
  - "stripe-checkout-elements-quickstart-2025.md"
tags: [stripe, checkout, elements, checkout-elements, react, useCheckout, CheckoutElementsProvider, adaptive-pricing, payment-element]
---

## Summary

Complete quickstart guide for building a checkout page using Stripe's Checkout Elements integration (`ui_mode: 'elements'`): Checkout Sessions API on the server + React Elements client. Covers full server setup, client wiring, payment confirmation, return page handling, and optional features (Stripe Tax, Adaptive Pricing, address collection).

## Key Takeaways

- **`ui_mode: 'elements'`** on session create — activates Checkout Elements path
- **Client package**: `@stripe/react-stripe-js/checkout` (separate from `@stripe/react-stripe-js`)
- **`CheckoutElementsProvider`**: wraps routes; receives `clientSecret`, `elementsOptions`, `adaptivePricing`
- **`useCheckout()` hook**: central hook; returns `checkoutState.type` (`loading`/`error`/ready) + `checkout` object
- **`checkout.confirm()`**: completes payment; `checkout.canConfirm`: boolean for gating submit button
- **`checkout.total.total.amount`**: live total for display (handles Adaptive Pricing conversions)
- **Return page**: poll `/session-status` → `session.status` = `complete` (success) or `open` (remount)
- **Adaptive Pricing**: `adaptivePricing: { allowed: true }` in provider + `CurrencySelectorElement`

### September 2026 Endive Stripe.js Checkout canConfirm during updates

The September 30, 2026 Stripe.js notice for Elements with Checkout Sessions says `canConfirm` is `false` while any Custom Checkout server update is queued or in progress. Previously, pending updates did not change that flag. After all updates finish, the flag reflects ordinary readiness and can still be `false` (changelog raw lines 5–13).

Allow confirmation only while `canConfirm` is `true`. Update the confirmation control when the flag changes and use the refreshed information when requests resolve. The notice covers the hosted client readiness signal and gives no direct REST version header, package minimum, behavior after an update failure, or server-side rejection contract (raw lines 9–17). See [[stripe-checkout#Checkout Sessions vs Payment Intents (for Elements)|Checkout integration scopes]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[raw/stripe-js-custom-checkout-run-server-update-2026-11-07]] — November 2026 raw reference — Run server update.

- [[source-stripe-js-custom-checkout-session-object]] — November 2026 Stripe guide — The Session object.

- [[raw/stripe-js-custom-checkout-validate-elements-2026-11-07]] — November 2026 raw reference. Validate all mounted inputs without confirming, then check the separate Session canConfirm for required-input readiness.

## Integration Architecture

```
Server                           Client
──────                           ──────
POST /create-checkout-session    CheckoutElementsProvider
  → stripe.checkout.sessions       clientSecret (Promise)
    .create({                       adaptivePricing.allowed: true
      ui_mode: 'elements',        
      return_url: '...{CHECKOUT_SESSION_ID}',
      automatic_tax: {enabled:true},
    })                           useCheckout() hook
  ← { clientSecret }               checkout.confirm()
                                   checkout.canConfirm
GET /session-status              Complete.jsx
  → sessions.retrieve(id,          fetch /session-status
      {expand:['payment_intent']})  status: complete → success
  ← { status, payment_status,       status: open → remount
      payment_intent_id,
      payment_intent_status }
```

- [[source-github-stripe-js#March 2026 Dahlia Stripe.js Checkout initialization migration]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements and Form initialization and React providers.

- [[source-stripe-js-custom-checkout]] — November 2026 Stripe guide — Elements with the Checkout Sessions API.

### November 2026 Stripe.js Checkout Elements SDK initialization

For composed Checkout Elements, `stripe.initCheckoutElementsSdk(options?: object)` accepts a Checkout Session `clientSecret` or a promise that resolves to it. This is the hosted browser method for the Checkout Elements path. The React provider and exact package declarations above have their own scope. See the [[source-stripe-js-custom-checkout#Initialize the Checkout SDK and load actions|Checkout Sessions browser chapter]] for the separate Form initializer and subsequent actions (2026-11-07 initializer raw lines 5–16).

- `elementsOptions` controls appearance, fonts, the skeleton loader, saved-payment-method display and consent, and the address sync checkbox. The loader defaults to `auto`. When both Billing and Shipping Address Elements share an Elements instance, `syncAddressCheckbox` chooses the Element showing the sync option and defaults to `billing` (initializer raw lines 17–38).
- `savedPaymentMethod.enableRedisplay` controls redisplay of the customer's saved methods, while `enableSave` controls collection of consent to save a method. Both default to `auto` in the captured method and previously defaulted to `never` before Clover. See [[source-stripe-save-during-payment-elements#September 2025 Clover Stripe.js saved payment method defaults|the Clover saved-payment-method release note]] for the dated default change (initializer raw lines 25–30).
- `adaptivePricing.allowed` defaults to `false` and additional Adaptive Pricing setup is required. `defaultValues` can prefill billing and shipping addresses, email and phone in the Session and related Elements (initializer raw lines 39–85).

## Elements Used

| Element | Purpose |
| --- | --- |
| `PaymentElement` | Main payment form (40+ methods) |
| `BillingAddressElement` | Billing address collection |
| `ShippingAddressElement` | Shipping address collection |
| `CurrencySelectorElement` | Adaptive Pricing currency chooser |

- [[raw/stripe-js-custom-checkout-element-events-2026-11-07]] — November 2026 raw reference — Listen to Elements events.

- [[raw/stripe-js-custom-checkout-element-events-on-change-2026-11-07]] — November 2026 raw reference — Change event.

- [[raw/stripe-js-custom-checkout-element-events-on-escape-2026-11-07]] — November 2026 raw reference — Escape event.

- [[raw/stripe-js-custom-checkout-element-events-on-focus-2026-11-07]] — November 2026 raw reference — Focus event.

- [[raw/stripe-js-custom-checkout-element-events-on-loaderror-2026-11-07]] — November 2026 raw reference — LoadError event.

- [[raw/stripe-js-custom-checkout-element-events-on-loaderstart-2026-11-07]] — November 2026 raw reference — LoaderStart event.

- [[raw/stripe-js-custom-checkout-get-payment-element-2026-11-07]] — November 2026 raw reference — Get the Payment Element.

- [[raw/stripe-js-custom-checkout-get-shipping-address-element-2026-11-07]] — November 2026 raw reference — Get the Shipping Address Element.

## Key Imports

```js
// All from @stripe/react-stripe-js/checkout (NOT @stripe/react-stripe-js)
import { CheckoutElementsProvider } from "@stripe/react-stripe-js/checkout";
import {
  PaymentElement,
  BillingAddressElement,
  ShippingAddressElement,
  CurrencySelectorElement,
  useCheckout,
} from "@stripe/react-stripe-js/checkout";
```

## Session Status Handling

`/session-status` returns `payment_intent_id` and `payment_intent_status` (via `expand: ['payment_intent']`) in addition to `session.status` and `session.payment_status`.

- [[source-stripe-js-custom-checkout-confirm]] — November 2026 Stripe guide — Confirm the Checkout Session.

## Optional Features

| Feature | Server param | Client |
| --- | --- | --- |
| Tax | `automatic_tax: { enabled: true }` | `BillingAddressElement` |
| Billing address | `billing_address_collection: 'auto'` | `BillingAddressElement` |
| Shipping address | `shipping_address_collection.allowed_countries` | `ShippingAddressElement` |
| Adaptive Pricing | Dashboard setting | `adaptivePricing: { allowed: true }` + `CurrencySelectorElement` |
| Prefill email | `customer_email` or `customer` | Remove `updateEmail` if using `customer` |

- [[raw/stripe-js-custom-checkout-update-email-2026-11-07]] — November 2026 raw reference — Update the Customer's email address.

## Test Cards

| Scenario | Card |
| --- | --- |
| Success | `4242 4242 4242 4242` |
| 3DS required | `4000 0025 0000 3155` |
| Declined | `4000 0000 0000 9995` |

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page (Checkout Elements = ui_mode: 'elements')
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents comparison for Elements
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive

- [[raw/stripe-js-custom-checkout-custom-checkout-elements-2026-11-07]] — November 2026 raw reference — Use Elements with the Checkout Sessions API.

- [[raw/stripe-js-custom-checkout-element-events-on-focus-2026-11-07]] — November 2026 raw reference — Focus event.

- [[raw/stripe-js-custom-checkout-events-2026-11-07]] — November 2026 raw reference — Checkout events.

## Raw Sources

- [[raw/stripe-js-custom-checkout-init-2026-11-07|Stripe.js Checkout Elements SDK initialization (2026-11-07)]]
- [[raw/stripe-changelog-endive-2026-09-30-block-custom-checkout-confirmation-pending-updates-2026-11-07|September 2026 Endive Stripe.js Checkout canConfirm during updates]]
- [[stripe-checkout-elements-quickstart-2025]] — Full Checkout Elements quickstart: server setup, CheckoutElementsProvider, useCheckout hook, all 4 elements, return page, Adaptive Pricing, Stripe Tax, address collection, test cards
