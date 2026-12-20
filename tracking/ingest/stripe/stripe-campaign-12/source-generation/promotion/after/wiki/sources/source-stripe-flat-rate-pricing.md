---
title: "Stripe — Set Up Flat Rate Pricing"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-24
original_format: webpage
canonical_url: "https://docs.stripe.com/subscriptions/pricing-models/flat-rate-pricing"
raw_files:
  - "stripe-subscriptions-pricing-models-flat-rate-pricing-2026-11-07.md"
  - "stripe-flat-rate-pricing-2026.md"
tags: [stripe, subscriptions, flat-rate, pricing, products, prices]
---

## Summary

The May 12 and November 7, 2026 [[stripe]] guides describe flat-rate [[stripe-subscriptions|subscriptions]]. Model each service level as a Product and use separate recurring Prices for its billing intervals. In the example, the Basic Product has a 10 USD monthly Price and a 100 USD yearly Price. Both share its description on the customer's receipt and invoice.

## Dashboard Setup

Create a named Product in the Product catalog and optionally add a description. Add a recurring flat-rate Price for each offered interval and save the Product with its Prices.

> [!note] Product and Price edits
> Both flat-rate captures describe an edit cutoff at subscription creation within the Dashboard setup steps. The separate [[source-stripe-products-prices#Product and Price lifecycle|catalog management guide]] describes editing existing Products in the Dashboard or through the API. Its April and November editions list `metadata`, `nickname`, and `active` in the generic post-creation Price note. Both editions separately describe adding currencies to an existing Price in the Dashboard and illustrate updating `lookup_key` through the API. These documents leave a universal subscription-time edit cutoff unresolved. See [[source-stripe-products-prices#Update a Price API]] for the dated REST Price update contract and its omitted-field qualification.

## Key API Pattern

The following Node pattern follows the May examples. The November cURL examples use the same Product, recurring Price, and Subscription parameters.

```js
// Create the Product
stripe.products.create({ name: 'Basic' })

// Create the two recurring Prices for that Product
stripe.prices.create({ product: productId, unit_amount: 1000, currency: 'usd', recurring: { interval: 'month' } })
stripe.prices.create({ product: productId, unit_amount: 10000, currency: 'usd', recurring: { interval: 'year' } })

// Create a Subscription with the customer's selected Price
stripe.subscriptions.create({ customer: customerId, items: [{ price: priceId }] })
```

## Related Pages

- [[stripe-subscriptions]] — subscriptions concept
- [[source-stripe-recurring-pricing-models]] — pricing models overview
- [[source-stripe-products-prices]] — Product and Price lifecycle

## Raw Sources

- [[raw/stripe-subscriptions-pricing-models-flat-rate-pricing-2026-11-07|2026-11-07 flat-rate pricing guide]]
- [[raw/stripe-flat-rate-pricing-2026|2026-05-12 flat-rate pricing guide]] — includes the original illustration and Node examples
