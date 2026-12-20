---
title: "November 2026 Stripe Sigma Query Migration"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/migrate-queries"
raw_files:
  - "stripe-data-migrate-queries-2026-11-07.md"
tags: [stripe, sigma, sql, trino]
---

## November 2026 Stripe Sigma query migration

The November 7, 2026 [[stripe|Stripe]] Sigma guide describes an upgrade from Presto v334 to Trino v414. It warns that some previously used queries might error or change output formats and supplies examples for that version pair. [Migration scope](../../raw/stripe-data-migrate-queries-2026-11-07.md#L5-L11)

### Repair query syntax and formatting

- Use `America/New_York` where the example previously used `AMERICA/NEW_YORK`. For a derived table, reference the selected column directly or place the alias at the scope where it is used. The failed sample comments say “Presto error” within the guide's Trino v414 compatibility discussion. [Time zone casing and alias scope](../../raw/stripe-data-migrate-queries-2026-11-07.md#L13-L62)
- A direct double-to-`varchar` cast can use scientific notation in the described Trino behavior. The example inserts a `decimal(18,1)` cast before converting to `varchar` to display `100.0` in place of `1.0E2`. [Number formatting](../../raw/stripe-data-migrate-queries-2026-11-07.md#L64-L78)
- The Trino `from_unixtime(0)` example ends with `UTC`. The guide shows casting the result to `timestamp` to remove that suffix. Its `to_iso8601` example for a timestamp without time zone drops the `Z` suffix in Trino. Attach UTC before calling the function when the desired output includes `Z`. These outputs belong to the shown examples. [Timestamp functions and printed results](../../raw/stripe-data-migrate-queries-2026-11-07.md#L80-L114)

### Break ties explicitly in ordered queries

The guide describes tie behavior as independent of the migration. A top-K query ordered only by creation time can select either of two tied rows at the cutoff. The example adds charge ID to the ordering. To select one largest charge per customer with `row_number()`, the sample orders by amount descending, creation time descending and charge ID as the final unique key. [Top-K and window examples](../../raw/stripe-data-migrate-queries-2026-11-07.md#L116-L178)

## Related Pages

- [[source-stripe-data-how-sigma-works#November 2026 how Stripe Sigma works|Sigma SQL in Dashboard]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Sigma scheduled query routes]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc SQL Query Runs]]

## Raw Sources

- [[raw/stripe-data-migrate-queries-2026-11-07|November 7, 2026 Stripe Sigma Presto-to-Trino query migration]]
