---
title: "Stripe — Automatically collect tax with the Checkout page"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout/page"
raw_files:
  - "stripe-tax-checkout-page-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide documented automatic tax calculation and verification for new and existing customers on Stripe-hosted and full embedded Checkout pages. It covered one-time and recurring Checkout Sessions, while the separate no-code preview was limited to one-time Checkout payments.

## Key takeaways and detail locators

- The guide invited users to request access to the no-code preview. The capture did not establish live availability or enrollment. (L11–21)
- Collection required an active registration in each applicable jurisdiction. Businesses could add each registration once through the Dashboard or server-side API, with country-specific options. (L23–36)
- The server-side examples used `mode=payment`, with `success_url` for the hosted page and `ui_mode=embedded_page` plus `return_url` for the full embedded page. The guide separately described recurring Session support. (L38–40, L65–90)
- For new customers, the guide specified `customer_creation=always` to create a customer-configured Account or Customer with the collected addresses. Shipping took precedence over billing when provided. (L42–47, L61–89)
- For existing customers, the Session used `customer_account` for Accounts v2 or `customer` for Customer v1. Collecting shipping required `customer_update.shipping=auto` to save or replace the address. Checkout used the newly entered shipping address first, then saved shipping if shipping was not collected. (L46–47, L92–131, L168–205)
- Without shipping, `billing_address_collection=required` always collected billing details and the default `auto` collected them when needed. With billing collected, `customer_update.address=auto` selected the entered address and `never` selected the saved address. Saved billing was the default. The guide linked to a separate hierarchy for remaining fallback cases. (L46, L133–166, L207–240)
- `automatic_tax.enabled=true` applied across eligible Session payment methods. Checkout collected additional billing details when needed for location. Offering Google Pay with Stripe Tax required shipping collection or an existing customer with saved shipping. (L49–59)
- In the stablecoin example, Checkout calculated tax before authorization using the Session amount and presentment currency. Token, wallet, network selection and subsequent settlement did not trigger recalculation or require crypto-specific tax configuration. (L55)
- The server could inspect the latest calculation through the Session’s `total_details.amount_tax`. The Dashboard also showed the tax outcome for each payment. (L242–244)
- Unspecified product tax codes and price tax behavior used Tax Settings defaults. The inline product examples supplied a tax code through `line_items.price_data.product_data.tax_code`. (L246–287)

> [!warning] Contradiction
> The Stripe Tax concept says new customer creation and address saving need no extra configuration. This guide explicitly instructed integrations to set `customer_creation=always` for that outcome, and both payment-mode examples included it. (L61–89)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-checkout-page-2026-11-07|tax/checkout/page · 2026-11-07]]
