---
title: "Stripe — The Report Run object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reporting/report_run/object"
raw_files:
  - "stripe-api-reporting-report-run-object-2026-11-07.md"
tags: [stripe, api-v1, reporting, report-runs, files]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. A `reporting.report_run` object includes an ID, the Report Type ID, the run parameters, and `livemode`, which indicates whether it ran on live or test data (lines 27–48). See [[stripe-financial-reporting|Stripe Financial Reporting API]].

## Status and result

| Status | Meaning |
| --- | --- |
| `pending` | Initial status when the Run is created. |
| `succeeded` | The Run completed successfully. `result` is the File object, and `succeeded_at` gives the completion timestamp in Unix seconds. |
| `failed` | The Run encountered an error. `error` carries a failure message. |

The result, success timestamp, and error fields are nullable. The non-live `balance.summary.1` object illustrates the pending state with all three fields null (lines 9–25, 38–42 and 50–57).

## Related Pages

- [[source-stripe-api-reporting-report-run]] — Report Runs family and event triggers.
- [[source-stripe-api-reporting-report-run-create]] — creation and per-type inputs.
- [[source-stripe-api-reporting-report-type-object]] and [[source-stripe-api-files-object]] — Report Type definition and File object.

## Raw Sources

- [[raw/stripe-api-reporting-report-run-object-2026-11-07|The Report Run object, captured 2026-11-07]]
