---
title: "November 2026 Treasury Financial Accounts API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/financial_accounts"
raw_files:
  - "stripe-changelog-endive-2026-09-30-includable-insurance-eligibility-field-for-v2-financial-accounts-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-v2-financial-accounts-statuses-filter-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-update-financial-account-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-financial-account-display-name-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-multi-fa-2026-11-07.md"
  - "stripe-api-treasury-financial-accounts-2026-11-07.md"
tags: [stripe, treasury, financial-accounts, api-reference]
---

## Treasury v1 and v2 scope

Stripe's November reference classifies these FinancialAccounts as legacy Treasury for platforms v1. It says they lack many v2 features and directs new integrations to the [v2 Financial Accounts reference](https://docs.stripe.com/api/v2/money-management/financial-accounts.md). The capture gives no discontinuation date or migration steps for existing v1 integrations. (Raw line 25.)

A FinancialAccount holds money separately from the Payments balance. FinancialAccounts serve as sources and destinations for Treasury for platforms money movement APIs. (Raw line 27.)

- [[raw/stripe-connect-multiprocessor-payouts-marketplaces-2026-11-07]] — Exact Connect multiprocessor marketplace Money Management v2 chooser.

- [[source-stripe-issuing-how-issuing-works]] — November 2026 Stripe guide — How Issuing works.

### August 2025 preview Money Management FinancialAccount display name

The August 27, 2025 preview changelog adds `display_name` on the [[stripe-money-management-v2|Money Management v2]] FinancialAccount Create request and object. The Stripe Dashboard and embedded components use it to label the account. The direct header is `Stripe-Version: 2025-08-27.preview`. This versioned v2 field has a separate scope from the Treasury v1 `nickname` entry below. The note supplies no Update or rename request, validation, or stable API rollout information. (Changelog raw lines 9–21 and 67–74.)

PHP lists an object binding only. The other SDK tables list the object and Create-linked types. (Changelog raw lines 23–63.)

### October 2025 preview Money Management Financial Account update

The October 29, 2025 preview adds Update for a Money Management v2 Financial Account. Stripe says callers can now change `metadata` and `display_name` after creation. Both are optional at Create. `metadata` stores caller-supplied key-value pairs, and `display_name` helps identify one Financial Account among others. According to the October release, callers could supply `metadata` and `display_name` at creation before this change and could no longer modify them once the account was created (raw lines 13–17). (October changelog raw lines 9–25.)

