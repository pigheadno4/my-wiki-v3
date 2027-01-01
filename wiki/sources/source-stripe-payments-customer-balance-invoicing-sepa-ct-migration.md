---
title: "Stripe — Migrate from SEPA Credit Transfers to EUR bank transfers with Invoicing or Billing"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/invoicing-sepa-ct-migration"
raw_files:
  - "stripe-payments-customer-balance-invoicing-sepa-ct-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 guide describes how existing Sources-based SEPA Credit Transfer users can migrate invoices and subscriptions to EUR bank transfers, verify bank details for the same customer in a sandbox and roll out the new method individually in live mode.

## Key takeaways and detail locators

- Check whether SEPA Credit Transfer was enabled in Invoice Template Settings or ever selected for an invoice or subscription. For API integrations with explicit payment methods, look for `sepa_credit_transfer` in `payment_settings.payment_method_types`. The guide applies only to legacy users. (L17–30)
- Activate EUR bank transfers in Payment methods settings. Integrations that relied on the legacy invoice template setting and omitted `payment_settings.payment_method_types` must explicitly include `customer_balance` in that array when migrating. (L32–34, L53)
- The optional single-customer test covers both the Dashboard and API. The guide recommends customer-configured Accounts for most use cases and also shows Customers v1. It describes Accounts v2 as generally available for Connect users and in public preview for others. Preview participants must specify a preview version. The example uses `2026-10-28.preview`. (L36–49, L55–90)
- Create a legacy invoice or subscription using `sepa_credit_transfer`. The API examples use `send_invoice` with `customer_account` for Accounts v2 or `customer` for Customers v1. For subscriptions, wait for the first invoice to be generated and finalized. Billing test clocks can speed this up. (L92–184)
- Record the legacy bank details from the invoice PDF or hosted page. Follow the linked Invoicing or Subscriptions bank transfer guide with the same test customer. The new integration coexists with Sources at this stage. After testing, confirm that the new invoice shows matching bank details. (L186–194)
- After sandbox testing, explicitly attach Bank Transfers to each live invoice or subscription. The guide says EUR bank transfers could not be enabled through Invoice Template Settings as a default for all invoices or subscriptions. (L196–198)

> [!warning] Contradiction
> The guide covers EUR SEPA Credit Transfers, but its Sources API deprecation notice directs ACH Credit Transfer users to the Payment Methods API and refers to USD Bank Transfer. It gives no SEPA removal date. (L5–13)

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-invoicing-sepa-ct-migration-2026-11-07|payments/customer-balance/invoicing-sepa-ct-migration · 2026-11-07]]
