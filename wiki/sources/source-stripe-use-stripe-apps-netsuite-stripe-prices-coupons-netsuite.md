---
title: "Stripe — Prices and coupons in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-prices-coupons-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite mapped Stripe prices and coupons to NetSuite items and discounts. It covered matching settings, metadata restrictions, revenue recognition and limits on account changes. Stripe products grouped prices without separate NetSuite product records (L9–L19).

## Key takeaways and detail locators

- A unique NetSuite item per price allowed separate reporting, revenue accounts and revenue recognition. The guide recommended this approach for fewer than 100 new items daily. Hundreds of entries per day could impair transaction syncing with unique or customized mappings (L23–L29).
- A global price item used one revenue account and prevented price-specific revenue recognition. The implementation partner had to enable **Enable global item workflow** in Stripe app settings. The guide advised consulting the partner about accounting and technical implications (L25–L27).
- For product-to-item matching, recurring prices required the implementation partner to enable **Price matching** in Stripe app settings. One-time prices required **Invoice item matching**. Matching compared complete field values, ignored whitespace and capitalization, supported only certain item types and selected the first match. An unmatched price created a unique item by default or used a generic Stripe item if configured (L31–L46).
- Programmatic price metadata required the correct key for the existing NetSuite item type. **Price matching** overrode `netsuite_service_sale_item_id` for service sales items. The guide referred existing price mappings to the implementation partner (L48–L56).
- One-time prices used product-to-item matching and could not select a NetSuite item through metadata. When creating an invoice item through the API, passing `price_data` with a product ID allowed a single-invoice price that was automatically archived (L54).
- Coupons could use unique discount items or a shared item. The shared workflow required the implementation partner to enable **Enable global discount workflow**. Custom mappings required programmatic coupon metadata before use. Without metadata, the connector created a unique coupon by default or used a global discount item according to settings (L60–L73).
- Coupons had no revenue period. For revenue recognition, non-posting discounts were the documented default and reduced recognized revenue for the associated item. The guide directed the implementation partner to configure **Field defaults** with `"discount_item": { "non_posting": true }`. Posting discounts could disrupt calculations and required changing the connector to non-posting discounts if revenue recognition became necessary later (L75–L83).
- The connector supported multiple invoice and line-item discounts. Each discount appeared on its own NetSuite line, so one Stripe line could produce several NetSuite lines. Stripe credit note lines could only inherit discounts from the parent invoice (L60, L85–L92).
- The connector used a default income account when creating NetSuite items. The guide identified **Account mapping** > **Income** in Stripe app settings and described editing income or deferred revenue accounts in NetSuite without breaking the price link. An item with a transaction from a closed accounting period could not have its income account changed. A discount item could not be modified after use on a transaction (L94–L100).

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-use-stripe-apps-netsuite-custom-payment-application|custom payment application guide]] (L77) and prices and coupons guide (L48, L54) say price matching overrides `netsuite_service_sale_item_id` on a price. The latter also rules out metadata for one-time prices. The [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation|Invoice Automation setup guide]] (L180–L185) describes metadata links for both recurring and one-time prices and gives them priority over dynamic linking. The captures leave precedence and one-time metadata support unresolved where these workflows overlap.

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-prices-coupons-netsuite · 2026-11-07]]
