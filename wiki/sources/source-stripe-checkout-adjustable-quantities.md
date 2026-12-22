---
title: "Make Line Item Quantities Adjustable"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/adjustable-quantity"
raw_files:
  - "stripe-payments-advanced-adjustable-quantity-2026-11-07.md"
  - "stripe-changelog-clover-2026-01-28-line-items-adjustable-quantity-2026-11-07.md"
  - "stripe-checkout-adjustable-quantities-2025.md"
tags: [stripe, checkout-sessions, line-items, adjustable-quantity, updateLineItemQuantity, fulfillment]
---

## November 2026 · payments/advanced/adjustable-quantity

The November 7, 2026 advanced Checkout Sessions guide explains how merchants enable adjustable quantities on existing line items, accept customer changes through Checkout Elements, and retrieve finalized quantities after payment for order reconciliation. This integration excludes other line item updates, including adding new items.

- **Server configuration** (`Enable adjustable quantities [Server-side]`). Set `line_items[].adjustable_quantity.enabled=true` when creating the Checkout Session. The example uses `mode=payment` and `ui_mode=elements`. The default minimum is 0 and the default maximum is 99. Both bounds are configurable, with a maximum of up to 999999. Checkout prevents customers from removing the last remaining item.
- **Client updates** (`Update line item quantities [Client-side]`, `HTML + JS`, `React`). Pass the Session line item ID and the new quantity to `updateLineItemQuantity({lineItem, quantity})`. The JavaScript example obtains the action through `loadActions()` after initializing `stripe.initCheckoutElementsSdk`. The React example uses `useCheckoutElements()`. Both illustrate initialization error handling without demonstrating how to handle a failed quantity update.
- **Order reconciliation** (`Handle completed transactions [Server-side]`). After payment completes, the server can retrieve finalized line items and quantities. Removed items disappear from the response. The Ruby example suggests using `checkout_session.metadata` and `price.metadata` to match internal order and item IDs.
- **Webhook example** (`Ruby`). The handler verifies the webhook signature and returns HTTP 400 for invalid payloads or signatures. On `checkout.session.completed`, it requests line items with `limit: 100` and calls an unimplemented `fulfill_order` function. The example does not demonstrate pagination, idempotency or a payment-status check for delayed methods.
- **Payment Intents alternative** (`Payment Intents API`). Merchants using this API must track line item changes manually and modify the payment amount or create a new PaymentIntent with adjusted amounts.

