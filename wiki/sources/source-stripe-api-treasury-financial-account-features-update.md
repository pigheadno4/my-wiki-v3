---
title: "November 2026 Update Treasury FinancialAccount Features API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_account_features/update"
raw_files:
  - "stripe-api-treasury-financial-account-features-update-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Update requests and feature status

`POST /v1/treasury/financial_accounts/{id}/features` requires the FinancialAccount ID. Its optional groups cover Issuing, deposit insurance eligibility, financial addresses, same-owner inbound transfers, flows between FinancialAccounts, outbound payments to someone else, and outbound transfers to a same-owner account. The response is a dictionary of Features whose entries can contain child Features. (Raw lines 5–16 and 74–102.)

The Endive example sends `card_issuing[requested]=false`. Its response omits `card_issuing` and shows separate `requested`, `status`, and `status_details` values for other features. The capture gives no general omission rule or timing for the request to take effect, and it does not describe the impact on existing cards or specific error responses. (Raw lines 11–72 and 79–102.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Feature activation and restrictions|Treasury FinancialAccount feature access]]
- [[source-stripe-api-treasury-financial-account-features|Financial Account Features API]]
- [[source-stripe-api-treasury-financial-account-features-object|FinancialAccount Features Object]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]

## Raw Sources

- [[raw/stripe-api-treasury-financial-account-features-update-2026-11-07|November 2026 Update Treasury FinancialAccount Features API reference]]
