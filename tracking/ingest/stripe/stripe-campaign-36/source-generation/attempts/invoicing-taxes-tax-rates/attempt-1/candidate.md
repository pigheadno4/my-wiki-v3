---
title: "Stripe manual Tax Rates on draft invoices"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/tax-rates"
raw_files:
  - "stripe-invoicing-taxes-tax-rates-2026-11-07.md"
tags: [stripe, invoicing, tax-rates]
---

## Overview

[[stripe|Stripe]] Invoicing lets you apply a previously created manual Tax Rate to individual items on a draft invoice or set invoice-wide defaults. Stripe recommends setting rates per item. A line's rates override the invoice default for that line. The guide allows up to ten rates per line and ten defaults per invoice (raw lines 7–20 and 41–47). See [[stripe-tax#Manual Tax Rates (Legacy Alternative)|manual Tax Rates]] and the separate [[source-stripe-billing-taxes-collect#Tax Rates — manual route in the May capture|recurring Billing guide]] for its subscription-item scope.

## Dashboard and API placement

In the Dashboard, assign rates to individual items or add a default after adding an item. The item API example sends `tax_rates` to `/v1/invoiceitems/{id}`; the invoice example sends `default_tax_rates` to `/v1/invoices/{id}`. The guide identifies the line `id` for `subscription` and `invoiceitem` types, and says `invoice_item` is another choice for `invoiceitem` (raw lines 18–37 and 41–58).

For API version 2018-05-21 and earlier, the same note directs readers to use `unique_line_item_id` instead of the line's `id` and to pass an `id` beginning with `sli_`. The capture does not clarify how those directions map to the historical request. Its examples show request fields, while the dated [[source-stripe-api-invoices-object#March 2025 Basil invoice and credit note tax migration|Invoice Object tax response reference]] covers a separate readback question. See [[source-stripe-invoicing-taxes-account-tax-ids|account tax IDs on invoices]] for the separate PDF ID display feature (raw lines 26–39 and 49–58).

## Raw Sources

- [[raw/stripe-invoicing-taxes-tax-rates-2026-11-07|November 7, 2026 capture]]
