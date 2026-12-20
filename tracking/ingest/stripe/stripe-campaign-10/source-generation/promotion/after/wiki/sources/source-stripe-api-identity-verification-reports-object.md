---
title: "Stripe — Identity VerificationReport object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_reports/object"
raw_files:
  - "stripe-api-identity-verification-reports-object-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-reports, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `identity.verification_report`. The nullable `client_reference_id` can reconcile the verification with an internal customer or session. The nullable `verification_session` identifies the session that created the report, and the separate nullable `verification_flow` is the configuration token from a Dashboard verification flow (raw lines 54–61 and 87–103).

## Report type and check results

The report `type` can be `document`, `id_number` or `verification_flow`. The nullable per-check result fields are `document`, `email`, `id_number`, `phone` and `selfie`. The reference also lists nullable report `options`. A per-check result field describes what the report can contain. For request inputs, see [[source-stripe-api-identity-verification-sessions-create|VerificationSession Create]] for verification configuration and [[source-stripe-api-identity-verification-reports-list|VerificationReports List]] for report filters (raw lines 66–103).

The non-live example is a `document` report with a verified check, null check error and file references. The example neither defines check results for other types nor establishes access to identity data or images (raw lines 9–50).

## Related

- [[source-stripe-api-identity-verification-reports]] — report purpose, creation and retrieval routes.
- [[source-stripe-api-identity-verification-reports-list]] — supported filters for listing reports.
- [[source-stripe-api-identity-verification-sessions-object]] — separate VerificationSession object reference.
- [[source-stripe-api-files-object]] — File access context.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native verification client context.

## Raw Sources

- [[raw/stripe-api-identity-verification-reports-object-2026-11-07|VerificationReport object, captured 2026-11-07]]
