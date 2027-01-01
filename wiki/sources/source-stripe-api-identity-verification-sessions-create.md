---
title: "Stripe — Create an Identity VerificationSession"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/create"
raw_files:
  - "stripe-changelog-basil-2025-06-30-identity-related-person-2026-11-07.md"
  - "stripe-api-identity-verification-sessions-create-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents server-side `POST /v1/identity/verification_sessions`. Use the returned Session's `client_secret` to display the verification modal or direct the user to its `url`. The reference says a test-mode API key follows the flow without actually processing verification checks (raw lines 5–11 and 82–84).

## Check configuration and user association

Provide `type` when `verification_flow` is absent. The input `type` enum lists `document` and `id_number`. `verification_flow` is the ID of a Dashboard flow. The capture does not define validation if both are supplied (raw lines 70–80).

Optional inputs include an internal `client_reference_id`, metadata, check options and related Customer, customer-configured Account or Person references. `provided_details` may be shown to the user. The optional `return_url` is the destination after the user completes the flow (raw lines 44–68). Creating the Session or returning from the flow does not establish a verified identity.

- [[source-stripe-connect-additional-verifications#November 2026 Connect additional verification]] — Dated supplemental verification requirements for connected accounts.

- [[source-stripe-identity#November 2026 Identity capabilities and availability]] — Stripe Identity check capabilities, dated availability and integration routes.

- [[source-stripe-identity-verification-flows#November 2026 Stripe Identity verification flows]] — Dashboard verification configuration, future use and static link scope.

### June 2025 Basil Identity verification for related persons

In `2025-06-30.basil`, a Connect platform can create a VerificationSession with `related_person` for a Person on one of its connected accounts who must provide a `document` or `proof_of_liveness` during onboarding. After Stripe completes verification, collected data attaches to that Person. The release describes fulfilling the Person’s unmet requirements in this verification context. Session creation alone does not establish completed verification or account-wide clearance. (June raw lines 7–15.)

The REST table adds `related_person` on the Create request and the returned VerificationSession. It lists `matching` only under the returned object’s `options` and provides no matching behavior. PHP lists only the object for `related_person`; the other listed SDK rows cover the request and object. The direct REST upgrade used `Stripe-Version: 2025-06-30.basil`. See [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]] for result scope. The changelog links the v1 Person resource and does not establish an Accounts v2 Person contract. (June raw lines 9, 19–73 and 75–84.)

## Example and related routes

The authenticated example creates a document Session with `Stripe-Version: 2026-10-28.endive`. Its non-live response illustrates `requires_input` with a client secret and URL (raw lines 17–42).

- [[source-stripe-api-identity-verification-sessions-object]] — state, credential and result fields.
- [[source-stripe-api-identity-verification-reports]] — verification attempt results.
- [[stripe-ios-sdk#Financial Connections and Identity]] and [[stripe-android-sdk#Specialized Modules]] — native client setup. See [[source-stripe-api-ephemeral-keys-create]] for the separate Android credential context.

- [[source-stripe-identity-use-cases#November 2026 Stripe Identity use cases]] — Identity use-case eligibility and separate verification scope.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-06-30-identity-related-person-2026-11-07|June 30, 2025 Basil Identity verification for related persons changelog]]
- [[raw/stripe-api-identity-verification-sessions-create-2026-11-07|Create a VerificationSession, captured 2026-11-07]]