> [!info] Earlier evidence
> The sections below retain the 2026-04-21 guide and its original scope. The November update above comes from [a separate URL](https://docs.stripe.com/payments/advanced/adjustable-quantity).

## Summary

The full 2026-04-21 guide describes quantity adjustment for Checkout Session line items. Its server and client examples use the Checkout Elements path (`ui_mode: "elements"`). The 2026-11-07 capture at this URL is only a variant index for Full page and Embedded form; it does not contain either variant body or renew the April API, bounds, or lifecycle details. The April integration changes quantities, not the set of line items.

## Session Setup (2026-04-21 Elements example)

Set `line_items[].adjustable_quantity.enabled: true` while creating the Checkout Session on the server. The captured Node example uses `mode: "payment"`, `ui_mode: "elements"`, and a `return_url`:

```js
stripe.checkout.sessions.create({
  line_items: [{
    price_data: { /* currency, product_data, unit_amount */ },
    quantity: 1,
    adjustable_quantity: {
      enabled: true,
      minimum: 0,   // default: 0
      maximum: 100, // example override; default: 99; allowed up to 999999
    },
  }],
  mode: "payment",
  ui_mode: "elements",
  return_url: "{{RETURN_URL}}",
});
```

The April guide says the default minimum is 0 and maximum is 99; `adjustable_quantity.maximum` may be set up to 999999. Checkout prevents removal of the last remaining item. Adding a new line item is outside this quantity-only integration. See old raw lines 14-49.

## Client Quantity Update (2026-04-21 Elements example)

The April HTML/JS example initializes `stripe.initCheckoutElementsSdk({ clientSecret })`, calls `loadActions()`, takes a line-item ID and current quantity from the loaded Session's `lineItems`, and calls `actions.updateLineItemQuantity({ lineItem, quantity })` on interaction. Its React example uses `useCheckout` and `checkoutState.checkout.updateLineItemQuantity`. These calls are shown for that captured Elements/custom Checkout route; the November variant index does not establish them for both linked UI variants. See old raw lines 51-110.

```js
actions.updateLineItemQuantity({ lineItem: lineItemId, quantity: newQty });
// React example: checkoutState.checkout.updateLineItemQuantity({ lineItem: props.lineItem, quantity: props.quantity + 1 });
```

The `lineItem` argument is the Checkout Session line-item ID, not a Product or Price ID.

- [[raw/stripe-js-custom-checkout-update-line-item-quantity-2026-11-07]] — November 2026 raw reference — Update line item quantities.

## Payment Intents Boundary (2026-04-21)

The guide separately says Payment Intents API integrations must track line-item changes themselves and modify the payment amount or create a new PaymentIntent with adjusted amounts. This is distinct from `updateLineItemQuantity` on the Checkout Session client path. See old raw lines 8-12.

## Post-Payment Reconciliation (2026-04-21)

After payment completes, the guide says to request finalized line items and quantities. A removed item is absent from the line-items response. Its Node `checkout.session.completed` webhook example calls `stripe.checkout.sessions.listLineItems(session.id, { limit: 100 }, ...)`; the suggested `checkout_session.metadata` and `price.metadata` map those items to an internal order. The example's `fulfillOrder` is an unfinished TODO that throws, so the snippet illustrates reconciliation plumbing rather than successful fulfillment of an order. It does not establish any observed payment outcome. See old raw lines 113-181.

## January 2026 Clover LineItem adjustable quantity readback

The January 28, 2026 Clover changelog adds `adjustable_quantity` to LineItem readback for Checkout Sessions, Payment Links, and Quotes. The property reports whether the customer can adjust the quantity through the required Boolean `enabled` field. Optional integer `minimum` and `maximum` fields report the configured selectable bounds.

The REST change table adds the property to `LineItem`. The impact statement includes returned LineItem objects in API responses and event payloads for the three named APIs, without conditioning that field on completed payment. It leaves event types, list inclusion mechanics and numeric defaults unspecified. The REST upgrade instruction pins `Stripe-Version: 2026-01-28.clover`. The April guide above covers a separate Checkout setup and post-payment reconciliation workflow.

See [[source-stripe-api-checkout-sessions-object#Detail locators|Checkout Session object field locators]], [[source-stripe-payment-links#Retrieve the full list of line items|Payment Link line-item retrieval]], [[source-stripe-api-quotes-line-items-list#Overview|Quote line-item listing]], and [[source-stripe-api-changelog#Named release families and preview companions|API changelog version navigation]].

## November Variant Index

The 2026-11-07 root capture gives a short purpose sentence and links to `?ui=full-page` and `?ui=checkout-form` versions. Neither linked body is pinned here. Their current setup, controls, bounds, and payment lifecycle remain unresolved from this capture.

## Related Pages

- [[stripe]] — Stripe company route.
- [[stripe-checkout]] — Checkout concept and reciprocal dated quantity scope.
- [[source-stripe-how-checkout-works]] — broader Checkout overview.
- [[source-stripe-checkout-dynamic-amounts]] — separately scoped dynamic amount updates.

## Related raw API references

- [[raw/stripe-payments-checkout-adjustable-quantity-2026-11-07|2026-11-07 adjustable-quantity variant index]] — navigation only; links to Full page and Embedded form variants without their bodies.

## Raw Sources
- [[raw/stripe-payments-advanced-adjustable-quantity-2026-11-07|payments/advanced/adjustable-quantity · 2026-11-07]]

- [[raw/stripe-changelog-clover-2026-01-28-line-items-adjustable-quantity-2026-11-07|January 2026 Clover adjustable quantity LineItem response changelog]]
- [[raw/stripe-checkout-adjustable-quantities-2025|2026-04-21 full adjustable-quantity guide]] — dated factual evidence for the Elements example and reconciliation pattern.