The REST operation row links to the v2 Financial Account object. It does not specify the request path, replacement, merge or clearing behavior, validation rules, or availability. The SDK tables list the v2 bindings, including Python’s `modify` method. The direct REST upgrade pins `Stripe-Version: 2025-10-29.preview`. See [[stripe-money-management-v2#Overview|Money Management v2]] and the [[source-stripe-api-changelog#2025-10-29.preview change notes|October preview release section]]. The Treasury v1 Update route and v1 `nickname` below have separate scopes. (October changelog raw lines 21–78.)

### June 2026 preview Financial Accounts status filter

The June 24, 2026 preview replaces the singular `status` request filter on Money Management v2 Financial Accounts List with the `statuses` array. The changelog illustrates `statuses[]=open` in place of `status=open` and describes requesting `open` and `closed` together in one call. The old property link is pinned to `2026-05-27.preview`. The direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 9–17 and 79–86).

The REST and seven SDK tables list add and remove rows for List. The change leaves the accepted values beyond the examples, omission and empty-array behavior, the old-parameter error, pagination, and response-object status behavior unspecified. It applies to the v2 List request. See [[stripe-money-management-v2#Overview|Money Management v2 overview]] and the Treasury v1 List locator below for their separate routes (changelog raw lines 21–75).

### September 2026 preview Financial Account insurance eligibility readback

The September 30, 2026 preview adds `storage.deposit_insurance_eligibility` to the Money Management v2 Financial Account object. The array describes the bank holding funds, eligible currencies and insurance type, with FDIC and FDIC pass-through given as examples. The field is omitted by default. Request it by passing `storage.deposit_insurance_eligibility` in `include` on List or Retrieve. Stripe says existing integrations require no changes (changelog raw lines 9–15).

The REST table separately lists the property under Financial Account Create `storage` and object `storage`. It places `include` on List and Retrieve and gives no Create example, requiredness or write behavior for the property (raw lines 19–24). The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 77–84).

This is v2 eligibility readback. The release leaves the included field’s empty or null cases, eligibility criteria, coverage limits and coverage of any specific balance unspecified. See [[source-stripe-api-includable-response-values|API v2 includable responses]] and [[stripe-money-management-v2#Overview|Money Management v2]].

## Financial Account operations

> [!warning] Contradiction
> The legacy v1 guide listed multiple financial accounts but conditioned them on preview enrollment in its architecture section, despite a January 2025 general-availability announcement for Treasury-enabled accounts. The applicable enrollment rule remained unresolved. See [[source-stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works]] for the November 7, 2026 evidence.

| Operation | Treasury v1 endpoint |
| --- | --- |
| Create | `POST /v1/treasury/financial_accounts` |
| Update | `POST /v1/treasury/financial_accounts/{id}` |
| Retrieve | `GET /v1/treasury/financial_accounts/{id}` |
| List | `GET /v1/treasury/financial_accounts` |

The endpoints route to their individual v1 references. (Raw lines 7–23.)

- [[raw/stripe-changelog-basil-2025-06-30-financial-accounts-status-filter-2026-11-07]] — 2025-06-30.basil reference. Treasury v1 FinancialAccount List open and closed status filter.

### January 2025 Acacia multiple Treasury Financial Accounts

Stripe announced general availability of multiple FinancialAccounts per business in `2025-01-27.acacia` for accounts that had Treasury for platforms enabled. The announcement links Treasury v1 and gives no numeric account limit or closure prerequisites. Browse the release through the [[source-stripe-api-changelog|Stripe API Changelog]]. (Changelog raw lines 5–17.)

| Treasury v1 surface | January 2025 REST change |
| --- | --- |
| [[source-stripe-api-treasury-financial-accounts-object\|FinancialAccount]] | Adds a `close` operation and `is_default` and `nickname` on the FinancialAccount resource. |
| [[source-stripe-api-treasury-outbound-transfers-create\|OutboundTransfer Create]] | Adds the request field `destination_payment_method_data`. |
| [[source-stripe-api-treasury-outbound-transfers-object\|OutboundTransfer Object]] | Adds `destination_payment_method_details.financial_account` and changes `destination_payment_method_details.type` from the single literal `us_bank_account` to an enum with `financial_account` and `us_bank_account`. |
| [[source-stripe-api-treasury-received-credits-object\|ReceivedCredit Object]] and [[source-stripe-api-treasury-received-credits\|Received Credits API]] | Adds `linked_flows.source_flow_details.outbound_transfer` and adds `outbound_transfer` to the response field `linked_flows.source_flow_details.type` and separately to the List filter `linked_flows.source_flow_type`. |

The REST rows identify which operation or object changed at the January release. For the Treasury v1 operation references and version boundary, see [[stripe-treasury-financial-accounts#Financial Account operations|Treasury Financial Account operations]]. (Changelog raw lines 13–32.)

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

- [[raw/stripe-changelog-endive-2026-09-30-includable-insurance-eligibility-field-for-v2-financial-accounts-2026-11-07|September 2026 preview Financial Account insurance eligibility readback]]
- [[raw/stripe-changelog-dahlia-2026-06-24-v2-financial-accounts-statuses-filter-2026-11-07|June 2026 preview Financial Accounts status filter changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-update-financial-account-2026-11-07|October 29, 2025 preview Money Management Financial Account update changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-financial-account-display-name-2026-11-07|August 27, 2025 preview Money Management FinancialAccount display name changelog]]
- [[raw/stripe-changelog-acacia-2025-01-27-multi-fa-2026-11-07|January 2025 Acacia multiple Treasury Financial Accounts changelog]]
- [[raw/stripe-api-treasury-financial-accounts-2026-11-07|November 2026 Treasury Financial Accounts API family reference]]
