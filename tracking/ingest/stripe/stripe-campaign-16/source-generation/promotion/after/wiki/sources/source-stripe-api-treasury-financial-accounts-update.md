---
title: "November 2026 Update a Treasury FinancialAccount API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_accounts/update"
raw_files:
  - "stripe-api-treasury-financial-accounts-update-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Update a FinancialAccount

`POST /v1/treasury/financial_accounts/{id}` requires the FinancialAccount ID and returns a FinancialAccount. Optional fields include `features`, `forwarding_settings`, `metadata`, `nickname`, and `platform_restrictions`. Feature access has a status enum and `status_details`. Stripe or the platform may control a feature through its `requested` field. `platform_restrictions` identifies functions the platform can restrict. (Raw lines 5–16 and 74–96.)

`forwarding_settings` designates a different bank account that can be debited or credited to bring the closing FinancialAccount balance to zero. The reference documents this configuration and gives no closure procedure, eligibility, forwarding schedule, or specific failure codes. The Endive fixture only sets metadata and shows the returned account still open with that value. (Raw lines 11–16, 57–72 and 82–96.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Financial Account operations|Treasury Financial Account operations]]
- [[source-stripe-api-treasury-financial-accounts|Treasury Financial Accounts API]]
- [[source-stripe-api-treasury-financial-accounts-object#Account status and features|FinancialAccount status and features]]
- [[source-stripe-api-treasury-financial-account-features-update|Update FinancialAccount Features]]

- [[source-stripe-api-treasury-financial-account-features-object]] — Separate Treasury Financial Account Features object and detailed status fields.

## Raw Sources

- [[raw/stripe-api-treasury-financial-accounts-update-2026-11-07|November 2026 Update a Treasury FinancialAccount API reference]]
