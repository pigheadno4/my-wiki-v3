---
title: "November 2026 List Tax Codes API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_codes/list"
raw_files:
  - "stripe-api-tax-codes-list-2026-11-07.md"
tags: [stripe, tax, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/tax_codes` to list tax codes that can be associated with Products. Its linked Tax Categories guide covers the category catalog (raw lines 5–7).

## Pagination and return

Use `ending_before` or `starting_after` with a tax code ID to page through the list. `limit` ranges from 1 to 100 and defaults to 10. The `data` array is empty when no more codes are available. The reference says the request “should never return an error” (raw lines 92–105).

## Performance location examples

Both examples use the same GET, `Stripe-Version: 2026-10-28.endive`, and `limit=3`. The default example shows General – Tangible Goods without a `requirements` object. The example headed “Tax codes with performance location option” shows `requirements.performance_location=required` for two admission codes and `optional` for General – Services. The capture supplies no request selector for that variant or general rule for when the field appears (raw lines 13–38 and 40–90).

## Related Pages

- [[stripe-tax#Key Concepts]] — tax code classification.
- [[source-stripe-api-tax-calculations-line-items-object#Venue sourcing and tax detail]] — venue sourcing conditions when calculating a line item.

## Related raw API references

- [[raw/stripe-api-tax-codes-2026-11-07|Tax Codes API family]] — List and Retrieve routes.
- [[raw/stripe-api-tax-codes-retrieve-2026-11-07|Retrieve a Tax Code]] — lookup by ID.

## Raw Sources

- [[raw/stripe-api-tax-codes-list-2026-11-07|List Tax Codes API, captured 2026-11-07]]
