---
title: "November 2026 Retrieve an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/retrieve"
raw_files:
  - "stripe-api-v2-core-accounts-retrieve-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Retrieve an Account and select response fields

`GET /v2/core/accounts/{id}` returns an Account. Its optional `include` array can expose `configuration.customer`, `configuration.merchant`, `configuration.recipient`, `defaults`, `future_requirements`, `identity`, and `requirements`. The Endive example uses indexed query fields to include defaults, identity and the merchant configuration. The response illustrates applied customer and merchant configurations while only the merchant configuration details appear. Its card capability is `restricted` with `requirements_past_due` and resolution `provide_info`. Those fields describe the fixture. (Raw lines 5–91 and 93–121.)

## Identifier and access errors

The reference lists HTTP 400 for v2 incompatibility and access, including the case that calls for a newer API version or Connect onboarding. It lists distinct errors for supplying a v1 Account ID or v1 Customer ID to Accounts v2, plus 404 `not_found`. The 429 account rate-limit description refers to update concurrency and gives no separate Retrieve threshold. (Raw lines 123–133.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events|Accounts v2 customer interoperability]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-retrieve-2026-11-07|November 2026 Accounts v2 Retrieve Account reference]]
