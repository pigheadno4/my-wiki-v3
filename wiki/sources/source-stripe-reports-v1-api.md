---
title: "Stripe — Run a report from the Reports v1 API"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-financial-reporting]
canonical_url: "https://docs.stripe.com/reports/v1-api"
raw_files:
  - "stripe-reports-v1-api-2026-12-29.md"
---

## December 29, 2026 · Run a report from the Reports v1 API

Stripe’s Reports v1 API guide covers generating and downloading financial reports for existing integrations. Stripe directs new integrations to the Reports v2 API at `/v2/data/reports` and `/v2/data/report_runs`.

- Use a live-mode API key. Restricted keys need `report_runs_and_report_types_read` to create runs and retrieve report types and runs. Store the key in an environment variable or secrets manager.
- Check the `ReportType` availability bounds in Unix seconds and supply the required parameters for that report type. Report eligibility varies by user.
- For automation, explicitly subscribe a live-mode webhook to `reporting.report_type.updated` and verify incoming signatures. Stripe publishes updates at 00:00 and 12:00 UTC. All-events subscriptions, Connect webhook endpoints and sandboxes do not receive these updates. Retrieve the report type between notifications to check for newer data.
- A `ReportRun` starts `pending`. On `succeeded`, download the file at `result.url` using your API key. Stripe recommends handling `reporting.report_run.failed` like an HTTP 500 response. Dashboard runs do not trigger reporting webhooks.
- CSV amounts use major currency units, while API resources use integer minor units. For example, USD 10 appears as `10.00` in CSV and `1000` in the API.
- Stripe may throttle concurrent runs per account. After HTTP 429, wait for some pending runs to finish before requesting more.

Evidence — [[raw/stripe-reports-v1-api-2026-12-29|Run a report from the Reports v1 API, December 29]] · L9–21 covers integration choice and key permissions. L23–56 covers data availability, Unix timestamps and update webhook restrictions. L58–136 covers run parameters, status, authenticated file retrieval and monetary units. L138–149 covers completion, failure and the Dashboard exception. L151–163 covers live-mode automation, eligibility and concurrent-run throttling.

## Related

[[stripe]] · [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-v1-api-2026-12-29|December 29, 2026 · Run a report from the Reports v1 API]]

