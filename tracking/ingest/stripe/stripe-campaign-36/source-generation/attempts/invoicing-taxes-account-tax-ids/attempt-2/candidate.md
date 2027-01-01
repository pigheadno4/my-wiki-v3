---
title: "Stripe account tax IDs on invoices"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/taxes/account-tax-ids"
raw_files:
  - "stripe-invoicing-taxes-account-tax-ids-2026-11-07.md"
tags: [stripe, invoicing, tax-ids]
---

## Overview

[[stripe|Stripe]] Invoicing stores up to 100 account tax IDs. The invoice and credit note PDF header can show both the account's and the customer's IDs. An account tax ID's country and value are immutable after saving. To replace an ID, delete it and create another. Account tax IDs on a finalized invoice cannot be added, changed or removed (raw lines 7–40). See [[stripe-tax#Key Concepts|Stripe Tax concepts]] for related Tax ID context.

## How invoices select account tax IDs

Stripe uses an explicit `account_tax_ids` override first, automatic tax ID display next when enabled, then the account defaults. The override may come from an invoice, subscription, Payment Link or Checkout Session. Automatic display uses the taxable location at finalization and falls back to the head office's IDs if no IDs match the taxable location. It requires `automatic_tax[enabled]=true` on the invoice and is configured in Invoice settings. The Dashboard Invoice Editor supports manual selection and does not support automatic tax ID display (raw lines 58–105). See [[source-stripe-invoicing-taxes|invoice taxes]] and [[source-stripe-invoicing-customize#Tax IDs, customer language and addresses|invoice customization]].

## API scopes and type reference

The guide illustrates account Tax ID creation and deletion using top-level `/v1/tax_ids` routes. It uses Tax ID object IDs, up to 100 in the list, for account tax IDs on Invoice, Subscription and Subscription Schedule create and update routes, subject to the invoice finalization restriction. The v1 Invoice Create examples use `customer_account` for a customer-configured Account and `customer` for a Customer. See [[source-stripe-api-tax-ids#Customer-nested and top-level routes|Tax IDs API ownership routes]] (raw lines 36–56 and 106–156).

The capture includes a dated region and type matrix with a Stripe Tax calculation-impact column. Consult the exact row and its footnote for what Stripe describes. A linked Connect guide covers connected-account tax IDs separately (raw lines 158–331).

## Raw Sources

- [[raw/stripe-invoicing-taxes-account-tax-ids-2026-11-07|November 7, 2026 capture]]
