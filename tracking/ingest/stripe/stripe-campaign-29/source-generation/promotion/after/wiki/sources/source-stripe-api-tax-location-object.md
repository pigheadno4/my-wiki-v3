---
title: "Stripe — Tax Location object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/location/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-stripe-tax-tickets-2026-11-07.md"
  - "stripe-api-tax-location-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-location]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference defines `tax.location` with an address, a nullable description for the venue or services, and a live-mode indicator. The only documented type is `performance`. For this type, the object describes tax based on the performance or event location rather than the customer's address (Tax Location raw lines 27–48).

The [[source-stripe-api-products-object#Customer-facing, shipping, and tax fields|Product object]] separately documents a nullable `tax_details` object with a tax code and an optional performance location. The Product field description does not define sourcing precedence. For the conditions on a calculation line, see [[source-stripe-api-tax-calculations-line-items-object#Venue sourcing and tax detail]] (Product object raw lines 76–80).

The object fixture shows a Boulder venue with `type=performance` and `livemode=true`. This example supplies no observed calculation, tax outcome or eligibility rule (Tax Location raw lines 9–25).

### September 2026 Endive ticket sales Tax Location

The September 30, 2026 Endive changelog adds venue-based Stripe Tax for ticket sales. Create a performance location for the event venue and associate it with ticket line items or products. Stripe uses the venue address to calculate tax and applies supported event-specific taxes. The REST table adds the Tax Location resource and Create, List, and Retrieve. It also adds `performance_location` on Tax Calculation Create line items and the [[source-stripe-api-tax-calculations-line-items-object#Venue sourcing and tax detail|Calculation Line Item object]], and `requirements` on Tax Code (changelog raw lines 9–33).

The `tax_details` row covers the Product object and Product Create and Update, plus named inline product-data inputs on Checkout Session Create and Update, Invoice Add Lines and Update Lines, Invoice Line Item Update, Payment Link Create, Plan Create, and Price Create. The `performance` sourcing value is added to Calculation line-item breakdowns, Calculation shipping breakdowns, and Tax Transaction shipping breakdowns (changelog raw lines 34–38).

The REST rows list `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, and `tourism_tax` on the US Tax Registration Create and object branches, and in tax type readback on Calculation summary, shipping and line-item breakdowns and Transaction shipping breakdowns. See the separately dated [[source-stripe-api-tax-registrations-create#April 2026 preview ticket sales Tax Registration types|April registration preview]]. Direct REST uses `Stripe-Version: 2026-09-30.endive`. The changelog gives no rate or jurisdiction availability matrix, full Tax Code requirement schema, universal sourcing precedence, observed tax outcome, or tax liability conclusion (changelog raw lines 29–39 and 184–193).

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Stripe Tax calculation context.
- [[source-stripe-api-tax-location-create]] — Create a venue location.
- [[raw/stripe-api-tax-location-2026-11-07|Tax Locations API family]] — Create, Retrieve and List routes.

- [[raw/stripe-api-tax-location-list-2026-11-07]] — List Tax Locations using required `type=performance`. This is a venue route with separate address sourcing.

- [[raw/stripe-api-tax-location-retrieve-2026-11-07]] — Retrieve a Tax Location venue by ID.

- [[raw/stripe-changelog-dahlia-2026-07-29-tax-location-live-mode-indicator-2026-11-07]] — 2026-07-29.preview reference. Dated Tax Location livemode response indicator.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-stripe-tax-tickets-2026-11-07|September 30, 2026 Endive Stripe Tax ticket sales changelog]]
- [[raw/stripe-api-tax-location-object-2026-11-07|Tax Location object API, captured 2026-11-07]]
