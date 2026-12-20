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

## List, retrieve, and PDF

- [[source-stripe-api-tax-reporting-forms-list|November 2026 List Tax Reporting Forms API]] — required payee, oldest-first ordering, and form-state and type filters.
- [[source-stripe-api-tax-reporting-forms-pdf|November 2026 Tax Form PDF download]] — Files host, required ID, and the PDF prose versus JSON fixture.

- [[raw/stripe-api-tax-reporting-forms-retrieve-2026-11-07]] — Retrieve a Tax Reporting Form by its form ID.

## Related routes

- [[source-stripe-accounting-integrations]] — Separate Connect accounting integrations and accounting connection scope.

- [[stripe-financial-reporting]] — Separate Report Runs and their result files.

## Sources

- [[raw/stripe-api-tax-reporting-forms-2026-11-07]] — Tax Reporting Forms family and operation map.
