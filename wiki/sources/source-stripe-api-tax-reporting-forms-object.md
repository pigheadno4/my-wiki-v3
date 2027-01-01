---
title: "November 2026 Tax Reporting Form Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax_reporting/forms/object"
raw_files:
  - "stripe-api-tax-reporting-forms-object-2026-11-07.md"
tags: [stripe, tax-reporting, connect, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines `tax.form`. The `payee` identifies whose volume the form represents. The `type` determines the matching details object. Nullable, expandable `corrected_by` points to a form that corrects this one if present (raw lines 47–69 and 82–95).

## Form state and direct filing

A form can be `draft`, when values can still change, or `finalized`. The separate `filing_statuses` array includes a jurisdiction's filing status only if the form was filed directly with that jurisdiction's tax authority (raw lines 70–71 and 85–92).

The non-live 2022 US 1099-K fixture shows a US country-level status of `accepted` and California status of `rejected`. Its response omits the declared form-level `status`. The fixture gives no rule for when that field is serialized and shows no observed government acceptance (raw lines 9–45 and 85–92).

The type enum covers AU-SERR, CA-MRDP, EU-DAC7, GB-MRDP, NZ-MRDP, and US 1099-K, 1099-MISC and 1099-NEC. See raw lines 94–128 for the type identifiers and metadata links.

- [[source-stripe-connect-1099-k#November 2026 Connect 1099-K state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-K.

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-MISC.

- [[source-stripe-connect-1099-nec#November 2026 Connect 1099-NEC state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-NEC.

- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]] — Dated Connect 1099 e-delivery, postal delivery and status evidence.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect tax reporting setup]] — Dated Connect Dashboard tax reporting setup and form operations.

## Related Pages

- [[stripe-tax-reporting-forms]] — form metadata and PDF routes.
- [[source-stripe-api-tax-reporting-forms-list]] — list by payee and filter by form state or type.
- [[source-stripe-api-tax-reporting-forms-pdf]] — separate PDF download.
- [[source-stripe-accounting-integrations#Connect scope]] — separate accounting export and mapping context.
- [[stripe-financial-reporting]] — separate Financial Reporting runs and results.

- [[raw/stripe-api-tax-reporting-forms-retrieve-2026-11-07]] — Retrieve a Tax Reporting Form by form ID. The fixture’s beta header has its own scope.

- [[raw/stripe-api-tax-reporting-forms-2026-11-07]] — Tax Reporting Forms family operation map. See separate form and Connect accounting sources for their own scope.

## Raw Sources

- [[raw/stripe-api-tax-reporting-forms-object-2026-11-07|Tax Reporting Form object, captured 2026-11-07]]
