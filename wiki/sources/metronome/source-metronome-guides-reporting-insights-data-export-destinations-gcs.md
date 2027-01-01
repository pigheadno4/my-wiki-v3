---
title: "Metronome — GCS"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/gcs"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/gcs-2026-12-29.md"
---

## December 29, 2026 · GCS

The Metronome GCS guide configures a Google Cloud Storage bucket as a data export destination. It covers access for the data-syncing service and the details you must share with Metronome to complete the connection.

- For the preferred role-based setup, give the data-syncing service’s existing account the Service Account Users role and Service Account Token Creator on the transfer account you create. Grant the new transfer account Storage Legacy Bucket Writer on the destination bucket.
- The guide also allows HMAC authentication. It shows how to create a key for the transfer account and tells you to record the access key and secret.
- Choose a bucket name and region. Metronome recommends enforcing public access prevention. Securely share the bucket name, chosen folder name and new transfer account’s email with Metronome.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/gcs-2026-12-29|GCS, December 29]] · Lines 19–29 cover role-based access, lines 32–45 cover HMAC, lines 47–57 cover bucket setup and permissions, and lines 61–63 list the connection details.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/gcs-2026-12-29|December 29, 2026 · GCS]]

