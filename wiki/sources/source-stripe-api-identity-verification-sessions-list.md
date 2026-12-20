---
title: "Stripe — List Identity VerificationSessions"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_sessions/list"
raw_files:
  - "stripe-api-identity-verification-sessions-list-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-sessions, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/identity/verification_sessions`. It returns VerificationSessions matching the supplied filters (raw lines 5–16 and 87–89).

## Reconciliation and lifecycle filters

- Filter by `client_reference_id` for an identifier from your own system, or by `created` for a creation-date interval (raw lines 49–55).
- `related_customer` expects a Customer ID. `related_customer_account` expects the ID of an Account representing a customer. The capture does not specify how combined filters interact (raw lines 63–67).

- [[raw/stripe-changelog-acacia-2024-09-30-identity-verification-session-related-customer-2026-11-07]] — Acacia archived related_customer route for Identity Verification Sessions.

- `status` accepts `canceled` for submissions invalidated, `processing` for checks underway after submission, `requires_input` when more user input is needed, or `verified` after all checks complete successfully. The reference says most checks take less than a minute, without making this a completion deadline (raw lines 72–85).

## Pagination and example

The object-ID cursors are `ending_before` and `starting_after`. `limit` is 1–100, default 10. The request fixture uses a secret-key placeholder, `Stripe-Version: 2026-10-28.endive`, and `limit=3`. The non-live response illustrates a document session in `requires_input` (raw lines 11–47 and 57–70).

## Related

- [[source-stripe-api-identity-verification-sessions-object]] — Session fields and statuses.
- [[source-stripe-api-identity-verification-reports-list]] — separate attempt report listing.
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — customer-configured Account context.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native Identity presentation.

## Raw Sources

- [[raw/stripe-api-identity-verification-sessions-list-2026-11-07|List VerificationSessions, captured 2026-11-07]]
