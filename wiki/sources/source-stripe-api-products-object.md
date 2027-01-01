---
title: "Stripe — The Product object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/products/object"
raw_files:
  - "stripe-api-products-object-2026-11-07.md"
tags: [stripe, api-v1, products, prices, catalog]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A Product describes what a merchant sells. The `active` field indicates availability for purchase. `default_price` is a nullable ID that can be expanded into a [[source-stripe-api-prices-object|Price object]]. The example shows an active non-live Product with no default Price (lines 9–30 and 40–47). See [[source-stripe-products-prices|Products and Prices]] for catalog lifecycle.

- [[raw/stripe-changelog-2018-02-05-plans-link-individual-products-several-fields-moved-2026-11-07]] — 2018-02-05 archived Stripe API reference. Plan-to-Product relationship and field migration.

- [[raw/stripe-changelog-2018-02-05-products-require-type-field-differentiating-use-2026-11-07]] — 2018-02-05 archived Stripe API reference. Historical Product type distinction.

- [[raw/stripe-changelog-2018-05-21-products-no-longer-embed-sku-lists-2026-11-07]] — 2018-05-21 archived Stripe API reference. Product SKU-list response change.

- [[raw/stripe-changelog-2018-10-31-names-products-character-limit-2026-11-07]] — 2018-10-31 archived Stripe API reference. Product name length.

- [[raw/stripe-changelog-2024-04-10-renames-features-attribute-product-object-2026-11-07]] — April 2024 archived Product features field migration.

## Customer-facing, shipping, and tax fields

- The object can carry up to eight customer-displayable image URLs and up to 15 marketing features for [[stripe-pricing-table|pricing tables]] (lines 49–59). The optional `unit_label` appears in receipts, invoices, Checkout, and the customer portal when set (lines 82–83).
- `statement_descriptor` applies only to subscription payments. When multiple Products are billed together, the reference says the first statement descriptor is used. It leaves selection order unspecified (lines 73–74).
- `package_dimensions` and `shippable` carry nullable shipping details. The nullable `tax_code` ID is expandable. Nullable `tax_details` includes a tax code and optional performance location (lines 67–80). See [[source-stripe-api-tax-location-object]] for the separate Tax Location object that describes `performance` venue fields.

- [[source-stripe-api-tax-codes-object]] — Tax Code object and separately documented requirements fields.

- [[source-stripe-api-tax-registrations-create#April 2026 preview ticket sales Tax Registration types]] — 2026-04-22.preview reference. Dated ticket-specific Tax Registration inputs and related Product readback.

## Related Pages

- [[source-stripe-products-prices#Create a Product API]] — Product Create inputs and default Price creation.
- [[source-stripe-pricing-table]] — Pricing Table guide.
- [Stripe tax categories](https://docs.stripe.com/tax/tax-categories.md) — tax code reference.

## Raw Sources

- [[raw/stripe-api-products-object-2026-11-07|The Product object, captured 2026-11-07]]
