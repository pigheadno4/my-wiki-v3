---
title: "Stripe — Create a plan"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/plans/create"
raw_files:
  - "stripe-api-plans-create-2026-11-07.md"
tags: [stripe, api-v1, billing, plans, prices]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. It describes legacy `POST /v1/plans` and identifies the backwards-compatible Prices API as the replacement (lines 5–25). See [[source-stripe-billing-apis|Billing APIs]], [[source-stripe-products-prices|Products and Prices]], and [[source-stripe-subscriptions-migration-api|subscription migration]] for the separate `price_data` flow.

## Creation contract

- `currency` and `interval` are required. Intervals can be day, week, month, or year, and `interval_count` supports up to a three-year cadence (lines 55–64 and 84–85).
- The reference lists `amount` as required unless `billing_scheme=tiered` and describes `amount_decimal` as the alternative, with at most 12 decimal places. Supply only one. Tiered billing requires `tiers` and `tiers_mode`, and `transform_usage` cannot be combined with tiers (lines 69–79 and 99–109).
- `product` is listed as optional and can be an existing Product ID or a dictionary for creating a service Product (lines 96–97). The versioned example creates the Product first, then passes its ID for a monthly USD Plan with an amount of 1200 in the smallest currency unit (lines 9–25). The operation returns the Plan object (lines 120–122).

## Raw Sources

- [[raw/stripe-api-plans-create-2026-11-07|Create a plan, captured 2026-11-07]]
