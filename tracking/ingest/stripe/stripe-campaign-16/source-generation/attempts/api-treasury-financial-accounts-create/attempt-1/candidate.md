---
title: "November 2026 Create a Treasury FinancialAccount API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_accounts/create"
raw_files:
  - "stripe-api-treasury-financial-accounts-create-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Create a FinancialAccount

`POST /v1/treasury/financial_accounts` creates a FinancialAccount. The documented default is up to three FinancialAccounts per connected account. The required `supported_currencies` array identifies currencies in which the account can hold a balance. Optional parameters include `features`, `metadata`, `nickname`, and `platform_restrictions`. Stripe or the platform can control features through their `requested` field. The capture gives no process to override the limit or specific failure responses. (Raw lines 5–16 and 72–91.)

The Endive request specifies USD with a secret-key placeholder. The example response shows a US, open, live-mode FinancialAccount with USD, zero cash and pending balances, and selected active features, including an ABA address and ACH and US domestic wire outbound payment features. These values describe the fixture. The endpoint reference does not establish default feature activation, current eligibility, or required connected-account routing headers. (Raw lines 11–70.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Financial Account operations|Treasury Financial Account operations]]
- [[source-stripe-api-treasury-financial-accounts|Treasury Financial Accounts API]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]
- [[source-stripe-api-treasury-financial-account-features|Financial Account Features API]]

## Raw Sources

- [[raw/stripe-api-treasury-financial-accounts-create-2026-11-07|November 2026 Create a Treasury FinancialAccount API reference]]
