---
title: "Metronome — ClickHouse"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/clickhouse"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/clickhouse-2026-12-29.md"
---

## December 29, 2026 · ClickHouse

The guide configures ClickHouse as the destination for Metronome data exports. The data-syncing service stages compressed files in object storage, loads them into session-only temporary tables and merges the data into the target tables.

- Make ClickHouse reachable over the public internet using native TCP. SSH tunneling and HTTPS are unsupported. If IP allowlisting is required, allow inbound connections from the service's static IP to the host and port and outbound connections from ports `1024` through `65535` to that IP.
- Create a writer with the grants in Step 2, including global `CREATE TEMPORARY TABLE` and `S3` privileges. Passwords may contain only ASCII letters, digits, dashes and underscores. Configure S3 or GCS staging, or choose implicit staging if the cluster has staging resources enabled with environment credentials.
- Supply the connection and write databases separately if they differ. When querying the resulting `ReplacingMergeTree` tables, use `FINAL` to remove duplicates.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/clickhouse-2026-12-29|ClickHouse, December 29]] · Lines 19–39 cover public access and regional IP rules, lines 41–66 cover writer grants and transfer mechanics, lines 68–82 cover staging, lines 84–108 cover connection fields and lines 110–123 cover duplicate removal.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/clickhouse-2026-12-29|December 29, 2026 · ClickHouse]]

