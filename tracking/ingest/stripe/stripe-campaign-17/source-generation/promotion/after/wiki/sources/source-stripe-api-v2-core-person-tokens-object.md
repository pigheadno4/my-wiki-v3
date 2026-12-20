---
title: "November 2026 Account v2 Person Token Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/person-tokens/object"
raw_files:
  - "stripe-api-v2-core-person-tokens-object-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## Person Token attributes

A Person Token has `object=v2.core.account_person_token` and a unique token ID. `created` is a UTC RFC 3339 date-time with millisecond precision. `expires_at` gives the expiration time and `livemode` distinguishes live from test. `used` indicates whether the token has already been consumed. Each token can be used only once (raw lines 20–38).

The live, unused response fixture has an expiration time ten minutes after creation. The object contract specifies an expiration timestamp and leaves a general token lifetime unspecified (raw lines 9–18, 28–38). See the Create Person Token operation for mode-specific key rules.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account and Person Tokens]]
- [[source-stripe-api-v2-core-person-tokens-create]]
- [[source-stripe-api-v2-core-persons-create]]
- [[source-stripe-api-tokens-create-person]] for the v1 Connect Person Token operation.

- [[raw/stripe-api-v2-core-person-tokens-2026-11-07]] — Person Tokens API family and operation map.

- [[raw/stripe-api-v2-core-person-tokens-retrieve-2026-11-07]] — Person Tokens Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-core-person-tokens-object-2026-11-07|Person Token object API reference]]
