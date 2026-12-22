---
title: "Stripe Checkout: Set Up Future Payments"
type: source
date_ingested: 2026-04-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/save-and-reuse?payment-ui=embedded-page"
raw_files:
  - "stripe-payments-checkout-save-and-reuse-variant-51e01a55c8-2026-11-07.md"
  - "stripe-checkout-save-and-reuse-2025.md"
tags: [stripe, checkout, setup-mode, setup-intents, payment-methods, save-payment, off-session, recurring]
date_updated: 2026-12-21
---

## November 2026 · payments/checkout/save-and-reuse?payment-ui=embedded-page

The November 7, 2026 guide for `payment-ui=embedded-page` shows how to save payment details through a setup-mode Checkout Session, mount the full embedded page in JavaScript or React, and attempt a later off-session payment with a separate PaymentIntent.

- Create the Session on the server with `mode=setup` and `ui_mode=embedded_page`. Passing an existing `customer` automatically attaches the new payment method. Return the Session’s `client_secret` to the browser for mounting. The Ruby example uses USD, and Checkout considers currency and restrictions when selecting payment methods dynamically. (L32–70)
- The HTML example loads Endive Stripe.js, initializes it with a publishable key, passes `fetchClientSecret` to `stripe.createEmbeddedCheckoutPage()` and calls `checkout.mount('#checkout')`. In React, call `loadStripe` outside render and pass its promise and the `fetchClientSecret` options to `EmbeddedCheckoutProvider` around `EmbeddedCheckout`. Avoid nesting Checkout’s iframe inside another iframe because some methods require redirects. (L76–174)
- For a custom return page, include `{CHECKOUT_SESSION_ID}` in `return_url`. The server can retrieve the Session using the substituted ID or read it from `checkout.session.completed`. Webhooks cover customers who close the tab before returning. The `success_url` field appears in a test webhook example marked API version `2019-03-14`. (L36, L182–196, L198–229)
- Retrieve the Session’s `setup_intent` to obtain its `payment_method` ID, or expand the SetupIntent during synchronous Session retrieval. If the Session was created without an existing Customer, attach the PaymentMethod to a Customer before charging it. (L196, L232–247)
- For the later charge, create a PaymentIntent on the server with the Customer and PaymentMethod IDs, `off_session=true` and `confirm=true`. The absent customer cannot authenticate. If a payment partner requests authentication, Stripe requests an exemption using prior on-session information. The attempt can fail if the exemption conditions are unmet. (L249–262)
- The guide describes a failed attempt returning HTTP 402 with PaymentIntent status `requires_payment_method`, called `requires_source` before API version `2019-02-11`. Notify the customer to return and choose another method. The recovery example creates a new embedded Session with `mode=payment` and line items. (L264–276)

> [!warning] Contradiction
> The earlier summary states that every setup Session requires `currency`. The November embedded guide shows `currency` in the example and explains dynamic method selection without establishing a universal requirement. The Checkout concept records the Create reference’s requirement when `allowed_payment_method_types` is unset. (L56–70)

- [[stripe]]

## Summary

Guide for using Checkout's setup mode to save payment details for future use. Covers the full flow from session creation through SetupIntent retrieval to off-session charging, for both hosted and embedded modes.

## Key Takeaways

- **Setup mode**: `mode: 'setup'` — saves payment method without charging; uses Setup Intents API
- **`currency` required** in setup mode (needed for Dynamic payment methods selection)
- **Optionally pass `customer`** to auto-attach the payment method to an existing customer
- **Full flow**: session create → customer completes → retrieve session → get `setup_intent` ID → retrieve SetupIntent → get `payment_method` → attach to Customer → charge later
- **Two retrieval methods**: async (`checkout.session.completed` webhook, recommended) or sync (session ID from `success_url`/`return_url`)
- **Expand tip**: expand SetupIntent in session retrieve call to avoid 2 API calls
- **Off-session charge**: `paymentIntents.create({ off_session: true, confirm: true })` — on 402 failure → redirect customer to new Checkout session

## Integration Flow

```
1. stripe.checkout.sessions.create({ mode: 'setup', currency: 'usd', customer: '...' })
2. Customer completes → checkout.session.completed event fires
3. Get setup_intent from session object
4. stripe.setupIntents.retrieve(setup_intent_id) → payment_method ID
   (or expand in step 3 to save one API call)
5. stripe.paymentMethods.attach(pm_id, { customer: cus_id })   ← if no customer in step 1
6. Later: stripe.paymentIntents.create({
     customer, payment_method, off_session: true, confirm: true
   })
7. On 402 failure: redirect customer to new Checkout session
```

## Checkout Session Payload (Setup Mode)

Key fields in `checkout.session.completed`:
- `mode: "setup"`
- `setup_intent: "seti_..."` — ID to retrieve the SetupIntent
- No `payment_intent` or `subscription`

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page (3 modes: payment, subscription, setup)
- [[source-stripe-checkout-build-subscriptions]] — Subscription integration (for recurring charges after save)

## Raw Sources

- [[raw/stripe-payments-checkout-save-and-reuse-variant-51e01a55c8-2026-11-07|payments/checkout/save-and-reuse?payment-ui=embedded-page · 2026-11-07]]

- [[stripe-checkout-save-and-reuse-2025]] — Setup mode: session creation, webhook vs sync retrieval, SetupIntent retrieval, off-session charging, 402 failure handling, hosted + embedded variants

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal. The full embedded page was collected separately and is cited under Raw Sources.

- [[raw/stripe-payments-checkout-save-and-reuse-2026-11-07|payments/checkout/save-and-reuse · 2026-11-07]]
  - Full hosted page `?payment-ui=stripe-hosted` (uncollected)
  - Full embedded page `?payment-ui=embedded-page` (collected separately)
  - Embedded form `?payment-ui=checkout-form` (uncollected)
