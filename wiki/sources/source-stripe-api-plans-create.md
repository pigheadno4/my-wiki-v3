---
title: "Stripe — Create a plan"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/plans/create"
raw_files:
  - "stripe-api-plans-create-2026-12-29.md"
  - "stripe-api-plans-create-2026-11-07.md"
tags: [stripe, api-v1, billing, plans, prices]
---

## December 29, 2026 · Create a plan

Stripe’s `POST /v1/plans` creates and returns a recurring billing Plan. Stripe identifies the backwards-compatible Prices API as the replacement for the Plans API.

- Supply a supported lowercase three-letter ISO `currency` and an `interval` of `day`, `week`, `month` or `year`. The maximum billing interval is three years. The example creates a Product first, but `product` is listed as optional and accepts an existing ID or inline Product fields.
- The reference marks `amount` as required unless `billing_scheme=tiered` and describes `amount_decimal` as an alternative with up to 12 decimal places. Set only one. Integer amounts use the smallest currency unit, with `0` for a free Plan. Tiered billing requires `tiers` and `tiers_mode` and excludes `transform_usage`.

On 2026-11-07, the inline `product` description specified a service Product and `metered` described aggregation from usage records (lines 96–97, 114–115). On 2026-12-29, it says Product and describes billing total reported usage for the period, with meter events as an example (lines 96–97, 114–115). Both list `meter` as optional and default `usage_type` to `licensed` (lines 90–91, 114–115). The sample version changed from `2026-10-28.endive` to `2026-12-16.endive` (line 21 in each capture).

Evidence — [[raw/stripe-api-plans-create-2026-12-29|Create a plan, December 29]] · Prerequisites and Request, lines 9–25. Parameters, lines 55–85, 90–91 and 96–118. Returns, lines 120–122.

Related — [[stripe]] · [[stripe-subscriptions]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. It describes legacy `POST /v1/plans` and identifies the backwards-compatible Prices API as the replacement (lines 5–25). See [[source-stripe-billing-apis|Billing APIs]], [[source-stripe-products-prices|Products and Prices]], and [[source-stripe-subscriptions-migration-api|subscription migration]] for the separate `price_data` flow.

- [[raw/stripe-changelog-2011-06-28-plans-no-longer-identifier-field-2026-11-07]] — 2011-06-28 historical Stripe API change. Plans no longer include the identifier field.

- [[raw/stripe-changelog-2011-06-28-2026-11-07]] — Historical 2011-06-28 release navigator and linked change notes.

## Creation contract

- `currency` and `interval` are required. Intervals can be day, week, month, or year, and `interval_count` supports up to a three-year cadence (lines 55–64 and 84–85).
- The reference lists `amount` as required unless `billing_scheme=tiered` and describes `amount_decimal` as the alternative, with at most 12 decimal places. The integer amount uses the smallest currency unit and can be `0` for a free plan. Supply only one amount field. Tiered billing requires `tiers` and `tiers_mode`, and `transform_usage` cannot be combined with tiers (lines 69–79 and 99–109).
- `active` defaults to `true`, making the Plan available to new subscriptions. `usage_type` defaults to `licensed`, which bills the set quantity. `metered` aggregates reported usage records (lines 66–67 and 114–118).
- `product` is listed as optional and can be an existing Product ID or a dictionary for creating a service Product (lines 96–97). The `2026-10-28.endive` example creates the Product first, then passes its ID for a monthly USD Plan with an amount of 1200 in the smallest currency unit (lines 9–25). The operation returns the Plan object (lines 120–122).

- [[raw/stripe-changelog-2018-02-05-plans-link-individual-products-several-fields-moved-2026-11-07]] — February 2018 archived required Product input for Plan creation. The separate November schema lists it as optional, and its Endive example supplies a Product ID.

- [[raw/stripe-changelog-2018-08-23-renames-amount-field-plan-tiers-unit-amount-2026-11-07]] — 2018-08-23 archived Stripe API reference. Legacy Plan tier unit amount name.

## Raw Sources

- [[raw/stripe-api-plans-create-2026-12-29|December 29, 2026 · Create a plan]]

- [[raw/stripe-api-plans-create-2026-11-07|Create a plan, captured 2026-11-07]]
