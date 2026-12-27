---
title: "Stripe — Enable manual capture in Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/enable-manual-capture"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce cookbook described how developers could extend the Stripe Payments helper’s list of payment methods eligible for separate authorization and capture without upgrading the Stripe module.

## Key takeaways and detail locators

- The payment method must already support manual capture. In the application settings, the merchant could set its `Payment Action` to **Authorize Only** (L7–L11).
- The example registered a custom Magento module that loaded after `StripeIntegration_Payments`. Its plugin intercepted `getPaymentMethodsThatCanCaptureManually` and appended another eligible payment method code to the returned list (L15–L48, L52–L63, L67–L85).
- Enabling the customization still required Magento’s `setup:upgrade` command, followed by cleaning and flushing the cache. This was separate from upgrading the Stripe module (L11, L88–L95).

> [!warning] Contradiction
> The `di.xml` example referenced `Vendor\StripeCustomizations\Plugin\Helper\PaymentMethodPlugin`, but the PHP example declared `PaymentMethodPlugin` in `Vendor\Module\Plugin`. The cookbook did not resolve the namespace mismatch (L57–L62, L72–L76).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/enable-manual-capture · 2026-11-07]]
