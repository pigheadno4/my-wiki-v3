---
title: "November 2026 Stripe Sigma Data Freshness"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-freshness"
raw_files:
  - "stripe-data-data-freshness-2026-11-07.md"
tags: [stripe, sigma, data-freshness]
---

## November 2026 Stripe data freshness

The November 7, 2026 [[stripe|Stripe]] Sigma guide says most transaction data is queryable within three hours and describes API activity availability as approximately three hours after the event. Its dataset matrix gives table-specific values. The separate Data Pipeline guide covers delivery freshness for that product. [Sigma scope and general timing](../../raw/stripe-data-data-freshness-2026-11-07.md#L5-L15)

### Use the processed-data timestamp in scheduled queries

Dashboard displays the last payments-data update. The `data_load_time` value represents the account's most recently processed data and can define a relative date window. The guide also says a table can reflect activity later than that timestamp, such as a charge authorized just before midnight and captured shortly after. [Dashboard and watermark caveat](../../raw/stripe-data-data-freshness-2026-11-07.md#L17-L23)

- The Balance Transactions illustration uses an inclusive lower bound one month before `data_load_time` and an exclusive upper bound at that timestamp. With the November 3, 2026 cutoff, it describes data through November 2 and results available by 2 p.m. UTC on November 3. [Balance example and timeline](../../raw/stripe-data-data-freshness-2026-11-07.md#L23-L45)
- The fee illustration joins `icplus_fees.balance_transaction_id` to `balance_transactions.id` and applies the analogous window to `balance_transactions.created`. For the same November 3 cutoff, the daily example places result availability by 2 a.m. UTC on November 6. These times belong to the two dated examples. [Fee join and separate timeline](../../raw/stripe-data-data-freshness-2026-11-07.md#L47-L69)

### Look up freshness by table

The listed API-backed tables have three-hour freshness. Derived tables vary. Examples include three hours for the preview `subscription_item_change_events_v2_beta`, six hours for Payment Records, 72 hours for `icplus_fees`, 100 hours for `authentication_report_attempts`, and 120 hours for `network_cost_insights_report`, `card_testing`, `itemized_fees`, `terminal_locations` and `terminal_readers`. The matrix supplies the individual table values. Use the schema browser for the table relationships and column definitions. [API-backed table matrix](../../raw/stripe-data-data-freshness-2026-11-07.md#L71-L168) · [Derived table matrix](../../raw/stripe-data-data-freshness-2026-11-07.md#L170-L249) · [Schema lookup](../../raw/stripe-data-data-freshness-2026-11-07.md#L251-L255)

## Related Pages

- [[stripe-sigma-scheduled-query-runs#Overview|Sigma scheduled queries and results]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Scheduled query references]]
- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works|How Stripe Sigma works]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Data Pipeline delivery freshness]]

## Raw Sources

- [[raw/stripe-data-data-freshness-2026-11-07|November 7, 2026 Stripe Sigma data freshness]]
