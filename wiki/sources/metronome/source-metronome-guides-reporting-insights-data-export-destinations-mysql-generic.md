---
title: "Metronome — MySQL"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/mysql-generic"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/mysql-generic-2026-12-29.md"
---

## December 29, 2026 · MySQL

The Metronome guide explains how to configure MySQL as a data export destination. You allow network access, create a writer user and securely share the connection details.

- For a protected database, obtain the syncing service’s static IP. Allow incoming connections from that IP to the host and port, usually `3306`, and outgoing connections from ports `1024` through `65535` to that IP.
- The guide’s writer grant applies to `*.*` and includes `DELETE` and `DROP`. The service creates a schema by default. If you create it before connecting, grant the writer `ALL PRIVILEGES` on that database. MySQL treats schema and database as synonyms.
- Securely share the host name, database name, port, chosen schema name, username and password to complete connection setup.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/mysql-generic-2026-12-29|MySQL, December 29]] · Lines 19–28 cover prerequisites and network access, lines 30–49 cover writer privileges and existing schemas, and lines 51–53 list the secure handoff details.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/mysql-generic-2026-12-29|December 29, 2026 · MySQL]]

