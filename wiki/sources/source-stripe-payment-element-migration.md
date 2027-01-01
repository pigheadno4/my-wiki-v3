---
title: "Stripe: Migrate to the Payment Element (Payment Intents API)"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-element/migration-ct"
raw_files:
  - "stripe-payments-payment-element-migration-ct-2026-12-29.md"
  - "stripe-payments-payment-element-migration-ct-2026-11-07.md"
  - "stripe-payment-element-migration-2025.md"
  - "stripe-confirmation-tokens-migration-2025.md"
tags: [stripe, payment-element, card-element, migration, payment-intents, setup-intents, elements, confirmPayment, elements-submit, confirmation-tokens]
---

## December 29, 2026 · Migrate to Confirmation Tokens

For server-side PaymentIntent confirmation, replace `stripe.createPaymentMethod()` with `stripe.createConfirmationToken()` in the browser. Handle immediate creation errors before sending `confirmationToken.id` to the server, which passes it as `confirmation_token` at confirmation.

- Pass PaymentMethod parameters through `params.payment_method_data`. The server can omit `shipping` and `return_url` already supplied on the token. Direct confirmation parameters on a PaymentIntent or SetupIntent override corresponding token properties.
- If client/server consistency checks conflict with `setup_future_usage` or `capture_method` settings that depend on the customer's payment method, omit those settings from Elements initialization and the Intent's top level. Set them per method under `payment_method_options`.

On November 7, 2026, both server examples returned `intent.client_secret` under `client_secret` (L105–107, L133–135). On December 29, 2026, both used `clientSecret` for the same value (L105–107, L133–135). The conditional PaymentIntent example switched from JavaScript (November 7, L155–169) to cURL (December 29, L155–163), retaining off-session setup for cards and iDEAL and manual capture only for cards. The token handoff, error handling and confirmation rules stayed the same (both captures, L68–82, L121–153).

Evidence — [[raw/stripe-payments-payment-element-migration-ct-2026-12-29|Migrate to Confirmation Tokens, December 29]] · L13–17, L44–82 for browser token creation and submission, L86–90, L121–145 for server confirmation and precedence, L147–163 for conditional settings.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/payment-element/migration-ct

The November 7, 2026 web Payment Element guide described migrating from client-created PaymentMethods to ConfirmationTokens for server-side PaymentIntent confirmation. It also explained parameter precedence and conditional payment method settings for PaymentIntents and SetupIntents.

- The browser called `stripe.createConfirmationToken()` with Elements and supplied PaymentMethod parameters through `params.payment_method_data`. It could also supply `shipping` and `return_url`. After handling immediate errors, it sent the token ID in the JSON request body. (L13–17, L44–82)
- The server example created a PaymentIntent with `confirm: true` and passed the token ID as `confirmation_token`. Shipping and return URL already supplied on the token did not need to be repeated. The example described `automatic_payment_methods` as enabled by default only for the then-latest API version, which it did not identify. (L86–90, L121–136)
- For both PaymentIntents and SetupIntents, parameters supplied directly at confirmation took precedence over corresponding token properties, including `shipping`. (L145)
- ConfirmationToken validation checked consistency between client and server settings. If that validation conflicted with setting `setup_future_usage` or `capture_method` according to the customer's chosen payment method, the guide advised omitting those settings from Elements initialization and the Intent's top level. Each applicable setting belonged under the corresponding method in the Intent's `payment_method_options`. (L147–153)
- The PaymentIntent example set `setup_future_usage` to `off_session` for both cards and iDEAL and set `capture_method` to `manual` only for cards. (L155–169)

- [[stripe]]

## Summary

Migration guide from Card Element to Payment Element using the Payment Intents API. Covers both PaymentIntent (one-time) and SetupIntent (future payments) paths. Key changes: Elements options now required, `elements.submit()` before confirm, new confirm methods.

## Key Takeaways

- **LLM instruction**: Use Checkout Sessions API over Payment Intents for most integrations; migrate to Payment Element with Checkout Sessions if you need subscriptions, tax, discounts, shipping, or currency conversion
- **Two migration paths**: PaymentIntent (one-time payments) + SetupIntent (future payments)
- **3 main code changes**: (1) add options to `stripe.elements()`, (2) replace CardElement with PaymentElement, (3) replace confirm method
- **New required step**: `await elements.submit()` before confirm — validates form + collects wallet data
- **Unsupported**: BLIK, ACSS; `customer_balance` needs server-side intent creation

## PaymentIntent Migration Steps

### 1. Update Elements instance

```javascript
// Before
const elements = stripe.elements();

// After
const elements = stripe.elements({
  mode: 'payment',
  currency: 'usd',
  amount: 1099,
  setup_future_usage: 'off_session',  // optional
});
```

### 2. Replace CardElement with PaymentElement

```jsx
// Before: <CardElement />
// After:
<PaymentElement />
```

