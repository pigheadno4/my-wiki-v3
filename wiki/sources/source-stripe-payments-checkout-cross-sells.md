---
title: "Stripe — Cross-sells in Checkout"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/cross-sells"
raw_files:
  - "stripe-payments-checkout-cross-sells-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 guide explains how merchants configure complementary products in the Dashboard so customers can optionally add them to eligible Checkout Sessions.

## Key takeaways and detail locators

- The cross-sell product must have exactly one active Price, with neither metered billing nor a custom amount. Archived Prices do not affect eligibility. The currency must match the other prices in the Session. (L14–15)
- A recurring cross-sell requires subscription mode and a matching recurring interval. When using subscription upsells, merchants can offer only non-recurring cross-sells. (L16–17)
- Automatic taxes require specified tax behavior, either on the Price or through the Dashboard default. Managed Payments requires an eligible product. The guide links to separate eligibility criteria. (L18–19)
- On the original product’s Dashboard details page, select the complementary product in **Cross-sells to**. Checkout offers it in all eligible Sessions. (L24–26)
- Customers can add the product, remove it and see the option to add it again. As of November 7, 2026, the quantity was fixed at one when added. (L30–32)
- Adding a cross-sell updates the Session’s `line_items`. When using the `checkout.session.completed` webhook for fulfillment, retrieve the Session’s line items to account for the addition. (L34–36)
- Removing the cross-sell configuration from the product details page stops the offer in new Sessions. The guide does not specify the effect on existing Sessions. (L38–40)

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-cross-sells-2026-11-07|payments/checkout/cross-sells · 2026-11-07]]
