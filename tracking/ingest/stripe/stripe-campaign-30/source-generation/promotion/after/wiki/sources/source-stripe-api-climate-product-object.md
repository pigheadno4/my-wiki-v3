---
title: "Stripe API: Climate Product Object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/product/object"
raw_files:
  - "stripe-api-climate-product-object-2026-11-07.md"
tags: [stripe, climate, carbon-removal, inventory, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `climate.product`, the carbon-removal inventory object. It uses a human-readable `climsku_` ID, lists suppliers that fulfill orders, and gives the quantity available for reservation as a decimal-string `metric_tons_available`. `current_prices_per_metric_ton` gives per-ton prices in each currency's smallest unit (raw lines 47–74). See the separate [[source-stripe-products-prices|merchant Products and Prices]] route for the payments catalog.

- [[raw/stripe-changelog-dahlia-2026-03-25-marine-carbon-removal-pathway-2026-11-07]] — 2026-03-25.dahlia reference. Dated Marine Carbon Removal enum on Climate Product suppliers.

- [[source-stripe-api-climate-order#November 2026 Climate Orders product guide]] — Dated Stripe product guide for Climate Orders and Frontier purchases.

## Delivery and example

A nullable `delivery_year` describes the expected year of delivery. The reference says a past year identifies spot inventory with guaranteed delivery (raw lines 61–62). The test-mode example illustrates a Frontier portfolio with a supplier, a year, prices and a reservable quantity (raw lines 9–45). See the [[source-stripe-api-climate-order-object|Climate Order object]] for order status and delivery evidence.

- [[source-stripe-climate-orders-carbon-removal-inventory#November 2026 Climate Orders carbon removal inventory]] — Dated Climate Orders project inventory and purchase context.

## Raw Sources

- [[raw/stripe-api-climate-product-object-2026-11-07|Climate Product object reference, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-climate-product-2026-11-07|Climate Products API overview]]
- [[raw/stripe-climate-orders-carbon-removal-inventory-2026-11-07|Carbon removal inventory guide]]
