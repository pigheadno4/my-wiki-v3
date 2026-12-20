---
title: "November 2026 Querying Stripe Itemized Fees Data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-all-fees-data"
raw_files:
  - "stripe-data-query-all-fees-data-2026-11-07.md"
tags: [stripe, sigma, fees, financial-reporting]
---

## November 2026 querying Stripe itemized fees data

The November 7, 2026 [[stripe|Stripe]] guide uses `itemized_fees` in Sigma or Data Pipeline to examine fees charged or deducted from the Stripe balance. It excludes real-time sync to PostgreSQL for this workflow. [Supported data products and fee table](../../raw/stripe-data-query-all-fees-data-2026-11-07.md#L5-L13)

### Choose the amount and time fields

`amount` is the fee exclusive of tax, and `tax` is the separate tax component. Both use the row currency's major units. `incurred_at` is the originating event's UTC time. `balance_transaction_created` is when the related balance transaction affected the Stripe balance, also in UTC. Period-based fees can include separate activity start and end dates. `incurred_by` can be absent, and `incurred_by_type` identifies the kind of linked object when present. [Fee, tax and timing fields](../../raw/stripe-data-query-all-fees-data-2026-11-07.md#L13-L28)

The reconciliation example joins `balance_transactions.id` to `itemized_fees.balance_transaction_id` to retrieve the balance reporting category, fee and tax. The example truncates the balance-impact timestamp to the day for display. [Balance join example](../../raw/stripe-data-query-all-fees-data-2026-11-07.md#L46-L64)

### Query fees paid by connected accounts

Connect platforms use `connected_account_itemized_fees`, which adds the `account` column. The top-ten example filters by `incurred_at` and sums `amount` per account. The printed aggregation leaves currency ungrouped and omits the separate tax field. Keep the fee currency and tax distinction when interpreting or adapting that query. [Connect dataset and ranking example](../../raw/stripe-data-query-all-fees-data-2026-11-07.md#L66-L89)

## Related Pages

- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works|Sigma SQL in Dashboard]]
- [[source-stripe-data-data-freshness#November 2026 Stripe data freshness|Sigma data freshness]]
- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access|Data Pipeline warehouse access]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#November 2026 hosted Data Pipeline real-time PostgreSQL sync|Separate managed PostgreSQL data path]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-query-all-fees-data-2026-11-07|November 7, 2026 querying Stripe itemized fees data]]
