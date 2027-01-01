---
title: "Stripe Data Pipeline Warehouse Access"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse"
raw_files:
  - "stripe-data-access-data-in-warehouse-2026-12-29.md"
  - "stripe-data-access-data-in-warehouse-2026-11-07.md"
tags: [stripe, data-pipeline, warehouse, reporting, organizations]
---

## December 29, 2026 · How Data Pipeline works

Stripe Data Pipeline syncs Stripe data without code to Postgres, a data warehouse or cloud storage for application queries or financial analysis. The sync model determines the available datasets, schema and update timing.

- Stripe excludes customers, businesses and users in India. Dataset availability also varies with regional product availability and regulations.
- For Snowflake, Amazon Redshift, Databricks and BigQuery, core data is accessible within 12 hours of accepting the share. Stripe sends Parquet files to Google Cloud Storage, Azure Blob Storage or Amazon S3 locations you own. Both routes describe full loads every 3 hours after the initial load, with some tables on different schedules. The destination section gives no Postgres delivery schedule.
- Warehouse data uses `STRIPE` for live mode and `STRIPE_TESTMODE` for sandboxes. Filter by `merchant_id` to distinguish accounts. For sandbox data, use the specific sandbox merchant ID.

On November 7, 2026, the introduction described general exports, and the sandbox instructions named `TESTMODE` despite the schema table naming `STRIPE_TESTMODE` (lines 9, 44–45, 104). On December 29, 2026, the introduction explicitly includes Postgres, application queries and sync-model choices, and the sandbox instructions now agree with the table on `STRIPE_TESTMODE` (lines 9, 44–45, 104). Both captures retain the same warehouse and cloud storage delivery terms (lines 20–36).

Evidence — [[raw/stripe-data-access-data-in-warehouse-2026-12-29|How Data Pipeline works, December 29]] · Lines 9–18 cover sync choices and India. Destination support, lines 20–36, covers delivery. Database schemas, lines 38–47, and Sandbox support, lines 100–104, cover filtering. Lines 49–58 cover Organization controls and line 98 qualifies refresh schedules.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Data Pipeline warehouse access

The November 7 [[stripe|Stripe]] overview describes managed Data Pipeline export so a business can work with Stripe data alongside its own data. It excludes customers, businesses and users in India. The guide's example joins an internal order's transaction identifier to `balance_transactions.id` to retrieve amounts, fees and payout reference data. [Scope](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L9-L18) · [Example join](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L60-L92)

### Destinations and delivery

| Destination | Delivery in the overview |
| --- | --- |
| Snowflake, Amazon Redshift, Databricks or BigQuery | Stripe sends a data share. Core data is accessible within 12 hours of accepting the share. The overview describes full loads every three hours after the initial load. |
| Google Cloud Storage, Azure Blob Storage or Amazon S3 | Stripe sends Parquet files to storage the recipient owns. The overview describes new full loads every three hours after the initial load. |

Stripe shares each dataset separately as its data becomes available. Dataset availability varies by region and local product availability. Some tables have different update schedules. See the separate freshness guidance for dataset and table cadence. [Destinations](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L20-L36) · [Dataset availability](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L94-L98)

### Schema and Organization controls

The warehouse schema table labels live data `STRIPE` and sandbox data `STRIPE_TESTMODE`. The sandbox instructions separately refer to `TESTMODE` and say to filter by the sandbox merchant ID. The capture does not reconcile the two sandbox names. Its warehouse instructions say every table has `merchant_id` for account filtering. Sandbox testing does not affect the free trial according to the guide. [Schemas and account filtering](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L38-L47) · [Sandbox](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L100-L104)

An Organization-level Super Administrator, Administrator or Data Engineer can create a pipeline. Organizations can add accounts to an existing warehouse without extra verification, unsubscribe accounts or delete the setup. Removing an account from the Organization stops its share immediately. The guide does not describe deletion or retention of data already delivered. The Dashboard route to turn off Data Pipeline is **Manage plan**. [Organization controls](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L49-L58) · [Turn off](../../raw/stripe-data-access-data-in-warehouse-2026-11-07.md#L106-L108)

- [[source-stripe-get-started-account-orgs-build#November 2026 building with Stripe organizations]] — Organization integration, API scopes and account boundaries.

## Related Pages

- [[stripe-financial-reporting#Related routes]]
- [[source-stripe-data-access-data-in-warehouse-data-warehouses#November 2026 Data Pipeline cloud data warehouses]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-2026-12-29|December 29, 2026 · How Data Pipeline works]]

- [[raw/stripe-data-access-data-in-warehouse-2026-11-07|Managed Data Pipeline overview]]
