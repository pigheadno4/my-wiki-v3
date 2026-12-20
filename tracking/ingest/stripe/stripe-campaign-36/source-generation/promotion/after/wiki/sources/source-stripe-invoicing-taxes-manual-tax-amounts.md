---
title: "Stripe Billing manual invoice tax amounts"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/manual-tax-amounts"
raw_files:
  - "stripe-invoicing-taxes-manual-tax-amounts-2026-11-07.md"
tags: [stripe, billing, invoicing, tax]
---

## Overview

[[stripe|Stripe]] Billing lets you import externally calculated tax amounts from a third-party engine without a supported app. Create the invoice and attach an Invoice Item, then set `tax_amounts` with `tax_rate_data` on the resulting draft Invoice Line Item. Manual amounts cannot be set on the Invoice Item itself or changed after invoice finalization. See [[source-stripe-subscriptions-invoices#Update a single draft invoice line item|Invoice Line Item Update]] for its separate API input limits, and [[stripe-tax#How It Works|Stripe Tax]] for automated calculation (raw lines 7–40 and 84–91).

## Amount, rendering and generated Tax Rates

The supplied `amount` determines the invoice's tax. Stripe uses `taxable_amount` and `tax_rate_data` for rendering and does not check their consistency with that amount. See raw lines 40–58 for the required and optional inputs. The guide says Stripe creates or deduplicates Tax Rates using percentage, inclusive, display name, jurisdiction, jurisdiction level, country, state and tax type. Its reuse prose says the two example lines share a Tax Rate ID, but the responses print different IDs. The second request's tax and taxable amounts are 50 and 500, while its response prints 10 and 100. Those examples do not verify reuse or an amount transformation (raw lines 58–82 and 93–137).

## Restrictions and credit notes

Manual amounts cannot coexist with an invoice default Tax Rate or a Tax Rate on any line in the invoice. Existing manual amounts persist unless edited directly and may go stale after amount, discount or price changes. Automatically generated Tax Rates can be retrieved by ID. They are omitted from the all-rates endpoint, cannot be updated directly, and cannot be supplied to invoice or payment endpoints except Credit Note Create. A credit note line based on an invoice line with manual tax requires its own `tax_amounts`. The example supplies the tax amount, taxable amount and generated Tax Rate ID (raw lines 137–181). See [[source-stripe-api-credit-notes-create#Request and response locators|Credit Note Create]], [[source-stripe-billing-taxes-collect|Billing tax collection]], and [[source-stripe-api-tax-rates-object|Tax Rate Object]].

## Raw Sources

- [[raw/stripe-invoicing-taxes-manual-tax-amounts-2026-11-07|November 7, 2026 capture]]
