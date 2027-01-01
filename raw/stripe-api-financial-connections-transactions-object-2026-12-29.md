<!-- Source URL: https://docs.stripe.com/api/financial_connections/transactions/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Transaction object

### The Transaction object

```json
{
  "id": "fctxn_1MwVKd2eZvKYlo2ChNw2UxSa",
  "object": "financial_connections.transaction",
  "account": "fca_1MwVKd2eZvKYlo2CnlgoF3I4",
  "amount": -1000,
  "currency": "usd",
  "description": "Payment to Rocket Rides",
  "livemode": false,
  "status": "posted",
  "status_transitions": {
    "posted_at": 1681412239,
    "void_at": null
  },
  "transacted_at": 1681412239,
  "transaction_refresh": "fctxnref_NhvAgiKSFDg9jOe6eIlj41X5",
  "updated": 1681412239
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "financial_connections.transaction")
  String representing the object’s type. Objects of the same type share the same value.

- `account` (string)
  The ID of the Financial Connections Account this transaction belongs to.

- `amount` (integer)
  The amount of this transaction, in the smallest currency unit.

- `currency` (string)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `description` (string)
  The description of this transaction.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `status` (enum)
  The status of the transaction.
Possible enum values:
  - `pending`
    This transaction is processing and does not yet affect the account’s balance.

  - `posted`
    This transaction has processed and affects the account’s balance.

  - `void`
    This transaction has disappeared and no longer affects the account’s balance.

- [`status_transitions`](https://docs.stripe.com/api/financial_connections/transactions/object.md?query=status_transitions) (object)
  The timestamps at which the transaction status was updated.

- `transacted_at` (timestamp)
  Time at which the transaction was transacted. Measured in seconds since the Unix epoch.

- `transaction_refresh` (string)
  The token of the transaction refresh that last updated or created this transaction.

- `updated` (timestamp)
  Time at which the object was last updated. Measured in seconds since the Unix epoch.
