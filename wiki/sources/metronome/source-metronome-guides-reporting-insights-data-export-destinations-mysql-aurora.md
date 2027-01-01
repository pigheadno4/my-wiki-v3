---
title: "Metronome — MySQL Aurora"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/mysql-aurora"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/mysql-aurora-2026-12-29.md"
---

## December 29, 2026 · MySQL Aurora

Metronome’s guide configures Aurora MySQL as a destination for exported data. You grant the syncing service network access, create a database writer and securely share the connection details.

- If security groups or firewalls protect the database, obtain the syncing service’s static IP before setup. Confirm public accessibility and allowlist all service IPs using `/32` for each. Use the port shown in RDS. The guide gives `5432` as an example.
- The service creates a schema by default. If you create it first, the guide specifies `ALL PRIVILEGES` on that database. MySQL treats schema and database as synonyms, though the handoff requests both names.

> [!warning] Contradiction
> Step 1 describes access to part of the database, but Step 2 grants the writer privileges including `DELETE` and `DROP` on `*.*` across all databases. The example user also permits connections from any host that can reach the database.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/mysql-aurora-2026-12-29|MySQL Aurora, December 29]] · December 29, 2026 capture, lines 19–45 for RDS access and the port, 49–81 for VPC network ACLs, 83–102 for writer privileges and schema creation, and 104–106 for the secure handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/mysql-aurora-2026-12-29|December 29, 2026 · MySQL Aurora]]

