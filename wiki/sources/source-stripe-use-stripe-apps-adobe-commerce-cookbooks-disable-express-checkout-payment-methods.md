---
title: "Stripe — Disable specific shipping methods in Express Checkout modals"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/disable-express-checkout-payment-methods"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce cookbook described a Magento module customization for excluding shipping methods from Express Checkout wallet modals. Despite the payment-method URL, the example filtered shipping rates (L1–L11, L83–L89).

## Key takeaways and detail locators

- Store pickup might require additional customer input, such as a pickup address. The cookbook explained that Express Checkout wallets did not support customizing the payment modal to collect that input (L9–L11).
- The example registered `Vendor_StripeCustomizations` with Magento, configured it to load after `StripeIntegration_Payments` and declared a plugin on `StripeIntegration\Payments\Model\Config` (L15–L65).
- The `afterGetShippingRatesForQuoteShippingAddress` interceptor used `array_filter` to retain rates whose `id` differed strictly from the example value `store_pickup` (L77–L89). The module enablement, setup upgrade and cache commands appeared at L94–L101.

> [!warning] Contradiction
> The directory tree omitted `etc/di.xml`, which the instructions later required. The plugin declaration and file path used `Plugin\Api\Response`, while the PHP namespace used `Plugin\Payments`. The cookbook left both discrepancies unresolved (L17–L26, L52–L65, L68–L72).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/disable-express-checkout-payment-methods · 2026-11-07]]
