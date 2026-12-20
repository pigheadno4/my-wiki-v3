---
title: "November 2026 Stripe Data Pipeline Delivery to Google Cloud Storage"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/google-cloud-storage"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md"
tags: [stripe, data-pipeline, google-cloud-storage]
---

## November 2026 Data Pipeline delivery to Google Cloud Storage

The November 7, 2026 [[stripe|Stripe]] Google Cloud Storage introduction describes Parquet exports with a directory of files per table delivered and updated every three hours. The separate file organization guide gives the listed core and Connect API-backed tables a 6-hour refresh and a 12-hour freshness requirement. It ties derived datasets to daily refresh intervals and respective freshness requirements of 28 to over 100 hours. The captures leave the relationship between the introduction's three-hour wording and the dataset schedules unspecified. Use the separate file organization mapping for the corresponding completion file. [GCS destination wording](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L7-L12) · [API-backed schedule](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L13-L15) · [Connect API-backed schedule](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L136-L138) · [Derived schedules and markers](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L249-L251)

### Set up the project, service account and bucket

- The guide requires permission to create a GCS bucket and a service account that allows Stripe to create objects, plus Stripe Dashboard admin access. In the chosen project, assign the service account `Storage Object User`, `Storage Object Creator` and `Storage Insights Collector Service` and download its JSON key. [Permissions, project and service account](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L13-L37)
- The bucket creation section instructs you to include `stripe` in the name, choose **Multi-Regional US** and **Standard**, and prevent public access with **Uniform** access control. A retention policy might block deletions or replacements and cause exports to fail. The later Stripe onboarding section separately says that selecting GCS generates a bucket name to enter. The guide leaves the relationship between those two naming instructions unspecified. [Bucket setup and retention](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L39-L51) · [Dashboard naming step](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L75-L81)

### Verify test delivery and start the initial load

In onboarding, upload the service-account JSON and choose an encryption option. If you choose customer-owned PGP, upload the public key for Stripe's encryption and decrypt in GCS. **Next** sends test data only. Download `account_validation.csv` under the `acct_` or `org_` prefixed subdirectory of `penny_test`, upload it to Stripe and choose **Confirm value**. **Subscribe** then schedules the initial full load, which the guide says can take 6–12 hours. [Optional encryption](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L53-L73) · [Test and subscription sequence](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07.md#L81-L90)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage export overview]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|Dataset schedules and file organization]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#November 2026 Data Pipeline cloud storage connection management|Diagnose cloud storage connection issues]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage-2026-11-07|November 7, 2026 Stripe Data Pipeline delivery to Google Cloud Storage]]
