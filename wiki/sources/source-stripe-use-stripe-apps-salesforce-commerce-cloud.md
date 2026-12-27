---
title: "Stripe — App for Salesforce B2C Commerce Cloud"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud"
raw_files:
  - "stripe-use-stripe-apps-salesforce-commerce-cloud-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 overview described the Stripe cartridge for collecting payments through Salesforce B2C Commerce Cloud (Demandware) storefronts. It covered payment capture, checkout workflows, optional order updates and configuration across multiple storefronts.

## Key takeaways and detail locators

- The cartridge supported automatic capture, manual single capture, manual multi-capture and refunds. It mapped the Payment Intents API and payment events to Salesforce Commerce Cloud objects. Merchants could integrate the supplied mapping and automation to update payment information and order statuses after order creation. L11–L13
- The integration used deferred PaymentIntents with server-side confirmation. Automatic support applied to payment methods compatible with both dynamic payment methods and deferred PaymentIntents. L14
- Bank transfers required a dedicated checkout workflow. Merchants could offer them alone or alongside existing deferred dynamic payment methods. L15
- Customers could select saved payment methods in the Payment Element using Customer Sessions. The checkout template also supported faster checkout from the product catalog, cart and mini-cart. L12, L16
- A single Commerce Cloud instance could manage multiple storefronts. Each storefront could use its own Stripe account, API keys and payment methods, or all storefronts could share one Stripe configuration. L17
- The overview directed SiteGenesis integrators to separate documentation on Salesforce’s website and linked to a component overview, installation and configuration instructions, and a user guide. L21–L27

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-commerce-cloud-2026-11-07|use-stripe-apps/salesforce-commerce-cloud · 2026-11-07]]
