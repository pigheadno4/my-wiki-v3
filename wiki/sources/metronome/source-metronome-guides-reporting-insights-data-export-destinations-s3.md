---
title: "Metronome — S3"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/s3"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/s3-2026-12-29.md"
---

## December 29, 2026 · S3

The guide configures an Amazon S3 bucket as a destination for Metronome data exports. IAM role authentication is the preferred default, with an AWS user and HMAC access keys as an alternative.

- For role-based access, use the provided trust policy populated with the data-syncing service’s identifier. Attach an IAM permissions policy granting `s3:PutObject` and `s3:DeleteObject` on objects in the destination bucket.
- The default connection test needs `s3:DeleteObject` to clean up test artifacts. You can remove that permission once the test succeeds and the destination has been added. S3 destinations are append-only by default.
- For the role setup, securely share the bucket name, bucket region and role ARN with Metronome. The HMAC instructions say to record the access key ID and secret access key and leave the handoff unspecified.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/s3-2026-12-29|S3, December 29]] · Prerequisites and bucket creation, lines 19–50. IAM permissions, test cleanup and authentication options, lines 52–97. Destination handoff, lines 99–101.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/s3-2026-12-29|December 29, 2026 · S3]]

