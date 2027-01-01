---
title: "Stripe invoice taxes and filing currency"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes"
raw_files:
  - "stripe-invoicing-taxes-2026-12-29.md"
  - "stripe-invoicing-taxes-2026-11-07.md"
tags: [stripe, invoicing, tax, invoice-pdf]
---

## December 29, 2026 · Taxes

Stripe Tax calculates invoice tax per line at the published rate in effect when the invoice is finalized. The December guide shows how to enable automatic tax for both customer-configured Accounts v2 and Customers v1.

- An active tax registration in the customer’s jurisdiction is necessary for nonzero tax. US addresses require a five-digit postal code and Canadian addresses require a province or postal code. An unresolved Accounts v2 address leaves the requested `automatic_indirect_tax` capability `restricted` (lines 17–23, 33–69, 185).
- Once a Price has `inclusive` or `exclusive` tax behavior, changing it requires creating a new Price and archiving the old one. When switching an existing invoice from manual rates in the Dashboard, remove the applied rates before enabling automatic tax (lines 168–172, 191–202).
- With automatic tax, Stripe-generated PDFs show tax in both currencies when the filing currency differs and the converted tax is positive. They omit the taxable amount in filing currency and the exchange rate. Stripe’s rate can differ from the prescribed local rate, so review local requirements with a tax advisor (lines 262–270).

On November 7, 2026, the invoice API examples covered only Customer v1 using `customer` (lines 204–232). On December 29, 2026, Stripe added Accounts v2 examples using `customer_account` for invoice item and invoice creation, retaining the Customer v1 examples and the same `automatic_tax[enabled]=true` invoice setting for both flows (lines 204–260). The Accounts v2 location examples changed from `2026-10-28.preview` to `2026-12-16.preview` (lines 40 and 76 in both captures). These examples do not establish a required migration or rollout.

Evidence — [[raw/stripe-invoicing-taxes-2026-12-29|Taxes, December 29]] · December 29, 2026, Enable automatic tax → API → Accounts v2, lines 206–232, and Customer v1, lines 234–260. See Set up the customer, lines 33–144, for location validation and capability status.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Tax uses account and customer settings, customer location, product tax codes and price behavior to calculate invoice tax per line. It applies the published rate in effect at invoice finalization, so a rate change between draft creation and finalization can change the result (raw lines 9–15). See [[stripe-tax#How It Works|Stripe Tax]].

## Customer location and invoice setup

- Supply at least the country where that suffices. The guide names a five-digit ZIP code for the US and province or postal code for Canada. Dashboard changes to the saved customer location apply to future invoices (raw lines 17–29).
- The Accounts v2 example uses `2026-10-28.preview` and requests the customer `automatic_indirect_tax` capability. An unresolved address can create the Account with the capability `restricted`. The update guide uses `configuration.customer.automatic_indirect_tax.validate_location="immediately"` to validate a corrected address. The Customers v1 flow instead uses `tax.validate_location` and expands `tax`; its readback distinguishes `supported`, `unrecognized_location`, `not_collecting` and `failed`. Both location setup sections show an IP-address input as an alternative (raw lines 33–144). See [[stripe-tax#Accounts v2 vs Customers v1]].
- A Price's configured `inclusive` or `exclusive` behavior cannot change. Create a replacement Price to use the other behavior. Defaults apply when the Price behavior or Product tax code is omitted, where configured. Automatic tax returns zero without an active registration in the customer location. Dashboard defaults apply to new Dashboard invoices. For an existing invoice, the documented edit creates a new draft, and switching from manual rates requires removing those rates. The separate Customers v1 API examples use `automatic_tax[enabled]` on Invoice Create or Update (raw lines 146–232).

## Filing currency and PDF rendering

Automatic tax converts the tax amount to the filing currency using an available exchange rate at the time of the transaction. A Stripe-generated invoice PDF displays tax in both currencies when the filing currency differs from the invoice currency and the converted filing tax is positive. The PDF omits the taxable amount in filing currency and the exchange rate. Stripe Tax reports separately provide conversion details. The guide cautions that local presentation and exchange-rate requirements can differ (raw lines 234–244).

The separate net-price setting controls whether a PDF line-item price shows inclusive tax. Hosted invoices and emails still show inclusive prices. Customer defaults override account defaults. See the separate Accounts v2 and Customer v1 rendering fields at raw lines 263–268 and [[source-stripe-invoicing-customize#Memo, footer, custom fields and PDF layout|invoice PDF customization]] (raw lines 246–268).

## Raw Sources

- [[raw/stripe-invoicing-taxes-2026-12-29|December 29, 2026 · Taxes]]

- [[raw/stripe-invoicing-taxes-2026-11-07|November 7, 2026 capture]]

## Related raw API references

- [[raw/stripe-tax-invoicing-2026-11-07|tax/invoicing · 2026-11-07]] — Stripe Tax on one-off and subscription-generated invoices, including Dashboard setup, Accounts v2 preview and Customer v1 location setup, Customer v1 invoice API examples and filing-currency PDFs.
