---
title: "Stripe Financial Connections Account Ownership"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/ownership"
raw_files:
  - "stripe-financial-connections-ownership-2026-11-07.md"
tags: [stripe, financial-connections, ownership]
---

## November 2026 Financial Connections account ownership

Live ownership access requires completed Financial Connections registration. Test data is separately available. Collect the account first and request access to its ownership data. Custom Accounts collected through Connect Onboarding can use Dashboard data access settings. API integrations request the user-visible `ownership` permission, with the parameter path depending on the API. The guide shows SetupIntent, PaymentIntent, Financial Connections Session, Checkout, Invoice and Subscription examples. It recommends a Customer with email and phone for the payments flow and says to enable the US bank account payment method before creating the intent. Some dynamic payment method integrations can set permissions in the Dashboard.

### Initiate and check the refresh

Ownership retrieval is asynchronous. Set `prefetch` before collection to start refresh when the user links an account, or call the Account Refresh API after collection with the Financial Connections Account ID and `features[]=ownership`. Refreshes are unavailable on inactive accounts.

`ownership_refresh` stays null until the ownership permission is requested and a refresh starts. Once initiated, its status moves from `pending` to `succeeded` or `failed`. Stripe sends `financial_connections.account.refreshed_ownership` for either outcome, so check `ownership_refresh.status` before treating the data as refreshed. Another refresh will not start when `next_refresh_available_at` is null or later than the current time. The optional refresh error field and recommended next steps are preview.

### Retrieve the owner details

After a successful refresh, retrieve the Account with `expand[]=ownership`. The expanded Account fixture shows the ownership record and a list of owners. Stripe returns the owners and fields provided by the institution, which can include name, address, email and phone. The exact data varies by institution. The separate Ownership Match API is preview and returns comparisons with input owner information.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-accounts#Account and refresh events]]
- [[source-stripe-api-financial-connections-accounts-object#Data refresh]]
- [[source-stripe-api-financial-connections-ownership-list#Related]]

## Raw Sources

- [[raw/stripe-financial-connections-ownership-2026-11-07|November 2026 capture]]
