---
title: "Stripe — Create a Report Run"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reporting/report_run/create"
raw_files:
  - "stripe-api-reporting-report-run-create-2026-11-07.md"
tags: [stripe, api-v1, reporting, report-runs]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/reporting/report_runs` creates a Report Run and starts processing it. Pass the required `report_type` ID. The endpoint marks the top-level `parameters` object optional. Individual Report Types have their own required and optional inputs, listed in the [API Access to Reports guide](https://docs.stripe.com/reporting/statements/api.md). Certain Report Types require a live-mode API key (lines 5–7 and 40–50).

- [[raw/stripe-changelog-basil-2025-07-30-america-coyhaique-timezone-2026-11-07]] — 2025-07-30.basil reference. America/Coyhaique Report Run Create parameter addition.

## Example scope

The `2026-10-28.endive` example passes `balance.summary.1` with `parameters[interval_start]` and `parameters[interval_end]`. The returned non-live Run has `status: pending` and null `result`, `error`, and `succeeded_at`. It illustrates creation before report completion (lines 11–38).

## Related Pages

- [[stripe-financial-reporting]] and [[source-stripe-api-reporting-report-run]] — reporting lifecycle and events.
- [[source-stripe-api-reporting-report-type]] and [[source-stripe-api-reporting-report-run-object]] — Type definition and Run fields.
- [[source-stripe-payouts-reconciliation]] — separate payout reconciliation workflow.

## Raw Sources

- [[raw/stripe-api-reporting-report-run-create-2026-11-07|Create a Report Run, captured 2026-11-07]]
