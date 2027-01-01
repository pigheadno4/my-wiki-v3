---
title: "Stripe: Build a Checkout Page with Payment Intents API (Quickstart)"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/quickstart-payment-intents"
raw_files:
  - "stripe-payments-quickstart-payment-intents-2026-12-29.md"
  - "stripe-payments-quickstart-payment-intents-2026-11-07.md"
  - "stripe-payment-intents-quickstart-2025.md"
tags: [stripe, payment-intents, elements, react, useStripe, useElements, confirmPayment, stripe-tax, off-session]
---

## December 29, 2026 · Build an advanced integration with the Payment Intents API

Stripe’s web quickstart displays the Payment Element before creating a `PaymentIntent`. After form validation succeeds, the server creates the Intent and the browser uses its client secret to confirm payment.

- Calculate the order from catalog prices on the server, including tax if enabled. Match the amount, currency and any future-use setting between Elements and the Intent. Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it. Never send personal information with the public sample test key (L2134–2136, L2347–2349, L2413, L2425–2437).
- Use the return page for customer-facing status. Verify webhook signatures and fulfill after `payment_intent.succeeded`. Handle processing and failure separately. Include Stripe’s webhook addresses if the endpoint uses an IP allowlist (L2519–2533, L2759).

> [!warning] Contradiction
> The earlier wiki summary initializes Elements with an existing Intent’s `clientSecret`. Both 2026 captures supply the secret at confirmation in this deferred flow. The December Ruby Customer example also lists cards with `customer` but creates the new Intent with `customer_account`. The separate Node examples consistently use the corresponding owner for both operations (L68–114, L264–287, L2425–2437, L2497–2505).

On November 7, 2026, the development sample forwarded events with `stripe listen --forward-to` and listed no CLI minimum. On December 29, 2026, it requires Stripe CLI v1.51.0 or later and adds `--all-snapshot` for local forwarding. The production build command changes from `npm build` to `npm run build` (November L2158–2175, December L2156–2176). Both dates defer creation until validation succeeds and recommend verified webhooks for order actions (November L2480–2516, December L2497–2533).

Evidence — [[raw/stripe-payments-quickstart-payment-intents-2026-12-29|Build an advanced integration with the Payment Intents API, December 29]] · L2150–2181 for local webhook forwarding and production builds, L2345–2357 for server calculation and creation, L2491–2533 for confirmation and event handling, L2675–2741 for tax, receipts and saved cards.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/quickstart-payment-intents

The November 7, 2026 web quickstart showed how to display the Payment Element before creating a PaymentIntent, validate the submitted form, create the Intent on the server and confirm it in the browser. It included React, HTML and Next.js examples. Stripe recommended Checkout Sessions with the Payment Element for most integrations and linked separately to mobile and subscription guides (L7–21).

> [!warning] Contradiction
> The earlier quickstart summary initializes Elements with an existing Intent’s `clientSecret`. The November quickstart initializes Elements with the order details and supplies `clientSecret` only at confirmation. These are separate creation sequences (L13, L2408–2420, L2480–2488).

- **Order calculation.** The server looked up catalog prices, calculated the total including tax when enabled, and returned the amount and currency without creating an Intent. The PHP example selected calculation through the `action=calculate-order` query parameter on a POST request. The server used the same order for payment creation. Dynamic method selection depended on eligibility and preferences, with ordering influenced by amount, currency and customer location (L119–124, L633–639, L1572–1576, L2330–2340).
- **Elements and confirmation.** Initialize Elements with `mode: "payment"`, the server’s amount and currency, and `setupFutureUsage: "off_session"` when saving details. Match those values on the PaymentIntent, using `setup_future_usage` on the server. `elements.submit()` validated the form and collected wallet details. Validation errors stopped creation. After successful validation, the server endpoint or Next.js server action created the Intent. The browser passed `elements`, `clientSecret` and a `return_url` to `stripe.confirmPayment`. Authentication could use a 3D Secure modal or redirect. Immediate errors and creation failures allowed a retry (L1668–1697, L2330–2336, L2408–2420, L2480–2500).
- **Security and PCI.** The browser used a publishable key. The Next.js example kept the secret key in server-only code. The client secret exposed fields such as status, amount and currency while hiding metadata and customer information. Stripe.js and Elements sent payment details directly to Stripe without passing through the merchant’s server. PCI compliance remained a shared responsibility. The guide required loading Stripe.js from `js.stripe.com` and prohibited bundling or self-hosting the script (L1661–1662, L1803–1807, L2336, L2372, L2388–2404).
- **Return and fulfillment.** The browser examples read `payment_intent_client_secret` from the return URL and called `stripe.retrievePaymentIntent`. The Next.js example read the `payment_intent` ID and retrieved the Intent on the server. These lookups supported customer-facing status messages. For order actions, the guide recommended signature-verified webhooks for `payment_intent.succeeded`, `payment_intent.processing` and `payment_intent.payment_failed`, with fulfillment after success. Client callbacks could be missed or manipulated. Any endpoint IP allowlist needed Stripe’s webhook addresses (L1493–1508, L1637–1651, L1719–1727, L2504–2516, L2742).
- **Tax and receipts.** Stripe Tax required Dashboard activation. The calculation request body included `currency`, `customer_details` and `line_items`. The guide added `tax_amount_exclusive` to the subtotal and linked the calculation through `hooks[inputs][tax][calculation]` to record tax after success. It described `receipt_email` receipts for successful live payments and excluded sandbox delivery (L1741–1764, L1793–1802, L2658–2672, L2690–2692).
- **Saving and reusing cards.** The guide showed separate owners created before the Intent, a Customer identified by `customer` or a customer-configured Account identified by `customer_account`. With `setup_future_usage: "off_session"`, it described automatic attachment to the corresponding owner after success. Method support and regional reuse requirements mattered, including in Europe and India. The final recharge instructions named a Customer. Separate examples also used `customer_account` for both card lookup and a new Intent. Both examples supplied the saved PaymentMethod ID, `off_session: true` and `confirm: true`, and anticipated possible `authentication_required` errors (L70–116, L147–192, L2706–2724).
- **Sample limits.** The capture combined overlapping amount calculations and owner fields, and listed different Stripe SDK dependencies. It did not establish one runnable configuration or a universal API version. The guide prohibited sending personally identifiable information with the public sample test key and required the reader’s own test key for the Dashboard details link. Its test instructions established neither a completed transaction nor live eligibility (L119–124, L149–154, L1058–1066, L1819–1835, L1882–1891, L2136–2138, L2646–2652).

