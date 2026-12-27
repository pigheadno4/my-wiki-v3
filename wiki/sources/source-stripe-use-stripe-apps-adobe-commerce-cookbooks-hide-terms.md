---
title: "Stripe — Hide payment method terms in the Adobe Commerce PaymentElement"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/hide-terms"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-hide-terms-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce cookbook showed how to use a custom Magento module to hide payment method terms beneath the PaymentElement. Its example targeted PayPal only.

## Key takeaways and detail locators

- The recipe registered `Vendor_StripeCustomizations` with Magento and configured `etc/module.xml` to load it after `StripeIntegration_Payments` (L13–L50).
- In `etc/di.xml`, it attached a plugin to `StripeIntegration\Payments\Helper\PaymentMethodOptions`. The plugin class implemented `afterGetPaymentElementTerms` in `Plugin/Helper/PaymentMethodOptions.php` (L52–L82).
- The example set `paypal` to `never` only when `isset($result['paypal'])` was true and returned the result without changing other payment methods (L82–L90).
- The recipe listed `auto`, `always` and `never` as possible values. It recommended against `auto` because the module used deferred intents (L86–L87).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-hide-terms-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/hide-terms · 2026-11-07]]
