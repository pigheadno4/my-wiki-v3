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

- [[source-stripe-reports]] — November 2026 reporting overview covering free reports, advanced accounting tools, scheduling and Revenue Recognition export formats.

- [[source-stripe-reports-activity-breakdown]] — November 2026 Dashboard guide to platform account activity breakdown, inherited report settings and filtered CSV exports.
- [[source-stripe-reports-all-fees]] — November 2026 Fees report guide to transaction attribution, date selection, balance reconciliation, organization exports and version 2 report schemas.

> [!warning] Contradiction
> The Fees report guide excluded fees invoiced after service use but documented invoice settlement fields without clarifying their coverage. See [[source-stripe-reports-all-fees]].

- [[source-stripe-reports-api]] — November 2026 Reports API overview of Dashboard CSV report categories and scheduled or on-demand access.
- [[source-stripe-reports-balance]] — November 2026 Dashboard Balance summary guide covering period reconciliation, balance timing, export limits and versioned Reporting API tables.
- [[source-stripe-reports-balance-transaction-types]] — November 2026 balance transaction type guide covering activity triggers, account balance effects and accounting classification.
- [[source-stripe-reports-metadata]] — November 2026 guide to financial report metadata columns, persistent key limits and the connected account Dashboard exception.
- [[source-stripe-reports-multiple-accounts]] — November 2026 Dashboard guide to multi-account consolidation, settlement currency, download permissions, export formats and file limits.
- [[source-stripe-reports-options]] — November 2026 Dashboard financial report configuration guide covering filters, download timing and exceptions, Connect visibility and scheduling.
- [[source-stripe-reports-payout-reconciliation]] — November 2026 Dashboard payout reconciliation guide covering automatic payout matching, export limits, failed payouts and versioned Reporting API columns.
- [[source-stripe-api-v2-reporting-query-runs#November 2026 · reports/query-runs]] — November 2026 Reporting Query Runs guide covering Sigma access, organization scope, result retrieval, operating limits and the replacement API for new integrations.
- [[source-stripe-reports-report-types-balance]] — November 2026 Balance report reference covering versioned API parameters, CSV defaults and reconciliation of activity, payouts and balances.
- [[source-stripe-reports-report-types-connect]] — November 2026 Connect report reference covering account selection, versioned run parameters, CSV defaults and reconciliation fields.
- [[source-stripe-reports-report-types-fees]] — November 2026 Fees report guide covering six versioned report types, date and invoice-month parameters, CSV tax treatment and deprecated columns.
- [[source-stripe-reports-report-types-financial-accounts]] — November 2026 Financial account report guide covering reconciliation, connected-account filters and version-specific CSV columns.
- [[source-stripe-reports-report-types-payout-reconciliation]] — November 2026 payout reconciliation reference covering versioned report IDs, run parameters, CSV defaults and transaction matching fields.
- [[source-stripe-reports-report-types-tax]] — November 2026 Tax report reference covering run parameters, CSV schemas and restricted-key access for itemized, summarized and Connect platform exports.
- [[source-stripe-reports-reporting-categories]] — November 2026 guide to balance transaction types, reporting categories and partial-capture reversals.

> [!warning] Contradiction
> The prose grouped Connect platform fee refunds under `fee` (L17), while the table mapped `application_fee_refund` to `platform_earning_refund` (L46). See [[source-stripe-reports-reporting-categories]].

- [[source-stripe-reports-reserves]] — November 2026 Dashboard guide to the Reserve releases report, scheduled amounts, processing dates, data freshness and CSV exports.
- [[source-stripe-reports-select-a-report]] — November 2026 report selection guide covering accounting models, reporting dates and a worked reconciliation across Balance and Payout reconciliation reports.
- [[source-stripe-reports-v2-api]] — November 2026 guide to the deprecated Reports API v2 private preview, Organization account selection, file retrieval, operational limits and successor API.
- [[source-stripe-reports-v2-api-supported-reports]] — November 2026 deprecated v2 Reporting API catalog with environment-specific report IDs, connected-account variants and aggregation limits.

- [[source-stripe-plan-integration-get-started-reporting-reconciliation]] — November 2026 integration planning guide to payout matching, financial report selection and automation, balance reconstruction and custom Sigma reporting.

- [[source-stripe-network-sponsor-reporting]] — Related November 2026 guide to network sponsor CSV reports delivered over SFTP, including clearing reconciliation limits and merchant reporting schedules.


- [[source-stripe-api-reporting-report-run]] — 2026-11-07 Report Run family, operations, and events.
- [[source-stripe-api-reporting-report-type]] — 2026-11-07 Report Types family, discovery, and update event.

## December 2026 documentation

- [[source-stripe-reports-report-types-connect#December 29, 2026 · Connect report|Connect report]] — December 2026 Stripe Connect report reference for platforms covering connected-account payout selection, balance-impact timestamps and optional Terminal identifiers in date-ranged reconciliation version 7.
- [[source-stripe-changelog-endive-2026-10-28-data-api#December 29, 2026 · Adds the Queries and Reports API for querying your Stripe data with SQL|Adds the Queries and Reports API for querying your Stripe data with SQL]] — Stripe `2026-10-28.preview` release note on `/v2/data` SQL queries, Stripe-defined reports and migration from Sigma and earlier Reporting APIs.

- [[source-stripe-data#December 29, 2026 · Stripe data|Stripe data]] — December 2026 Stripe data overview covering scheduled CSV exports, Google Cloud Storage imports and outbound Data Pipeline sync.
- [[source-stripe-data-api-query-runs#December 29, 2026 · Queries API|Queries API]] — Stripe `Queries API` guide with `2026-10-28.preview` examples for ad-hoc SQL runs, cached results and shared result data limits.
- [[source-stripe-data-analytics-supported-metrics#December 29, 2026 · Supported metrics|Supported metrics]] — December 2026 Stripe `Metrics API` catalog covering paid subscriber counts, churn calculations, payment and Checkout dimensions, usage and Connect query restrictions.
- [[source-stripe-data-query-data#December 29, 2026 · Query business data|Query business data]] — December 2026 Stripe guide to querying business and product data with Stripe Sigma, Data Pipeline and the `Queries`, `Reports` and `Metrics` APIs.
- [[source-stripe-data-schema#December 29, 2026 · Stripe data schema|Stripe data schema]] — December 2026 Stripe data schema guide to discovering and verifying Stripe Sigma tables and columns with the `Schemas API` in the `analytical` dataset.

- [[source-stripe-reports-v1-api#December 29, 2026 · Run a report from the Reports v1 API|Run a report from the Reports v1 API]] — Stripe Reports v1 API guide for existing integrations using live-mode keys to automate financial report runs and download CSV results. Stripe directs new integrations to Reports v2.

- [[source-stripe-reports-report-types-payout-reconciliation#December 29, 2026 · Payout reconciliation report|Payout reconciliation report]] — Stripe Payout reconciliation report reference for choosing versioned API parameters and matching payouts by balance-impact interval or payout ID.

- [[source-stripe-reports-report-types-balance#December 29, 2026 · Balance report|Balance report]] — Stripe Balance report reference covering versioned API parameters, CSV schemas, Link funding sources and Stripe Tax refresh timing.

- [[source-stripe-reports-payout-reconciliation#December 29, 2026 · Payout reconciliation report|Payout reconciliation report]] — December 2026 Stripe payout reconciliation guide covering automatic payout matching, balance transaction timing and Reporting API interval boundaries.
- [[source-stripe-reports-balance#December 29, 2026 · Balance summary report|Balance summary report]] — December 2026 Balance summary guide covering period reconciliation, export limits and Link funding sources in `balance_change_from_activity.itemized.7`.
- [[source-stripe-reports-report-types-tax#December 29, 2026 · Tax report|Tax report]] — December 2026 Stripe Tax report reference covering export parameters, CSV schemas, itemized taxability reasons and restricted-key access.
- [[source-stripe-connect-margin-reports#December 29, 2026 · Connect margin reports|Connect margin reports]] — December 2026 Stripe Connect margin reports guide for monthly platform, connected-account and transaction profitability analysis.
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#December 29, 2026 · Cloud storage file organization|Cloud storage file organization]] — December 2026 Stripe Data Pipeline guide to cloud storage directories, dataset SUCCESS files and refresh intervals.
- [[source-stripe-data-api-reports#December 29, 2026 · Run a report from the Reports v2 API|Run a report from the Reports v2 API]] — Stripe Reports v2 preview guide for running financial report templates, retrieving results and handling shared result data limits.
- [[source-stripe-reports-all-fees#December 29, 2026 · Fees report|Fees report]] — December 2026 Stripe Fees report guide to tax invoice reconciliation, transaction attribution, organization exports and version 2 report schemas.
- [[source-stripe-data-api#December 29, 2026 · Access Stripe data with the API|Access Stripe data with the API]] — December 2026 Stripe Data API guide to choosing SQL or report runs, checking cached results and handling shared result data limits.
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure#December 29, 2026 · Configure Postgres for real-time syncing|Configure Postgres for real-time syncing]] — December 2026 Stripe Data Pipeline PostgreSQL setup guide covering provider version requirements, Supabase connection choices and managed schemas.
- [[source-stripe-reports-activity-breakdown#December 29, 2026 · Activity breakdown|Activity breakdown]] — December 2026 Stripe Dashboard guide to platform account transaction drilldowns and automatic payout trace IDs in Payout reconciliation.
- [[source-stripe-data-access-data-in-warehouse#December 29, 2026 · How Data Pipeline works|How Data Pipeline works]] — Stripe Data Pipeline overview for choosing a sync model, checking warehouse and cloud storage delivery, and locating sandbox data.
- [[source-stripe-data-api-search#December 29, 2026 · Search data resources|Search data resources]] — Stripe `Data Search API` preview guide for finding account-accessible schemas, metrics and reports through the API or MCP.
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors#December 29, 2026 · Resolve common errors with real-time sync to Postgres|Resolve common errors with real-time sync to Postgres]] — Stripe Data Pipeline troubleshooting guide for Supabase connection methods and Postgres sync errors, stale data and backfills.
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#December 29, 2026 · Diagnose connection issues with cloud storage|Diagnose connection issues with cloud storage]] — Stripe Data Pipeline troubleshooting guide for cloud storage connections, Azure authentication checks and missing tables.
- [[source-stripe-data-import-external-data-connectors-apple-app-store#December 29, 2026 · Import data from the Apple App Store®|Import data from the Apple App Store®]] — December 2026 Stripe Apple App Store connector guide covering daily financial report imports and Revenue Recognition processing time.
- [[source-stripe-data-analyze-with-ai#December 29, 2026 · Analyze your data with AI|Analyze your data with AI]] — December 2026 guide to read-only Stripe data analysis with AI agents, `Queries API` pricing and the seasonal dashboard removal warning.
- [[source-stripe-reports-reporting-categories#December 29, 2026 · Reporting categories and types|Reporting categories and types]] — Stripe reporting categories guide covering partial-capture reconciliation before and from API version `2025-03-31.basil` and transfer reversal mappings.
