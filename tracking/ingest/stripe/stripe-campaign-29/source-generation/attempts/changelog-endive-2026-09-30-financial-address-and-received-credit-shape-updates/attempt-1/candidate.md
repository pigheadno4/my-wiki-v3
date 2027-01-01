---
title: "November 2026 Stripe Money Management v2 Financial Addresses"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/financial-addresses"
raw_files:
  - "stripe-changelog-endive-2026-09-30-financial-address-and-received-credit-shape-updates-2026-11-07.md"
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

### September 2026 preview Financial Address and Received Credit shapes

The September 30, 2026 preview changes both Money Management v2 Financial Address and Received Credit. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (broad changelog raw lines 198–205).

| Surface | September preview migration |
| --- | --- |
| Financial Address Create | Send `type=bank_account` instead of `gb_bank_account` or `us_bank_account`. Supply the required `bank_account.currency`. |
| Financial Address object | Read `bank_account` instead of `credentials`. It carries routing details, a type such as `aba`, `iban` or `sort_code`, and currency. The REST table adds object-level `type` and removes the old object-level `currency`. |
| Financial Address List and Retrieve | Remove `include` from the requests. |
| Received Credit object | Adds `amount_received` and `bank_transfer.originating_bank_account`. Replace reads of `bank_transfer.origin_type` with `bank_transfer.originating_bank_account.type`. |

The broad changelog separates request inputs, returned fields and List/Retrieve parameters (raw lines 9–46). The narrower [[raw/stripe-changelog-endive-2026-09-30-updating-financial-address-request-and-response-structure-2026-11-07|same-date Create note]] illustrates `bank_account.currency` with `usd` and says requests using the removed type values fail, without giving the error body (narrow changelog raw lines 9–29). In the Create binding rows the broader note calls the currency field `settlementCurrency` in Java and `SettlementCurrency` in Go and .NET. The narrower note uses `currency` in Java and `Currency` in .NET and shows only a Go object row. It marks PHP unaffected, while the broader note lists PHP object and operation bindings (broad raw lines 94–132 and 155–194, narrow raw lines 59–97). These are the published binding rows. The exact REST request nesting follows the prose and example.

The broad REST error table lists `us_bank_account_cannot_be_archived` under `controlled_by_alternate_resource` and separately removes `controlled_by_dashboard` (broad raw lines 48–51). It leaves exact triggers and HTTP status unspecified. The shape changes leave full routing subtype fields, field nullability and mapping of earlier Received Credit origin values open. See [[source-stripe-api-v2-money-management-received-credits-object#Credited amount and originating flow|Received Credit readback]] and [[stripe-money-management-v2#Financial address credit simulation|Financial Address and test-helper routes]].

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Financial address credit simulation]]
- [[source-stripe-api-v2-money-management-financial-addresses-credit]]
- [[stripe-treasury-financial-accounts]] and [[source-stripe-api-treasury-financial-accounts]] for legacy Treasury routes.

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-simulation-object-2026-11-07]] — Financial Addresses Credit simulation object reference.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-financial-address-and-received-credit-shape-updates-2026-11-07|September 2026 preview Financial Address and Received Credit shapes]]
- [[raw/stripe-changelog-dahlia-2026-06-24-financial-addresses-replace-swift-with-bic-2026-11-07|June 2026 preview Financial Address SWIFT to BIC migration changelog]]
- [[raw/stripe-api-v2-money-management-financial-addresses-2026-11-07|Financial Addresses API family]]
