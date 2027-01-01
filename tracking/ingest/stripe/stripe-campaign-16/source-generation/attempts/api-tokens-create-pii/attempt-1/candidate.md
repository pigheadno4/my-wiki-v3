---
title: "November 2026 Create PII Token API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tokens/create_pii"
raw_files:
  - "stripe-api-tokens-create-pii-2026-11-07.md"
tags: [stripe, connect, tokens, pii, api]
---

## Purpose and scope

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tokens` with a required `pii` object. The token represents personally identifiable information for one use in place of `id_number` or `id_number_secondary` in Account Update or Person Update. This scope is separate from the Person Token that represents Person details (raw lines 5–7 and 33–40).

Success returns the created token and failure raises an error. The `2026-10-28.endive` example illustrates an unused, non-live token with `type=pii`. The example gives no identification or verification outcome (raw lines 9–31 and 38–40).

## Related Pages

- [[stripe-api-tokens#Token types and operations]] — token-type-specific scope.
- [[source-stripe-api-accounts-update]] and [[source-stripe-api-persons-update]] — consuming Account and Person operations.
- [[source-stripe-api-tokens-create-person]] — separate Person Token creation.
- [[source-stripe-legacy-apis#November 2026 Tokens API overview]] — data handling and tokenization guidance.

## Raw Sources

- [[raw/stripe-api-tokens-create-pii-2026-11-07|Create PII Token API, captured 2026-11-07]]
