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

## List, retrieve, and PDF

- [[source-stripe-api-tax-reporting-forms-list|November 2026 List Tax Reporting Forms API]] — required payee, oldest-first ordering, and form-state and type filters.
- [[source-stripe-api-tax-reporting-forms-pdf|November 2026 Tax Form PDF download]] — Files host, required ID, and the PDF prose versus JSON fixture.

- [[raw/stripe-api-tax-reporting-forms-retrieve-2026-11-07]] — Retrieve a Tax Reporting Form by its form ID.

## Related routes

- [[source-stripe-accounting-integrations]] — Separate Connect accounting integrations and accounting connection scope.

- [[stripe-financial-reporting]] — Separate Report Runs and their result files.

- [[source-stripe-connect-1099-k#November 2026 Connect 1099-K state filing|November 2026 Connect 1099-K state filing]] — Route 2026 Form 1099-K state filings to the dated threshold matrix, State Portal, CFSF, withholding and deadline guidance.
- [[source-stripe-connect-1099-nec#November 2026 Connect 1099-NEC state filing|November 2026 Connect 1099-NEC state filing]] — See the dated 2026-season 1099-NEC matrix and guidance for state filing responsibility, withholding exports, required IDs and the Dashboard filing date.
- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation|November 2026 Connect 1099 calculation and reconciliation]] — See the dated Connect calculation and reconciliation guide for fee and refund treatment, UTC tax-year matching and the payout reversal and manual adjustment boundaries.

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-MISC.

## Sources

- [[raw/stripe-api-tax-reporting-forms-2026-11-07]] — Tax Reporting Forms family and operation map.
