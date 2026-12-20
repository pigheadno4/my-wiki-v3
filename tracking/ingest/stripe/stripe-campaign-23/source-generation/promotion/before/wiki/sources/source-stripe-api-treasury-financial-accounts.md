---
title: "November 2026 Treasury Financial Accounts API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_accounts"
raw_files:
  - "stripe-api-treasury-financial-accounts-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Treasury v1 and v2 scope

Stripe's November reference classifies these FinancialAccounts as legacy Treasury for platforms v1. It says they lack many v2 features and directs new integrations to the [v2 Financial Accounts reference](https://docs.stripe.com/api/v2/money-management/financial-accounts.md). The capture gives no discontinuation date or migration steps for existing v1 integrations. (Raw line 25.)

A FinancialAccount holds money separately from the Payments balance. FinancialAccounts serve as sources and destinations for Treasury for platforms money movement APIs. (Raw line 27.)

## Financial Account operations

| Operation | Treasury v1 endpoint |
| --- | --- |
| Create | `POST /v1/treasury/financial_accounts` |
| Update | `POST /v1/treasury/financial_accounts/{id}` |
| Retrieve | `GET /v1/treasury/financial_accounts/{id}` |
| List | `GET /v1/treasury/financial_accounts` |

The endpoints route to their individual v1 references. (Raw lines 7–23.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Overview|Treasury Financial Accounts]]
- [[source-stripe-api-treasury-financial-accounts-create|Create a Treasury FinancialAccount]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]
- [[source-stripe-api-treasury-financial-accounts-update|Update a Treasury FinancialAccount]]
- [[source-stripe-api-treasury-financial-account-features|Financial Account Features API]]
- [[stripe-treasury-money-movement|Treasury money movement]]
- [[stripe-financial-account-disclosures|React Financial Account disclosures]]

## Raw Sources

- [[raw/stripe-api-treasury-financial-accounts-2026-11-07|November 2026 Treasury Financial Accounts API family reference]]
