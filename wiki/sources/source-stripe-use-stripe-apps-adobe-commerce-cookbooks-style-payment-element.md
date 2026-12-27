---
title: "Stripe — Style the payment form at the checkout"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/style-payment-element"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-style-payment-element-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The Adobe Commerce cookbook captured on November 7, 2026 described how to customize the checkout Payment Element through a Magento module that overrides the Stripe Payments module’s Appearance API options.

## Key takeaways and detail locators

- The web Appearance API offered a base theme, theme-wide CSS variables and rules targeting individual elements inside the payment form’s iframe. L9–L17
- The recipe registered `Vendor_StripeCustomizations` with Magento in `registration.php` and declared `StripeIntegration_Payments` in the `etc/module.xml` sequence so the customization loaded after the Stripe module. `Vendor` stood for the developer’s chosen vendor name. L19–L57
- In `etc/di.xml`, the recipe attached a plugin to `StripeIntegration\Payments\Helper\InitParams`. Its `afterGetElementOptions` method modified the returned `appearance` options and returned the updated array. L59–L94, L113–L116
- The example set `colorPrimary` to `#FF5733` and `spacingUnit` to `4px`. Its `button` rule changed the background color and font size, and its `input` rule changed the border color. L95–L111
- To activate the customization, the recipe ran `php bin/magento module:enable Vendor_StripeCustomizations`, then `php bin/magento setup:upgrade`, `php bin/magento cache:clean` and `php bin/magento cache:flush` in that order. L118–L125

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-style-payment-element-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/style-payment-element · 2026-11-07]]
