---
title: "Stripe — Update an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/update"
raw_files:
  - "stripe-api-identity-verification-sessions-update-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents server-side `POST /v1/identity/verification_sessions/{id}`. It requires the VerificationSession ID and returns the updated Session. The reference says a Session in `requires_input` can change its verification check and options. It does not say whether that same state condition governs every optional field (raw lines 5–9 and 47–72).

## Inputs and example

The optional input `type` enum lists `document` and `id_number`. Optional fields also include check `options`, `metadata` and `provided_details`. Stripe may display the supplied details to the user (raw lines 52–68).

The example first creates a document Session, then sets `type=id_number` with a secret-key placeholder and `Stripe-Version: 2026-10-28.endive`. The non-live response shows the changed type with `status: requires_input`. That fixture illustrates a change to the check configuration. The capture does not give a specific failure or completed verification outcome (raw lines 11–45).

## Related

- [[source-stripe-api-identity-verification-sessions-create]] — initial check configuration.
- [[source-stripe-api-identity-verification-sessions-retrieve]] — valid resubmission credentials in the documented state.
- [[source-stripe-api-identity-verification-sessions-object]] — state, options and result fields.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native verification UI context.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-update-2026-11-07|Update a VerificationSession, captured 2026-11-07]]
