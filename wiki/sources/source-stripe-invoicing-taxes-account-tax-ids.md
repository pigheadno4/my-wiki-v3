---
title: "Stripe account tax IDs on invoices"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/account-tax-ids"
raw_files:
  - "stripe-invoicing-taxes-account-tax-ids-2026-12-29.md"
  - "stripe-invoicing-taxes-account-tax-ids-2026-11-07.md"
tags: [stripe, invoicing, tax-ids]
---

## December 29, 2026 · Account tax IDs

Stripe Invoicing lets you store up to 100 account tax IDs and display them alongside customer tax IDs in invoice and credit note PDF headers. Choose the account IDs before invoice finalization, after which you can’t add, change or remove them on that invoice.

- In invoice settings, open **General** and find **Invoice tax information**. Use **Add to defaults** and **Save** to set a default. A **Default** badge confirms the selection. To replace an immutable saved ID, delete it and create another.
- Explicit `account_tax_ids` take precedence over automatic display and then account defaults. Automatic display requires `automatic_tax[enabled]=true` on the invoice and the taxable-location display setting. Stripe selects IDs at finalization and uses head office IDs if none match the taxable location. The Dashboard Invoice Editor supports manual selection only.

On November 7, 2026, the Dashboard instructions used **Tax** and **Set as default**. On December 29, 2026, they use **General** → **Invoice tax information** and **Add to defaults**, followed by **Save** and a **Default** badge (November lines 31–34, 60–68, December lines 31–34, 60–64). The Uzbekistan `uz_tin` calculation-impact entry changed from **No** to **Yes**. The unchanged footnote says Stripe Tax won’t apply tax when the ID is provided, in line with relevant laws (November lines 319–327, December lines 311–319).

Evidence — [[raw/stripe-invoicing-taxes-account-tax-ids-2026-12-29|Account tax IDs, December 29]] · Lines 19–64 cover managing IDs and defaults, 66–96 cover selection and finalization, 100–148 cover Accounts v2 and Customers v1 API examples, and 150–319 list regional types and calculation impact.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Invoicing stores up to 100 account tax IDs. The invoice and credit note PDF header can show both the account's and the customer's IDs. An account tax ID's country and value are immutable after saving. To replace an ID, delete it and create another. Account tax IDs on a finalized invoice cannot be added, changed or removed (raw lines 7–40). See [[stripe-tax#Key Concepts|Stripe Tax concepts]] for related Tax ID context.

## How invoices select account tax IDs

Stripe uses an explicit `account_tax_ids` override first, automatic tax ID display next when enabled, then the account defaults. The override may come from an invoice, subscription, Payment Link or Checkout Session. Automatic display uses the taxable location at finalization and falls back to the head office's IDs if no IDs match the taxable location. It requires `automatic_tax[enabled]=true` on the invoice and is configured in Invoice settings. The Dashboard Invoice Editor supports manual selection and does not support automatic tax ID display (raw lines 58–105). See [[source-stripe-invoicing-taxes|invoice taxes]] and [[source-stripe-invoicing-customize#Tax IDs, customer language and addresses|invoice customization]].

## API scopes and type reference

The guide illustrates account Tax ID creation and deletion using top-level `/v1/tax_ids` routes. It uses Tax ID object IDs, up to 100 in the list, for account tax IDs on Invoice, Subscription and Subscription Schedule create and update routes, subject to the invoice finalization restriction. The v1 Invoice Create examples use `customer_account` for a customer-configured Account and `customer` for a Customer. See [[source-stripe-api-tax-ids#Customer-nested and top-level routes|Tax IDs API ownership routes]] (raw lines 36–56 and 106–156).

The capture includes a dated region and type matrix with a Stripe Tax calculation-impact column. Consult the exact row and its footnote for what Stripe describes. A linked Connect guide covers connected-account tax IDs separately (raw lines 158–331).

## Raw Sources

- [[raw/stripe-invoicing-taxes-account-tax-ids-2026-12-29|December 29, 2026 · Account tax IDs]]

- [[raw/stripe-invoicing-taxes-account-tax-ids-2026-11-07|November 7, 2026 capture]]
