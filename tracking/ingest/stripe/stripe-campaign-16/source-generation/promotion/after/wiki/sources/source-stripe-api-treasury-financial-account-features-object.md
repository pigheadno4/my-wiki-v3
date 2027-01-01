---
title: "November 2026 Treasury FinancialAccount Features Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_account_features/object"
raw_files:
  - "stripe-api-treasury-financial-account-features-object-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## FinancialAccount Feature groups

A `treasury.financial_account_features` object exposes seven nullable groups. (Raw lines 68–92.)

| Group | Scope |
| --- | --- |
| `card_issuing` | Attaching Issuing cards and drawing funds from the FinancialAccount. |
| `deposit_insurance` | Account eligibility for deposit insurance. The amount depends on other factors. |
| `financial_addresses` | Adding FinancialAddresses to the FinancialAccount. |
| `inbound_transfers` | Adding funds from another account with the same owner. |
| `intra_stripe_flows` | Sending to or receiving from another FinancialAccount, for example through an OutboundPayment. |
| `outbound_payments` | Sending funds from the FinancialAccount to someone else. |
| `outbound_transfers` | Sending funds from the FinancialAccount to another account with the same owner. |

The object example shows `requested=true`, `status=active`, and empty `status_details` across its illustrated feature groups. It includes an ABA address, ACH inbound transfers, and ACH and US domestic wire for both outbound groups. The fixture gives no default activation or eligibility rule. (Raw lines 9–66.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Feature activation and restrictions|Treasury FinancialAccount features]]
- [[source-stripe-api-treasury-financial-account-features|Financial Account Features API]]
- [[source-stripe-api-treasury-financial-account-features-update|Update Financial Account Features]]
- [[source-stripe-api-treasury-financial-accounts-object|Treasury FinancialAccount Object]]
- [[stripe-treasury-money-movement|Treasury money movement]]

- [[raw/stripe-api-treasury-financial-account-features-retrieve-2026-11-07]] — Financial Account Features Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-treasury-financial-account-features-object-2026-11-07|November 2026 Treasury FinancialAccount Features Object reference]]
