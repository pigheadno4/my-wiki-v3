---
title: "November 2026 Connect identity document verification"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/additional-verifications/identity-document"
raw_files:
  - "stripe-connect-additional-verifications-identity-document-2026-11-07.md"
tags: [stripe, connect, identity, verification, persons]
---

## November 2026 Connect identity document verification

The November 7, 2026 guide describes Document Additional Verifications as an invite-only Connect path to require government-issued photo identification for connected-account representatives. Stripe reports the Person requirement as `currently_due` or `past_due` until satisfied. See [[source-stripe-api-accounts-create#Related Pages|Accounts v1 Create]] for the separately scoped operation and [[source-stripe-api-persons-object#Requirements and verification]] for the Person fields (raw lines 5–9, 28–30).

### Document and profile checks

Stripe collects the photo ID, checks authenticity and tampering, and extracts and validates document information. `require_matching_selfie` adds an optional match against the document photo. Stripe matches name and date of birth to the document by default. The guide describes a Connect Onboarding settings opt-out for that profile-data match (lines 11–19). The capture supplies no complete request schema, country matrix, due-date calculation, error codes or representative verification result (lines 21–30).

## Related Pages

- [[stripe]] and [[source-stripe-connect-additional-verifications]] — provider and supplemental verification overview.
- [[source-stripe-api-persons-object#Requirements and verification]] — Person requirement status.
- [[source-stripe-api-accounts-create#Related Pages]] — Accounts v1 Create and connected operations.

- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]] — Dated Accounts API verification requirements and remediation.

## Raw Sources

- [[raw/stripe-connect-additional-verifications-identity-document-2026-11-07|Connect identity document additional verifications, 2026-11-07]]