See [[stripe-payment-intents]].

- [[stripe]]

## Summary

Complete quickstart guide for building a checkout page using the Payment Intents API + React Elements. Covers server-side PaymentIntent creation (with Stripe Tax integration), client-side Elements wiring, payment confirmation, return page status handling, email receipts, and saving payment methods for future use.

## Key Takeaways

- **Payment Intents API** — `stripe.paymentIntents.create()` server-side; returns `client_secret`
- **Client package**: `@stripe/react-stripe-js` (NOT the `/checkout` subpackage)
- **`Elements` provider**: wraps routes; receives `clientSecret`, `appearance`, `loader: 'auto'`
- **`useStripe()` + `useElements()` hooks**: access Stripe and Elements in form components
- **`stripe.confirmPayment()`**: confirms payment; redirects for bank auth; immediate error for card declines
- **Return page**: `payment_intent_client_secret` URL param → `stripe.retrievePaymentIntent()` → status map
- **Webhook events**: `payment_intent.succeeded`, `payment_intent.processing`, `payment_intent.payment_failed`

## Integration Architecture

```
Server                           Client
──────                           ──────
POST /create-payment-intent      Elements provider
  stripe.paymentIntents.create()   clientSecret, appearance, loader
  → client_secret                
                                 useStripe() + useElements()
                                 stripe.confirmPayment({
                                   elements,
                                   confirmParams: {
                                     return_url,
                                     receipt_email
                                   }
                                 })

Return page                      
  payment_intent_client_secret   stripe.retrievePaymentIntent(cs)
  → paymentIntent.status           succeeded / processing /
                                   requires_payment_method
```

## Status Map (return page)

| Status | Message |
| --- | --- |
| `succeeded` | Payment succeeded |
| `processing` | Your payment is processing |
| `requires_payment_method` | Payment not successful, please try again |
| default | Something went wrong, please try again |

## Stripe Tax Integration

```js
// 1. Calculate tax
const taxCalculation = await stripe.tax.calculations.create({
  currency: 'usd',
  customer_details: { address: {...}, address_source: 'shipping' },
  line_items: [{ amount, reference }],
});

// 2. Use tax total as PaymentIntent amount
const amount = taxCalculation.amount_total;

// 3. Link to PaymentIntent
stripe.paymentIntents.create({
  amount,
  hooks: { inputs: { tax: { calculation: taxCalculation.id } } },
})
```

## Save Payment Method for Future Use

```js
// On PaymentIntent create
setup_future_usage: 'off_session'

// To charge later
stripe.paymentIntents.create({
  customer: customerId,
  payment_method: paymentMethods.data[0].id,
  off_session: true,
  confirm: true,
})
```

## Vs Checkout Elements (Sessions API)

| | Payment Intents API | Checkout Elements |
| --- | --- | --- |
| Server creates | `PaymentIntent` | `Checkout Session` |
| Client provider | `Elements` (`@stripe/react-stripe-js`) | `CheckoutElementsProvider` (`@stripe/react-stripe-js/checkout`) |
| Client hooks | `useStripe()` + `useElements()` | `useCheckout()` |
| Confirm method | `stripe.confirmPayment()` | `checkout.confirm()` |
| Return page param | `payment_intent_client_secret` | `session_id` |
| Built-in tax/shipping | Manual (Tax API) | Automatic (`automatic_tax`) |
| Effort | Most coding | Low coding |

## Related Pages

- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents comparison
- [[source-stripe-checkout-elements-quickstart]] — Checkout Elements (Sessions API) quickstart
- [[stripe-checkout]] — Stripe Checkout concept page

## Raw Sources

- [[raw/stripe-payments-quickstart-payment-intents-2026-12-29|December 29, 2026 · Build an advanced integration with the Payment Intents API]]

- [[raw/stripe-payments-quickstart-payment-intents-2026-11-07|payments/quickstart-payment-intents · 2026-11-07]]

- [[stripe-payment-intents-quickstart-2025]] — Full Payment Intents quickstart: server setup (Tax API, save future usage), client Elements wiring, confirmPayment, return page status, email receipts, off-session charging
