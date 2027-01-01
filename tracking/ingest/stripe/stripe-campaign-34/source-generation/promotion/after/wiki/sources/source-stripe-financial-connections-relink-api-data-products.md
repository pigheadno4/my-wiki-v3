---
title: "Stripe Financial Connections Relink for Data Products"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/relink/api/data-products"
raw_files:
  - "stripe-financial-connections-relink-api-data-products-2026-11-07.md"
tags: [stripe, financial-connections, relink, data]
---

## November 2026 Financial Connections relink for data products

To recover data access or change permissions, create a Session on the server with the existing Financial Connections Account’s `account_holder`, the data `permissions` you need, and the existing `authorization` under `relink_options.authorization`. The user sees and consents to the requested data. Limit eligible account types with optional `filters.account_subcategories`. The shown Customer request asks for `payment_method` and `balances`.

Use the returned `client_secret` to start the client SDK flow. Expose it only to the intended end user on TLS-protected pages and keep it out of storage, logs and URLs. Stripe.js `collectFinancialConnectionsAccounts` resolves with a relink result and includes the relinked accounts on success.

### Reconcile accounts after the client returns

When `relink_result.authorization` matches `relink_options.authorization`, compare the Session accounts with the existing Accounts to see which were reauthorized. A different returned Authorization means the user authenticated but generated a new Authorization. Reconcile the accounts in that branch too. The sample handles a missing Authorization by checking `failure_reason`: `no_account` means authentication succeeded without linking the expected account, `no_authorization` means authentication failed, and `other` means an unexpected failure.

After successful authentication, the server can access or refresh the data specified in the Session permissions and consented by the user. An Authorization describes the connection across its accounts. Relinking one account can reactivate others on the same Authorization. This matters when consuming `financial_connections.account.reactivated` or assuming that one selected account implies one reactivation. The optional Authorization Retrieve example uses `2026-10-28.preview`. The Session Create example supplies no explicit version.

The guide lists test institutions for already inactive accounts, TAN refresh and anticipated deactivation. Those names apply to the documented test flows.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-sessions-create#November 2026 Financial Connections API relink outcomes]]
- [[source-stripe-api-financial-connections-accounts-object#Link status and permissions]]
- [[source-stripe-financial-connections-inactive-accounts#November 2026 Financial Connections inactive accounts]]

## Raw Sources

- [[raw/stripe-financial-connections-relink-api-data-products-2026-11-07|November 2026 capture]]
