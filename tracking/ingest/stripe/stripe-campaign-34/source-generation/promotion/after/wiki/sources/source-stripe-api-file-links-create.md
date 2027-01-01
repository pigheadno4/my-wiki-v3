---
title: "Stripe — Create a file link"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/file_links/create"
raw_files:
  - "stripe-api-file-links-create-2026-11-07.md"
tags: [stripe, api-v1, files, file-links, expiration]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/file_links`. It requires an existing File ID and restricts link creation to the supported file purposes listed in the capture. The separate [[source-stripe-api-file-links|File Links overview]] says someone with the download URL can read the file without authentication (create raw lines 5–15 and 34–40, File Links overview capture line 25).

## Purpose and expiration

- The supported-purpose allowlist is at raw lines 36–37. It includes `dispute_evidence`, `identity_document_downloadable`, `financial_account_statement` and `terminal_android_apk`. Submitting an uploaded File ID as dispute evidence is a separate workflow.
- The optional `expires_at` is a future timestamp. The link cannot be used after that time. The reference also accepts metadata (raw lines 39–43).

- [[source-stripe-api-files-create#November 2026 Stripe File upload guide]] — Multipart File uploads, allowed purpose and separate linking behavior.

## Result and related routes

Success returns a FileLink, and failure raises an error. The example request uses a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. It illustrates a non-live link with `expired=false`, `expires_at=null` and a populated URL. The capture does not specify a universal lifetime when expiry is omitted (raw lines 11–32 and 45–47).

- [[source-stripe-api-file-links-object]] — FileLink object fields.
- [[source-stripe-api-file-links-update]] — change or expire an existing link.
- [[source-stripe-disputes-api#Evidence types and limits]] — dispute evidence File ID workflow.

## Raw Sources

- [[raw/stripe-api-file-links-create-2026-11-07|Create a file link, captured 2026-11-07]]
