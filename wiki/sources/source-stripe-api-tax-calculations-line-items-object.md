---
title: "Stripe — Tax Calculation Line Item object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/calculations/line_items/object"
raw_files:
  - "stripe-api-tax-calculations-line-items-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-calculations, tax-location]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines `tax.calculation_line_item`. `amount` and `amount_tax` use the currency's smallest unit. With inclusive tax, `amount` includes tax. The documented default, `exclusive`, computes tax on top of `amount` (raw lines 24–36 and 56–63). The non-live fixture illustrates an exclusive line with `amount=1499` and `amount_tax=148` (raw lines 9–22).

- [[raw/stripe-changelog-basil-2025-05-28-add-metadata-on-tax-calculation-line-item-2026-11-07]] — 2025-05-28.basil reference. Optional per-line Tax Calculation metadata on Create and object.

## Venue sourcing and tax detail

The nullable `performance_location` can identify a performance venue for the line. Leave it empty when the tax code does not require a location. With a tax code whose location requirement is optional, supplying the venue overrides the customer's address for the line (raw lines 44–45). The nullable `tax_breakdown` is omitted by default and can be requested with `expand`. Its [nested schema link](https://docs.stripe.com/api/tax/calculations/line_items/object.md?query=tax_breakdown) locates the fields (raw lines 65–69).

The `quantity` description mentions a reversed quantity. This is wording on the Calculation Line Item field and supplies no reversal operation (raw lines 50–51).

- [[source-stripe-api-tax-codes-object]] — Tax Code fields, with separate Calculation Line Item venue sourcing.

- [[source-stripe-api-tax-codes-list]] — Tax Code lookup and the separate performance-location requirement examples.

- [[source-stripe-api-tax-location-object#September 2026 Endive ticket sales Tax Location]] — 2026-09-30.endive reference. Dated ticket-sales Tax Location and separate line and registration fields.

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Stripe Tax calculation and recording contexts.
- [[source-stripe-api-tax-calculations-create]] — Calculation requests and examples.
- [[raw/stripe-api-tax-calculations-line-items-2026-11-07|List an unexpired Calculation's line items]] — Separate collection lookup.
- [[source-stripe-api-tax-transactions-line-items-object]] — Separate Tax Transaction Line Item object.
- [[source-stripe-api-tax-location-object]] — Venue location fields.

## Raw Sources

- [[raw/stripe-api-tax-calculations-line-items-object-2026-11-07|Tax Calculation Line Item object API, captured 2026-11-07]]
