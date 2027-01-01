---
title: "Dynamically Customize Shipping Options"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-20
canonical_url: https://docs.stripe.com/payments/checkout/custom-shipping-options
original_format: webpage
raw_files:
  - "stripe-payments-advanced-shipping-2026-11-07.md"
  - "stripe-checkout-dynamic-shipping-2025.md"
tags: [stripe, checkout-sessions, shipping, dynamic-shipping, server-side, runServerUpdate, beta, payment-intents]
---

## November 2026 · payments/advanced/shipping

The November 7, 2026 guide describes dynamic shipping for web Checkout Sessions using `ui_mode=elements` in payment mode. The merchant’s server validates the address, calculates shipping options and updates the Session. The browser uses `runServerUpdate` to refresh the available options. Server-only shipping updates disable the client-side `updateShippingAddress` method and wallets such as Apple Pay and Google Pay.

- **Shipping rules** (`### Use cases`). Merchants can validate delivery addresses against their own rules, show only available shipping methods and calculate rates based on the address or order total.
- **Compatibility** (`### Limitations`). Dynamic shipping is supported only in payment mode. Shipping rates are unavailable in subscription mode. Express Checkout Element is incompatible because wallets such as Apple Pay and Google Pay collect addresses directly and bypass the server-only flow. Setting `permissions.update_shipping_details=server_only` automatically disables these wallets.
- **Session creation** (`## Configure update permissions for the Checkout Session [Server-side]`). Set `shipping_address_collection.allowed_countries` to the shipping destinations and pass `permissions.update_shipping_details=server_only` when creating the Session. This disables the client-side `updateShippingAddress` method and enables the server to update the address and shipping options. The example uses `ui_mode=elements` and `mode=payment`.
- **Server endpoint** (`## Customize shipping options [Server-side]`). Retrieve the Session using the submitted ID, validate the shipping details and calculate options from the address and Session line items. The examples send `checkout_session_id` and `shipping_details`, although the numbered instructions call the ID `checkoutSessionId`.
- **Incomplete Ruby example** (`## Customize shipping options [Server-side]`, `#### Ruby`). Both `validate_shipping_details` and `calculate_shipping_options` raise `NotImplementedError` as supplied. Implement both helpers to complete the intended flow. Its success branch updates `collected_information.shipping_details` and `shipping_options` together. Its error branches cover unsupported addresses and unavailable shipping options.
- **Browser updates** (`## Request server updates [Client-side]`). The HTML and React examples check for a complete address before wrapping the asynchronous server request in `runServerUpdate`. The guide states that a successful request updates the client Session with the new options. Display errors and let the customer edit the address when an update fails.
- **React SDK example** (`## Update the client SDK [Client-side]` and `## Request server updates [Client-side]`, `#### React`). The installation command specifies `@stripe/react-stripe-js@^5.0.0` and `@stripe/stripe-js@^8.0.0`. The example uses `useCheckoutElements()`.

> [!warning] Incomplete React example
> The sample checks the fetch response without parsing its JSON, returns an undefined `result` and renders `AddressElement` while importing `ShippingAddressElement`. These inconsistencies prevent the sample from demonstrating the documented update flow as written.

- **Payment Intents** (`#### Payment Intents API` under `### Limitations`). Merchants using Payment Intents must manually update shipping options and adjust the payment amount for the selected option or create a new PaymentIntent with the adjusted amount.
- **Sandbox verification** (`## Test the integration`). Use sandbox keys in an environment that mirrors production. Test varied and invalid addresses, verify that the Session update response contains both shipping details and options, check browser updates and error messages, and simulate server failures.

