---
title: "Stripe — Tax for Shopify"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/shopify"
raw_files:
  - "stripe-use-stripe-apps-shopify-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described how merchants could use the Stripe Tax app to import Shopify transactions daily for consolidated threshold monitoring, reporting and filing. The separate apps directory identified automatic tax imports as a public preview. This guide covered tax imports rather than Shopify subscriptions.

## Key takeaways and detail locators

- The merchant needed a Developer or Administrator role on the Stripe account, a valid Shopify business address representing the sales or shipping origin, and Stripe Tax configured with the primary office address and tax registrations. Merchants had to register with tax authorities where required and enter matching locations and registration numbers in both platforms. New registrations did not sync automatically. L25–L37, L111
- Installing the Shopify app redirected the merchant to the Stripe Dashboard to confirm or switch accounts. Multiple stores could connect to one Stripe account, sync independently and appear in consolidated reports. The Dashboard listed imports separately by store. L39–L47, L75–L81
- The guide described initial imports starting January 1 of the previous calendar year for January–March connections and January 1 of the current year for April–December connections. L49–L52

> [!warning] Contradiction
> The guide explicitly excluded orders created before March 1, 2025. Its February and June 2025 examples gave earlier import start dates of January 1, 2024 and January 1, 2025 respectively. Those examples do not establish that earlier orders could be imported. L49–L52, L113

- Before connecting the live account, the guide recommended testing in a general sandbox with its own account ID and isolated settings. Even after copying the account, the merchant had to configure the origin address and tax registrations separately. Imports usually took minutes but could take hours for tens of thousands of orders. The merchant was to verify transactions, a location’s itemized export, refunds and exempt orders before switching out of the sandbox and connecting the live account. L54–L73
- Stripe Tax assigned product tax codes from Shopify categories. Merchants could override a product’s assignment by entering the full Stripe tax code in the `stripe.product_tax_code` metafield created on connection. L83–L90
- Sales to customers marked exempt in Shopify imported as exempt without a separate Stripe Tax exemption setting. The exempt customer list itself did not sync automatically. For filing details, merchants had to supply `stripe.tax_id` and `stripe.tax_id_type` together. L92–L103, L112
- Imported transactions lacked US state reporting summaries, so reporting and filing required the itemized export. Orders with more than 100 line items were unsupported. L109–L110
- Full, line-item and manual refunds processed in Shopify, with or without discounts, synced automatically into Stripe Tax reports. Decreasing a line-item quantity or removing a line item produced a separate adjustment transaction at the next sync. Adding or removing discounts, increasing quantities or adding line items invalidated the original transaction and created a replacement. L23, L114

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-shopify-2026-11-07|use-stripe-apps/shopify · 2026-11-07]]
