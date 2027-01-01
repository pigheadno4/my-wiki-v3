---
title: "Stripe — Create a Tax Calculation"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/calculations/create"
raw_files:
  - "stripe-changelog-dahlia-2026-03-25-stripe-tax-ticket-sales-event-location-2026-11-07.md"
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

- [[source-stripe-api-errors#September 2026 Endive failed Tax Calculation error]] — 2026-09-30.endive reference. Dated diagnostic error for named Tax Calculation request scopes.

## Examples and routing

Both `2026-10-28.endive` requests show test-mode calculations. The first uses a shipping address, shipping cost and `expand[0]=line_items`. The performance example still supplies `customer_details` and includes `line_items[0][performance_location]` for a concert ticket. The illustrated breakdowns are sample outputs, with no general jurisdiction rule or payment outcome established (raw lines 15–30, 35–115 and 117–206). The [line items](https://docs.stripe.com/api/tax/calculations/create.md?query=line_items) and [customer details](https://docs.stripe.com/api/tax/calculations/create.md?query=customer_details) tabs lead to nested schemas.

- [[raw/stripe-changelog-basil-2025-05-28-add-metadata-on-tax-calculation-line-item-2026-11-07]] — 2025-05-28.basil reference. Optional per-line Tax Calculation metadata on Create and object.

### March 2026 preview Tax Calculation event location

The March 25, 2026 preview supports venue-based tax sourcing for ticket sales and other event transactions. Create a [[source-stripe-api-tax-location-object|Tax Location]] for the venue and pass its ID in `line_items[].performance_location` on Tax Calculation Create. The REST table adds Create, List, and Retrieve for Tax Location and `performance_location` on the returned Calculation Line Item. The [[source-stripe-api-tax-codes-object#Tax location requirements|Tax Code requirement]] `requirements.performance_location` indicates whether the code supports or requires a location. This sourcing rule leaves the other request requirements to their operation references. The separately captured November ticket example above supplies `customer_details` as well as the location.

The REST table adds `tax_details` on Product Create and Update, Checkout Session Create and Update under `line_items[].price_data.product_data`, Invoice Add and Update Lines under `lines[].price_data.product_data`, Invoice Line Item Update under `price_data.product_data`, Payment Link Create under `line_items[].price_data.product_data`, Plan Create under `product[0]`, and Price Create under `product_data`. The SDK tables have their own coverage.

The REST enum row adds `performance` to the Calculation Line Item tax breakdown and the Calculation and Transaction shipping-cost tax breakdowns. The prose highlights `admissions_tax`, `entertainment_tax`, and `tourism_tax` for US registration types. The REST table lists those three plus `attendance_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, and `resort_tax` on `Tax.Registration.country_options.us`. It also lists those eight values for Registration Create `country_options.us` and for `tax_rate_details` in Calculation Line Item, Calculation shipping and overall, and Transaction shipping breakdowns.

The direct REST upgrade uses `Stripe-Version: 2026-03-25.preview`. The release leaves rates, jurisdiction and eligible-code coverage, complete validation, and tax collection outcomes unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-api-tax-registrations-create#April 2026 preview ticket sales Tax Registration types]] — April preview registration inputs and the release’s separate prior-availability statement.

## Related Pages

- [[source-stripe-api-tax-calculations-object]] — Tax Calculation result fields.
- [[source-stripe-api-tax-calculations-line-items-object]] — Separate calculation line item schema.
- [[source-stripe-api-tax-location-object]] — Separate Tax Location object.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate tax transaction recording.
- [[source-stripe-api-tax-transactions-object]] — Tax Transaction object.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-03-25-stripe-tax-ticket-sales-event-location-2026-11-07|March 2026 preview Stripe Tax event location changelog]]
- [[raw/stripe-api-tax-calculations-create-2026-11-07|Create a Tax Calculation API, captured 2026-11-07]]