> [!info] Earlier evidence
> The sections below retain the 2026-04-21 guide and its original scope. The November update above comes from [a separate URL](https://docs.stripe.com/payments/advanced/shipping).

## Summary

The April 21, 2026 full guide documents a beta Checkout Sessions `ui_mode: 'elements'` path for address-based server updates to shipping details and options. Its merchant-owned validation and calculation can produce region-specific or order-total-based rates. The November 7 capture at this canonical URL is a 14-line variant index linking Full page and Embedded form; it provides no current implementation contract for either linked body.

## Key Constraints

- **April 21 Elements example: payment mode only** — its guide says this dynamic shipping path is unavailable in subscription mode; November's linked variant bodies are uncaptured.
- **April 21 beta example**: initializes Stripe.js with `betas: ['custom_checkout_server_updates_1']`; the November index does not establish whether either linked variant needs that header.
- **April 21 React sample**: suggests `@stripe/react-stripe-js@^5.0.0` and `@stripe/stripe-js@^8.0.0`; these are dated sample versions, not a verified November requirement.
- **Payment Intents alternative in the April guide**: manually update shipping options and modify the existing PaymentIntent amount after selection, or create a new PaymentIntent with adjusted amounts. The guide does not provide a Checkout Session shipping update for that API path.

## April 21 Elements setup

The following Session and client examples are dated to the full April capture. The server owns shipping validation, rate calculation, and the Session update; the client submits completed address details and refreshes local Session state after a successful server update. That update does not complete an order or prove payment success.

### Session Creation

```js
stripe.checkout.sessions.create({
  ui_mode: 'elements',
  permissions: { update_shipping_details: 'server_only' }, // disables client-side updateShippingAddress
  shipping_address_collection: { allowed_countries: ['US'] },
  mode: 'payment',
  // ...
});
```

`server_only` disables the client-side `updateShippingAddress` method and enables server-side updates.

### Client Beta Flag

```js
// HTML+JS
const stripe = Stripe('PK', { betas: ['custom_checkout_server_updates_1'] });

// React
const stripe = loadStripe('PK', { betas: ['custom_checkout_server_updates_1'] });
```

## Server Endpoint Pattern

```
POST /calculate-shipping-options
Body: { checkout_session_id, shipping_details }

1. Retrieve session: stripe.checkout.sessions.retrieve(id)
2. Validate shipping_details (custom business logic)
3. Calculate shipping_options (custom business logic)
4. Update session:
   stripe.checkout.sessions.update(id, {
     collected_information: { shipping_details },
     shipping_options: [...],
   })

Response: { type: 'object', value: { succeeded: true } }
       or: { type: 'error', message: '...' }
```

## Client `runServerUpdate` Pattern

```js
// HTML+JS
await checkout.runServerUpdate(() => updateShippingOptions(addressValue));

// React
const { runServerUpdate } = checkoutState.checkout;
await runServerUpdate(() => updateShippingOptions(aeValue.value));
```

`runServerUpdate` wraps the server call and refreshes the local Session shipping state after a successful server update. The April Ruby endpoint leaves validation and calculation as `NotImplementedError` placeholders. Its React example checks `response.type` without parsing the response and returns an undefined `result`; the vanilla JS example interpolates address fields into `innerHTML`. Repair and review the sample before implementation rather than copying those fragments as verified production code.

## Use Cases

| Use case | Description |
| --- | --- |
| Address validation | Block shipping to unsupported addresses; show custom error |
| Region-based options | Show overnight only for domestic, exclude international options |
| Dynamic rate calculation | Calculate fee based on address (distance, zone, weight) |
| Order-total-based rates | Calculate from the order total or Checkout Session line items; for example, free shipping over 100 USD |

## Related Pages

- [[stripe]] — Stripe company route.
- [[source-stripe-checkout-custom-shipping-options]] — separate April 20, 2026 Embedded Checkout `onShippingDetailsChange` path; that callback is deprecated in Stripe.js 9.14.0 and is distinct from this April 21 Elements `runServerUpdate` example.
- [[source-stripe-charge-shipping]] — basic static shipping rates
- [[stripe-checkout]] — Checkout concept page

## Raw Sources
- [[raw/stripe-payments-advanced-shipping-2026-11-07|payments/advanced/shipping · 2026-11-07]]

- [[raw/stripe-checkout-dynamic-shipping-2025|2026-04-21 full dynamic shipping guide]] — dated Elements beta, payment-mode, server_only and runServerUpdate example

## Related raw API references

- [[raw/stripe-payments-checkout-dynamic-updates-2026-11-07|payments/checkout/dynamic-updates · 2026-11-07]]

- [[raw/stripe-payments-checkout-custom-shipping-options-2026-11-07|2026-11-07 shipping-options variant index]] — navigation-only capture linking Full page (`ui=full-page`) and Embedded form (`ui=checkout-form`); no linked body was captured and neither path's API behavior is inferred.
