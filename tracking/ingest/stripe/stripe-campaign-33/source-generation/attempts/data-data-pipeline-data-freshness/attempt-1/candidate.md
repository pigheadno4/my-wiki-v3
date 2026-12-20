---
title: "November 2026 Stripe Data Pipeline Delivery Freshness"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-pipeline/data-freshness"
raw_files:
  - "stripe-data-data-pipeline-data-freshness-2026-11-07.md"
tags: [stripe, data-pipeline, data-freshness]
---

## November 2026 Data Pipeline delivery freshness

The November 7, 2026 [[stripe|Stripe]] Data Pipeline guide distinguishes how often Stripe shares data from the time between event creation and data availability. Delivery varies by dataset and customer, largely with data size. [Delivery scope](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L5-L11)

- **Cadence** is the frequency of sharing to the destination. In the example, a three-hour cadence puts a 00:01 UTC event into the 03:00 batch. With typical delivery three hours after that batch closes, the example places data availability at 06:00 UTC, about six hours from creation. [Cadence and example](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L13-L20)
- **Freshness P50 and P90** are the durations from event creation to availability met 50% and 90% of the time. **Max delay** is the maximum expected event-to-availability time. [Freshness definitions](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L15-L18)

### Read destination timestamps and filter a table

In Dashboard, **Data landed** gives the last arrival at the destination. **Data as of** gives the cutoff through which API-backed data is included in the exported snapshot. Its meaning varies for derived datasets. **Next sync start time** is when the next load begins. [Dashboard timestamps](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L22-L28)

In the warehouse share, check the `LOADED` column of `data_load_times` to see the update time for each table. The Balance Transactions example selects the `balance_transactions` entry in that metadata table and filters with `datediff(day, created, data_load_times.loaded) <= 7`, anchoring the example to the table's load time. The capture ends at the API-backed and derived dataset headings without individual freshness rows. Use the related file organization guide for the separate cloud storage group schedules and markers. [Table-level timestamp and query](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L30-L52) · [End of dataset section](../../raw/stripe-data-data-pipeline-data-freshness-2026-11-07.md#L54-L58)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization#November 2026 Data Pipeline cloud storage file organization|Cloud storage dataset completion markers]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage exports and load metadata]]
- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness|Sigma table freshness and query watermark]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-data-freshness-2026-11-07|November 7, 2026 Stripe Data Pipeline delivery freshness]]
