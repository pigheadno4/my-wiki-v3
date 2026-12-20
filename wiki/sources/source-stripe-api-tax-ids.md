---
title: "November 2026 Tax IDs API Family"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_ids"
raw_files:
  - "stripe-api-tax-ids-2026-11-07.md"
tags: [stripe, tax, billing, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Tax IDs reference says a Customer or account can have one or multiple tax IDs. Customer and account tax IDs appear on their related invoices and credit notes (raw line 52).

- [[raw/stripe-changelog-acacia-2024-09-30-adds-tax-id-type-hr-oib-croatian-personal-id-number-2026-11-07]] — Acacia Croatian Personal Identification Number tax type.

- [[raw/stripe-changelog-acacia-2024-10-28-tax-ids-2026-11-07]] — 2024-10-28.acacia reference. Versioned Tax ID enum additions for the listed country and identifier pairs.

- [[raw/stripe-changelog-dahlia-2026-04-22-new-tax-id-types-support-2026-11-07]] — 2026-04-22.dahlia reference. Dated additional Tax ID type values.

## Customer-nested and top-level routes

| Operation | Customer-nested | Top-level |
| --- | --- | --- |
| Create | `POST /v1/customers/{customer_id}/tax_ids` | `POST /v1/tax_ids` |
| Retrieve | `GET /v1/customers/{customer_id}/tax_ids/{tax_id}` | `GET /v1/tax_ids/{tax_id}` |
| List | `GET /v1/customers/{customer_id}/tax_ids` | `GET /v1/tax_ids` |
| Delete | `DELETE /v1/customers/{customer_id}/tax_ids/{tax_id}` | `DELETE /v1/tax_ids/{tax_id}` |

The family map gives methods and paths. Use the individual operation references for their inputs, ownership and errors (raw lines 7–39).

- [[source-stripe-billing-customer-tax-ids#December 2024 Acacia tax IDs for 19 countries]] — 2024-12-18.acacia reference. Versioned tax ID enum and country scope.

- [[source-stripe-billing-customer-tax-ids#July 2026 Dahlia Canary Islands customer tax ID]] — 2026-07-29.dahlia reference. Dated Canary Islands customer tax ID enum and exact API scopes.

- [[source-stripe-invoicing-taxes-account-tax-ids]] — November 2026 Stripe guide — Account tax IDs.

## Customer events

The reference lists `customer.tax_id.created` when a tax ID is created for a Customer, `customer.tax_id.deleted` when one is deleted from a Customer, and `customer.tax_id.updated` when a Customer’s tax ID is updated. The map lists no update operation. The [[source-stripe-billing-customer-tax-ids#Key takeaways|Billing Customer Tax IDs guide]] separately covers verification and the event routes for v1 Customers and customer-configured Accounts (raw lines 41–54).

## Related Pages

- [[stripe-tax]] — Stripe Tax and billing context.
- [[source-stripe-billing-customer-tax-ids]] — customer ID management, display, and dated verification guidance.

- [[raw/stripe-api-tax-ids-delete-2026-11-07]] — Top-level Delete Tax ID operation with owner-specific scope.

## Raw Sources

- [[raw/stripe-api-tax-ids-2026-11-07|Tax IDs API family, captured 2026-11-07]]
