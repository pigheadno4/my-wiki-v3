---
title: "November 2026 Stripe Data Pipeline Delivery to Azure Blob Storage"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/azure-blob-storage"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md"
tags: [stripe, data-pipeline, azure-blob-storage]
---

## November 2026 Data Pipeline delivery to Azure Blob Storage

The November 7, 2026 [[stripe|Stripe]] destination guide describes recurring Parquet exports to an Azure Blob Storage container, with a directory of files per table. It says the destination refreshes after the initial load and describes delivery and updates every three hours. The [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|file organization guide]] is the separate lookup for dataset-specific schedules and completion markers. [Azure destination description](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L5-L13)

### Configure Azure access

- The guide calls for permission to create an Azure App Registration, a storage account and a container, plus Stripe Dashboard admin access. Record the application's client ID, tenant ID and secret **value**. The guide's registration steps set the new client secret expiry to 730 days. [Prerequisites and registration](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L15-L32)
- Record the storage account's Subscription ID and Resource group and the container URL. Set the container anonymous access level to **Private (no anonymous access)**. The capture excludes Azure data regions in India. Assign both `Storage Blob Data Contributor` and `Reader and Data Access` to the registered application at storage-account scope. [Storage account and container](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L34-L55) · [Role assignments](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L57-L68)
- Choose the encryption option in Stripe. Optional customer-owned PGP uses the public key supplied to Stripe. The owner decrypts in Azure. [PGP and customer key](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L70-L90) · [Onboarding inputs](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L94-L100)

### Verify the destination before subscribing

In Data Pipeline onboarding, supply the three app credential fields, Subscription ID, Resource group and container URL. **Next** sends test data only. Download `account_validation.csv` from the `acct_` or `org_` prefixed subdirectory under `penny_test` and upload it to the Stripe Dashboard. After the file shows as verified, **Subscribe** schedules the initial full load, which the capture estimates at 6–12 hours. [Connection setup and test artifact](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07.md#L92-L107)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage export overview]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|File layout and dataset completion markers]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#November 2026 Data Pipeline cloud storage connection management|Manage cloud storage connections]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage-2026-11-07|November 7, 2026 Stripe Data Pipeline delivery to Azure Blob Storage]]
