---
title: "Stripe — Create a File"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/files/create"
raw_files:
  - "stripe-file-upload-2026-12-29.md"
  - "stripe-file-upload-2026-11-07.md"
  - "stripe-api-files-create-2026-11-07.md"
tags: [stripe, api-v1, files, file-upload, disputes]
---

## December 29, 2026 · File upload guide

Stripe’s December 29, 2026 guide allows direct browser uploads with a publishable key. To generate a file link with the upload, call the API from your back end using a secret key with `Files: Write` permission or a well-protected full-access secret key.

- Send `file` and `purpose` as `multipart/form-data` to `https://files.stripe.com/v1/files`. A successful upload returns a `File` object. Use the upload ID in only one subsequent API request, such as attaching dispute evidence (lines 11–15, 65, 97–107).
- Format and size limits depend on purpose. The MIME type must match the format. `identity_document` images must be smaller than 8,000 × 8,000 pixels. Stripe rejects Microsoft Office documents containing VBA macros (lines 57–63).
- Retrieve the `File` by ID on `files.stripe.com`. Secret keys require prior access to `Files`. For downloadable purposes, the `File` contents URL requires API authentication. A `file_link` URL permits unauthenticated access (lines 67–95).
- PDFs that fail validation return an error. Try removing annotations or added media. If removal is impractical or you combined PDFs, try printing a fresh PDF (lines 109–118).

On November 7, 2026, Stripe named a restricted API key with `Files: Write` or a well-protected secret API key for back-end uploads that generate links. It specified prior `Files` access for retrieval with restricted API keys (lines 9, 78). On December 29, 2026, it names a secret key with `Files: Write` or a well-protected full-access secret key and specifies prior `Files` access for retrieval with secret keys (lines 9, 76). Browser uploads still use a publishable key. The revised curl examples adjust authentication syntax, line continuations and quoting (November 7, lines 71–76, 83–97, 105–111 and December 29, lines 71–74, 82–93, 101–105). These edits do not establish a runtime permission change or removal of restricted-key support.

Evidence — [[raw/stripe-file-upload-2026-12-29|File upload guide, December 29]] · December 29, 2026, lines 7–15 and 57–65 for credentials and upload requirements, 67–95 for retrieval and downloads, 97–107 for single use, and 109–118 for PDF errors.

Related — [[stripe]] · [[stripe-api-operations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents multipart upload via `POST https://files.stripe.com/v1/files`. Include the required `file` and `purpose` in the `multipart/form-data` request. Stripe points to RFC 2388 for formatting and says its officially supported client libraries support this encoding (raw lines 5–18 and 43–49).

## Purpose and optional File Link

The input purpose enum at raw lines 48–94 includes `dispute_evidence`, `identity_document` for account provisioning, and several Terminal purposes. Use that create-specific enum for selecting the input value. The separate [[source-stripe-api-files-object|File object reference]] documents the returned object's purpose.

- [[source-stripe-global-payouts-send-money-paper-checks#November 2026 Global Payouts paper checks]] — The dated Global Payouts paper-check guide specifies `check_send_attachment` for the connected-owner attachment upload. This generic Files Create enum omits that purpose, and the captures leave API version, entitlement and runtime acceptance unresolved.

The optional `file_link_data` can create a FileLink for the upload. This capture does not detail its nested parameters or establish universal link eligibility. Use the [[source-stripe-api-file-links-create|separate FileLink creation reference]] for its purpose allowlist and expiry setting (raw lines 96–101).

- [[raw/stripe-changelog-basil-2025-08-27-terminal-android-apk-file-purpose-2026-11-07]] — 2025-08-27.basil reference. Dated terminal_android_apk File purpose on upload and readback.

- [[raw/stripe-changelog-clover-2025-10-29-upload-file-terms-of-service-2026-11-07]] — 2025-10-29.clover reference. Dated Files API purpose for terms-of-service uploads.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-wifi-certificates-and-private-keys-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal EAP-TLS File purposes and related configuration.

- [[source-stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions]] — November 2026 Stripe guide — Report required regulatory data for credit decisions.

## Result and related routes

The operation returns a File object. The curl example sends a secret-key placeholder, `purpose=dispute_evidence` and a JPEG path without an explicit API version header. Its response illustrates a PNG File and an empty link list. The example does not establish format conversion or automatic link creation without the optional input (raw lines 13–41 and 99–101).

- [[disputes#Stripe Disputes API]] and [[source-stripe-disputes-api#Evidence types and limits]] — how dispute evidence uses the uploaded File ID.
- [[source-stripe-acceptable-verification-documents#Document and submission requirements]] — separately scoped account verification evidence.
- [[source-stripe-api-file-links]] — separate FileLink management and download access.

## November 2026 Stripe File upload guide

The November 7 File upload guide describes browser uploads with a publishable key. To generate a FileLink with an upload, use a server-side restricted key with **Files: Write** or a protected secret key. Send multipart `file` and `purpose` to the Files host. Purpose determines allowed formats and sizes. The MIME type has to match the format, `identity_document` images must be smaller than 8,000 by 8,000 pixels, and Office documents containing VBA macros are rejected (guide raw lines 5–15 and 57–65).

Retrieve File metadata on `files.stripe.com` by upload ID, with Files access for a restricted key. For eligible purposes, the File's non-null contents URL requires API authentication. The separate [[source-stripe-api-files-object#Contents access and purpose|File object reference]] specifically names a live secret key for its contents URL. An eligible [[source-stripe-api-file-links-create#Purpose and expiration|FileLink]] URL allows unauthenticated contents access (guide raw lines 67–99 and File object raw lines 123–124).

The guide illustrates attaching a File ID to dispute evidence and says an uploaded file can be used in only one API request. It supplies no retry or duplicate-use behavior. PDFs that fail format checks return an error. For those errors, the guide suggests removing annotation or media, or printing a fresh PDF (guide raw lines 101–124).

## Raw Sources

- [[raw/stripe-file-upload-2026-12-29|December 29, 2026 · File upload guide]]

- [[raw/stripe-file-upload-2026-11-07|November 2026 capture]]

- [[raw/stripe-api-files-create-2026-11-07|Create a file, captured 2026-11-07]]
