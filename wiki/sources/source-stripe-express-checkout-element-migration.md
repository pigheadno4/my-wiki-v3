---
title: "Migrate to the Express Checkout Element"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/express-checkout-element/migration"
raw_files:
  - "stripe-elements-express-checkout-element-migration-2026-12-29.md"
  - "stripe-elements-express-checkout-element-migration-2026-11-07.md"
  - "stripe-stripe-js-elements-payment-request-button-2026-11-07.md"
  - "stripe-express-checkout-element-migration-2025.md"
tags: [stripe, elements, express-checkout, payment-request-button, migration, apple-pay, google-pay, paypal, payment-intents]
---

## December 29, 2026 · Migrate to the express checkout element

Developers can replace the Payment Request Button Element with the Express Checkout Element while keeping the Payment Intents API. Stripe recommends Checkout Sessions and directs integrations using Charges with tokens to migrate to either Checkout Sessions or Payment Intents before proceeding.

- Enable at least one payment method. Stripe enables cards and other common methods by default. Pass `mode: 'payment'`, amount and currency to Elements. Currency and method restrictions affect which buttons customers see. Express Checkout can display multiple buttons and adds PayPal, Amazon Pay and Klarna to the earlier Apple Pay, Google Pay and Link options (lines 9–28).
- React Stripe.js users should update to the latest package. Replace the old `paymentRequest` object and `canMakePayment()` check with Express Checkout options. After mounting, optionally inspect `paymentMethods` in `availablepaymentmethodschange` to see which buttons appear (lines 89–207, 364–416).
- If saving card details during payment, move `setup_future_usage` from confirmation to Elements initialization and set the same value on the server-created `PaymentIntent`. Methods that cannot be saved during payment remain available for other uses if enabled but are hidden during future payment setup (lines 209–257).
- On `confirm`, the examples call `elements.submit()`, stop on submission errors, fetch the new `PaymentIntent` client secret and call `stripe.confirmPayment` with that secret and the Elements instance. Stripe attempts required authentication and normally redirects to `return_url`. With `redirect: 'if_required'`, handle successful redirect and non-redirect confirmations separately (lines 422–500, 536–594).
- Keep listening for payment events on the server for fulfillment, confirmations and delayed or failed payments. A client callback alone is insufficient (lines 596–598).

On November 7, 2026, the page named the Payment Request Button migration and linked separate Checkout Sessions and Payment Intents variants without describing either implementation (lines 5–14). On December 29, 2026, it retained that migration goal and supplied the Payment Intents implementation, with a separate link to the recommended Checkout Sessions path (lines 5–28, 89–95, 422–430). The earlier wiki summary of the April 21 guide required Charges-with-tokens users to move to Payment Intents first. December explicitly permits either API (lines 13–14) and specifies matching client and server `setup_future_usage` values and the exclusion of methods that cannot be saved during payment (lines 209–213, 249–257). The November index cannot establish when these instructions changed or whether either API became the default.

Evidence — [[raw/stripe-elements-express-checkout-element-migration-2026-12-29|Migrate to the express checkout element, December 29]] · December 29, 2026, lines 9–28 for API choice and payment method eligibility, 30–207 for HTML + JS and React migration, 209–257 for saving details, 259–420 for styling, availability and Apple Pay merchant tokens, 422–594 for confirmation and 596–598 for server events.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · stripe-js/elements/payment-request-button

The November 7, 2026 Payment Request Button index marked its guidance for collecting payment and address information from Apple Pay, Google Pay, or Link customers as deprecated and directed readers to the Express Checkout Element.

