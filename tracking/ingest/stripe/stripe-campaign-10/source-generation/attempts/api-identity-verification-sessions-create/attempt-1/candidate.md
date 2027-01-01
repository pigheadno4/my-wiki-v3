---
title: "Stripe — Create an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/create"
raw_files:
  - "stripe-api-identity-verification-sessions-create-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents server-side `POST /v1/identity/verification_sessions`. Use the returned Session's `client_secret` to display the verification modal or direct the user to its `url`. The reference says a test-mode API key follows the flow without actually processing verification checks (raw lines 5–11 and 82–84).

## Check configuration and user association

Provide `type` when `verification_flow` is absent. The input `type` enum lists `document` and `id_number`. `verification_flow` is the ID of a Dashboard flow. The capture does not define validation if both are supplied (raw lines 70–80).

Optional inputs include an internal `client_reference_id`, metadata, check options and related Customer, customer-configured Account or Person references. `provided_details` may be shown to the user. The optional `return_url` is the destination after the user completes the flow (raw lines 44–68). Creating the Session or returning from the flow does not establish a verified identity.

## Example and related routes

The authenticated example creates a document Session with `Stripe-Version: 2026-10-28.endive`. Its non-live response illustrates `requires_input` with a client secret and URL (raw lines 17–42).

- [[source-stripe-api-identity-verification-sessions-object]] — state, credential and result fields.
- [[source-stripe-api-identity-verification-reports]] — verification attempt results.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native client setup. See [[source-stripe-api-ephemeral-keys-create]] for the separate Android credential context.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-create-2026-11-07|Create a VerificationSession, captured 2026-11-07]]
