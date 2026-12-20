---
title: "Stripe — Cancel an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/cancel"
raw_files:
  - "stripe-api-identity-verification-sessions-cancel-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions, cancellation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/identity/verification_sessions/{id}/cancel`. A VerificationSession can be canceled in `requires_input`. Cancellation is irreversible and disables further submission attempts. The path requires the VerificationSession ID (raw lines 5–9, 20–24 and 50–57).

## Result and example

Success returns the canceled VerificationSession. The example creates a document session first and uses a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. Its non-live response shows `status: canceled` and null `client_secret`, `url` and `redaction` fields. The sample does not establish deletion or redaction of collected data. The endpoint capture does not name a failure code (raw lines 11–48 and 55–57).

## Related

- [[source-stripe-api-identity-verification-sessions-object]] — session state and identity fields.
- [[source-stripe-api-identity-verification-sessions-redact]] — separate data-redaction operation.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native verification UI context. Use the server-side session operation for the documented cancellation effect.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-cancel-2026-11-07|Cancel a VerificationSession, captured 2026-11-07]]
