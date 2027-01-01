---
title: "Metronome — Staging GCS"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/staging-gcs"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/staging-gcs-2026-12-29.md"
---

## December 29, 2026 · Staging GCS

Metronome’s Staging GCS guide configures a Google Cloud Storage bucket for temporary data transfers. Some sources or destinations without built-in staging resources require this bucket when you connect them.

- Create a GCP service account. You can skip role assignment during account creation, then grant the account `Storage Object Creator` and `Storage Object Viewer` on the staging bucket.
- Choose a bucket name and region. If a warning appears, you may enforce public access prevention.
- Generate an HMAC key for that service account and record both values. Depending on the connection method, enter the HMAC access key as `Bucket Access ID` and the HMAC secret as `Bucket Secret Key`.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-gcs-2026-12-29|Staging GCS, December 29]] · Lines 19–35 cover staging requirements and bucket access. Lines 39–59 cover HMAC key creation and connection field mappings.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-gcs-2026-12-29|December 29, 2026 · Staging GCS]]

