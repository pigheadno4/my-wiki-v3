---
title: "Stripe — Automatically collect tax with the Checkout page"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/checkout/page"
raw_files:
  - "stripe-tax-checkout-page-2026-12-29.md"
  - "stripe-tax-checkout-page-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Automatically collect tax with the Checkout page

Enable `automatic_tax.enabled=true` on a Checkout Session to calculate tax across eligible payment methods on a full hosted or embedded full page. Stripe Tax collects only where you have an active registration.

- For new customers, set `customer_creation=always` to create a customer-configured Account or Customer with the collected addresses. Shipping takes precedence over billing. For existing customers, pass `customer_account` for Accounts v2 or `customer` for Customer v1. Collecting shipping requires `customer_update.shipping=auto` to save or replace the address. Otherwise, saved shipping takes precedence over billing. Without shipping, `customer_update.address=auto` selects collected billing and `never` selects saved billing, the default. (L42–47, L61–63, L94–133, L168–207)
- Google Pay requires shipping collection or an existing customer with saved shipping. Inspect the latest tax calculation through `total_details.amount_tax` on the Session or view each payment’s tax outcome in the Dashboard. (L57–59, L242–244)

> [!warning] Contradiction
> The earlier Stripe Tax concept said new customer creation and address saving needed no extra configuration. Both the November 7 and December 29, 2026 guides specified `customer_creation=always` for that outcome in their payment-mode examples. (Both L61–89)

November 7, 2026 used “Stripe-hosted page” and “Full embedded page” and the Accounts v2 example placeholder `CUSTOMERACCOUNT_ID` (L65, L78, L108, L123, L143, L158). December 29, 2026 used “Full hosted page” and “Embedded full page” and `CUSTOMER_ACCOUNT_ID` at the same lines. Both retained `customer_account`, the same tax inputs and both Google Pay shipping alternatives (both L51–59, L96–108).

Evidence — [[raw/stripe-tax-checkout-page-2026-12-29|Automatically collect tax with the Checkout page, December 29]] · L11–40 preview, registrations and purchase modes. L42–89 tax inputs, Google Pay and new customers. L92–166 Accounts v2. L168–240 Customer v1. L242–287 verification, Tax Settings defaults and inline product tax codes.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-checkout-page-2026-12-29|December 29, 2026 · Automatically collect tax with the Checkout page]]

- [[raw/stripe-tax-checkout-page-2026-11-07|tax/checkout/page · 2026-11-07]]
