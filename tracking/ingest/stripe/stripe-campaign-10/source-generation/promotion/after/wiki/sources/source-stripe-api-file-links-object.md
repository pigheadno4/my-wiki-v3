---
title: "Stripe — File Link object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/file_links/object"
raw_files:
  - "stripe-api-file-links-object-2026-11-07.md"
tags: [stripe, api-v1, files, file-links, expiration]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes `file_link`. Its expandable `file` field identifies the File the link points to. Its nullable `url` is the public download URL when present. The separate [[source-stripe-api-file-links|File Links overview]] says a recipient can use that URL without authentication (object raw lines 40–50, overview capture line 25).

## Expiry and example

`expired` indicates whether the link is already expired. The nullable `expires_at` is the expiration timestamp. The response fixture shows a non-live link with `expired=false`, `expires_at=null` and a populated URL. The object capture does not define a default lifetime or the conditions under which `url` becomes null (raw lines 9–21 and 34–50).

## Related

- [[source-stripe-api-file-links-create]] — supported File purposes and optional expiry on creation.
- [[source-stripe-api-file-links-update]] — change expiry on an existing link.
- [[source-stripe-api-files-object]] — File metadata and File access.
- [[source-stripe-disputes-api#Evidence types and limits]] — dispute evidence uses the uploaded File ID.

## Raw Sources

- [[raw/stripe-api-file-links-object-2026-11-07|The File Link object, captured 2026-11-07]]
