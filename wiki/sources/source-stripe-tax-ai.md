---
title: "Stripe — Tax for AI"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/ai"
raw_files:
  - "stripe-tax-ai-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to set up Stripe Tax for AI services in supported countries. It distinguished product tax codes by delivery model and customer type and covered US taxability, EU VAT registration and cross-border business sales.

## Key takeaways and detail locators

- For cloud-only AI services, the guide listed `txcd_10105001` for personal use and `txcd_10105002` for business use. For cloud delivery combined with a downloadable component, it listed `txcd_10105003` for personal use and `txcd_10105004` for business use. (L19–24)
- The guide also identified business-use PaaS for platforms where customers build or deploy models and personal- or business-use SaaS for AI-powered applications. It recommended choosing the closest match to delivery and customer type. (L26–32)
- Setup covered registrations, automated filing, sales-volume threshold monitoring and product tax code assignment. Tax customizations could override default rules for services with special taxability requirements. (L34–38, L63–65)
- For US sales, the guide warned against the generic electronically supplied services code `txcd_10000000`. It could lead to incorrect calculations because state rules vary and many states distinguish personal from business use. (L44–46)
- The guide tied EU VAT to customer location. It directed businesses to domestic registration for sales within their EU country of establishment and One Stop Shop (OSS) for cross-border sales to other EU countries. For OSS, EU businesses were directed to select their home country and non-EU businesses could select any EU country. (L52–55)
- Cross-border AI sales to business customers outside the US often qualified for reverse charge. Applying it required collecting the customer’s tax ID. The guide linked separately to tax ID collection in Checkout and display on invoices. (L57–61)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-ai-2026-11-07|tax/ai · 2026-11-07]]
