---
title: "Stripe — The Price object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/prices/object"
raw_files:
  - "stripe-api-prices-object-2026-11-07.md"
tags: [stripe, api-v1, prices, catalog, billing]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Price is associated with a Product, and `active` controls availability for new purchases. `type` is either `one_time` or `recurring`. The nullable `recurring` object describes recurring details such as interval and usage type (lines 46–47, 79–83, and 104–108).

## Expansion and amount representation

- `currency_options` and `tiers` are nullable and omitted by default. Request them with `expand`. The `product` ID can expand into the Product object (lines 61–62, 79–80 and 92–93).
- With `billing_scheme=per_unit`, the fixed amount is charged per unit of set quantity for licensed Prices or per unit of total usage for metered Prices. The nullable integer `unit_amount` represents the amount as a whole integer when possible. The nullable `unit_amount_decimal` represents it as a decimal string with up to 12 decimal places. Both are in the smallest currency unit and only set for a per-unit scheme (lines 49–53 and 110–114).
- Tiered billing uses `tiers` and `tiers_mode`. Volume tiering uses the period’s maximum quantity to determine unit price, while graduated pricing can change as quantity grows. `transform_quantity` cannot be combined with `tiers` (lines 49–53 and 92–102).
- The object reference marks `tax_behavior` nullable and describes it as required only if a default tax behavior was not provided in Stripe Tax settings. Its values are `inclusive`, `exclusive`, and `unspecified`. The first two values are immutable once set (lines 85–90). For the separately scoped request rule, see [[source-stripe-products-prices#Create a Price API|Create a Price API]]. Nullable `custom_unit_amount` configures a customer-adjusted amount in Checkout Sessions and Payment Links when set (lines 64–65).

The non-live example shows an active, monthly, per-unit USD Price with both `unit_amount: 1000` and `unit_amount_decimal: "1000"` in the returned object (lines 9–36). See [[source-stripe-products-prices|Products and Prices]] for lifecycle, [[source-stripe-tiered-pricing|Tiered pricing]] for worked calculations, and [[source-stripe-api-prices-list|List all prices]] for list filters.

## Raw Sources

- [[raw/stripe-api-prices-object-2026-11-07|The Price object, captured 2026-11-07]]
