---
title: "Stripe — Report Runs API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reporting/report_run"
raw_files:
  - "stripe-api-reporting-report-run-2026-11-07.md"
tags: [stripe, api-v1, reporting, report-runs]
---

## Overview

This [[stripe|Stripe]] API family reference was captured on 2026-11-07. A Report Run is an instance of a Report Type with specific run parameters. Creating the Run starts processing. After a successful run, the result is represented by a reference to a File. Certain report types can run only on live-mode data and raise an error when queried without a live-mode key (lines 29–31). See [[stripe-financial-reporting|Stripe Financial Reporting API]].

## Routes and events

The family lists `POST /v1/reporting/report_runs` for Create, `GET /v1/reporting/report_runs/{id}` for Retrieve, and `GET /v1/reporting/report_runs` for List (lines 7–19).

`reporting.report_run.succeeded` signals a requested run that completed successfully. `reporting.report_run.failed` signals a requested run that failed to complete (lines 21–27).

## Related Pages

- [[source-stripe-api-reporting-report-run-create]] — Create requests and parameters.
- [[raw/stripe-api-reporting-report-run-retrieve-2026-11-07|Retrieve a Report Run]] and [[raw/stripe-api-reporting-report-run-list-2026-11-07|List all Report Runs]] — exact operation references. Use the optional `created` filter to list runs in a creation-date interval (List raw lines 47–48).
- [[source-stripe-api-reporting-report-run-object]] — Report Run object and result fields.
- [[source-stripe-api-reporting-report-type]] — Report Type definitions and update event.
- [[source-stripe-api-files-object]] — File object.
- [[source-stripe-api-events-types]] — public v1 snapshot event catalog.
- [API Access to Reports](https://docs.stripe.com/reporting/statements/api.md) — provider overview.

- [[source-stripe-api-reporting-report-type-object]] — Report Type definition and defaults.

## Raw Sources

- [[raw/stripe-api-reporting-report-run-2026-11-07|Report Runs API family, captured 2026-11-07]]
