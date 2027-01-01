---
title: "Stripe — Third-party tax for agentic commerce"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/third-party-apps/agentic-commerce"
raw_files:
  - "stripe-tax-third-party-apps-agentic-commerce-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to configure a third-party tax app and product feed for agentic commerce transactions. It listed Anrok and Stripe Tax as supported for this flow and offered an email request for Avalara preview access (L7–9, L23–37).

## Key takeaways and detail locators

- Setup required a Stripe account configured for agentic commerce, a supported provider account and access to its dashboard. The guide directed sellers to install the provider’s Stripe app, connect their account through provider onboarding, then enable automatic tax and select the app as the calculation provider in Tax settings under Integrations (L13–19, L45–52).
- When switching providers from Stripe Tax, sellers were to replace `stripe_product_tax_code` with `third_party_tax_code` in the product CSV. Only one field was needed per product. The value followed `provider:tax_code` with a lowercase provider name (L43, L54–62).
- Anrok required default tax codes for both products and shipping under **Configure new products** for the connected Stripe data source. Without shipping tax codes, orders with shipping could return zero tax (L70–80).
- To classify a product individually, sellers first created it in Anrok with an explicit custom ID and assigned a product tax category. The feed then used `anrok:product_id`. If the provider product ID was omitted, Anrok used the account’s default product tax code (L82–95).
- For zero tax, the guide also recommended checking whether tax applied in the customer’s shipping jurisdiction and whether the provider recognized the feed codes (L97–104).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-third-party-apps-agentic-commerce-2026-11-07|tax/third-party-apps/agentic-commerce · 2026-11-07]]
