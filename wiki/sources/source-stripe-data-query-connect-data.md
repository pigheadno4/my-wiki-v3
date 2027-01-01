---
title: "November 2026 Querying Stripe Connect Data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-connect-data"
raw_files:
  - "stripe-data-query-connect-data-2026-11-07.md"
tags: [stripe, connect, sigma, data-pipeline]
---

## November 2026 querying Connect data

The November 7, 2026 [[stripe|Stripe]] guide describes platform-wide reporting for platform-controlled connected accounts with Sigma or Data Pipeline. Connect-specific schema groups appear for Connect platforms. The `connected_accounts` table provides account-level fields and current and future requirements for reporting. [Platform scope and account table](../../raw/stripe-data-query-connect-data-2026-11-07.md#L5-L15)

### Read payout state and requirements

The payout-disabled example's prose attributes the condition to missing verification details. The SQL filters US individuals with `payouts_enabled=false`, and contains no filter on the disabling reason. The separate requirements example selects current and future fields but filters on nonempty `requirements_currently_due`, while some illustrative result rows show that field blank. The documented fields for both requirement families are comma-separated lists for past due, currently due, eventually due and pending verification. [Payout sample](../../raw/stripe-data-query-connect-data-2026-11-07.md#L17-L52) · [Requirements SQL, fixtures and fields](../../raw/stripe-data-query-connect-data-2026-11-07.md#L54-L86)

### Find connected-account transactions by charge flow

Connected-account transaction and subscription tables use the `connected_account_` prefix and include an `account` identifier for joins. For Balance Transactions, the guide's prose describes a ten-row example, but the printed cross-account SQL uses `LIMIT 5`. [Connected account tables and example](../../raw/stripe-data-query-connect-data-2026-11-07.md#L88-L118)

- **Direct charges.** Direct charges live on the connected account. The guide routes platforms to tables such as `connected_account_charges` and `connected_account_balance_transactions`. [Direct-charge data](../../raw/stripe-data-query-connect-data-2026-11-07.md#L122-L130)
- **Destination charges.** Charge data lives on the platform. The guide describes a separate transfer that creates a payment on the connected account. The SQL joins `charges.transfer_id` to `transfers.id` and selects the platform charge ID, charge and transfer amounts, and destination ID. Its projection omits a distinct resulting-payment field mentioned by the prose. The guide points to Connect-specific tables for connected-account payment and transfer details. [Destination-charge prose, join and projection](../../raw/stripe-data-query-connect-data-2026-11-07.md#L132-L158)
- **Separate charges and transfers.** Charges live on the platform, with funds transferred separately. `charges` and `transfers` both include `transfer_group`. The guide routes the resulting connected-account payment, transfer and group information to `connected_account_charges`. [Separate charge and transfer data](../../raw/stripe-data-query-connect-data-2026-11-07.md#L160-L164)

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges|Operational Connect charge types]]
- [[source-stripe-data-connect-analytical-data#November 2026 Connect analytical data overview|Separate Connect analytical datasets]]
- [[source-stripe-data-query-billing-data#November 2026 querying Billing data with Sigma|Query Billing data]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-query-connect-data-2026-11-07|November 7, 2026 querying Stripe Connect data]]
