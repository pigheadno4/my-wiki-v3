---
title: "Stripe Identity"
type: concept
category: technology
tags: [stripe, stripe-identity]
---

## Overview

Stripe Identity uses VerificationSessions and related records, including VerificationReports, to represent identity verification and the information collected during it.

## December 2026 documentation

- [[source-stripe-identity-access-verification-results#December 29, 2026 · Access verification results|Access verification results]] — Stripe Identity guide to choosing restricted key permissions for client image display or direct server downloads and accessing sensitive verification results.
- [[source-stripe-identity-use-cases#December 29, 2026 · Supported use cases and locations for Stripe Identity|Supported use cases and locations for Stripe Identity]] — Stripe Identity eligibility guide for checking business location, intended use, industry restrictions and whom a business may verify.
- [[source-stripe-identity-verification-sessions#December 29, 2026 · The Verification Sessions API|The Verification Sessions API]] — Stripe Identity Verification Sessions API guide covering verification outcomes, retries and which webhook to expect when redacting a session in `requires_input`.

- [[source-stripe-api-identity-verification-reports-object#December 29, 2026 · The VerificationReport object|The VerificationReport object]] — Stripe Identity VerificationReport API object reference for check results, session linkage and `livemode` interpretation.
- [[source-stripe-api-identity-verification-reports-list#December 29, 2026 · List VerificationReports|List VerificationReports]] — Stripe Identity REST API reference for listing and filtering VerificationReports with `GET /v1/identity/verification_reports`.

- [[source-stripe-api-identity-verification-sessions-redact#December 29, 2026 · Redact a VerificationSession|Redact a VerificationSession]] — Stripe Identity v1 API reference for irreversible VerificationSession redaction, eligible session states and completion signals.
