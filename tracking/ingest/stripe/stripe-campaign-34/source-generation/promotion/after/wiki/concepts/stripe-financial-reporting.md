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

- [[source-stripe-data-connect-analytical-data-payments#November 2026 Connect analytical payments data]] — Connect analytical payments schemas and reporting boundaries.

## Report Runs

- A [[source-stripe-api-reporting-report-run|Report Run]] is an instance of a Report Type with specific parameters. Certain types can run only on live-mode data.
- The [[source-stripe-api-reporting-report-run-create|Report Run Create reference]] requires a Report Type ID. The request’s top-level `parameters` object is optional, and individual Report Types have their own required and optional inputs.

- [[source-stripe-data-api-reports#November 2026 Data API Reports v2]] — Reports v2 preview templates, reuse criteria, results and delivery.

## Result files and events

- The [[source-stripe-api-reporting-report-run#Routes and events|Report Runs family]] lists `reporting.report_run.succeeded` for a requested run that completes successfully and `reporting.report_run.failed` for one that fails to complete.
- The [[source-stripe-api-reporting-report-run-object|Report Run object]] starts `pending`. A run that reaches `succeeded` populates the File `result` and `succeeded_at`. A run that reaches `failed` populates `error`.
- The [[source-stripe-api-reporting-report-type#Report Type updates|Report Types family]] says `reporting.report_type.updated` occurs when a Report Type updates, typically when a new day’s data becomes available.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization]] — Cloud storage object paths, manifests, operation types and formats.

- [[source-stripe-data-api-reports#November 2026 Data API Reports v2]] — Reports v2 preview templates, reuse criteria, results and delivery.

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

- [[raw/stripe-data-2026-11-07]] — Stripe data documentation hub with Sigma, reporting and Data Pipeline navigation.

- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access]] — Data Pipeline warehouse and cloud-storage access options and conditions.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports]] — Data Pipeline cloud storage exports and provider-specific delivery.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage#November 2026 Data Pipeline delivery to Amazon S3]] — Outbound Data Pipeline S3 connection, permissions and delivery boundaries.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage#November 2026 Data Pipeline delivery to Azure Blob Storage]] — Azure Blob Storage export access, connection setup and delivery behavior.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#November 2026 Data Pipeline cloud storage connection management]] — Cloud storage destination management, status and delivery scope.

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage#November 2026 Data Pipeline delivery to Google Cloud Storage]] — Google Cloud Storage export setup, permissions and delivery conditions.

- [[source-stripe-data-analytics#November 2026 Analytics API]] — Analytics API querying, dimensions and result behavior.

- [[source-stripe-data-api#November 2026 Stripe Data API overview]] — Data API route choice, report and query jobs, events and data access.

- [[source-stripe-data-api-search#November 2026 Data API resource search]] — Search across catalogs within the authenticated account’s accessible resources.

- [[raw/stripe-data-data-pipeline-2026-11-07]] — Data Pipeline documentation navigation hub.

- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness]] — Data Pipeline destination freshness and scheduled data availability.

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#November 2026 hosted Data Pipeline real-time PostgreSQL sync]] — Hosted Data Pipeline PostgreSQL sync overview and managed replication scope.

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure#November 2026 configuring hosted PostgreSQL Data Pipeline sync]] — Hosted PostgreSQL replication setup, database privileges and troubleshooting.

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema#November 2026 hosted Data Pipeline PostgreSQL schema]] — Hosted PostgreSQL synchronization schema and relationship handling.

- [[source-stripe-data-export-customizations#November 2026 Stripe Data Pipeline export customizations]] — Data Pipeline sync pauses, scheduled loads and supported Dashboard CSV report delivery.

- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works]] — Sigma Dashboard schema browser, queries and scheduled workflows.

- [[source-stripe-data-import-external-data-connectors-s3#November 2026 Data Management inbound Amazon S3 connector]] — General inbound S3 import, formats, credentials and cadence.

- [[source-stripe-data-query-all-fees-data#November 2026 querying Stripe itemized fees data]] — Itemized fees data, fee attribution and query scope.

- [[source-stripe-data-query-billing-data#November 2026 querying Billing data with Sigma]] — Sigma Billing data joins, examples and metered usage boundaries.

- [[source-stripe-data-query-connect-data#November 2026 querying Connect data]] — Connect SQL query paths for charges, transfers and account context.

- [[source-stripe-data-query-tax-data#November 2026 Stripe Tax data queries]] — November 2026 Sigma and Data Pipeline guide to tax transaction, item and jurisdiction joins, currency-safe aggregation, and reporting examples.
- [[source-stripe-data-query-transactions#November 2026 Stripe transactional data queries]] — November 2026 ledger-first SQL joins for fees, refunds and automatic payout attribution.

- [[source-stripe-data-query-issuing-data#November 2026 Stripe Issuing data queries]] — Issuing ledger and card activity SQL with distinct Connect versus account scope.

## Sources

- [[source-stripe-api-reporting-report-run]] — 2026-11-07 Report Run family, operations, and events.
- [[source-stripe-api-reporting-report-type]] — 2026-11-07 Report Types family, discovery, and update event.
