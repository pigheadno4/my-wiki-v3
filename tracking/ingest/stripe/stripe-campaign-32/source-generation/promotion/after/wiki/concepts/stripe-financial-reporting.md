---
title: "Stripe Financial Reporting API"
type: concept
category: technology
tags: [stripe, reporting, report-run, report-type, reconciliation]
---

## Overview

- [[source-stripe-api-reporting-report-type]] — Discover the available Stripe financial Report Types and their documented parameters.

- [[source-stripe-api-reporting-report-run]] — A Report Run uses a defined Report Type with a specific set of parameters.

## Report Types

- A [[source-stripe-api-reporting-report-type|Report Type]] has an enumerated ID for a defined report, such as Activity summary or Itemized payouts. The linked API Access to Reports guide documents the IDs and per-type parameters.
- The [[source-stripe-api-reporting-report-type-object|Report Type object]] exposes earliest and most recent available data times in Unix seconds. It gives default output columns when supported, and warns that versions can differ in run parameters or result schema.

- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation]] — Dated Connect 1099 calculation methods and reconciliation guidance.

- [[source-stripe-connect-margin-reports#November 2026 Connect Margin Reports|Connect Margin Reports]] — Live Dashboard monthly reports by platform, account or transaction, with attribution, adjustments and inclusion limits.

- [[source-stripe-connect-platform-earnings-report#November 2026 Connect platform earnings report]] — Platform earnings report, report-period scope and treatment of disconnected accounts.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded balance report]] — Connect embedded Balance report, account permissions and reporting scope.

## Report Runs

- A [[source-stripe-api-reporting-report-run|Report Run]] is an instance of a Report Type with specific parameters. Certain types can run only on live-mode data.
- The [[source-stripe-api-reporting-report-run-create|Report Run Create reference]] requires a Report Type ID. The request’s top-level `parameters` object is optional, and individual Report Types have their own required and optional inputs.

## Result files and events

- The [[source-stripe-api-reporting-report-run#Routes and events|Report Runs family]] lists `reporting.report_run.succeeded` for a requested run that completes successfully and `reporting.report_run.failed` for one that fails to complete.
- The [[source-stripe-api-reporting-report-run-object|Report Run object]] starts `pending`. A run that reaches `succeeded` populates the File `result` and `succeeded_at`. A run that reaches `failed` populates `error`.
- The [[source-stripe-api-reporting-report-type#Report Type updates|Report Types family]] says `reporting.report_type.updated` occurs when a Report Type updates, typically when a new day’s data becomes available.

## Related routes

- [[source-stripe-api-files-object]] — File object fields for the result exposed by a successful Report Run.

- [[source-stripe-api-events-types]] — Public v1 event catalog and event selection scope.

- [[source-stripe-payouts-reconciliation]] — Separate payout-to-balance-transaction reconciliation workflow.

- [[source-stripe-api-sigma-scheduled-queries-object]] — Separate Sigma Scheduled Query Run resource and file handling.

- [[source-stripe-api-v2-reporting-query-runs#April 2026 preview Reporting Query Runs API v2|April 2026 preview Reporting Query Runs API v2]] — SQL Query Run Create and Retrieve, five-minute result URLs, and query-run lifecycle events.

- [[source-stripe-connect-dashboard-understand-your-connect-business#Performance metrics and coverage]] — November 2026 Connect Dashboard metrics, the monthly reporting lag and supported charge scope.
- [[source-stripe-connect-network-cost-passthrough-platforms#Report and reconcile network costs|IC+ network cost reports]] — Monthly Report Runs, dated reporting categories and platform reconciliation joins.

- [[source-stripe-connect-dashboard-understand-your-connect-business#November 2026 Connect Dashboard reporting and metrics]] — Dated Connect Dashboard reporting, metrics and payment performance.

- [[raw/stripe-connect-direct-charge-buy-rate-reporting-overview-2026-11-07]] — Exact November Connect direct-charge buy-rate reporting overview.

- [[source-stripe-connect-network-cost-passthrough-platforms#November 2026 Connect network cost passthrough]] — Dated platform network cost reporting and fee scope.

## Sources

- [[source-stripe-api-reporting-report-run]] — 2026-11-07 Report Run family, operations, and events.
- [[source-stripe-api-reporting-report-type]] — 2026-11-07 Report Types family, discovery, and update event.
