---
title: "Stripe — Tax Location object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/location/object"
raw_files:
  - "stripe-api-tax-location-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-location]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference defines `tax.location` with an address, a nullable description for the venue or services, and a live-mode indicator. The only documented type is `performance`. For this type, the object describes tax based on the performance or event location rather than the customer's address (Tax Location raw lines 27–48).

The [[source-stripe-api-products-object#Customer-facing, shipping, and tax fields|Product object]] separately documents a nullable `tax_details` object with a tax code and an optional performance location. The Product field description does not define sourcing precedence. For the conditions on a calculation line, see [[source-stripe-api-tax-calculations-line-items-object#Venue sourcing and tax detail]] (Product object raw lines 76–80).

The object fixture shows a Boulder venue with `type=performance` and `livemode=true`. This example supplies no observed calculation, tax outcome or eligibility rule (Tax Location raw lines 9–25).

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Stripe Tax calculation context.
- [[source-stripe-api-tax-location-create]] — Create a venue location.
- [[raw/stripe-api-tax-location-2026-11-07|Tax Locations API family]] — Create, Retrieve and List routes.

- [[raw/stripe-api-tax-location-list-2026-11-07]] — List Tax Locations using required `type=performance`. This is a venue route with separate address sourcing.

- [[raw/stripe-api-tax-location-retrieve-2026-11-07]] — Retrieve a Tax Location venue by ID.

- [[raw/stripe-changelog-dahlia-2026-07-29-tax-location-live-mode-indicator-2026-11-07]] — 2026-07-29.preview reference. Dated Tax Location livemode response indicator.

## Raw Sources

- [[raw/stripe-api-tax-location-object-2026-11-07|Tax Location object API, captured 2026-11-07]]
