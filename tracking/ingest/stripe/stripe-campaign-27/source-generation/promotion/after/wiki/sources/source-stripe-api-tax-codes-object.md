---
title: "November 2026 Tax Code Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_codes/object"
raw_files:
  - "stripe-api-tax-codes-object-2026-11-07.md"
tags: [stripe, tax, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the `tax_code` object with a unique ID, a short name, and a description of the product types the code represents (raw lines 40–52).

## Tax location requirements

The nullable `requirements` object describes the location needed for the code. Some tax codes require a performance location to calculate tax correctly. The reference links to the nested schema and the required-versus-optional location guide (raw lines 54–55).

Both object examples show `txcd_99999999`, General – Tangible Goods, with different descriptions. The default variant omits `requirements`. The “With requirements” variant shows `requirements.performance_location=optional`. The capture leaves the conditions for showing the object and the full set of nested values unspecified (raw lines 7–38).

- [[source-stripe-api-tax-calculations-create#March 2026 preview Tax Calculation event location]] — 2026-03-25.preview reference. Dated Tax Calculation event location for ticket sales.

## Related Pages

- [[stripe-tax#Key Concepts]] — product classification for tax.
- [[source-stripe-api-products-object#Customer-facing, shipping, and tax fields]] — the Product's separate tax fields.
- [[source-stripe-api-tax-calculations-line-items-object#Venue sourcing and tax detail]] — using a performance venue in a tax calculation.
- [[source-stripe-api-tax-codes-list]] — code lookup and separate sample responses.

## Raw Sources

- [[raw/stripe-api-tax-codes-object-2026-11-07|Tax Code object reference, captured 2026-11-07]]
