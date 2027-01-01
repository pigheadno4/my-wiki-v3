---
title: "Metronome — Staging S3"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/staging-s3"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/staging-s3-2026-12-29.md"
---

## December 29, 2026 · Staging S3

The Metronome guide shows how to configure an Amazon S3 staging bucket for data loads. Some destinations without built-in staging resources require this intermediate storage.

- For the default role-based access, create an IAM role with the supplied trust policy prepopulated with the data-syncing service’s identifier. Attach the S3 permissions policy to the role.
- Grant `s3:ListBucket` on the bucket and `s3:PutObject`, `s3:GetObject` and `s3:DeleteObject` on its objects. The service can delete staged objects.
- Record the bucket name, AWS Region and role ARN for connection setup. AWS recommends disabling ACLs and blocking all public access. The guide allows both settings.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-s3-2026-12-29|Staging S3, December 29]] · Lines 21–43 cover the trust policy, lines 45–76 cover bucket settings and permission scope, and lines 78–89 cover role creation and use during connection setup.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-s3-2026-12-29|December 29, 2026 · Staging S3]]

