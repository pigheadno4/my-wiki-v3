---
title: "Stripe — File object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/files/object"
raw_files:
  - "stripe-api-files-object-2026-11-07.md"
tags: [stripe, api-v1, files, file-links, file-upload]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] File object reference describes uploaded file metadata and access. Its nullable `expires_at` is an epoch-seconds timestamp at which the File becomes unavailable. The separate nullable `links` field lists FileLinks targeting the File. The response fixture shows a `dispute_evidence` PNG with an empty link collection and a contents URL (raw lines 9–28 and 30–48).

## Contents access and purpose

The File's nullable `url` points to its contents. The object reference directs callers to use a **live secret API key** to download from that URL. The separate [[source-stripe-api-file-links|File Links overview]] explains how a FileLink URL allows download without authentication. The File expiry and a FileLink's expiry each belong to their respective objects (File raw lines 41–48 and 120–124, File Links overview capture line 25).

The returned `purpose` enum is at raw lines 50–112. It includes dispute evidence, verification, reporting and Terminal purposes. Use the [[source-stripe-api-files-create|File Create reference]] for upload inputs and the [[source-stripe-api-file-links-create|FileLink Create reference]] for link eligibility. The File object enum does not specify per-purpose download authorization.

- [[raw/stripe-changelog-2015-01-11-file-uploads-describe-type-format-2026-11-07]] — 2015-01-11 historical Stripe API note. File uploads describe their file type with the simpler type field and format.

- [[raw/stripe-changelog-2018-09-24-file-uploads-renamed-files-require-secret-keys-2026-11-07]] — 2018-09-24 archived Stripe API reference. FileUpload-to-File rename. The title and Impact say File.url needs a secret key, while the change text says the authenticated URL eliminates that need. The separate File Link supplies a public URL.

- [[source-stripe-api-file-links-object]] — Separate November File Link object and public URL route.

- [[raw/stripe-changelog-basil-2025-08-27-terminal-android-apk-file-purpose-2026-11-07]] — 2025-08-27.basil reference. Dated terminal_android_apk File purpose on upload and readback.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-wifi-certificates-and-private-keys-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal EAP-TLS File purposes and related configuration.

- [[source-stripe-api-files-create#November 2026 Stripe File upload guide]] — Multipart File uploads, allowed purpose and separate linking behavior.

## Related

- [[source-stripe-api-file-links-object]] — public link identity and expiry.
- [[disputes#Stripe Disputes API]] — File IDs as dispute evidence.
- [[source-stripe-acceptable-verification-documents#Document and submission requirements]] — separate account verification evidence requirements.

## Raw Sources

- [[raw/stripe-api-files-object-2026-11-07|The File object, captured 2026-11-07]]
