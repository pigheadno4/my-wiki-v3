---
title: "Stripe — Add external payment methods to the Adobe Commerce payment form"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/external-payment-methods"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-external-payment-methods-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 Adobe Commerce cookbook described how to customize Magento’s Stripe Payments module to display external payment methods in the Payment Element and redirect customers to an external provider for payment collection. It covered display and redirection only, without establishing current availability or addressing deprecation.

## Key takeaways and detail locators

- When the customer clicked **Place Order**, Magento redirected them to the URL specified for the external method. The transaction took place entirely outside Stripe. Stripe had no information about its amount, currency or status, displayed no payment in the Dashboard and collected no payment fees (L9–L15).
- Without separate reconciliation, the Magento order remained in **Pending Payment** with no payment status details. The merchant needed to implement reconciliation using guidance from the external provider’s support team. Stripe supplied no reconciliation instructions (L11–L13).
- The recipe registered `Vendor_StripeCustomizations` and configured it to load after `StripeIntegration_Payments`. It attached a plugin to the Stripe payment method helper. The module structure, registration and dependency configuration appear at L17–L69. Enablement, setup upgrade and cache commands appear at L96–L103.
- The `afterGetExternalPaymentMethods` example appended a method code and redirect URL to the result array. It calculated the URL’s `amount` query parameter as `$quote->getGrandTotal() * 100`. This was an example calculation, with no currency-specific conversion guidance (L71–L94).
- The example left a namespace mismatch unresolved. `di.xml` referenced `Vendor\StripeCustomizations\Plugin\Helper\PaymentMethodPlugin`, while the PHP class declared the namespace `Vendor\Module\Plugin` (L64, L71–L78).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-external-payment-methods-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/external-payment-methods · 2026-11-07]]
