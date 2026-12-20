---
title: "Stripe — Redact an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/redact"
raw_files:
  - "stripe-api-identity-verification-sessions-redact-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions, redaction, webhooks]
---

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

- [[raw/stripe-api-identity-verification-sessions-redact-2026-11-07|Redact a VerificationSession, captured 2026-11-07]]
