<!-- Source URL: https://docs.stripe.com/financial-connections/webhooks -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Get real-time updates from Financial Connections with webhooks

Use webhooks to get notifications about activity on Financial Connections accounts.

After you collect a [Financial Connections Account](https://docs.stripe.com/api/financial_connections/accounts/object.md), you can access account data or listen for account changes with the Financial Connections API and associated *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination).

Core webhooks notify you of account-level updates and newly created accounts. These include:

- `financial_connections.account.created`
- `financial_connections.account.deactivated`
- `financial_connections.account.reactivated`

Other webhooks notify you when Stripe completes asynchronous data refreshes for accounts that your customers have connected.

| Event | Description |
| --- | --- |
| `financial_connections.account.created` | Sent when a customer links a new account. If they link multiple accounts, it emits multiple events (one per account). |
| `financial_connections.account.deactivated` | Sent when the [status](https://docs.stripe.com/api/financial_connections/accounts/object.md#financial_connections_account_object-status) of your user’s account moves from `active` to `inactive`. Accounts can change status after a [refresh](https://docs.stripe.com/api/financial_connections/accounts/refresh.md) if we detect that the account connection is broken. New data refreshes aren’t allowed on `inactive` accounts, but previously refreshed data stays available. Use the [relink API](https://docs.stripe.com/financial-connections/relink.md) to help your user reconnect their inactive account. |
| `financial_connections.account.reactivated` | Sent when the [status](https://docs.stripe.com/api/financial_connections/accounts/object.md#financial_connections_account_object-status) of your user’s account moves from `inactive` to `active`. After an account moves from `inactive` to `active`, you can refresh account data again. |
| `financial_connections.account.disconnected` | Sent on account disconnection. See the [disconnections guide](https://docs.stripe.com/financial-connections/disconnections.md) for further detail. |
| `financial_connections.account.refreshed_balance` | Sent after a [balance](https://docs.stripe.com/financial-connections/balances.md) refresh is complete. |
| `financial_connections.account.refreshed_ownership` | Sent after an [ownership](https://docs.stripe.com/financial-connections/ownership.md) refresh is complete. |
| `financial_connections.account.refreshed_transactions` | Sent after a [transaction](https://docs.stripe.com/financial-connections/transactions.md) refresh is complete. |
| `financial_connections.account.upcoming_deactivation` | Sent when the [expected_deactivation_date](https://docs.stripe.com/api/financial_connections/accounts/object.md#financial_connections_account_object-status_details-active-expected_deactivation_date) of the account is in 30 days. |
| `financial_connections.account.expected_deactivation_date_updated` | Sent when the [expected_deactivation_date](https://docs.stripe.com/api/financial_connections/accounts/object.md#financial_connections_account_object-status_details-active-expected_deactivation_date) of the account is updated or removed. |

## See also

- [Webhook documentation](https://docs.stripe.com/webhooks.md)
- [Event object reference](https://docs.stripe.com/api/events.md)
