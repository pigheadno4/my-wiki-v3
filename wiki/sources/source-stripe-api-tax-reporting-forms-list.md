---
title: "November 2026 List Tax Reporting Forms API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_reporting/forms/list"
raw_files:
  - "stripe-api-tax-reporting-forms-list-2026-11-07.md"
tags: [stripe, tax-reporting, connect, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/tax/forms` for previously created tax reporting forms. It returns the oldest forms first. The required `payee` is the payee whose volume the form represents. The example selects an account payee and sends `Stripe-Version: 2026-10-28.endive; retrieve_tax_forms_beta=v1` (raw lines 5–17 and 66–69).

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US Connect tax report delivery, manual transmission and scoped download support.

## Filters and pagination

Use `status` to filter for `draft` or `finalized`. The optional `type` filter selects a form type. Omitting it allows current and future types, so the reference directs integrations that expect a single type to pass it explicitly (raw lines 80–111).

Pagination uses optional `ending_before` and `starting_after` object IDs. `limit` ranges from 1 to 100 and defaults to 10. The result has an array of up to `limit` forms, with an empty `data` array at exhaustion. The Returns paragraph uses the unrelated phrase “charge `starting_after`,” while the operation, collection, and generic cursor definitions concern tax forms and object IDs (raw lines 71–78 and 113–115).

## Example scope

The non-live US 1099-K example shows an accepted filing status for the country and a rejected filing status for California. Those are separate jurisdiction records, distinct from the form-state filter. The fixture supplies no observed filing result (raw lines 19–64 and 80–84).

## Related Pages

- [[stripe-tax-reporting-forms#List, retrieve, and PDF]] — form retrieval and separate document download.
- [[source-stripe-api-tax-reporting-forms-object]] — form metadata and status fields.
- [[source-stripe-accounting-integrations]] — separate accounting export and mapping routes.

## Raw Sources

- [[raw/stripe-api-tax-reporting-forms-list-2026-11-07|List Tax Reporting Forms API, captured 2026-11-07]]
