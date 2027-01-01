---
title: "Stripe — The Report Type object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reporting/report_type/object"
raw_files:
  - "stripe-api-reporting-report-type-object-2026-11-07.md"
tags: [stripe, api-v1, reporting, report-types]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A `reporting.report_type` object identifies a report definition, its data window, default columns, and version. The example is a non-live `balance.summary.1` definition (lines 9–31). See [[stripe-financial-reporting|Stripe Financial Reporting API]].

## Availability and schema

- `data_available_start` is the earliest available time, and `data_available_end` is the most recent. Both use Unix seconds. `updated` is the time the Report Type last changed (lines 36–40 and 51–52).
- `default_columns` lists columns included by default when the Type runs. The field is null when the Type lacks a `columns` parameter (lines 42–43).
- `version` identifies the Report Type version. The reference says versions reporting with the same ID have the same purpose and may differ in run parameters or result schemas (lines 54–55).

## Related Pages

- [[source-stripe-api-reporting-report-type]] — discovery and the Report Type update event.
- [[source-stripe-api-reporting-report-run-create]] and [[source-stripe-api-reporting-report-run-object]] — running a Type and reading the result.
- [[source-stripe-api-events-types#Selection and preview scope]] — v1 event selection rules.

## Raw Sources

- [[raw/stripe-api-reporting-report-type-object-2026-11-07|The Report Type object, captured 2026-11-07]]
