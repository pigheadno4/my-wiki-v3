---
title: "Stripe — Add additional metadata to Adobe Commerce payments"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/add-additional-metadata"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-add-additional-metadata-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce Payments cookbook described how developers could extend the Stripe module to send additional metadata to Stripe with each payment (L5–L9).

## Key takeaways and detail locators

- A payment in the Stripe Dashboard might already show the Magento order number and the version of the module used to collect the payment (L9).
- The example registered `Vendor_StripeCustomizations` with Magento and configured it to load after `StripeIntegration_Payments`. The setup version `1.0.0` belonged to the example customization module (L11–L48).
- In `etc/di.xml`, the example registered `ConfigPlugin` against `StripeIntegration\Payments\Model\Config`. Its `afterGetMetadata` interceptor extended the existing result array with two illustrative key-value pairs and a `Customer Group` value drawn from the order’s customer group ID, then returned the array (L50–L98).
- The activation sequence enabled the customization module, ran `setup:upgrade`, then ran `cache:clean` and `cache:flush`. The cookbook reported no execution results (L100–L107).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-add-additional-metadata-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/add-additional-metadata · 2026-11-07]]
