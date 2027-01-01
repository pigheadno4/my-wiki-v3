---
title: "Stripe Checkout: Charge for Shipping"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-shipping-rates-object-2026-11-07.md"
  - "stripe-api-shipping-rates-update-2026-11-07.md"
  - "stripe-checkout-charge-shipping-2025.md"
tags: [stripe, checkout, shipping, shipping-rates, delivery-estimate, tax, checkout-sessions]
---

## Summary

How to create shipping rates and charge customers for shipping in Stripe Checkout. Covers the ShippingRate API, inline `shipping_rate_data`, delivery estimates, shipping tax, and post-payment fulfillment — for both hosted and embedded Checkout modes.

## Key Takeaways

- **ShippingRate API**: `stripe.shippingRates.create()` with `type: 'fixed_amount'`, `display_name`, `fixed_amount`, and optional `delivery_estimate`
- **Fixed amount only**: shipping rates apply to the entire order — cannot adjust per item count
- **Immutable amounts**: once a currency+amount is set on a shipping rate, it cannot be updated — must archive and create a new one

- [[source-stripe-checkout-shipping#November 2026 Shipping Rate Update API]] — The November Update API parameter and metadata-only example leave amount changes unresolved.

- **2 ways to attach**: pre-created shipping rate ID, or inline `shipping_rate_data` within `shipping_options` on the Checkout Session
- **Payment mode only**: `shipping_options` only supported in `mode: 'payment'` Checkout Sessions
- **Pre-selection**: first option in `shipping_options` array is pre-selected for the customer
- **Dynamic shipping rates** (preview): can update rates based on customer address or order value via `custom-shipping-options`

- [[raw/stripe-api-shipping-rates-create-2026-11-07]] — Create Shipping Rate API reference next to the guide’s reusable rate workflow.

- [[raw/stripe-api-shipping-rates-list-2026-11-07]] — List Shipping Rates using the documented active, currency and creation filters.

- [[raw/stripe-api-shipping-rates-retrieve-2026-11-07]] — Retrieve a Shipping Rate by Shipping Rate ID.

- [[source-stripe-api-checkout-sessions-create#August 2022 Checkout shipping rates parameter migration]] — 2022-08-01 reference. August 2022 Create Checkout Session shipping_rates to shipping_options migration.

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

- [[source-stripe-api-checkout-sessions-object#March 2025 Basil Checkout shipping details migration]] — 2025-03-31.basil reference. Checkout Session shipping_details migration to collected_information.

## November 2026 Shipping Rate Object

The [November 7 object reference](https://docs.stripe.com/api/shipping_rates/object) defines `active` as availability for new purchases, defaulting to `true`. The nullable `display_name` and `delivery_estimate` are intended for display on [[stripe-checkout|Checkout Sessions]]. The returned `fixed_amount` object is nullable in the schema and must be present when `type=fixed_amount`, the only documented type (raw lines 37–50 and 68–72).

`tax_behavior` is nullable and lists `inclusive`, `exclusive` and `unspecified`. The separate `tax_code` is nullable and expandable, and the reference identifies `txcd_92010001` as the Shipping code. The test-mode Ground shipping fixture shows `fixed_amount.amount=500`, `fixed_amount.currency=usd`, `tax_behavior=unspecified` and `tax_code=null` (raw lines 9–27 and 58–66). The linked [delivery estimate](https://docs.stripe.com/api/shipping_rates/object.md?query=delivery_estimate) and [fixed amount](https://docs.stripe.com/api/shipping_rates/object.md?query=fixed_amount) query views locate nested schemas (raw lines 43–50). The object reference supplies no archive-operation or Checkout-mode contract.

## November 2026 Shipping Rate Update API

The [November 7 Update reference](https://docs.stripe.com/api/shipping_rates/update) documents `POST /v1/shipping_rates/{id}` and returns the modified rate on success. `active` controls availability for new purchases and is described as defaulting to `true`. Empty metadata values clear a key or the whole map, depending on which field is empty. The API recommends `tax_behavior` when calculating taxes and lists `exclusive`, `inclusive` and `unspecified` (Update raw lines 49–72).

> [!warning] Fixed amount update scope
> The Update reference labels `fixed_amount` optional and says it must be present if `type=fixed_amount` (Update raw lines 57–58). Its `2026-10-28.endive` secret-key example sends metadata alone. The test response retains `fixed_amount.amount=500` and `fixed_amount.currency=usd` (Update raw lines 9–47). The example leaves the conditional requiredness and support for an amount change unresolved.
> The April Checkout guide says an amount already set for a currency cannot be changed and that a rate can only be updated to include new currencies. Its Dashboard instructions say to archive and recreate the rate. These are the dated guide's update and Dashboard scopes ([[raw/stripe-checkout-charge-shipping-2025|April Checkout guide]], raw lines 29–40 and 385–396).

The [fixed amount query](https://docs.stripe.com/api/shipping_rates/update.md?query=fixed_amount) navigates to the nested Update schema.

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page
- [[raw/stripe-checkout-collect-addresses-2025|Collect physical addresses]] — Collect billing and shipping addresses (prerequisite)
- [[source-stripe-how-checkout-works]] — How Checkout works: features, lifecycle, address collection
- [[source-stripe-checkout-custom-shipping-options]] — Dynamic shipping: address-based rate calculation, onShippingDetailsChange callback, embedded only

- [[raw/stripe-api-shipping-rates-2026-11-07]] — Shipping Rates API family and operation map.

## Raw Sources

- [[raw/stripe-api-shipping-rates-object-2026-11-07|Shipping Rate object API, captured 2026-11-07]]
- [[raw/stripe-api-shipping-rates-update-2026-11-07|Update a shipping rate API, captured 2026-11-07]]
- [[stripe-checkout-charge-shipping-2025]] — Charge for shipping: ShippingRate API, shipping_options, delivery estimates, shipping tax (txcd_92010001), post-payment fulfillment, hosted + embedded modes (3 CDN images)

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-during-payment-charge-shipping-2026-11-07|payments/during-payment/charge-shipping · 2026-11-07]]
  - Full page `?ui=full-page` (uncollected)
  - Embedded form `?ui=checkout-form` (uncollected)
