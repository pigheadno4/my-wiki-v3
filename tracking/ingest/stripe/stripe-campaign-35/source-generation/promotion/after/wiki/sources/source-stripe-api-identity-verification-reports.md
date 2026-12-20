---
title: "Stripe — Identity Verification Reports API overview"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_reports"
raw_files:
  - "stripe-api-identity-verification-reports-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-reports, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines a VerificationReport as the result of an attempt to collect and verify a user's data. The `type` and `options` used determine the checks performed. The family page names `document`, `id_number` and `selfie` as subresources where check results can appear (raw line 17). See the [[source-stripe-api-identity-verification-reports-object|VerificationReport object reference]] for its field schema.

## Report creation, retrieval and images

Configure and create VerificationReports through the [[source-stripe-api-identity-verification-sessions-create|VerificationSession API]]. The report family maps `GET /v1/identity/verification_reports/{id}` and `GET /v1/identity/verification_reports` to separate retrieve and list routes (raw lines 7–19).

The family says a report contains a copy of data collected from the user and reference IDs for accessing collected images through the File Upload API. It does not state image access permissions, which attempts collect images, retention or redaction behavior (raw lines 17–21). Use the separate [[source-stripe-api-files-object|File object reference]] for File access details.

- [[source-stripe-identity-review-tools#November 2026 Stripe Identity review tools]] — Manual review, blocklist lifecycle and live-only verification analytics.

## Related

- [[source-stripe-api-identity-verification-reports-list]] — list and filter reports.
- [[source-stripe-api-identity-verification-sessions-object]] — the VerificationSession and its result references.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native client context for verification sessions.

## Related raw API references

- [[raw/stripe-api-identity-verification-reports-retrieve-2026-11-07|Retrieve a VerificationReport]]

## Raw Sources

- [[raw/stripe-api-identity-verification-reports-2026-11-07|Verification Reports, captured 2026-11-07]]
