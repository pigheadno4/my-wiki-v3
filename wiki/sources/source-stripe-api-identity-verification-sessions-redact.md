---
title: "Stripe — Redact an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/redact"
raw_files:
  - "stripe-api-identity-verification-sessions-redact-2026-12-29.md"
  - "stripe-api-identity-verification-sessions-redact-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions, redaction, webhooks]
---

## December 29, 2026 · Redact a VerificationSession

`POST /v1/identity/verification_sessions/{id}/redact` irreversibly removes collected information from a VerificationSession and related Stripe objects, including VerificationReports, Events and request logs. Redacted objects remain accessible through the API with personal data replaced by placeholders and `metadata` erased, but they cannot be updated or used.

- The request requires the VerificationSession `id`. The December 29 example uses `2026-12-16.endive` (lines 24–30 and 58–61).
- Redaction may take up to four days. The non-live response shows session `status` as `canceled` while `redaction.status` is still `processing` (lines 11, 42 and 49–52).
- When redaction finishes, `redaction.status` changes to `redacted`. Both the November 7 and December 29, 2026 endpoint references identify `identity.verification_session.redacted` as the completion event (both captures, line 11). The earlier wiki chapter records an explicit webhook subscription requirement for event generation that these endpoint captures do not independently verify.

On November 7, 2026, Stripe listed `requires_input` and `verified` as eligible but named `requires_action` for automatic cancellation, leaving the two statements inconsistent (line 9). On December 29, 2026, Stripe added `canceled` to the eligibility list and explicitly documented automatic cancellation when redacting a session in `requires_input`, resolving the discrepancy (line 9). The examples use `2026-10-28.endive` and `2026-12-16.endive` respectively (both captures, line 29). The captures establish a documentation change without identifying a version-specific rollout.

Evidence — [[raw/stripe-api-identity-verification-sessions-redact-2026-12-29|Redact a VerificationSession, December 29]] · December 29, 2026, lines 7–13 cover scope, eligibility, completion and irreversible effects. Lines 17–30 cover example setup and request, lines 32–56 show the non-live response, and lines 58–65 identify the required parameter and returned object.

Related — [[stripe]] · [[stripe-identity]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/identity/verification_sessions/{id}/redact`, an irreversible operation to remove collected information from the Session and related Stripe objects, including VerificationReports, Events and request logs. Redacted objects remain retrievable with personal values replaced by placeholders and metadata erased. They cannot be updated or used (raw lines 5–13, 26–30 and 58–65).

- [[source-stripe-identity-explaining-identity#November 2026 explaining Stripe Identity to customers]] — Customer-facing verification purpose, information handling and alternatives.

- [[source-stripe-identity-review-tools#November 2026 Stripe Identity review tools]] — Manual review, blocklist lifecycle and live-only verification analytics.

## Eligibility and completion

The reference lists `requires_input` and `verified` as eligible. It separately says redacting in `requires_action` automatically cancels the Session. The [[source-stripe-api-identity-verification-sessions-object|VerificationSession object reference]] does not list `requires_action` in the Session status enum. Neither capture resolves the automatic-cancellation wording (Redact raw line 9, Session object capture lines 78–91).

Redaction may take up to four days. The separate field `redaction.status` moves from `processing` to `redacted`. Stripe identifies `identity.verification_session.redacted` as the completion event. The [[source-stripe-api-events-types|public v1 event catalog]] says Stripe generates this event only when at least one webhook explicitly subscribes to this exact event type. An all-events listener does not satisfy the requirement (Redact raw line 11, event catalog lines 9–11 and 505–508).

- [[source-stripe-identity-before-going-live#Production safeguards and support]] — Stripe Identity launch preparation, link expiry and privacy workflows.

- [[source-stripe-identity-verification-sessions#November 2026 Identity VerificationSession lifecycle]] — VerificationSession lifecycle, attempts, cancellation and redaction scope.

## Example and related routes

The example sends the required VerificationSession ID with a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. Its non-live response shows Session `status: canceled` while `redaction.status` remains `processing`. Use redaction status to distinguish a pending operation from completion. This capture gives no exact permission check or error code and leaves copies outside Stripe outside the documented effect (raw lines 17–65).

- [Verification Sessions redaction guide](https://docs.stripe.com/identity/verification-sessions.md#redact) — related guide linked by the endpoint at raw line 15.
- [[source-stripe-api-identity-verification-sessions-cancel]] — separate irreversible cancellation of future submission attempts.
- [[source-stripe-api-identity-verification-reports]] — linked verification attempt reports.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native presentation context.

- [[stripe-privacy-redaction-jobs]] — Separate Privacy Redaction Job lifecycle for selected Stripe objects.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-redact-2026-12-29|December 29, 2026 · Redact a VerificationSession]]

- [[raw/stripe-api-identity-verification-sessions-redact-2026-11-07|Redact a VerificationSession, captured 2026-11-07]]
