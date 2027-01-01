---
title: "Stripe Financial Connections Testing"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/testing"
raw_files:
  - "stripe-financial-connections-testing-2026-12-29.md"
  - "stripe-financial-connections-testing-2026-11-07.md"
tags: [stripe, financial-connections, testing, webhooks]
---

## December 29, 2026 · Test Financial Connections

Test Stripe Financial Connections with simulated bank accounts using a sandbox and its test API keys. For Canadian PAD payments or setup, configure `acss_debit`, use `cad` for standard test accounts and choose instant bank verification.

- Test both OAuth and non-OAuth connections. Select **Success** in a **Test** scenario or **Checking** in a **Bank** scenario, accept the PAD agreement and complete confirmation. Check `PaymentMethod.acss_debit.financial_connections_account` and, if you requested additional data permissions, retrieve the requested data and check its refresh status. Use PAD test account numbers for manual entry and microdeposit verification. Test payment method tokens bypass account collection and verification and therefore do not exercise Financial Connections.
- Handle the final asynchronous payment result before fulfillment. For setup, wait for `SetupIntent` success before reusing the attached payment method with the same customer and currency. Setting setup currency to `usd` leaves standard test accounts in CAD. For a USD account, setup and later payment currencies must match the account currency.

On 2026-11-07, the guide went directly from sandbox webhook separation to authentication scenarios (lines 23–29). On 2026-12-29, it added Canadian PAD testing instructions covering instant verification, confirmation, currency matching, separate payment and setup completion checks and the test token bypass (lines 25–37). Sandbox rate limits, manual client testing advice and authentication, tokenized account number, deactivation and relink scenarios remained unchanged (2026-11-07 lines 13–21 and 25–73, 2026-12-29 lines 13–21 and 39–87).

Evidence — [[raw/stripe-financial-connections-testing-2026-12-29|Test Financial Connections, December 29]] · Test Canadian bank accounts, lines 25–37, including manual entry and the test token bypass at line 37. Client-side authentication, tokenized account numbers, deactivation and relink, lines 39–87.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-financial-connections-testing-2026-12-29|December 29, 2026 · Test Financial Connections]]

- [[raw/stripe-financial-connections-testing-2026-11-07|November 2026 capture]]
