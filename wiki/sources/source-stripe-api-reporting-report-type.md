---
title: "Stripe — Report Types API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/reporting/report_type"
raw_files:
  - "stripe-api-reporting-report-type-2026-11-07.md"
tags: [stripe, api-v1, reporting, report-types]
---

## Overview

This [[stripe|Stripe]] API family reference was captured on 2026-11-07. A Report Type identifies a particular kind of report, such as Activity summary or Itemized payouts, by an enumerated ID. The [API Access to Reports guide](https://docs.stripe.com/reporting/statements/api.md) lists IDs and their required or optional report parameters. Certain types can be run only on live-mode data and raise an error when queried without a live-mode key (lines 22–24).

The family maps `GET /v1/reporting/report_types/{id}` to Retrieve and `GET /v1/reporting/report_types` to List (lines 7–15).

## Report Type updates

`reporting.report_type.updated` occurs when a Report Type is updated, typically when a new day’s data becomes available. Report Run completion has separate events. See [[source-stripe-api-events-types]] for the public v1 event catalog, and [[stripe-financial-reporting|Stripe Financial Reporting API]] for the related workflow (lines 17–20).

## Related Pages

- [[source-stripe-api-reporting-report-type-object]] — Report Type fields and availability window.
- [[source-stripe-api-reporting-report-run]] — Report Run lifecycle and completion events.
- [[raw/stripe-api-reporting-report-type-retrieve-2026-11-07|Retrieve a Report Type]] and [[raw/stripe-api-reporting-report-type-list-2026-11-07|List all Report Types]] — exact operation references.

## Raw Sources

- [[raw/stripe-api-reporting-report-type-2026-11-07|Report Types API family, captured 2026-11-07]]
