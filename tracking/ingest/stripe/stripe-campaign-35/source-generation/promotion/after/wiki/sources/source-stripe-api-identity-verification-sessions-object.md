---
title: "Stripe — Identity VerificationSession object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/object"
raw_files:
  - "stripe-api-identity-verification-sessions-object-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions, verification-reports]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines `identity.verification_session`. Its output `type` covers `document`, `id_number` and `verification_flow`. Nullable references associate the Session with a Customer, an Account representing a customer, or a Person and associated account. `client_reference_id` can reconcile it with an internal identifier (raw lines 31–40 and 69–109).

## Client credentials

- The nullable Stripe.js modal `client_secret` is single-use and expires after 24 hours. Use TLS on pages that contain it. Keep it out of storage, logs and URLs, and expose it only to the user (raw lines 42–43).
- The separate nullable hosted `url` is single-use and expires after 48 hours. Keep it out of storage, logs and email, and give it only to the user (raw lines 105–106).

- [[source-stripe-identity-before-going-live#Production safeguards and support]] — Stripe Identity launch preparation, link expiry and privacy workflows.

- [[source-stripe-identity-verification-flows#November 2026 Stripe Identity verification flows]] — Dashboard verification configuration, future use and static link scope.

## Status and results

`requires_input` needs user input before processing continues. `processing` means the session was submitted. `verified` means all verification checks completed successfully. `canceled` invalidates future submission attempts (raw lines 78–91). The test document fixture illustrates `requires_input` and a matching-selfie option (raw lines 9–29).

Use nullable `last_error` for the latest processing error and expandable, nullable `last_verification_report` for the most recent report ID. The nullable `provided_details` and `verified_outputs` are omitted by default and requested via v1 `expand` (raw lines 48–52, 63–65 and 111–112).

The separate nullable `redaction` field records redaction status. The [[source-stripe-api-identity-verification-sessions-redact|Redact reference]] mentions `requires_action` when discussing automatic cancellation, while this object's `status` enum lists `requires_input` and does not include `requires_action`. The captures do not resolve that wording (object raw lines 66–91, Redact capture line 9).

- [[source-stripe-api-identity-verification-reports-object#May 2025 Basil Identity document output fields]] — 2025-05-28.basil reference. Versioned document and session outputs with restricted-key and expansion scope.

- [[source-stripe-api-identity-verification-sessions-create#June 2025 Basil Identity verification for related persons]] — 2025-06-30.basil reference. Connect onboarding VerificationSession related_person scope.

- [[source-stripe-api-privacy-redaction-job-object#June 2026 Dahlia validated redaction status discrepancy]] — 2026-06-24.dahlia reference. Dated mismatch between the release prose and REST resource.

- [[source-stripe-identity#November 2026 Identity capabilities and availability]] — Stripe Identity check capabilities, dated availability and integration routes.

- [[source-stripe-identity-access-verification-results#November 2026 accessing Stripe Identity verification results]] — Verification result access, sensitive data and report scope.

- [[source-stripe-identity-handle-verification-outcomes#Verification events and result handling]] — Stripe Identity result, retry, signed-webhook and fulfillment guidance.

- [[source-stripe-identity-review-tools#November 2026 Stripe Identity review tools]] — Manual review, blocklist lifecycle and live-only verification analytics.

- [[source-stripe-identity-verification-sessions#November 2026 Identity VerificationSession lifecycle]] — VerificationSession lifecycle, attempts, cancellation and redaction scope.

## Related

- [[source-stripe-api-identity-verification-sessions-create]] and [[source-stripe-api-identity-verification-sessions-retrieve]] — creation and retrieval.
- [[source-stripe-api-identity-verification-sessions-cancel]] — irreversible cancellation.
- [[source-stripe-api-identity-verification-reports-object]] — attempt results.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native SDK context.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-object-2026-11-07|VerificationSession object, captured 2026-11-07]]