- **Deprecation warning.** Stripe identified the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md) and [migration guide](https://docs.stripe.com/elements/express-checkout-element/migration.md) as the successors. This notice gave no runtime removal date or version cutoff (lines 5–12).
- The index linked separate [HTML + JS](https://docs.stripe.com/stripe-js/elements/payment-request-button.md?client=html) and [React](https://docs.stripe.com/stripe-js/elements/payment-request-button.md?client=react) variants. These selectors identified client implementations, distinct from the migration guide’s API choices. Neither client variant’s body was captured (lines 14–19).

- [[stripe]]

## Summary

The guide captured on 2026-04-21 describes migration from the **Payment Request Button Element** (PRB) to the **Express Checkout Element** (ECE) using the Payment Intents API. The migration simplifies the integration significantly — the `paymentRequest` object and `canMakePayment()` availability check are eliminated; ECE handles availability internally.

> **Prerequisite**: If your existing integration uses the Charges API with tokens, you must first migrate to the Payment Intents API before following this guide.

## What Changes

| Area | Payment Request Button | Express Checkout Element |
| --- | --- | --- |
| Elements init | `stripe.elements()` (no options) | `stripe.elements({ mode, amount, currency })` |
| Availability check | `paymentRequest.canMakePayment()` required | Not needed — ECE handles internally |
| Element creation | `stripe.paymentRequest({...})` + `elements.create('paymentRequestButton', { paymentRequest })` | `elements.create('expressCheckout', { emailRequired, ... })` |
| `setup_future_usage` | Passed at confirm time via `confirmCardPayment` | Moved to Elements instance options |
| Confirmation | `stripe.confirmCardPayment(clientSecret, { payment_method: ev.paymentMethod.id })` | `stripe.confirmPayment({ elements, clientSecret, confirmParams: { return_url } })` |
| Styling | `style.paymentRequestButton.type/theme/height` | `buttonType`, `buttonTheme`, `buttonHeight` + Appearance API `borderRadius` |
| React component | `PaymentRequestButtonElement` + `useStripe` + `paymentRequest` state + `useEffect` | `ExpressCheckoutElement` with `onConfirm` prop — no state management needed |

## Migration Steps

### 1. Update Elements Instance

```js
// Before
const elements = stripe.elements();

// After
const elements = stripe.elements({ mode: 'payment', amount: 1099, currency: 'usd' });
```

### 2. Update PaymentIntent Creation (Server)

```js
const paymentIntent = await stripe.paymentIntents.create({
  amount: 1099,
  currency: 'usd',
  automatic_payment_methods: { enabled: true }, // The 2026-04-21 guide said this was optional on its latest API version.
});
```

### 3. Replace Element Creation

```js
// Before: complex setup with paymentRequest object
const paymentRequest = stripe.paymentRequest({ country, currency, total, requestPayerName, requestPayerEmail });
const prb = elements.create('paymentRequestButton', { paymentRequest });
paymentRequest.canMakePayment().then(result => { if (result) prb.mount('#...'); });

// After: simple
const ece = elements.create('expressCheckout', { emailRequired: true });
ece.mount('#express-checkout-element');
```

### 4. Replace Confirmation

```js
// Before
paymentRequest.on('paymentmethod', function(ev) {
  stripe.confirmCardPayment(clientSecret, { payment_method: ev.paymentMethod.id }, { handleActions: false })
    .then(/* manual requires_action handling */);
});

// After
ece.on('confirm', async (event) => {
  const { error } = await stripe.confirmPayment({
    elements,
    clientSecret,
    confirmParams: { return_url: 'https://example.com/order/complete' },
  });
});
```

`stripe.confirmPayment` uses the Elements instance (not a PaymentMethod ID) and automatically handles 3DS/redirects.

### 5. Update Styling

```js
// Before
elements.create('paymentRequestButton', {
  paymentRequest,
  style: { paymentRequestButton: { type: 'book', theme: 'dark', height: '55px' } }
});

// After
const elements = stripe.elements({ mode: 'payment', amount: 1099, currency: 'usd',
  appearance: { variables: { borderRadius: '4px' } }
});
elements.create('expressCheckout', {
  buttonType: { googlePay: 'book', applePay: 'book', paypal: 'buynow' },
  buttonTheme: { applePay: 'black' },
  buttonHeight: 55
});
```

### 6. Optional: Apple Pay Merchant Tokens (MPAN)

ECE supports merchant tokens (MPANs) — recommended over device tokens for MIT (recurring, deferred, auto-reload). Works across devices and survives device loss/theft.

## Webhook Events to Handle

| Event | Description | Action |
| --- | --- | --- |
| `payment_intent.succeeded` | Payment completed | Send order confirmation, fulfill |
| `payment_intent.processing` | Payment initiated but pending (bank debit) | Send pending confirmation; fulfill digital goods early if appropriate |
| `payment_intent.payment_failed` | Payment failed | Offer customer another payment attempt |

Always listen server-side — don't rely on client callbacks (customer may close browser).

## 2026-11-07 Variant Index

The later capture at this canonical URL is a navigation index. It links a Checkout Sessions API variant (`payment-ui=embedded-components`) and a Payment Intents API variant (`payment-ui=elements`). Their bodies were not captured for this update, so this index does not verify the earlier Payment Intents steps, a current API default, or migration behavior for Checkout Sessions. The absence of the earlier full guide from the index is not evidence that its flow was deprecated.

## Related raw API references

- [[raw/stripe-elements-express-checkout-element-migration-2026-11-07|2026-11-07 variant index]] — navigation to the two API variants only.

- [[raw/stripe-js-appendix-payment-item-object-2026-11-07]] — November 2026 raw reference — The PaymentItem object.

- [[raw/stripe-js-appendix-shipping-option-2026-11-07]] — November 2026 raw reference — The ShippingOption object.

## Related Pages

- [[stripe-express-checkout-element]] — concept page
- [[source-stripe-express-checkout-element]] — ECE overview/reference
- [[source-stripe-express-checkout-element-accept-payment]] — full integration guide

## Raw Sources

- [[raw/stripe-elements-express-checkout-element-migration-2026-12-29|December 29, 2026 · Migrate to the express checkout element]]

- [[raw/stripe-elements-express-checkout-element-migration-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-stripe-js-elements-payment-request-button-2026-11-07|stripe-js/elements/payment-request-button · 2026-11-07]] — Variant links provide navigation only. Missing implementations remain unverified.
  - HTML + JS `?client=html` (uncollected)
  - React `?client=react` (uncollected)

- [[raw/stripe-express-checkout-element-migration-2025|2026-04-21 Payment Intents migration guide]] — verbatim historical guide
