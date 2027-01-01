---
title: "November 2026 Stripe Identity"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity"
raw_files:
  - "stripe-identity-2026-11-07.md"
tags: [stripe, identity, verification]
---

## November 2026 Identity capabilities and availability

The November 7, 2026 overview describes checking the authenticity of government-issued ID documents from more than 120 countries, capturing photo IDs, matching IDs to selfies, validating Social Security numbers and accessing collected images and extracted document data (raw lines 5–16).

Under “Available for users in,” the capture lists 34 country codes in the [[raw/stripe-identity-2026-11-07|dated overview]] (raw lines 18–53). This is a separate list from document issuer coverage. The overview routes business-location and use-case questions to the [Identity use cases guide](https://docs.stripe.com/identity/use-cases.md). It leaves eligibility for a particular business, check or document open (raw lines 9–18 and 65–71).

## Identity integration routes

Activate Identity in the Dashboard. The overview then links to [session-based document collection](https://docs.stripe.com/identity/verify-identity-documents.md), [handling verification outcomes](https://docs.stripe.com/identity/handle-verification-outcomes.md) and [reusable verification flows in the Dashboard](https://docs.stripe.com/identity/verification-flows.md). It also routes to individual check types, optional selfie checks, separate Connect additional verifications, the [Identity demo](https://identity.stripedemos.com/) and [pay-as-you-go or custom pricing information](https://stripe.com/identity#pricing) (raw lines 55–79).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-create#Check configuration and user association|VerificationSession creation and check configuration]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]]

## Raw Sources

- [[raw/stripe-identity-2026-11-07|November 2026 Stripe Identity product overview]]

## Related raw API references

- [[raw/stripe-samples-identity-redirect-2026-11-07|samples/identity/redirect · 2026-11-07]] — Stripe Identity verification sample for the redirect integration