### 3. Update submit handler

```javascript
// Before: stripe.confirmCardPayment(clientSecret, {...})

// After:
const { error: submitError } = await elements.submit();  // NEW — required first
if (submitError) { handleError(submitError); return; }

const { client_secret: clientSecret } = await fetch('/create-intent', ...).then(r => r.json());

const { error } = await stripe.confirmPayment({
  elements,
  clientSecret,
  confirmParams: { return_url: 'https://example.com/complete' },
  // redirect: 'if_required'  // optional: only redirect for redirect-based PMs
});
```

### 4. Update PaymentIntent creation

```javascript
stripe.paymentIntents.create({
  amount: 1099,
  currency: 'usd',
  automatic_payment_methods: { enabled: true },
})
```

## SetupIntent Migration Steps

Same pattern but:
- `mode: 'setup'` (no `amount` needed)
- `stripe.confirmSetup()` instead of `stripe.confirmPayment()`
- `stripe.confirmCardSetup()` → `stripe.confirmSetup()`

## 11 Elements Options

| Option | Required | Notes |
| --- | --- | --- |
| `mode` | Yes | `payment` / `setup` / `subscription` |
| `currency` | Yes | Currency string |
| `amount` | For payment/subscription | Shown in Apple Pay, Google Pay, BNPL UIs |
| `setupFutureUsage` | No | `off_session` or `on_session` |
| `captureMethod` | No | `automatic` / `automatic_async` / `manual` |
| `onBehalfOf` | No | Connect only |
| `paymentMethodTypes` | No | Omit to use Dashboard-managed PMs |
| `paymentMethodConfiguration` | No | Specific PM configuration ID |
| `paymentMethodCreation` | No | `manual` — enables `stripe.createPaymentMethod` from Elements |
| `paymentMethodOptions.us_bank_account` | No | Verification method |
| `paymentMethodOptions.card.installments` | No | Card installment UI (requires explicit `paymentMethodTypes`) |

> **Important**: Elements options must match PaymentIntent params exactly — mismatches cause errors.

## CVC Recollection

For subsequent charges requiring CVC verification:

```javascript
// Use cardCvc Element + confirmCardPayment (not confirmPayment)
await stripe.confirmCardPayment(clientSecret, {
  payment_method: 'pm_...',
  payment_method_options: { card: { cvc: cardCvcElement } }
});
```

Configure Radar rules to block payments when CVC verification fails.

## Webhook Events

| Event | Action |
| --- | --- |
| `payment_intent.succeeded` | Fulfill order |
| `payment_intent.processing` | Send "pending" confirmation; fulfill digital goods |
| `payment_intent.payment_failed` | Offer customer another attempt |

## ConfirmationToken Migration

`ConfirmationToken` is a superset of `PaymentMethod` — includes `shipping`, `mandate_data`, `return_url`, and enables future Stripe features.

**Client change**:

```javascript
// Before: stripe.createPaymentMethod({ elements })
// After:
const { error, confirmationToken } = await stripe.createConfirmationToken({
  elements,
  params: {
    payment_method_data: { billing_details: { name: '...' } },
    shipping: { name: '...', address: {...} },
    return_url: 'https://example.com/complete',
  }
});
// → send confirmationToken.id to server
```

**Server change**: pass `confirmation_token: req.body.confirmationTokenId` to `paymentIntents.create()` instead of `payment_method`.

**Conditional `setup_future_usage`/`capture_method`**: don't set at Elements level or PI top-level — use `payment_method_options.{method}.setup_future_usage` per payment method.

## Related Pages

- [[stripe-elements]] — Stripe Elements concept page
- [[source-stripe-payment-element-vs-card-element]] — Card Element vs Payment Element comparison
- [[source-stripe-payment-intents-quickstart]] — Payment Intents quickstart

## Raw Sources

- [[raw/stripe-payments-payment-element-migration-ct-2026-12-29|December 29, 2026 · Migrate to Confirmation Tokens]]

- [[raw/stripe-payments-payment-element-migration-ct-2026-11-07|payments/payment-element/migration-ct · 2026-11-07]]

- [[stripe-payment-element-migration-2025]] — Full migration: PaymentIntent + SetupIntent paths, 11 Elements options, submit handler pattern, CVC recollection, comprehensive test tables
- [[stripe-confirmation-tokens-migration-2025]] — ConfirmationToken migration: createConfirmationToken vs createPaymentMethod, confirmation_token param on PaymentIntent, per-PM setup_future_usage pattern

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-payment-element-migration-2026-11-07|payments/payment-element/migration · 2026-11-07]] — Payment Element migration with the Payment Intents API for one-time payments (PaymentIntent) and future payments (SetupIntent).
  - PaymentIntent migration `?integration-path=one-time` (uncollected)
  - SetupIntent migration `?integration-path=future` (uncollected)
