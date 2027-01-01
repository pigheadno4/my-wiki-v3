---
title: "November 2026 Treasury FinancialAccount Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_accounts/object"
raw_files:
  - "stripe-api-treasury-financial-accounts-object-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Balances and financial addresses

A `treasury.financial_account` includes a `balance` whose positive values belong to the user and negative values represent funds the user owes. Although described as a multi-currency balance, the November reference says FinancialAccounts can currently hold only USD. `supported_currencies` identifies currencies in which the account can hold a balance. `financial_addresses` contains credentials that resolve to the account. (Raw lines 61–67, 84–97 and 153–154.)

The example shows separate `cash`, `inbound_pending`, and `outbound_pending` buckets, all zero in USD. It includes an ABA financial address supporting ACH and domestic wire, and shows `livemode=true` and `status=open`. Those are fixture values. (Raw lines 9–59.)

- [[source-stripe-api-treasury-received-credits-object#September 2026 Endive Treasury Received Credit RTP network]] — 2026-09-30.endive reference. Dated Treasury v1 RTP network readback and separate simulator scope.

## Account status and features

The account status is `open` or `closed`, with separate `status_details`. The `active_features`, `pending_features`, and `restricted_features` arrays list feature paths in each category. The nullable `features` hash gives per-feature statuses and is omitted by default. Request it with `expand`. The nullable `platform_restrictions` field describes functions the platform can restrict. Enum membership identifies possible feature paths and does not establish a feature's activation on a particular account. (Raw lines 69–82, 93–94 and 108–151.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-financial-accounts#Balances and financial addresses|Treasury balances and financial addresses]]
- [[stripe-treasury-financial-accounts#Feature activation and restrictions|Treasury feature activation and restrictions]]
- [[source-stripe-api-treasury-financial-accounts|Treasury Financial Accounts API]]
- [[source-stripe-api-treasury-financial-account-features-object|FinancialAccount Features Object]]
- [[stripe-financial-account-disclosures|React Financial Account disclosures]]

- [[raw/stripe-api-treasury-financial-accounts-list-2026-11-07]] — Financial Accounts List endpoint.

- [[raw/stripe-api-treasury-financial-accounts-retrieve-2026-11-07]] — Financial Accounts Retrieve endpoint.

## Raw Sources

- [[raw/stripe-api-treasury-financial-accounts-object-2026-11-07|November 2026 Treasury FinancialAccount Object reference]]
