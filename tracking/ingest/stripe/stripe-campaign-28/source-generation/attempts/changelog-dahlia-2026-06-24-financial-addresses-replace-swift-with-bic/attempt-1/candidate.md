---
title: "November 2026 Stripe Money Management v2 Financial Addresses"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/financial-addresses"
raw_files:
  - "stripe-changelog-dahlia-2026-06-24-financial-addresses-replace-swift-with-bic-2026-11-07.md"
  - "stripe-api-v2-money-management-financial-addresses-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## External-bank funding address limit

A Financial Address contains information for transferring money to a Financial Account. A Financial Account can have multiple addresses, subject to currency-specific creation limits. For funding from an external bank, the documented default is one active or pending Financial Address per currency per Financial Account. The overview gives no currency exception table or process to request another limit (raw line 25).

## Financial Address endpoint map

| Operation | API route |
| --- | --- |
| Create | `POST /v2/money_management/financial_addresses`. See [[source-stripe-api-changelog#July 2025 Money Management v2 financial address requirement preview]] for the July 2025 preview outbound-flow Financial Address creation requirement. |
| Retrieve | `GET /v2/money_management/financial_addresses/{id}` |
| List | `GET /v2/money_management/financial_addresses` |
| Credit test helper | `POST /v2/money_management/test_helpers/financial_addresses/{id}/credit` |

These links identify operations in the November family capture. The Credit route belongs to `test_helpers`; the page omits a live-credit endpoint (raw lines 7–23).

- [[raw/stripe-changelog-clover-2026-01-28-financial-address-account-holder-information-2026-11-07]] — 2026-01-28.preview reference. Dated Financial Address US bank credential account-holder metadata.

### June 2026 preview Financial Address SWIFT to BIC migration

The June 24, 2026 preview renames `credentials.us_bank_account.swift_code` to `credentials.us_bank_account.bic` on the Money Management v2 Financial Address object. Both names refer to the Bank Identifier Code. The changelog links the old field at `2026-05-27.preview` and specifies `Stripe-Version: 2026-06-24.preview` for the direct REST upgrade (changelog raw lines 9–17 and 79–86).

Update response readers to use `bic`. Stripe says the old property is no longer returned and requests that send `swift_code` fail. The REST change rows cover addition and removal on the US bank account object branch. The prose gives no affected request operation list, error code or HTTP status. The capture supplies no broader change to other credential branches or legacy Treasury. See [[stripe-money-management-v2#Financial address credit simulation|Financial Address family context]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] (changelog raw lines 9–26).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Financial address credit simulation]]
- [[source-stripe-api-v2-money-management-financial-addresses-credit]]
- [[stripe-treasury-financial-accounts]] and [[source-stripe-api-treasury-financial-accounts]] for legacy Treasury routes.

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-simulation-object-2026-11-07]] — Financial Addresses Credit simulation object reference.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-06-24-financial-addresses-replace-swift-with-bic-2026-11-07|June 2026 preview Financial Address SWIFT to BIC migration changelog]]
- [[raw/stripe-api-v2-money-management-financial-addresses-2026-11-07|Financial Addresses API family]]
