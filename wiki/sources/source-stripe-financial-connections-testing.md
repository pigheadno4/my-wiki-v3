---
title: "Stripe Financial Connections Testing"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/testing"
raw_files:
  - "stripe-financial-connections-testing-2026-11-07.md"
tags: [stripe, financial-connections, testing, webhooks]
---

## November 2026 Financial Connections testing

Create the Financial Connections Session with sandbox test API keys. Stripe.js then shows Stripe-managed test institutions, with simulated balances, ownership and transactions. Sandbox Accounts and Customers are invisible to live integrations, and sandbox webhooks are separate. The guide advises accounting for sandbox API rate limits and manually testing the OAuth and non-OAuth authentication interfaces because the client flow can change.

### Authentication fixtures

Use **Test (OAuth)** or **Test (Non-OAuth)** for basic success. **Bank (OAuth)** lets you choose accounts in an OAuth popup. **Bank (Non-OAuth)** allows arbitrary initial input for basic success, or the keywords `options`, `mfa`, `confirm_mfa` and `security_question` for additional prompts. `error` ends login and `incorrect` permits retry. **Ownership Accounts** and **Invalid Payment Accounts** cover ownership states and accounts unusable for ACH. **Down (Scheduled)**, **Down (Unscheduled)** and **Down (Error)** simulate distinct institution failure conditions.

### Tokenized account number fixtures

| Fixture | Documented sandbox behavior |
| --- | --- |
| Expired Tokenized Account Number | Session returns a TAN with `deactivated` status. |
| Eventually Expiring Tokenized Account Number | TAN expires after 30 days and triggers `financial_connections.account.upcoming_account_number_expiry`. |
| Immediately Expiring Tokenized Account Number | TAN expires immediately after the Session and triggers `financial_connections.account.account_numbers_updated`. |
| Eventually Activating Tokenized Account Number | TAN activates 45 minutes after account creation and triggers `financial_connections.account.account_numbers_updated`. |
| Immediately Activating Tokenized Account Number | TAN activates 5 minutes after account creation and triggers `financial_connections.account.account_numbers_updated`. |

### Account deactivation and relink fixtures

**Inactive Accounts** and **Immediately Requires Reauthentication** move Accounts from active to inactive shortly after authentication and can return them to active with relink. The latter sets an expected deactivation date one day ahead after each subsequent reactivation. **Eventually Requires Reauthentication** deactivates Accounts after 30 days and documents both `financial_connections.account.upcoming_deactivation` and `financial_connections.authorization.upcoming_deactivation`.

To exercise a different selection at relink, first choose a subset of accounts in **Bank (OAuth)**. Create a relink Session for one linked Account or the Authorization, then choose a different set. The guide stops at the different selection and gives no expected result. These timings describe sandbox fixtures.

## Related Pages

- [[stripe]]
- [[stripe-automated-testing#Testing and webhooks]]
- [[source-stripe-api-financial-connections-accounts-object#Link status and permissions]]
- [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection]]

## Raw Sources

- [[raw/stripe-financial-connections-testing-2026-11-07|November 2026 capture]]
