---
title: "Stripe Issuing — Capture a test-mode authorization"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/test_mode_capture"
raw_files:
  - "stripe-api-issuing-authorizations-test-mode-capture-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, test-mode, capture]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/authorizations/{id}/capture` for capturing a test-mode Issuing Authorization. The existing Authorization ID is required and the endpoint returns an Authorization object (raw lines 5–15 and 140–156).

## Capture amount and multiple captures

- Omit `capture_amount` to capture the full authorization amount. A supplied integer amount uses the authorization currency and its smallest unit.
- `close_authorization` defaults to true. Set it to false to enable multiple captures in test mode.
- The optional `purchase_details` takes additional information from the merchant. See its linked query for nested details (raw lines 145–152).

## Response example

The `2026-10-28.endive` request example provides only the Authorization ID. The non-live response shows `approved=true`, `status=reversed`, an empty `transactions` array and a canceled nested Card. The example does not demonstrate a successful capture or establish canceled-card eligibility, exact state transitions, or live movement of funds (raw lines 9–30, 85–109 and 125–129).

## Related

- [[source-stripe-api-issuing-authorizations-test-mode-create]] — create a test authorization.
- [[source-stripe-api-issuing-authorizations-object]] — authorization state and meaning.
- [[stripe-issuing#Testing and shipping]] — Issuing test helpers.

## Raw Sources

- [[raw/stripe-api-issuing-authorizations-test-mode-capture-2026-11-07|Capture a test-mode Issuing Authorization, captured 2026-11-07]]
