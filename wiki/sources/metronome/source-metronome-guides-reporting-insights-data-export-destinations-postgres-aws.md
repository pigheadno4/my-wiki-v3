---
title: "Metronome — Postgres AWS"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/postgres-aws"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/postgres-aws-2026-12-29.md"
---

## December 29, 2026 · Postgres AWS

Metronome’s Postgres AWS guide configures Amazon RDS or Aurora PostgreSQL as a data export destination. You grant the data-syncing service network and database access, then securely share the connection details.

- For a protected database, obtain the service’s static IP before setup. Set `Publicly accessible` to `Yes` and allow Custom TCP on the instance’s port, usually `5432`, from all service IPs using `/32` for each. Only one attached security group needs the new rule.
- Check the VPC network ACL in each direction. If the corresponding `0.0.0.0/0` allow rule is absent, allow inbound traffic from the Prequel static IP on the database port and outbound traffic to `0.0.0.0/0` on ports `1024–65535`.
- Grant the writer `CREATE` and `TEMPORARY` on the database. The service creates the configured schema by default. If you create it beforehand, grant the writer `ALL` on that schema.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/postgres-aws-2026-12-29|Postgres AWS, December 29]] · Lines 19–45 cover prerequisites and security groups, lines 49–81 cover network ACLs, lines 83–102 cover writer and schema permissions, and lines 104–106 cover the secure handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/postgres-aws-2026-12-29|December 29, 2026 · Postgres AWS]]

