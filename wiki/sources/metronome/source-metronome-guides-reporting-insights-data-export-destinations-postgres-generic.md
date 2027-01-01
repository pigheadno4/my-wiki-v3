---
title: "Metronome — Postgres"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/postgres-generic"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/postgres-generic-2026-12-29.md"
---

## December 29, 2026 · Postgres

Metronome’s guide explains how to configure Postgres as a data export destination. You prepare network access and a database writer account, then securely share the connection details with Metronome.

- If security groups or a firewall protect Postgres, obtain the syncing service’s static IP. Allow incoming connections from that IP to the database host and port, usually `5432`, and outgoing connections from ports `1024` through `65535` to that IP.
- Grant the writer `CREATE` and `TEMPORARY` on the database. The service creates a schema by default. If you create it beforehand, grant the writer `ALL` on that schema.
- Securely share the host name, database name, port, chosen schema name, username and password with Metronome.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/postgres-generic-2026-12-29|Postgres, December 29]] · Lines 19–28 cover prerequisites and network access, lines 30–49 cover the writer and existing schema, and lines 51–53 list the connection details to share.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/postgres-generic-2026-12-29|December 29, 2026 · Postgres]]

