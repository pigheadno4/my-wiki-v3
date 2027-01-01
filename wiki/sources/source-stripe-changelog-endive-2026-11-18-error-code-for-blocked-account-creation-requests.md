---
title: "Stripe — Adds an error code for account creation requests blocked due to inactivity"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-connect-accounts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/error-code-for-blocked-account-creation-requests"
raw_files:
  - "stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests-2026-12-29.md"
---

## December 29, 2026 · Adds an error code for account creation requests blocked due to inactivity

Stripe’s `2026-11-18.endive` release documents a new error `code` of `inactive_api_operation_confirmation_required` and a documentation URL in `doc_url` when Stripe blocks `POST /v1/accounts` because the operation has been inactive for the requesting account. Connect platforms can identify this block programmatically, confirm the operation in the Dashboard and retry the request.

The release note says these responses previously contained only a message. HTTP `400` and `invalid_request_error` remain unchanged. To adopt the API version, upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect. The change itself does not affect the Ruby, Java or .NET SDKs.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests-2026-12-29|Adds an error code for account creation requests blocked due to inactivity, December 29]] · What’s new and Impact, lines 7–13. Changes, lines 15–57. Upgrade, lines 59–147.

## Related

[[stripe]] · [[stripe-connect-accounts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests-2026-12-29|December 29, 2026 · Adds an error code for account creation requests blocked due to inactivity]]

