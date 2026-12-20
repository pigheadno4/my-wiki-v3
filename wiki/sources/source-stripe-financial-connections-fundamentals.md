---
title: "Stripe Financial Connections Fundamentals"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/fundamentals"
raw_files:
  - "stripe-financial-connections-fundamentals-2026-11-07.md"
tags: [stripe, financial-connections, integration]
---

## November 2026 Financial Connections integration fundamentals

In this capture, the server creates a Financial Connections Session and passes the Session’s `client_secret` to the client. The client launches `collectFinancialConnectionsAccounts`; after the user finishes, the linked Accounts are attached to the Session and the server can retrieve them. Once it has authenticated Accounts, the server can initiate data refreshes and retrieve the data after refresh completes. The guide uses a Session example and says the overall concepts and flow diagrams work similarly in SetupIntent and PaymentIntent integrations.

- [[raw/stripe-js-financial-connections-collect-financial-connections-accounts-2026-11-07]] — November 2026 raw reference — Collect Financial Connections Accounts.

### User consent and authentication

The client-side flow lets the user select a bank, consent to sharing the requested data, authenticate and choose the accounts to link. The separate flow for collecting Stripe-issued consent requires Stripe approval. SetupIntent integrations can configure microdeposits as a fallback using the bank account `verification_method` parameter. To enable Link reuse for returning users, launch the flow with a Customer that has an email address.

Stripe typically uses bank-hosted OAuth where available. In that flow, the bank redirects the user back with a token for approved data, and the user does not share login credentials with Stripe. In a non-OAuth flow, the user provides credentials to Stripe or a trusted partner. The integration handles the resulting Accounts alike. Successful linking produces one Financial Connections Account per authorized external account. ACH transfers are limited to cash-based accounts such as checking and savings accounts.

### Data available after linking

Account collection immediately returns the last four digits, account category and nickname when available. Request the additional data the application needs through the server-side `permissions` parameter. The captured permission table maps `payment_method` to tokenized account and routing numbers, `ownership` to owner names and mailing addresses, `balances` to current and available balances, and `transactions` to pending and posted transactions.

Tokenized account numbers can be used for ACH pay-ins and payouts on Stripe. Full account numbers for off-Stripe ACH are available in certain cases for businesses that meet separate risk and eligibility criteria. The user sees and consents to the requested data types during authentication. To expand those data types, the user must complete authentication again with the new permissions.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-sessions-create#Permissions and client return]]
- [[source-stripe-api-financial-connections-accounts-refresh#Response and refresh status]]

## Raw Sources

- [[raw/stripe-financial-connections-fundamentals-2026-11-07|November 2026 capture]]
