---
title: "November 2026 Treasury Financial Account Features API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_account_features"
raw_files:
  - "stripe-api-treasury-financial-account-features-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Feature access and control

The reference describes a Treasury FinancialAccount Feature as encoding whether an account can access the feature, via `status` and `status_details`. It says Stripe or the platform can control features through the `requested` field. Use each feature's effective status to assess access. This overview gives no per-feature authority, activation timing, or guarantee that a request grants access. (Raw line 17.)

| Operation | Treasury v1 endpoint |
| --- | --- |
| Update | `POST /v1/treasury/financial_accounts/{id}/features` |
| Retrieve | `GET /v1/treasury/financial_accounts/{id}/features`. See [[raw/stripe-api-treasury-financial-account-features-retrieve-2026-11-07]] for the November Financial Account Features retrieval by account ID. |

The operation links are navigation. (Raw lines 7–15.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Feature activation and restrictions|Treasury Financial Account feature access]]
- [[source-stripe-api-treasury-financial-account-features-object|Financial Account Features Object]]
- [[source-stripe-api-treasury-financial-account-features-update|Update Financial Account Features]]
- [[source-stripe-api-treasury-financial-accounts|Treasury Financial Accounts API]]

## Raw Sources

- [[raw/stripe-api-treasury-financial-account-features-2026-11-07|November 2026 Treasury Financial Account Features API family reference]]
