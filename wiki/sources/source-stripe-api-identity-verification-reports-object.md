---
title: "Stripe — Identity VerificationReport object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_reports/object"
raw_files:
  - "stripe-api-identity-verification-reports-object-2026-12-29.md"
  - "stripe-changelog-basil-2025-05-28-extract-sex-and-place-of-birth-2026-11-07.md"
  - "stripe-api-identity-verification-reports-object-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-reports, verification-sessions]
---

## December 29, 2026 · The VerificationReport object

Stripe’s `identity.verification_report` object describes Identity check results and the VerificationSession that created the report. A `livemode` value of `false` includes sandbox objects.

The report `type` can be `document`, `id_number` or `verification_flow`. Individual check results and `verification_session` are nullable. The separate `verification_flow` field holds a nullable Dashboard configuration token.

On 2026-11-07, the example used `document.address.zip` and the `livemode` description associated `false` with test mode (lines 25–30, 75–76). On 2026-12-29, the example uses `document.address.postal_code` and the description explicitly includes all non-live objects, including sandbox objects, under `false` (lines 25–30, 75–76). The example alone does not establish a runtime field rename.

Evidence — [[raw/stripe-api-identity-verification-reports-object-2026-12-29|The VerificationReport object, December 29]] · The VerificationReport object, lines 9–50. Attributes, lines 54–103.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `identity.verification_report`. The nullable `client_reference_id` can reconcile the verification with an internal customer or session. The nullable `verification_session` identifies the session that created the report, and the separate nullable `verification_flow` is the configuration token from a Dashboard verification flow (raw lines 54–61 and 87–103).

## Report type and check results

The report `type` can be `document`, `id_number` or `verification_flow`. The nullable per-check result fields are `document`, `email`, `id_number`, `phone` and `selfie`. The reference also lists nullable report `options`. A per-check result field describes what the report can contain. For request inputs, see [[source-stripe-api-identity-verification-sessions-create|VerificationSession Create]] for verification configuration and [[source-stripe-api-identity-verification-reports-list|VerificationReports List]] for report filters (raw lines 66–103).

The non-live example is a `document` report with a verified check, null check error and file references. The example neither defines check results for other types nor establishes access to identity data or images (raw lines 9–50).

- [[source-stripe-identity-access-verification-results#November 2026 accessing Stripe Identity verification results]] — Verification result access, sensitive data and report scope.

- [[source-stripe-identity-insights#November 2026 Stripe Identity insights]] — Identity insights access, interface and verification-report context.

### May 2025 Basil Identity document output fields

The `2025-05-28.basil` changelog added `sex`, `unparsed_sex`, and `unparsed_place_of_birth` under VerificationReport `document`. When the document lacks a datum, its corresponding value is null. Stripe recommends the parsed `sex` enum and gives `unparsed_sex` as the raw-value option. The REST table also lists the fields under VerificationSession `verified_outputs`; the prose separately points to access through the Session’s `last_verification_report`. (May raw lines 7–13 and 38–42.)

These are sensitive output fields. Retrieving them requires both a restricted API key and explicit expansion. The abbreviated Session example shows `sex` and `unparsed_place_of_birth` in `verified_outputs`, illustrating the response shape without establishing access for a specific integration. The direct REST upgrade header was `Stripe-Version: 2025-05-28.basil`. See [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]]. (May raw lines 15–30 and 84–93.)

## Related

- [[source-stripe-api-identity-verification-reports]] — report purpose, creation and retrieval routes.
- [[source-stripe-api-identity-verification-reports-list]] — supported filters for listing reports.
- [[source-stripe-api-identity-verification-sessions-object]] — separate VerificationSession object reference.
- [[source-stripe-api-files-object]] — File access context.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native verification client context.

## Raw Sources

- [[raw/stripe-api-identity-verification-reports-object-2026-12-29|December 29, 2026 · The VerificationReport object]]

- [[raw/stripe-changelog-basil-2025-05-28-extract-sex-and-place-of-birth-2026-11-07|May 28, 2025 Basil Identity document extraction changelog]]
- [[raw/stripe-api-identity-verification-reports-object-2026-11-07|VerificationReport object, captured 2026-11-07]]
