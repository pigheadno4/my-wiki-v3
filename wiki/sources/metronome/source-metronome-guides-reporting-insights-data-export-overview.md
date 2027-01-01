---
title: "Metronome Data Export Overview"
type: source
date_ingested: 2026-08-29
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/overview"
original_format: webpage
raw_files:
  - "metronome/guides/reporting-insights/data-export/overview-2026-12-29.md"
  - "metronome/guides/reporting-insights/data-export/overview-2026-08-28.md"
  - "metronome/guides/reporting-insights/data-export/overview-2026-07-13.md"
tags: [metronome, data-export, reporting, analytics]
---

## December 29, 2026 · Overview

Metronome can export Sandbox and Production data to one shared destination for reports and dashboards. The December 29, 2026 guide adds three tables to help readers plan reporting on billing provider configurations and credit type conversion schedules.

- Configure one destination across all environments at `https://app.metronome.com/developer/data-export`. The guide directs readers to `solutions@metronome.com` for warehouse setup. After the initial export, Metronome updates data automatically at least daily, depending on the table.
- Check each table’s transfer frequency and average freshness separately. Frequency measures how often Metronome sends new records. Freshness measures the average delay from generation to arrival, with no maximum delay specified. Incremental exports include only rows changed since the last export. Use `updated_at` to pull the latest updates.
- For the listed object storage destinations, Metronome delivers Parquet files as an append-only log with at-least-once delivery. Updates and retries can repeat a primary key across files. Use the most recent data for each row.

The August 28, 2026 matrix omitted three tables that appear on December 29, 2026. `customer_billing_provider_configuration` and `contracts_billing_provider_configuration_schedule` are incremental with transfers every 2 hours and 4 hours of average freshness. `contracts_credit_type_conversion_schedules` is a snapshot with transfers every 24 hours and 24 hours of average freshness. The existing tables retain their types and timing, and the single destination limit still applies across environments (August 28 lines 28 and 93–128, December 29 lines 37 and 101–139).

Evidence — [[raw/metronome/guides/reporting-insights/data-export/overview-2026-12-29|Overview, December 29]] · December 29, 2026 lines 19–37 cover setup and destination scope. Supported destination types spans lines 29–95, including object storage layout and delivery at lines 70–91. Data availability spans lines 97–145, with the added tables at lines 107, 117 and 127 and timing definitions at line 139.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide describes how Metronome sends sandbox and production data to one customer-configured warehouse, database, object-storage, or Google Sheets destination for downstream reporting and dashboards. It establishes destination scope, table-specific transfer and average-freshness labels, and object-storage and incremental-delivery behavior; the linked database reference remains the route for table schemas.

## Query-critical facts

- Data export requires one-time destination setup at Metronome's data-export connection page, and the refreshed guide directs customers to `solutions@metronome.com` for setup. After the initial export, updates occur automatically at least daily depending on the table.
- Only one data-export destination can be configured across all Metronome environments. Production and Sandbox cannot use distinct destinations.
- Supported destination categories are data warehouses, databases, object storage, and Google Sheets. The raw page contains the current provider list and destination-specific guide links.
- Object-storage destinations write Parquet files under a bucket, configured folder, table, transfer-date, part, and transfer-timestamp path. Delivery is an append-only log with at-least-once semantics, so updates or transfer retries can place the same primary key in multiple files and consumers must select the most recent data for each row.
- The availability matrix labels selected incremental tables with two-hour transfer frequency and four-hour average freshness, while the listed snapshot tables and some incremental tables have 24-hour transfer frequency and 24-hour average freshness. Transfer frequency means how often new records are sent; average freshness means the average delay between Metronome generation and destination appearance.
- Incremental exports contain only rows changed since the preceding export, and the guide directs consumers to use `updated_at` to pull the latest updates.

## Material boundaries

The overview defines transfer frequency and average freshness, but it does not state a maximum-latency or service-level guarantee. Its `Incremental` and `Snapshot` labels do not by themselves establish exact row grain, snapshot completeness or atomicity, ordering, retention, late-arriving-data treatment, or reconciliation guarantees. Use the linked database reference for table and column definitions rather than inferring schema from this overview.

The one-destination rule establishes a shared destination across environments; it does not describe environment-partitioning fields or prove that a downstream query isolates Production from Sandbox. The append-only, at-least-once and latest-row instructions are specific to the listed object-storage destinations and should not be generalized to every warehouse, database, or Google Sheets connector.

## Raw-detail coverage map

- **Destination setup and catalog:** the exact connection URL, support contact, provider list, and destination-guide links are in the raw page.
- **Object-storage layout:** the exact Parquet path template, path-component definitions, and append-only delivery note are in the raw page.
- **Availability matrix:** the complete table list, database-reference anchors, transfer-frequency values, average-freshness values, and `Incremental` or `Snapshot` labels are in the raw page.
- **Schema authority:** follow the matrix's database-reference links and [[source-metronome-guides-reporting-insights-data-export-database-reference]] for table-specific fields and semantics; this overview is not a row-grain or full-schema authority.

## Related

- Company: [[metronome]]
- Primary concept: [[metronome-reporting-and-analytics]]
- Related source: [[source-metronome-guides-reporting-insights-data-export-database-reference]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/overview-2026-12-29|December 29, 2026 · Overview]]

- [[raw/metronome/guides/reporting-insights/data-export/overview-2026-08-28|2026-08-28 snapshot - destination scope, object-storage delivery, availability matrix, and incremental-export behavior]]
- [[raw/metronome/guides/reporting-insights/data-export/overview-2026-07-13|2026-07-13 snapshot - prior retained version]]
