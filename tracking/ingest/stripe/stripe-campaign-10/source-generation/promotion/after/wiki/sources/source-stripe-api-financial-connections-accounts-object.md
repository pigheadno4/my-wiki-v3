---
title: "Stripe — Financial Connections Account object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/financial_connections/accounts/object"
raw_files:
  - "stripe-api-financial-connections-accounts-object-2026-11-07.md"
tags: [stripe, api-v1, financial-connections, bank-accounts, permissions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `financial_connections.account` object. The nullable `account_holder` identifies the holder. The object also has nullable account numbers and balance data, and a nullable, expandable `ownership` ID (raw lines 38–56 and 88–92).

## Link status and permissions

| Status | Meaning in the reference |
| --- | --- |
| `active` | Stripe can retrieve data from the account. |
| `inactive` | Stripe cannot retrieve data from the account. |
| `disconnected` | The connection ended through the disconnect API or an end-user request. |

The non-live [[source-stripe-api-financial-connections-accounts-refresh|Refresh]] response accompanying the `2026-10-28.endive` request shows both `balance_refresh.status: pending` and top-level `status: pending`. The object enum above does not include top-level `pending`. Treat that value as a fixture discrepancy, with no inferred Account status or transition (object raw lines 109–119, Refresh capture lines 14, 29–32, 38 and 42).

The nullable `permissions` field records grants separately for balances, ownership, payment method creation and transactions. The example shows an active non-live account with empty permissions, null data fields and `us_bank_account` among supported types. An active link or supported payment method type does not by itself establish a grant or payment outcome (raw lines 9–36 and 94–119).

## Data refresh

`balance_refresh`, `ownership_refresh` and `transaction_refresh` are nullable and describe the latest respective attempts. The nullable `subscriptions` records requested recurring refresh subscriptions and lists `transactions` as a supported subscription. `supported_payment_method_types` separately lists `link` and `us_bank_account` as types that can be created from an account (raw lines 52–56, 88–92 and 158–174).

## Related

- [[source-stripe-api-financial-connections-accounts]] — Account lifecycle and events.
- [[source-stripe-api-financial-connections-accounts-disconnect]], [[source-stripe-api-financial-connections-accounts-refresh]] and [[source-stripe-api-financial-connections-accounts-subscribe]] — separate operations.
- [[stripe-ach-direct-debit#Verification]] and [[source-stripe-ach-accept-payment]] — distinct ACH linking and permission context.

## Raw Sources

- [[raw/stripe-api-financial-connections-accounts-object-2026-11-07|Financial Connections Account object, captured 2026-11-07]]
