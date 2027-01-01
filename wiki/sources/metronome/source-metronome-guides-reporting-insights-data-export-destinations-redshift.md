---
title: "Metronome — Redshift"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/redshift"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/redshift-2026-12-29.md"
---

## December 29, 2026 · Redshift

The Metronome guide configures Amazon Redshift as the data export destination and an Amazon S3 bucket for staging. You prepare the writer, network access and AWS permissions, then securely share the connection details with Metronome.

- Role-based access is the preferred default. Use the trust policy populated with the sync service’s identifier. The Redshift writer can have its password disabled. The guide also describes an IAM user with HMAC access keys.
- Grant the writer database `CREATE` and `TEMPORARY` so the service can create the chosen schema on first connection and use temporary tables. For an existing schema, grant the writer `ALL` on that schema before removing database `CREATE`. Retain `TEMPORARY`.
- If your security policy requires IP allowlisting, permit the sync service’s static IP on the cluster’s actual TCP port. The example IAM policy scopes listing to the bucket, read, write and delete access to its objects, and cluster credential access to the specified Redshift user and database.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/redshift-2026-12-29|Redshift, December 29]] · Lines 19–41 cover prerequisites, 44–70 the writer and schema permissions, 72–92 the endpoint and inbound rule, 94–154 S3 staging and IAM authentication, and 156–158 the secure handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/redshift-2026-12-29|December 29, 2026 · Redshift]]

