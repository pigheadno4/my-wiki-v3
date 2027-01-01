---
title: "November 2026 Download Tax Form PDF API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_reporting/forms/pdf"
raw_files:
  - "stripe-api-tax-reporting-forms-pdf-2026-11-07.md"
tags: [stripe, tax-reporting, connect, api]
---

## Download

The November 7, 2026 [[stripe|Stripe]] reference documents `GET https://files.stripe.com/v1/tax/forms/{id}/pdf`. It requires the Tax Form ID. The example sends a secret-key placeholder and `Stripe-Version: 2026-10-28.endive` (raw lines 9–15 and 23–26).

> [!warning] Contradiction
> The Returns block says the response is the form’s PDF file. The example Response block is labeled JSON and contains `{}`. The capture leaves the actual wire body and response headers unresolved (raw lines 17–21 and 28–30).

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US Connect tax report delivery, manual transmission and scoped download support.

## Related Pages

- [[stripe-tax-reporting-forms#List, retrieve, and PDF]] — distinguish download from retrieval of metadata.
- [[source-stripe-api-tax-reporting-forms-object]] — the Tax Form’s attributes.
- [[source-stripe-api-tax-reporting-forms-list]] — locate a form by payee.
- [[stripe-financial-reporting]] — separate Report Runs and result files.

## Raw Sources

- [[raw/stripe-api-tax-reporting-forms-pdf-2026-11-07|Download Tax Form PDF API, captured 2026-11-07]]
