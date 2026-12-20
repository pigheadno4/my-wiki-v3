---
title: "November 2026 Stripe Data Pipeline Cloud Storage Exports"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-2026-11-07.md"
tags: [stripe, data-pipeline, cloud-storage]
---

## November 2026 Data Pipeline cloud storage exports

In the November 7, 2026 [[stripe|Stripe]] Data Pipeline cloud storage overview, Stripe sends Parquet files to your own cloud storage and regularly delivers a new full load after the initial load. The guide lists Google Cloud Storage, Azure Blob Storage and Amazon S3. It describes using the destination to move Stripe data into another system, including BigQuery or Databricks. [Cloud storage destinations and load scope](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-2026-11-07.md#L7-L15)

### Confirm a transfer and locate the latest successful loads

- The cloud storage overview describes a `SUCCESS` file for each run date and mode after Stripe transfers and validates all files for a specific set of tables. The file organization guide identifies the `livemode` and `testmode` paths and explicitly documents `coreapi_SUCCESS` and `connect-coreapi_SUCCESS` for each run date when the corresponding API-backed table set is available. [Completion scope](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-2026-11-07.md#L15-L17) · [Mode and API-backed markers](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L7-L15) · [Connect API-backed marker](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L136-L138)
- Stripe updates `/data_load_times.json` with the time and location of the most recent successful load for each table. Consult the file organization guide for per-dataset completion and freshness. It specifies 12-hour freshness and a 6-hour refresh for both documented API-backed groups and separately directs readers to check the matching derived-data `SUCCESS` file for the dataset. Derived data refreshes daily at dataset-specific intervals and has freshness varying by dataset. The derived-data section leaves the marker’s run-date cadence unspecified. [Latest successful load per table](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-2026-11-07.md#L19-L21) · [API-backed refresh](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L11-L15) · [Connect API-backed refresh](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L136-L138) · [Derived datasets](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L249-L251)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|Cloud storage file organization and completion markers]]
- [[source-stripe-data-export-customizations#November 2026 Stripe Data Pipeline export customizations|Data Pipeline export field and row customizations]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Data Pipeline delivery freshness]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-2026-11-07|November 7, 2026 Stripe Data Pipeline cloud storage exports]]
