---
title: "Charge for Shipping"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/charge-shipping"
raw_files:
  - "stripe-payments-advanced-charge-shipping-2026-12-29.md"
  - "stripe-payments-advanced-charge-shipping-2026-11-07.md"
  - "stripe-payments-mobile-charge-shipping-2026-11-07.md"
  - "stripe-charge-shipping-2025.md"
tags: [stripe, shipping, shipping-rates, checkout-sessions, payment-intents, stripe-tax, elements]
---

## December 29, 2026 · Charge for shipping

The `Payment Intents API` has no built-in shipping rate calculation or definition. Stripe recommends implementing this functionality yourself or using Checkout.

- Before creating a shipping rate, learn how to collect billing and shipping addresses. If you use a third-party application with Stripe, consult that service’s documentation to adjust its shipping rate. (L9–13)
- In a custom integration, determine shipping costs using criteria relevant to your business, such as destination, weight or distance. Include shipping in the product price or order total so the customer pays one amount. (L17–22)
- Use Stripe Elements to collect payment information, display the shipping-inclusive total at checkout and process the payment on your server when the customer submits their information. (L23–25)

On November 7, 2026, the base URL listed links to the `Checkout Sessions API` and `Payment Intents API` variants without either implementation guide (L9–14). On December 29, 2026, it directly described the `Payment Intents API` limitation, the custom shipping-inclusive payment flow, address collection preparation and third-party guidance (L9–25). Checkout remains an alternative, but the December capture does not include its implementation or establish a change in API support.

Evidence — [[raw/stripe-payments-advanced-charge-shipping-2026-12-29|Charge for shipping, December 29]] · L9–13 for address collection and third-party applications, L15–17 for the Payment Intents limitation and alternatives, L21–25 for the custom Elements flow.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/mobile/charge-shipping

The November 7, 2026 mobile guide said Stripe Elements lacked built-in shipping rate calculation and definition. Stripe recommended implementing that functionality yourself or using Checkout. The guide described the Payment Element flow without specifying a mobile SDK or payment API.

- For a custom implementation, the merchant could determine shipping costs using criteria such as destination, weight or distance and include shipping in the product price or order total so the customer paid a single amount. (L11–16)
- The guide directed merchants to collect payment information through the Payment Element, display the shipping-inclusive total at checkout and process the payment on the server when the customer submitted their information. (L17–19)
- The guide linked to Checkout as an alternative without describing its implementation. (L9)

See [[stripe-inapp-payments]].

- [[stripe]]

## Summary

The 2026-04-21 guide covers two distinct API paths. Its Checkout Sessions embedded-components variant uses the `ShippingRate` API and Session `shipping_options`; its Payment Intents elements variant has no built-in shipping-rate calculation or definition, so it describes calculating the shipping-inclusive total yourself or using Checkout. The 2026-11-07 capture at this URL is a variant index only.

> See also [[source-stripe-checkout-shipping]] for deeper Checkout Sessions shipping coverage.

## Payment Intents: No Built-In Shipping-Rate Calculation

The older Payment Intents variant says the API does not calculate or define shipping rates out of the box. Stripe presents two options:

1. Build it yourself: add shipping cost to the product total, display in checkout UI, process as a single amount
2. Use Checkout Sessions for its built-in shipping-rate features

## Checkout Sessions: Key Facts

- **Fixed-rate example** — the older guide's ShippingRate values are fixed for the entire order and do not scale with item count; its separate dynamic shipping-update route was explicitly a preview feature
- **`shipping_options` in the dated guide** — supported on Checkout Sessions in payment mode, not subscription or setup modes
- **Shipping rate IDs**: `shr_...`; created via API or Dashboard
- **Cannot update amount** of a set currency — must archive + create new rate

- [[source-stripe-checkout-shipping#November 2026 Shipping Rate Update API]] — The November Update API parameter and metadata-only example leave amount changes unresolved.

- Pass rates via `shipping_options[].shipping_rate` (pre-created ID) or `shipping_options[].shipping_rate_data` (inline)

## Checkout Sessions Embedded-Components: Client-Side Shipping Option Selection

```js
// Get shipping options from session
const options = actions.getSession().shippingOptions;

// When customer selects
actions.updateShippingOption(option.id);
```

React: use `useCheckout()` → `{ shippingOptions, updateShippingOption, shipping }` from `checkoutState.checkout`.

## Post-Payment: Retrieve Shipping Cost

```js
// In checkout.session.completed webhook handler
const selectedRate = await stripe.shippingRates.retrieve(session.shipping_cost.shipping_rate);
const shippingTotal = session.shipping_cost.amount_total;
```

## Delivery Estimate Units

`hour`, `day`, `business_day` — can mix min/max of different units. Set `maximum: null` for "at least N" open-ended estimates.

## Shipping Tax

```js
shipping_rate_data: {
  tax_behavior: 'exclusive',
  tax_code: 'txcd_92010001', // Shipping tax code
}
// With automatic_tax: { enabled: true } on the session
```

Use `txcd_00000000` (Nontaxable) to explicitly exclude shipping from tax.

## 2026-11-07 Variant Index

The later base-URL capture links Checkout Sessions (`payment-ui=embedded-components`) and Payment Intents (`payment-ui=elements`) variants. It does not include either body; their current detailed behavior and eligibility are unverified here. The difference from the older combined capture is a navigation change, not evidence that either path was removed.

## Related raw API references

- [[raw/stripe-payments-advanced-charge-shipping-2026-11-07|2026-11-07 variant index]] — navigation to the two API-specific pages only.

## Related Pages

- [[source-stripe-checkout-shipping]] — deeper shipping coverage for Checkout Sessions
- [[source-stripe-checkout-dynamic-shipping]] — dynamic server-side shipping (beta): address validation, region-based options, runServerUpdate pattern
- [[stripe-checkout]] — Checkout concept page
- [[stripe-payment-intents]] — Payment Intents (no built-in shipping-rate calculation or definition)

## Raw Sources

- [[raw/stripe-payments-advanced-charge-shipping-2026-12-29|December 29, 2026 · Charge for shipping]]

- [[raw/stripe-payments-advanced-charge-shipping-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-payments-mobile-charge-shipping-2026-11-07|payments/mobile/charge-shipping · 2026-11-07]]

- [[raw/stripe-charge-shipping-2025|2026-04-21 combined guide]] — verbatim Checkout Sessions and Payment Intents variants
