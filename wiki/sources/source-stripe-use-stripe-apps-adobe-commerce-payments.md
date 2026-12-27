---
title: "Stripe — Payments, Billing, and Tax plugin for Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide described how merchants could accept online payments through the combined Stripe Payments, Billing, and Tax plugin for Adobe Commerce. It covered checkout choices, customer authentication, subscriptions and storefront translations.

## Key takeaways and detail locators

- After installing the module, merchants could configure their preferred checkout flow. Stripe recommended embedding the Payment Element and also offered a redirect to Stripe-hosted Checkout. Both flows were SAQ-A eligible. PCI compliance remained a shared responsibility of Stripe and the merchant and applied to any party processing, transmitting or storing credit card data. L9–L18
- Merchants could enable or disable individual payment methods in the Stripe Dashboard for either flow without upgrading the integration. Stripe selected and sorted methods for each session based on the customer’s device, shipping country, cart currency and contents. Logged-in customers saw saved methods first. L26–L30, L34–L36
- The guide described Payment Element appearance customization through a PHP plugin and listed payment methods by family. L32–L82
- The plugin supported 3D Secure 2 and was described as ready for Strong Customer Authentication (SCA). By default, customers saw 3D Secure only when their bank required it. Stripe automatically displayed the flow when SCA required it. Merchants could configure preferences in Radar rules and test authentication by switching the module to a sandbox and placing an order with a 3D Secure test card number. L84–L95
- Subscription options included customer-customizable catalog products, trials and initial fees. On failed subscription payments, Stripe Billing could notify customers and collect new payment details. Stripe also worked with card networks to update card numbers and expiration dates automatically. L97–L104
- Merchants configuring a locale or currency for the first time needed to flush the configuration cache. For translations, they could copy `en_US.csv` in `/app/code/StripeIntegration/Payments/i18n/`, name the copy for the locale selected in Adobe Commerce and translate the second string in each row. L106–L124

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-2026-11-07|use-stripe-apps/adobe-commerce/payments · 2026-11-07]]
