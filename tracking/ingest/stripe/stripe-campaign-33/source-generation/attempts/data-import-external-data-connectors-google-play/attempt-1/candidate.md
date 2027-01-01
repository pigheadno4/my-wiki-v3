---
title: "November 2026 Stripe Google Play Store External Data Connector"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/import-external-data/connectors/google-play"
raw_files:
  - "stripe-data-import-external-data-connectors-google-play-2026-11-07.md"
tags: [stripe, data-management, google-play, connectors]
---

## November 2026 Google Play Store external data connector

The November 7, 2026 [[stripe|Stripe]] guide describes recurring Google Play financial-report file imports into Data Management. It requires Google Cloud and Play Console access, Stripe Dashboard admin, the Cloud Storage and Google Play Android Developer APIs, a service account and securely stored private key, and the financial-report Cloud Storage location. It also calls for the requisite permissions, notices and consents. [Scope and prerequisites](../../raw/stripe-data-import-external-data-connectors-google-play-2026-11-07.md#L5-L35)

### Configure service-account and app access

Grant the Google service account **Storage Object Viewer** and create a JSON private key. In Play Console, give the service account per-app **View app information (read-only)**, **View financial data**, and **Manage orders and subscriptions** permissions. Repeat the grants for apps added to reports. Successful authentication alone does not establish app access. [Service account, key and per-app permissions](../../raw/stripe-data-import-external-data-connectors-google-play-2026-11-07.md#L37-L66)

Copy the financial-report Cloud Storage URI with the `pubsite_prod_rev` prefix. In **Data management > Connectors**, add **Google Play Store**, upload the JSON private key, and enter the Google Cloud Storage Bucket ID. Enter an app package name if prompted. Without a package prompt, Stripe discovers apps from connected reports, so apps without report data are outside discovery. Catalog fetch also needs service-account access to each app. [Connection setup and discovery](../../raw/stripe-data-import-external-data-connectors-google-play-2026-11-07.md#L68-L85)

### Monitor the first sync and catalog status

The guide says it can take up to 24 hours after connection for the first sync to begin showing data in Dashboard. Later pulls are daily. In discovery mode, **App catalogs** shows **Pending catalog fetch**, **No subscriptions found**, or **Catalog fetch failed** for apps that require attention. An empty list means Stripe is still waiting to discover apps. On a failed fetch, check the service account's app access and the displayed guidance. Successful catalog fetch leaves transaction-level subscription detail and recognition completeness unverified. Updating credentials retains the saved package name. [Sync, catalog statuses and credential updates](../../raw/stripe-data-import-external-data-connectors-google-play-2026-11-07.md#L87-L100)

## Related Pages

- [[source-stripe-data-import-external-data-connectors-apple-app-store#November 2026 Apple App Store financial report connector|Apple App Store financial report imports]]
- [[source-stripe-data-import-external-data-connectors-s3#November 2026 Data Management inbound Amazon S3 connector|Data Management inbound Amazon S3 connector]]
- [[source-stripe-usage-based-billing-recording-usage-s3#Key Details|Separate Amazon S3 meter-event ingestion guide]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-import-external-data-connectors-google-play-2026-11-07|November 7, 2026 Stripe Google Play Store external data connector]]
