---
title: "Stripe — Retrieve a person"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/api/v2/core/persons/retrieve"
raw_files:
  - "stripe-api-v2-core-persons-retrieve-2026-12-29.md"
  - "stripe-api-v2-core-persons-retrieve-2026-11-07.md"
---

## December 29, 2026 · Retrieve a person

`GET /v2/core/accounts/{account_id}/persons/{person_id}` retrieves one Person associated with an Accounts v2 Account. The December 29 reference adds three HTTP 400 errors for connected-account KYC read access.

Use a v2 Account ID. For KYC read failures, check whether the connected account’s country supports sharing KYC data, whether the account can accept the required full service agreement and whether it has accepted it. The reference also lists account compatibility and merchant access restrictions. The HTTP 429 description concerns concurrent updates and gives no retrieval-specific limit.

> [!warning] Contradiction
> The response example pairs a `person_test_` ID with `livemode=true`. It does not establish the runtime mode (lines 21, 46).

The November 7, 2026 error table listed no KYC read errors (lines 64–74). The December 29, 2026 table adds three HTTP 400 errors distinguishing inability to accept the full service agreement, unsupported country and missing acceptance (lines 64–77). The account-scoped request and Person return remain unchanged (both captures, lines 7–13, 60–62). The example changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` and response `address.country` from `us` to `US` (both captures, lines 14, 28). These edits establish neither a new minimum version nor a country-code validation rule or enforcement date.

Evidence — [[raw/stripe-api-v2-core-persons-retrieve-2026-12-29|Retrieve a person, December 29]] · December 29, 2026 lines 5–15, 17–58, 60–77, especially Error Codes lines 70–72.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-persons-retrieve-2026-12-29|December 29, 2026 · Retrieve a person]]

- [[raw/stripe-api-v2-core-persons-retrieve-2026-11-07|Previous November 7 capture for comparison]]

