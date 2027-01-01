---
title: "Metronome — Databricks"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/databricks"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/databricks-2026-12-29.md"
---

## December 29, 2026 · Databricks

Metronome’s guide configures a Databricks SQL warehouse as a data export destination. You create the warehouse, grant the data transfer service access and securely share the connection details.

- The default integration requires Unity Catalog on the workspace. Enable it on the new SQL warehouse and select the `Preview` channel.
- Use a personal access token or generate a service principal token using your personal token. Grant the principal associated with the connection token `USE CATALOG` on the target catalog and either `ALL PRIVILEGES` or all nine listed privileges on the target schema.
- Record the port with the warehouse connection details. The secure handoff lists the server hostname, HTTP path, catalog, schema name and access token. The guide ends at handoff and gives no delivery confirmation step.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/databricks-2026-12-29|Databricks, December 29]] · Lines 19–33 cover workspace and warehouse settings, lines 37–69 cover connection details and authentication, lines 81–92 list grants and line 96 specifies the handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/databricks-2026-12-29|December 29, 2026 · Databricks]]

