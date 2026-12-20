---
title: "Stripe — Retrieve an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/retrieve"
raw_files:
  - "stripe-api-identity-verification-sessions-retrieve-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/identity/verification_sessions/{id}` for a previously created Session. The path requires its VerificationSession ID. When the Session is in `requires_input`, this GET can retrieve a valid `client_secret` or `url` to let the user resubmit. Retrieval itself does not submit or process the verification (raw lines 5–9, 20–24 and 50–57).

- [[source-stripe-identity-before-going-live#Production safeguards and support]] — Stripe Identity launch preparation, link expiry and privacy workflows.

## Example and related routes

The example first creates a document Session. The retrieval request sets `Stripe-Version: 2026-10-28.endive` and uses a secret-key placeholder. Its non-live VerificationSession illustrates `requires_input` and placeholder values for both credentials. This capture does not define credential rotation or error behavior (raw lines 11–48 and 55–57).

- [[source-stripe-api-identity-verification-sessions-object#Client credentials]] — modal and redirect credential lifetimes and handling.
- [[source-stripe-api-identity-verification-sessions-create]] — initial Session creation.
- [[source-stripe-api-identity-verification-reports]] — separate verification-attempt results.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native verification client context.

## Related raw API references

- [[raw/stripe-api-identity-verification-sessions-2026-11-07|Verification Sessions API family]]

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-retrieve-2026-11-07|Retrieve a VerificationSession, captured 2026-11-07]]
