---
title: "Stripe Financial Connections — Account balances"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/balances"
raw_files:
  - "stripe-financial-connections-balances-2026-11-07.md"
tags: [stripe, financial-connections, balances, ach, webhooks]
---

## November 2026 Financial Connections balance data

The November 7 [[stripe]] guide requires completed Financial Connections registration for live balance access, a collected account and the user's `balances` permission. Test data is available, and a Customer with email and phone is recommended. Enable US bank account before creating an intent. Standalone Session Create takes top-level `permissions`. The PaymentIntent, SetupIntent and Checkout examples use `payment_method_options[us_bank_account][financial_connections][permissions]`; Invoice and Subscription nest it under `payment_settings`. The non-standalone examples also request `payment_method` (raw lines 11–98).

### Prefetch and refresh state

Retrieval is asynchronous. Request `prefetch[]=balances` before collection to begin the refresh when the user links the account. For on-demand refresh after collection, pass `features[]=balance` to Account Refresh. Inactive accounts cannot refresh (raw lines 100–131).

`balance_refresh` is null until permission is requested and a refresh starts, then becomes `pending`. Both `succeeded` and `failed` emit `financial_connections.account.refreshed_balance`; inspect `balance_refresh.status` to distinguish them. For a subsequent refresh, a null or future `next_refresh_available_at` prevents initiation. The refresh `error` field is preview-only in this capture (raw lines 133–150).

### Balance interpretation

Read the Financial Connections Account from the completion event body or through the Account API. A successful refresh supplies balance data when the institution makes it available. The completion event also fires on failure, so check `balance_refresh.status`. `current` reflects posted funds. Cash `available` accounts for incoming and outgoing holds. Credit `used` reflects consumption after outgoing holds. Positive means owed to the holder, and negative means owed by the holder. Institution coverage can leave a null balance or return only current or data up to 24 hours stale. Disconnection also results in null. `as_of` records when the institution calculated the balance, independently of retrieval time. For an ACH funds check use cash `available` when present. When it is null, `current` is a possible fallback and excludes unposted movements and holds (raw lines 152–202).

## Related Pages

- [[source-stripe-api-financial-connections-accounts-object#Data refresh|Account object data refresh]]
- [[source-stripe-api-financial-connections-accounts-refresh#Response and refresh status|Account Refresh response and status]]
- [[source-stripe-api-financial-connections-sessions-create#Permissions and client return|Standalone Session Create permissions]]
- [[source-stripe-financial-connections-ach-direct-debit-payments#November 2026 Financial Connections for ACH Direct Debit|ACH account collection]]

## Raw Sources

- [[raw/stripe-financial-connections-balances-2026-11-07|November 2026 capture]]
