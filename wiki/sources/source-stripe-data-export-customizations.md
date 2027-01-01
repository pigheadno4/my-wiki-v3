---
title: "November 2026 Stripe Data Pipeline Export Customizations"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/export-customizations"
raw_files:
  - "stripe-data-export-customizations-2026-11-07.md"
tags: [stripe, data-pipeline, financial-reporting]
---

## November 2026 Stripe Data Pipeline export customizations

The November 7, 2026 [[stripe|Stripe]] capture describes table and pipeline pause controls, delivery schedule selection, and CSV exports of standard Dashboard reports. [Export controls overview](../../raw/stripe-data-export-customizations-2026-11-07.md#L5-L9)

### Table delivery and pause controls

- On an individual table, **Pause sync** stops future sync of that table to the warehouse or cloud storage destination. Pausing the entire pipeline stops receipts for every table until the pipeline is unpaused. The capture leaves backfill and catch-up behavior after unpausing unspecified. [Table pause](../../raw/stripe-data-export-customizations-2026-11-07.md#L11-L13) · [Pipeline pause](../../raw/stripe-data-export-customizations-2026-11-07.md#L19-L21)
- The guide describes default loads every three hours, with 00:00 and 03:00 UTC as examples. A custom schedule selects which existing loads to receive, such as one load per day. The separate delivery freshness guide covers how long data takes to become available. [Default and custom schedule](../../raw/stripe-data-export-customizations-2026-11-07.md#L15-L17)

### Dashboard report CSVs

Use **Export** next to a supported standard Dashboard report to select its data warehouse destination through the configured pipeline. The capture names Revenue Recognition, Balance Summary and Payout Reconciliation as examples and describes automatic delivery as CSV. [Dashboard report exports](../../raw/stripe-data-export-customizations-2026-11-07.md#L23-L25)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage export overview]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|Cloud storage file layout and completion markers]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Data Pipeline delivery freshness]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-export-customizations-2026-11-07|November 7, 2026 Stripe Data Pipeline export customizations]]
