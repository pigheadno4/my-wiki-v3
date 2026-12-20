---
title: "Stripe — List Identity VerificationReports"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/identity/verification_reports/list"
raw_files:
  - "stripe-api-identity-verification-reports-list-2026-11-07.md"
tags: [stripe, api-v1, identity, verification-reports, pagination]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/identity/verification_reports`. Filter by optional `client_reference_id` to reconcile a verification with your own system, or use the `created` date filter. The optional `type` filter lists `document` and `id_number` (raw lines 5–16 and 70–95).

The optional `verification_session` filters for reports created by the specified VerificationSession. The parameter prose also allows a VerificationIntent ID, without explaining that identifier's scope or lifecycle (raw lines 96–97).

## Pagination and response wording

The object-ID cursors are `ending_before` and `starting_after`. `limit` allows 1–100 items and defaults to 10 (raw lines 78–85).

The example sets `Stripe-Version: 2026-10-28.endive` and shows a list of non-live `identity.verification_report` objects, including a verified document check. The Returns sentence instead reads `VerificationInent`. The operation heading, path and example describe VerificationReports, while the captured return wording remains inconsistent. The example does not verify live field availability or access requirements (raw lines 5–16, 18–38 and 99–101).

## Related

- [[source-stripe-api-identity-verification-reports]] — report family and result context.
- [[source-stripe-api-identity-verification-reports-object]] — report object fields and types.
- [[source-stripe-api-identity-verification-sessions-object]] — separate session object.
- [[stripe-ios-sdk#Financial Connections and Identity]] — native client context.

## Raw Sources

- [[raw/stripe-api-identity-verification-reports-list-2026-11-07|List VerificationReports, captured 2026-11-07]]
