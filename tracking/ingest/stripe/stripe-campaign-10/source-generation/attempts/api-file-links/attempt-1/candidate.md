---
title: "Stripe — File Links API overview"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/file_links"
raw_files:
  - "stripe-api-file-links-2026-11-07.md"
tags: [stripe, api-v1, files, file-links]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference describes sharing a File's contents with someone who doesn't use Stripe. Creating a FileLink produces a URL that recipients can use to download the file without authentication. That access applies to the download URL. The four REST routes below manage the FileLink object (raw lines 7–25).

## FileLink management

| Operation | REST route |
| --- | --- |
| [[source-stripe-api-file-links-create|Create]] | `POST /v1/file_links` |
| [[source-stripe-api-file-links-update|Update]] | `POST /v1/file_links/{id}` |
| Retrieve | `GET /v1/file_links/{id}` |
| List | `GET /v1/file_links` |

The overview gives operation navigation. Use the individual references for destination files, expiry and failure behavior (raw lines 7–23).

## Related

- [[source-stripe-api-file-links-object]] — FileLink object fields and public URL.
- [[source-stripe-api-files-create]] — separate File creation.
- [[source-stripe-disputes-api#Evidence types and limits]] — dispute evidence uses an uploaded File ID.

## Related raw API references

- [[raw/stripe-api-file-links-retrieve-2026-11-07|Retrieve a file link]]
- [[raw/stripe-api-file-links-list-2026-11-07|List all file links]]

## Raw Sources

- [[raw/stripe-api-file-links-2026-11-07|File Links, captured 2026-11-07]]
