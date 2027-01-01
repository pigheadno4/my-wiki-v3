---
title: "Metronome — Snowflake"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/snowflake"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/snowflake-2026-12-29.md"
---

## December 29, 2026 · Snowflake

The guide configures Snowflake as a destination for Metronome data exports. You or a Snowflake admin on your team must have both `SECURITYADMIN` and `SYSADMIN` to set up the transfer role, user, warehouse and database.

- For key-pair authentication, locate the public key generated for you and register the complete key on the transfer user. One transfer role can serve up to two Snowflake destinations, each with its own public key.
- Grant the transfer role `USAGE` on the warehouse and database. Grant `CREATE SCHEMA` on the database for service-created schemas or `ALL PRIVILEGES` on a pre-created target schema. The role must retain ownership of tables and internal stages it creates. Avoid granting other roles `FUTURE OWNERSHIP` on destination tables.
- If network policies apply, allowlist `35.192.85.117`. A first policy blocks every IP outside its allowed list. Snowflake rejects a policy that blocks your current IP.

> [!warning] Contradiction
> Step 3 lists a password, and Step 1 shows a password alternative. The guide also says Snowflake would disallow passwords for `TYPE=SERVICE` users by October 2026. It strongly recommends a service user with key-pair authentication, which the FAQ says requires no password exchange or storage.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/snowflake-2026-12-29|Snowflake, December 29]] · Lines 19–29 cover prerequisites and password deprecation. Lines 31–130 cover setup and reuse options. Lines 132–176 cover network access, connection details and ownership. Lines 178–198 cover authentication, minimum grants and role reuse.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/snowflake-2026-12-29|December 29, 2026 · Snowflake]]

