---
title: "November 2026 Stripe Data Management Inbound Amazon S3 Connector"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/import-external-data/connectors/s3"
raw_files:
  - "stripe-data-import-external-data-connectors-s3-2026-11-07.md"
tags: [stripe, data-management, amazon-s3, connectors]
---

## November 2026 Data Management inbound Amazon S3 connector

The November 7, 2026 [[stripe|Stripe]] Data Management guide covers recurring file imports from Amazon S3 into Stripe. It requires access to the AWS account, bucket and files, plus Stripe Dashboard admin. Use a nonempty file no larger than 1 GB and a complete object key of at most 1,024 UTF-8 bytes. Stripe skips zero-byte objects and folder markers. The selected template determines the expected format from the supported CSV, TSV, JSON or JSONLINE choices. Poll size and file-count limits can defer eligible files. The guide leaves those numerical poll limits unspecified. [Import and file prerequisites](../../raw/stripe-data-import-external-data-connectors-s3-2026-11-07.md#L9-L45)

### Scope access and start imports

Add **Amazon S3** in Data Management Connectors with a unique name, AWS Account ID, bucket name and region. An optional folder scopes retrieval to that folder. Use the permission policy, trust policy and IAM role name supplied by Stripe Dashboard, and restrict IAM access to the intended data. File preview tests the connection to the expected bucket and folder. Choose a template for the expected file format and select **Done** to activate the connection and initiate the initial import. [Connector, IAM and activation](../../raw/stripe-data-import-external-data-connectors-s3-2026-11-07.md#L47-L63) · [IAM scope](../../raw/stripe-data-import-external-data-connectors-s3-2026-11-07.md#L65-L74)

### Distinguish initial imports and recurring polling

The initial import covers objects modified in the previous 90 days. Later imports require `LastModified` strictly later than the last sync. The general guide gives a daily default with more frequent intervals for some templates. The separate Stripe Billing meter-event guide describes a five-minute scan for its workflow and notes that unprocessed files can delay usage updates. The outbound Data Pipeline S3 destination has its own setup and timing route. [General import timing](../../raw/stripe-data-import-external-data-connectors-s3-2026-11-07.md#L52-L63) · [Meter-specific polling](../../raw/stripe-billing-subscriptions-usage-based-recording-usage-in-bulk-2026-11-07.md#L120-L138)

Use the connector Dashboard to see status and last sync or to edit, reauthenticate or remove the connection. The guide recommends keeping fewer than 50,000 files because the S3 listing API cannot filter objects by `LastModified`, so Stripe must list the contents for each import. This recommendation concerns list size. Poll deferral has separate constraints. [Connection monitoring and object-count guidance](../../raw/stripe-data-import-external-data-connectors-s3-2026-11-07.md#L65-L74)

## Related Pages

- [[source-stripe-usage-based-billing-recording-usage-s3#Key Details|Meter-specific Amazon S3 ingestion]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage#November 2026 Data Pipeline delivery to Amazon S3|Outbound Data Pipeline S3 exports]]
- [[source-stripe-data-import-external-data-connectors-google-play#November 2026 Google Play Store external data connector|Google Play Store external data connector]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-import-external-data-connectors-s3-2026-11-07|November 7, 2026 Stripe Data Management inbound Amazon S3 connector]]
