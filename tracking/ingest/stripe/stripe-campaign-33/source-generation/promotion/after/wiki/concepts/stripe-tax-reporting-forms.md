---
title: "Stripe Tax Reporting Forms"
type: concept
category: technology
tags: [stripe, tax, tax-reporting, connect, filing]
---

## Overview

A Stripe Tax Reporting Form represents a payee’s volume. Its type has a matching details object. See [[source-stripe-api-tax-reporting-forms-object|the Tax Reporting Form object]].

## Form states and filing fields

Draft form values can change. Form finalization is a separate field from jurisdiction filing status. Stripe includes a filing status for a jurisdiction only if the form was filed directly with that jurisdiction’s tax authority. [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing|Object reference]].

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing|November 2026 Connect 1099-MISC state filing]] — See the dated 2026-season 1099-MISC state matrix, federal box thresholds, Dashboard filing routes, state IDs and payee delivery timing.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect tax reporting setup|2026 Dashboard tax reporting setup]] — Platform roles, seasonal dates, readiness overrides and payee delivery.

- [[source-stripe-connect-platform-tax-reporting-missing-information#November 2026 non-US platform tax missing information]] — Non-US tax reporting remediation for missing or invalid details in private preview.

## List, retrieve, and PDF

- [[source-stripe-api-tax-reporting-forms-list|November 2026 List Tax Reporting Forms API]] — required payee, oldest-first ordering, and form-state and type filters.
- [[source-stripe-api-tax-reporting-forms-pdf|November 2026 Tax Form PDF download]] — Files host, required ID, and the PDF prose versus JSON fixture.

- [[raw/stripe-api-tax-reporting-forms-retrieve-2026-11-07]] — Retrieve a Tax Reporting Form by its form ID.

- [[source-stripe-connect-deliver-tax-forms#Platform-built delivery with the preview API]] — November 2026 guide with private-preview List and PDF request examples and the webhook endpoint requirement.

- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]] — Dated Connect 1099 e-delivery, postal delivery and status evidence.

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US Connect tax report delivery, manual transmission and scoped download support.

## Related routes

- [[source-stripe-accounting-integrations]] — Separate Connect accounting integrations and accounting connection scope.

- [[stripe-financial-reporting]] — Separate Report Runs and their result files.

- [[source-stripe-connect-1099-k#November 2026 Connect 1099-K state filing|November 2026 Connect 1099-K state filing]] — Route 2026 Form 1099-K state filings to the dated threshold matrix, State Portal, CFSF, withholding and deadline guidance.
- [[source-stripe-connect-1099-nec#November 2026 Connect 1099-NEC state filing|November 2026 Connect 1099-NEC state filing]] — See the dated 2026-season 1099-NEC matrix and guidance for state filing responsibility, withholding exports, required IDs and the Dashboard filing date.
- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation|November 2026 Connect 1099 calculation and reconciliation]] — See the dated Connect calculation and reconciliation guide for fee and refund treatment, UTC tax-year matching and the payout reversal and manual adjustment boundaries.

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-MISC.

- [[source-stripe-connect-tax-id-additional-verification#November 2026 Connect Tax ID Additional Verification]] — Dated US private-preview guide for name and TIN verification and payment or payout enforcement choices.
- [[source-stripe-connect-correct-tax-forms#November 2026 Connect tax form corrections]] — Dated Connect guide for accepted-form corrections, rejection routing and form versus Account edits.
- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]] — Dated Connect guide for recipient channels, consent and postal delivery.
- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 Connect W-8 and W-9 dashboard collection]] — Dated Dashboard setup, enforcement and CSV validation for W-8 and W-9 collection.
- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form e-delivery|Connect tax form e-delivery]] — 2026 interface eligibility, outreach and consent timing, exact-form TIN validation and correction gates.
- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect tax forms missing information|Missing 1099 tax information]] — Dashboard diagnosis, TIN mismatch versus grouping, and Account versus form updates.

- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]] — Dated Connect Dashboard filing windows and filing inputs.

- [[raw/stripe-connect-modify-tax-forms-2026-11-07]] — Exact November tax-form change variant selector.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax support FAQs]] — Express Dashboard support on consent, form availability, tax details and platform contact.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form walkthrough]] — Express Dashboard tax walkthrough for e-delivery, verification and form retrieval.

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview]] — Non-US Platform Tax Reporting scope, availability and supported workflow.

- [[source-stripe-connect-platform-tax-reporting-collection#November 2026 non-US platform tax data collection]] — Non-US platform tax data collection, validation and verification in private preview.

- [[source-stripe-connect-platform-tax-reporting-generate-reports#November 2026 non-US platform tax report generation]] — Non-US platform tax report generation and filing feedback in private preview.

- [[source-stripe-connect-platform-tax-reporting-modify#November 2026 non-US platform tax report modifications]] — Non-US platform tax report edits and correction scope in private preview.

- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect 1099 verification and payout eligibility]] — US Connect verification data and capability-related payout threshold scope.

- [[source-stripe-connect-split-tax-forms#November 2026 Connect split 1099 tax forms]] — Connect split 1099 forms in the stated correction and ownership workflow.

- [[raw/stripe-connect-supported-embedded-components-documents-2026-11-07]] — Embedded Documents 1099 display and consent navigation capture.

- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 Connect W-8 and W-9 collection eligibility and forms]] — Connect W-8 and W-9 eligibility, forms and collection options.

- [[source-stripe-connect-w8-w9-tax-forms-manage#November 2026 managing Connect W-8 and W-9 requests]] — W-8 and W-9 request states, withdrawal, export and job constraints.

## Sources

- [[raw/stripe-api-tax-reporting-forms-2026-11-07]] — Tax Reporting Forms family and operation map.
