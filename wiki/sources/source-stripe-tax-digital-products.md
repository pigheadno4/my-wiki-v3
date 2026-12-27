---
title: "Stripe — Tax for digital products"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/digital-products"
raw_files:
  - "stripe-tax-digital-products-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described Stripe Tax setup for digital product sales in supported countries. It distinguished product tax codes by delivery method, access rights, customer type and intended use, and covered in-person payments, US taxability, EU VAT registration and cross-border B2B reverse charges.

## Key takeaways and detail locators

- The guide covered account setup and registrations, sales threshold monitoring, product tax code assignment and filing through Stripe or its filing partners. It linked to the digital product catalog and described optional tax customizations for special rules or exemptions. (L13–17, L38–43, L78–80)
- For prewritten downloadable non-SaaS software, the examples used `txcd_10202000` for personal use and `txcd_10202003` for business use. For SaaS without buyer-specific customization, hosted access without downloading used `txcd_10103000` and `txcd_10103001` respectively. SaaS involving electronic transfer, such as an app download, used `txcd_10103100` and `txcd_10103101` respectively. (L25–30)
- Permanent, non-subscription downloads used `txcd_10401100` for audio and `txcd_10201000` for video games. Streaming subscriptions with access conditional on continued payment used `txcd_10401200` for audio and `txcd_10201004` for games. (L19, L31–36)
- Payment at a reader did not change the digital product’s place of receipt. The guide directed sellers to use the customer’s location, typically the billing address. Digital goods codes did not support `performance_location`. For carts combining digital products with in-person goods or services, it linked to separate eligibility and mixed-cart guidance. (L45–49)
- US state rules varied by delivery method, intended use and duration of access. The guide recommended the most specific matching code and warned against `txcd_10000000` for US sales because it could produce incorrect calculations. Some business customers might provide exemption certificates. (L53–63)
- The guide based EU VAT on customer location. It described domestic registration for sales within the seller’s EU country of establishment and One Stop Shop (OSS) registration for cross-border sales to customers in other EU countries. EU businesses were directed to select their home country for OSS. Businesses outside the EU could select any EU country. (L65–70)
- Cross-border digital sales to business customers outside the US often qualified for reverse charge. Applying it required collecting the customer’s tax ID. The guide linked separately to tax ID collection in Checkout and display on invoices. (L72–76)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-digital-products-2026-11-07|tax/digital-products · 2026-11-07]]
