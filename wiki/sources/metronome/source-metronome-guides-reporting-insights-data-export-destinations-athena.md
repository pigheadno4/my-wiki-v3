---
title: "Metronome — Athena"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/athena"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/athena-2026-12-29.md"
---

## December 29, 2026 · Athena

The guide configures Athena as a Metronome data export destination. You create an S3 bucket for staging and grant the data-syncing service access through AWS IAM.

- For the default, preferred role-based setup, use the trust policy populated with the data-syncing service’s identifier. Attach the Athena, Glue and S3 access policy to the role and record its ARN. The example policy includes permission to delete Glue tables and S3 objects.
- Use `primary` unless connection configuration specifies another workgroup. A missing schema is created automatically before transfer. For onboarding, `schema` names the S3 folder for final data and `database` names the folder for Athena query results.
- Securely share the database, schema, workgroup, bucket name, bucket region and IAM role ARN with Metronome. The alternative IAM user setup tells you to record the HMAC access key ID and secret access key. The guide gives handoff instructions only for the role-based setup.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/athena-2026-12-29|Athena, December 29]] · Lines 19–41 cover trust, 43–120 cover S3 staging and IAM permissions, 122–127 distinguish the two folders, and 131–152 cover authentication and connection handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/athena-2026-12-29|December 29, 2026 · Athena]]

