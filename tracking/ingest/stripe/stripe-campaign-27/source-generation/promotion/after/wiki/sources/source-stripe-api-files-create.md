---
title: "Stripe — Create a File"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/files/create"
raw_files:
  - "stripe-api-files-create-2026-11-07.md"
tags: [stripe, api-v1, files, file-upload, disputes]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents multipart upload via `POST https://files.stripe.com/v1/files`. Include the required `file` and `purpose` in the `multipart/form-data` request. Stripe points to RFC 2388 for formatting and says its officially supported client libraries support this encoding (raw lines 5–18 and 43–49).

## Purpose and optional File Link

The input purpose enum at raw lines 48–94 includes `dispute_evidence`, `identity_document` for account provisioning, and several Terminal purposes. Use that create-specific enum for selecting the input value. The separate [[source-stripe-api-files-object|File object reference]] documents the returned object's purpose.

The optional `file_link_data` can create a FileLink for the upload. This capture does not detail its nested parameters or establish universal link eligibility. Use the [[source-stripe-api-file-links-create|separate FileLink creation reference]] for its purpose allowlist and expiry setting (raw lines 96–101).

- [[raw/stripe-changelog-basil-2025-08-27-terminal-android-apk-file-purpose-2026-11-07]] — 2025-08-27.basil reference. Dated terminal_android_apk File purpose on upload and readback.

- [[raw/stripe-changelog-clover-2025-10-29-upload-file-terms-of-service-2026-11-07]] — 2025-10-29.clover reference. Dated Files API purpose for terms-of-service uploads.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-wifi-certificates-and-private-keys-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal EAP-TLS File purposes and related configuration.

## Result and related routes

The operation returns a File object. The curl example sends a secret-key placeholder, `purpose=dispute_evidence` and a JPEG path without an explicit API version header. Its response illustrates a PNG File and an empty link list. The example does not establish format conversion or automatic link creation without the optional input (raw lines 13–41 and 99–101).

- [[disputes#Stripe Disputes API]] and [[source-stripe-disputes-api#Evidence types and limits]] — how dispute evidence uses the uploaded File ID.
- [[source-stripe-acceptable-verification-documents#Document and submission requirements]] — separately scoped account verification evidence.
- [[source-stripe-api-file-links]] — separate FileLink management and download access.

## Raw Sources

- [[raw/stripe-api-files-create-2026-11-07|Create a file, captured 2026-11-07]]
