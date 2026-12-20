---
title: "November 2026 Accounts v2 Account Token Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/account-tokens/object"
raw_files:
  - "stripe-api-v2-core-account-tokens-object-2026-11-07.md"
tags: [stripe, accounts-v2, account-tokens, connect, api-reference]
---

## Single use and expiration

A `v2.core.account_token` has a unique ID, a `created` timestamp in RFC 3339 UTC with millisecond precision, and an `expires_at` timestamp that indicates when it expires. `livemode` distinguishes live from test mode. `used` indicates prior use, and a token can be used only once. (Raw lines 20–38.)

The object example shows `livemode=true`, `used=false`, and a ten-minute interval between creation and expiry. The interval belongs to the fixture. Consult the Create reference for key restrictions. (Raw lines 9–18.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account and Person Tokens|Accounts v2 tokens]]
- [[source-stripe-api-v2-core-account-tokens-create|Create an Accounts v2 Account Token]]
- [[stripe-api-tokens#Token types and operations|Stripe API v1 token types]]

- [[raw/stripe-api-v2-core-account-tokens-2026-11-07]] — Account Tokens API family and operation map.

- [[raw/stripe-api-v2-core-account-tokens-retrieve-2026-11-07]] — Account Tokens Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-core-account-tokens-object-2026-11-07|November 2026 Accounts v2 Account Token object reference]]
