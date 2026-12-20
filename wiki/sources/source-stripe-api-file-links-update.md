---
title: "Stripe — Update or expire a file link"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/file_links/update"
raw_files:
  - "stripe-api-file-links-update-2026-11-07.md"
tags: [stripe, api-v1, files, file-links, expiration]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/file_links/{id}`. The path requires the FileLink ID. The operation accepts optional `metadata` and `expires_at`, and an expired link can no longer be updated (raw lines 5–15 and 36–45).

## Expiration

Pass a future timestamp to make the link unusable after that time, or the literal `now` to expire the link immediately. This changes access through that FileLink URL. The separate [[source-stripe-api-file-links|File Links overview]] describes the URL as a way to download without authentication (update raw lines 38–42, overview capture line 25). The update capture does not establish an effect on the underlying File or copies already downloaded.

## Result and related routes

Success returns a FileLink. Other outcomes raise an error, with no specific error code in the capture. The `2026-10-28.endive` example sets metadata and returns an unexpired non-live link. It does not illustrate the expiration call (raw lines 11–34 and 47–49).

- [[source-stripe-api-file-links-create]] — link creation, file purpose and optional expiry.
- [[source-stripe-api-file-links-object]] — link identity, target, expiry and public URL fields.
- [[source-stripe-api-files-object]] — the distinct File object.

## Raw Sources

- [[raw/stripe-api-file-links-update-2026-11-07|Update a file link, captured 2026-11-07]]
