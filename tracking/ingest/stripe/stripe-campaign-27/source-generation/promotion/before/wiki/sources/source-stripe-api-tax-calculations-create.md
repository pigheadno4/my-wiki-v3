---
title: "Stripe — Create a Tax Calculation"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/calculations/create"
raw_files:
  - "stripe-api-tax-calculations-create-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-calculations, shipping]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/calculations` to calculate [[stripe-tax|tax]] from the request and return a Tax Calculation. It requires a supported lowercase currency and `line_items`. Use an existing `customer` or supply `customer_details` under the reciprocal requiredness labels. If a Customer ID is provided, its address and tax IDs are copied to `customer_details`. The capture does not specify combined-input precedence (raw lines 5–7 and 208–220).

## Limits and tax date

A request can contain up to 100 line items, or 1,000 if the account has an increased limit. The returned Calculation is documented as containing the first 100 input items. An invalid customer address is one example of an error (raw lines 213–214 and 231–233).

See [[raw/stripe-api-tax-calculations-line-items-2026-11-07|List an unexpired Calculation's line items]] for paginated `GET /v1/tax/calculations/{id}/line_items` (List raw lines 7, 18–22 and 49–69).

Optional `ship_from_details` identifies the shipping origin and `shipping_cost` provides shipping charges for the calculation. Optional `tax_date` uses the rules and rates effective at the supplied timestamp, up to 31 days in the past or future. Stripe does not guarantee that the expected future rules and rates will match those in effect on that date (raw lines 222–229).

- [[source-stripe-api-tax-calculations-retrieve]] — Separate Calculation retrieval and its documented expiration conditions.

## Examples and routing

Both `2026-10-28.endive` requests show test-mode calculations. The first uses a shipping address, shipping cost and `expand[0]=line_items`. The performance example still supplies `customer_details` and includes `line_items[0][performance_location]` for a concert ticket. The illustrated breakdowns are sample outputs, with no general jurisdiction rule or payment outcome established (raw lines 15–30, 35–115 and 117–206). The [line items](https://docs.stripe.com/api/tax/calculations/create.md?query=line_items) and [customer details](https://docs.stripe.com/api/tax/calculations/create.md?query=customer_details) tabs lead to nested schemas.

- [[raw/stripe-changelog-basil-2025-05-28-add-metadata-on-tax-calculation-line-item-2026-11-07]] — 2025-05-28.basil reference. Optional per-line Tax Calculation metadata on Create and object.

## Related Pages

- [[source-stripe-api-tax-calculations-object]] — Tax Calculation result fields.
- [[source-stripe-api-tax-calculations-line-items-object]] — Separate calculation line item schema.
- [[source-stripe-api-tax-location-object]] — Separate Tax Location object.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate tax transaction recording.
- [[source-stripe-api-tax-transactions-object]] — Tax Transaction object.

## Raw Sources

- [[raw/stripe-api-tax-calculations-create-2026-11-07|Create a Tax Calculation API, captured 2026-11-07]]
