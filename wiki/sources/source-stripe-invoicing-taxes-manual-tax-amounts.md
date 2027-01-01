---
title: "Stripe Billing manual invoice tax amounts"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/manual-tax-amounts"
raw_files:
  - "stripe-invoicing-taxes-manual-tax-amounts-2026-12-29.md"
  - "stripe-invoicing-taxes-manual-tax-amounts-2026-11-07.md"
tags: [stripe, billing, invoicing, tax]
---

## December 29, 2026 · Use tax amounts from unsupported systems with Stripe Billing

Stripe Billing lets you apply tax calculated by a third-party engine without a supported Stripe App Marketplace app. Set `tax_amounts` with `tax_rate_data` on each applicable invoice line item before finalization and read the returned amounts from `taxes`.

- Stripe uses the supplied tax `amount` for calculation. It does not validate the displayed taxable amount or rate against that amount. Manual amounts cannot coexist with a default invoice tax rate or a rate on any line and can go stale after price, amount or discount changes.
- Stripe creates or reuses tax rates from `tax_rate_data`. Generated rates can be retrieved individually but cannot be updated directly or listed with all rates. Credit Note Create is the exception to the restriction on referencing them in invoice or payment requests. A credit note line corresponding to a manually taxed invoice line requires `tax_amounts`.

November 7, 2026 documented `tax_amounts` in the response and showed different rate IDs despite claiming reuse. The second request supplied 50 and 500 but the response showed 10 and 100 (lines 58–77, 97–104, 117–137). December 29, 2026 documents `taxes` and shows the same `taxes[].tax_rate_details.tax_rate` ID on both lines, with 50 and 500 in the second response (lines 58–79, 99–105, 119–141). The request fields and finalization rule remain unchanged (November lines 40–58, 86 and December lines 40–58, 88).

Evidence — [[raw/stripe-invoicing-taxes-manual-tax-amounts-2026-12-29|Use tax amounts from unsupported systems with Stripe Billing, December 29]] · Lines 19–58 cover invoice creation and required inputs, 67–99 cover the response, calculation and finalization, 102–141 show rate reuse, and 145–185 cover credit notes and limitations.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Billing lets you import externally calculated tax amounts from a third-party engine without a supported app. Create the invoice and attach an Invoice Item, then set `tax_amounts` with `tax_rate_data` on the resulting draft Invoice Line Item. Manual amounts cannot be set on the Invoice Item itself or changed after invoice finalization. See [[source-stripe-subscriptions-invoices#Update a single draft invoice line item|Invoice Line Item Update]] for its separate API input limits, and [[stripe-tax#How It Works|Stripe Tax]] for automated calculation (raw lines 7–40 and 84–91).

## Amount, rendering and generated Tax Rates

The supplied `amount` determines the invoice's tax. Stripe uses `taxable_amount` and `tax_rate_data` for rendering and does not check their consistency with that amount. See raw lines 40–58 for the required and optional inputs. The guide says Stripe creates or deduplicates Tax Rates using percentage, inclusive, display name, jurisdiction, jurisdiction level, country, state and tax type. Its reuse prose says the two example lines share a Tax Rate ID, but the responses print different IDs. The second request's tax and taxable amounts are 50 and 500, while its response prints 10 and 100. Those examples do not verify reuse or an amount transformation (raw lines 58–82 and 93–137).

## Restrictions and credit notes

Manual amounts cannot coexist with an invoice default Tax Rate or a Tax Rate on any line in the invoice. Existing manual amounts persist unless edited directly and may go stale after amount, discount or price changes. Automatically generated Tax Rates can be retrieved by ID. They are omitted from the all-rates endpoint, cannot be updated directly, and cannot be supplied to invoice or payment endpoints except Credit Note Create. A credit note line based on an invoice line with manual tax requires its own `tax_amounts`. The example supplies the tax amount, taxable amount and generated Tax Rate ID (raw lines 137–181). See [[source-stripe-api-credit-notes-create#Request and response locators|Credit Note Create]], [[source-stripe-billing-taxes-collect|Billing tax collection]], and [[source-stripe-api-tax-rates-object|Tax Rate Object]].

## Raw Sources

- [[raw/stripe-invoicing-taxes-manual-tax-amounts-2026-12-29|December 29, 2026 · Use tax amounts from unsupported systems with Stripe Billing]]

- [[raw/stripe-invoicing-taxes-manual-tax-amounts-2026-11-07|November 7, 2026 capture]]
