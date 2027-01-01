---
title: "Stripe Financial Connections Transactions"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/transactions"
raw_files:
  - "stripe-financial-connections-transactions-2026-11-07.md"
tags: [stripe, financial-connections, transactions, webhooks]
---

## November 2026 Financial Connections transactions

Live transaction access requires completed Financial Connections registration. Test data is separately available. First collect an Account with the user-visible `transactions` permission. The capture shows different parameter paths for Financial Connections Sessions, PaymentIntent, SetupIntent, Checkout, Invoice and Subscription. It recommends a Customer with email and phone for the payment flow and enabling US bank account before creating an Intent.

### Subscribe, prefetch or refresh on demand

Call Subscribe with `features[]=transactions` to start an initial refresh and daily refresh attempts. Initiation alone does not establish data freshness. An inactive account cannot subscribe. Unsubscribe with the same feature and call Subscribe again to resume.

Prefetch configured before collection starts the refresh when the user connects. For a specific Account after collection, call Refresh with `features[]=transactions`. Both can coexist with a subscription. Inactive Accounts cannot refresh. A null or future `transaction_refresh.next_refresh_available_at` prevents another refresh from starting. The optional refresh `error` field is preview.

### Wait for success and page through the changes

`transaction_refresh` is null until the permission is requested and a refresh begins. Its status then goes from `pending` to `succeeded` or `failed`. Stripe sends `financial_connections.account.refreshed_transactions` on either completion. Check `transaction_refresh.status` before using the results.

After a successful refresh, List the account’s transactions. Results are paginated and cover up to 180 days, depending on the institution. Transaction status is `pending`, `posted` or `void`. For incremental sync, supply the previously observed refresh ID in `transaction_refresh[after]` to fetch new or updated transactions. The abbreviated sample processes the completion event and the displayed response page. The prose separately requires the refresh-status check and describes paginated results.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-accounts#Account and refresh events]]
- [[source-stripe-api-financial-connections-accounts-refresh#Response and refresh status]]
- [[source-stripe-api-financial-connections-accounts-subscribe#Inputs and result]]
- [[source-stripe-api-financial-connections-transactions-object#Balance effect and refresh]]

## Raw Sources

- [[raw/stripe-financial-connections-transactions-2026-11-07|November 2026 capture]]
