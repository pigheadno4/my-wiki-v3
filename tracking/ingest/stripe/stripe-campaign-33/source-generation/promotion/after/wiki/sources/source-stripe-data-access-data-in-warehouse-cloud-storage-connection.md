---
title: "November 2026 Stripe Data Pipeline Cloud Storage Connection Troubleshooting"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/connection"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md"
tags: [stripe, data-pipeline, cloud-storage]
---

## November 2026 Data Pipeline cloud storage connection management

The November 7, 2026 [[stripe|Stripe]] troubleshooting guide gives provider-specific checks for an existing Data Pipeline cloud storage connection and a separate check for a table missing from a particular load. [Troubleshooting scope](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md#L5-L9)

| Destination | Checks documented in the troubleshooting guide |
| --- | --- |
| Google Cloud Storage | Match the bucket and project to the Data Pipeline Dashboard. In the bucket's permissions, check that the service account has `Storage Object User`, `Storage Object Creator` and `Storage Insights Collector Service`. If unresolved, consult Google Cloud Status and Stripe Support. [GCS checks](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md#L11-L25) |
| Azure Blob Storage | Confirm the container named in Data Pipeline exists, the shared access key still exists, and the Resource group and Subscription ID match onboarding. Check Azure Status and contact Stripe Support if needed. The shared access key appears here as a diagnostic check. Follow the separate Azure setup guide for onboarding inputs. [Azure checks](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md#L27-L45) |
| Amazon S3 | In IAM, open the permission policy created during setup and verify that `stripe-data-pipeline-s3-role` is listed under **Attached as a permissions policy**. Attach the policy to that role if it is missing. [S3 checks](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md#L47-L54) |

### Check whether a missing table is due in that load

A non-API-backed table can be absent from a particular load. The guide's example is `exchange_rates_from_usd`, which it says appears every 28 hours. Check the matching success file or dataset freshness for that table. The 28-hour statement applies to the example. The separate file organization guide maps completion markers to table groups. [Missing-table example and checks](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07.md#L56-L58)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage#November 2026 Data Pipeline delivery to Google Cloud Storage|Google Cloud Storage setup]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage#November 2026 Data Pipeline delivery to Azure Blob Storage|Azure Blob Storage setup]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage#November 2026 Data Pipeline delivery to Amazon S3|Amazon S3 setup]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|File organization and completion markers]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Dataset freshness]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-connection-2026-11-07|November 7, 2026 diagnosing Stripe Data Pipeline cloud storage connection issues]]
