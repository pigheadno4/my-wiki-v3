<!-- Source URL: https://docs.stripe.com/payments/customer-balance/verify-incoming-funds -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Verify incoming bank transfer funds

Approve or decline incoming bank transfers.

### Request access to the private preview

Verifying incoming bank transfer funds is in private preview. Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/customer-balance/verify-incoming-funds" \
  -d '{"email": "EMAIL", "preview": "bt_funding_firewall_preview"}'
```

Verify incoming bank transfers using sender metadata before funds become available in your customer’s cash balance:

- Approve a transfer to make the funds available for [reconciliation](https://docs.stripe.com/payments/customer-balance/reconciliation.md) to a PaymentIntent or Invoice.
- Decline it to automatically return the funds to the sender.

## Review incoming funds 

#### Dashboard

1. Go to the [Customers page](https://dashboard.stripe.com/customers).
2. Under **Payment methods**, select the cash balance for the transfer’s currency, then click **View balance details**.
3. In **Transactions**, select the `pending` incoming funding transaction to review.
4. Review the amount and sender details under **Funding details**.
5. Click the toggle on the transaction to approve or decline the transfer.

After it’s approved, the transaction’s status becomes `approved` and the funds become available in the customer cash balance.

If it’s declined, the transaction’s status becomes `declined` and Stripe automatically returns the funds to the sender through the originating bank transfer network. Returns take approximately 7 business days for ACH transfers and 2 business days for wire transfers. When the funds have successfully been returned to the sender, the transaction’s status becomes `returned`.

#### API

Use API version `2026-07-29.preview` or a later supported preview version for your event destination and API requests.

1. Create an [event destination](https://docs.stripe.com/webhooks.md) that listens for `customer_cash_balance_transaction.pending_creation`.
2. When you receive `customer_cash_balance_transaction.pending_creation`, review the cash balance transaction metadata in `data.object`, including the available sender details, and store its `id`.
3. Approve or decline the transfer using the cash balance transaction `id` and the [approve](https://docs.stripe.com/api/cash_balance_transactions/approve.md) or [decline](https://docs.stripe.com/api/cash_balance_transactions/decline.md) endpoint.

#### Approve

```curl
curl -X POST https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/cash_balance_transactions/{{CUSTOMER_CASH_BALANCE_TRANSACTION_ID}}/approve \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-07-29.preview"
```

After it’s approved, the transaction’s status becomes `approved`, Stripe sends the `customer_cash_balance_transaction.created` event, and the funds become available in the customer cash balance.

#### Decline

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/cash_balance_transactions/{{CUSTOMER_CASH_BALANCE_TRANSACTION_ID}}/decline \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-07-29.preview" \
  -d "reason=Sender information could not be verified"
```

If it’s declined, the transaction’s status becomes `declined`, Stripe sends the `customer_cash_balance_transaction.declined` event and automatically returns the funds to the sender through the originating bank transfer network. Returns take approximately 7 business days for ACH transfers and 2 business days for wire transfers.

When the funds have been successfully returned to the sender, the transaction’s status becomes `returned` and Stripe sends the `customer_cash_balance_transaction.returned` event. To track returns, add this event to your event destination.

## Handle reversals 

The outcome of a reversal depends on the original transaction’s current `status`:

- If the funds are `pending`, the status becomes `pending_reversed`, and you can no longer approve or decline the transaction.
- If the funds are `approved`, the normal [funding reversal flow](https://docs.stripe.com/payments/payment-methods/bank-transfers/reversals-us.md) applies.
- If the funds are `declined`, Stripe aborts the return to avoid returning the funds twice.
