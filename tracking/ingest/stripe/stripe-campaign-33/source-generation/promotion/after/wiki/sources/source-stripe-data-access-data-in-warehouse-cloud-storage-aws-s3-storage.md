---
title: "November 2026 Stripe Data Pipeline Delivery to Amazon S3"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/aws-s3-storage"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md"
tags: [stripe, data-pipeline, amazon-s3]
---

## November 2026 Data Pipeline delivery to Amazon S3

In the November 7, 2026 [[stripe|Stripe]] S3 destination guide, Data Pipeline exports Parquet files to an Amazon S3 bucket with a directory per table. The S3 introduction describes a directory of files for each table that is delivered and updated every three hours. The separately captured file organization guide defines a 6-hour refresh and 12-hour freshness requirement for the two API-backed table groups, and daily refresh with varying freshness and distinct success markers for derived datasets. The relationship between the S3 introduction’s three-hour wording and the File Organization guide’s six-hour and daily refresh intervals remains unspecified in these captures. Use the file organization guide to identify the completion marker for the table’s dataset. [S3 delivery](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md#L5-L10) · [Core API-backed data](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L11-L15) · [Connect API-backed data](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L136-L138) · [Derived data](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L249-L251)

- [[source-stripe-data-import-external-data-connectors-s3#November 2026 Data Management inbound Amazon S3 connector]] — The inbound S3 connector imports external data into Stripe under a separate cadence and configuration.

### Configure the role and verify the bucket

1. Use an active AWS account with permissions to create a bucket and an IAM role enabling Stripe to create objects in it. Dashboard onboarding requires an admin or developer role. Select Amazon S3 in Data Pipeline onboarding and use the permission-policy and custom-trust snippets supplied there. Replace `<BUCKET_RESOURCE>` with the bucket name in the permission policy and attach that policy to the trust role. The role name is exactly `stripe-data-pipeline-s3-role`. The snapshot points to the generated snippets in the Dashboard. [Prerequisites and onboarding](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md#L11-L31) · [Permission policy and role](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md#L33-L50)
2. Supply the AWS Account ID, bucket name and region. Select the encryption option and upload the public key if using a customer-managed key. **Next** sends test data only. Under `penny_test`, open the `acct_` or `org_` prefixed directory, download `account_validation.csv` and upload it back to onboarding to confirm the value. **Subscribe** then schedules the initial full load, which the guide says can take 6–12 hours. [Validation and first load](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md#L52-L63)
3. Optional customer-owned PGP lets Stripe encrypt with the public key supplied during onboarding. The guide includes a public-key export example and describes decryption in Amazon S3. [PGP and customer-owned key](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07.md#L65-L85)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage export overview]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|Dataset freshness, file layout and success markers]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#November 2026 Data Pipeline cloud storage connection management|Manage a cloud storage connection]]
- [[source-stripe-data-import-external-data-connectors-s3#November 2026 Data Management inbound Amazon S3 connector|Inbound Amazon S3 connector]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage-2026-11-07|November 7, 2026 Stripe Data Pipeline delivery to Amazon S3]]
