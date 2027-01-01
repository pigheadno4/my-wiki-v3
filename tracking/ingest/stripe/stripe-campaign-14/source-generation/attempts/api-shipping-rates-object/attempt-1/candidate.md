---
title: "Stripe Checkout: Charge for Shipping"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-shipping-rates-object-2026-11-07.md"
  - "stripe-checkout-charge-shipping-2025.md"
tags: [stripe, checkout, shipping, shipping-rates, delivery-estimate, tax, checkout-sessions]
---

## Summary

How to create shipping rates and charge customers for shipping in Stripe Checkout. Covers the ShippingRate API, inline `shipping_rate_data`, delivery estimates, shipping tax, and post-payment fulfillment — for both hosted and embedded Checkout modes.

## Key Takeaways

- **ShippingRate API**: `stripe.shippingRates.create()` with `type: 'fixed_amount'`, `display_name`, `fixed_amount`, and optional `delivery_estimate`
- **Fixed amount only**: shipping rates apply to the entire order — cannot adjust per item count
- **Immutable amounts**: once a currency+amount is set on a shipping rate, it cannot be updated — must archive and create a new one
- **2 ways to attach**: pre-created shipping rate ID, or inline `shipping_rate_data` within `shipping_options` on the Checkout Session
- **Payment mode only**: `shipping_options` only supported in `mode: 'payment'` Checkout Sessions
- **Pre-selection**: first option in `shipping_options` array is pre-selected for the customer
- **Dynamic shipping rates** (preview): can update rates based on customer address or order value via `custom-shipping-options`

## Delivery Estimate

Configurable via `delivery_estimate.minimum` and `delivery_estimate.maximum` with `unit` (`hour`, `day`, `business_day`) and `value`. Examples:
- "1 business day" → min & max both `{ unit: 'business_day', value: 1 }`
- "At least 2 business days" → min `{ unit: 'business_day', value: 2 }`, max `null`
- "3 to 7 days" → min `{ unit: 'day', value: 3 }`, max `{ unit: 'day', value: 7 }`
- Mixed units supported: "4 hours to 2 business days"

## Shipping Tax

- Set `tax_code` and `tax_behavior` on the shipping rate to enable Stripe Tax for shipping
- Recommended: `tax_code: 'txcd_92010001'` (Shipping) — Stripe determines taxability per state/country
- Use `txcd_00000000` (Nontaxable) to explicitly skip shipping tax
- `tax_behavior: 'exclusive'` is common in the US
- Requires `automatic_tax: { enabled: true }` on the Checkout Session

## Post-Payment Fulfillment

- Shipping amount available at `shipping_cost.amount_total` on the Checkout Session
- Selected shipping rate ID at `shipping_cost.shipping_rate`
- Access via `checkout.session.completed` webhook handler

### November 2026 Shipping Rate Object

The [November 7 object reference](https://docs.stripe.com/api/shipping_rates/object) defines `active` as availability for new purchases, defaulting to `true`. The nullable `display_name` and `delivery_estimate` are intended for display on [[stripe-checkout|Checkout Sessions]]. The returned `fixed_amount` object is nullable in the schema and must be present when `type=fixed_amount`, the only documented type (raw lines 37–50 and 68–72).

`tax_behavior` is nullable and lists `inclusive`, `exclusive` and `unspecified`. The separate `tax_code` is nullable and expandable, and the reference identifies `txcd_92010001` as the Shipping code. The test-mode Ground shipping fixture shows `fixed_amount.amount=500`, `fixed_amount.currency=usd`, `tax_behavior=unspecified` and `tax_code=null` (raw lines 9–27 and 58–66). The linked [delivery estimate](https://docs.stripe.com/api/shipping_rates/object.md?query=delivery_estimate) and [fixed amount](https://docs.stripe.com/api/shipping_rates/object.md?query=fixed_amount) query views locate nested schemas (raw lines 43–50). The object reference supplies no archive-operation or Checkout-mode contract.

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page
- [[source-stripe-checkout-collect-addresses-2025]] — Collect billing and shipping addresses (prerequisite)
- [[source-stripe-how-checkout-works]] — How Checkout works: features, lifecycle, address collection
- [[source-stripe-checkout-custom-shipping-options]] — Dynamic shipping: address-based rate calculation, onShippingDetailsChange callback, embedded only

## Raw Sources

- [[raw/stripe-api-shipping-rates-object-2026-11-07|Shipping Rate object API, captured 2026-11-07]]
- [[stripe-checkout-charge-shipping-2025]] — Charge for shipping: ShippingRate API, shipping_options, delivery estimates, shipping tax (txcd_92010001), post-payment fulfillment, hosted + embedded modes (3 CDN images)
