---
title: "Stripe manual Tax Rates on draft invoices"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/tax-rates"
raw_files:
  - "stripe-invoicing-taxes-tax-rates-2026-12-29.md"
  - "stripe-invoicing-taxes-tax-rates-2026-11-07.md"
tags: [stripe, invoicing, tax-rates]
---

## December 29, 2026 · Tax rates and IDs

On a draft invoice, you can assign previously created tax rates to individual items or set defaults for the entire invoice. Stripe recommends item-level rates, which override invoice defaults for those items.

- In the Dashboard, assign rates per item or add defaults after adding an item. The API uses `tax_rates` on invoice items and `default_tax_rates` on invoices. Each line allows up to ten rates and each invoice allows up to ten defaults.
- Use the `InvoiceLineItem` ID. If `parent.type` is `invoice_item_details`, you can also use `parent.invoice_item_details.invoice_item`. For API version `2018-05-21` and earlier, the guide requires `unique_line_item_id` instead of the line’s `id` and also says to pass an `id` starting with `sli_`. It does not clarify how to combine those instructions.

On November 7, 2026, line 37 specified the line `id` for `type=subscription` or `type=invoiceitem` and allowed `invoice_item` for `type=invoiceitem`. On December 29, 2026, line 37 directs readers to the `InvoiceLineItem` ID and allows `parent.invoice_item_details.invoice_item` when `parent.type` is `invoice_item_details`. Both captures retain the same legacy API note, rate limits, override rule and curl examples (lines 20, 28–35, 39, 43 and 51–58).

Evidence — [[raw/stripe-invoicing-taxes-tax-rates-2026-12-29|Tax rates and IDs, December 29]] · Lines 7–20 cover draft invoices and item limits, lines 24–39 cover item assignment and identifiers, and lines 41–58 cover defaults and overrides.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Invoicing lets you apply a previously created manual Tax Rate to individual items on a draft invoice or set invoice-wide defaults. Stripe recommends setting rates per item. A line's rates override the invoice default for that line. The guide allows up to ten rates per line and ten defaults per invoice (raw lines 7–20 and 41–47). See [[stripe-tax#Manual Tax Rates (Legacy Alternative)|manual Tax Rates]] and the separate [[source-stripe-billing-taxes-collect#Tax Rates — manual route in the May capture|recurring Billing guide]] for its subscription-item scope.

## Dashboard and API placement

In the Dashboard, assign rates to individual items or add a default after adding an item. The item API example sends `tax_rates` to `/v1/invoiceitems/{id}`; the invoice example sends `default_tax_rates` to `/v1/invoices/{id}`. The guide identifies the line `id` for `subscription` and `invoiceitem` types, and says `invoice_item` is another choice for `invoiceitem` (raw lines 18–37 and 41–58).

For API version 2018-05-21 and earlier, the same note directs readers to use `unique_line_item_id` instead of the line's `id` and to pass an `id` beginning with `sli_`. The capture does not clarify how those directions map to the historical request. Its examples show request fields, while the dated [[source-stripe-api-invoices-object#March 2025 Basil invoice and credit note tax migration|Invoice Object tax response reference]] covers a separate readback question. See [[source-stripe-invoicing-taxes-account-tax-ids|account tax IDs on invoices]] for the separate PDF ID display feature (raw lines 26–39 and 49–58).

## Raw Sources

- [[raw/stripe-invoicing-taxes-tax-rates-2026-12-29|December 29, 2026 · Tax rates and IDs]]

- [[raw/stripe-invoicing-taxes-tax-rates-2026-11-07|November 7, 2026 capture]]
