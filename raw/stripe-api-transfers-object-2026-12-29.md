<!-- Source URL: https://docs.stripe.com/api/transfers/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Transfer object

### The Transfer object

```json
{
  "id": "tr_1MiN3gLkdIwHu7ixNCZvFdgA",
  "object": "transfer",
  "amount": 400,
  "amount_reversed": 0,
  "balance_transaction": "txn_1MiN3gLkdIwHu7ixxapQrznl",
  "created": 1678043844,
  "currency": "usd",
  "description": null,
  "destination": "acct_1MTfjCQ9PRzxEwkZ",
  "destination_payment": "py_1MiN3gQ9PRzxEwkZWTPGNq9o",
  "livemode": false,
  "metadata": {},
  "reversals": {
    "object": "list",
    "data": [],
    "has_more": false,
    "total_count": 0,
    "url": "/v1/transfers/tr_1MiN3gLkdIwHu7ixNCZvFdgA/reversals"
  },
  "reversed": false,
  "source_transaction": null,
  "source_type": "card",
  "transfer_group": "ORDER_95"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "transfer")
  String representing the object’s type. Objects of the same type share the same value.

- `amount` (integer)
  Amount in the smallest currency unit to be transferred.

- `amount_reversed` (integer)
  Amount in the smallest currency unit reversed (can be less than the amount attribute on the transfer if a partial reversal was issued).

- `balance_transaction` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  Balance transaction that describes the impact of this transfer on your account balance.

- `created` (timestamp)
  Time that this record of the transfer was first created.

- `currency` (enum)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `description` (string, nullable)
  An arbitrary string attached to the object. Often useful for displaying to users.

- `destination` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the Stripe account the transfer was sent to.

- `destination_payment` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  If the destination is a Stripe account, this will be the ID of the payment that the destination account received for the transfer.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `metadata` (map)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- [`reversals`](https://docs.stripe.com/api/transfers/object.md?query=reversals) (object)
  A list of reversals that have been applied to the transfer.

- `reversed` (boolean)
  Whether the transfer has been fully reversed. If the transfer is only partially reversed, this attribute will still be false.

- `source_transaction` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the charge that was used to fund the transfer. If null, the transfer was funded from the available balance.

- `source_type` (string, nullable)
  The source balance this transfer came from. One of `card`, `fpx`, or `bank_account`.

- `transfer_group` (string, nullable)
  A string that identifies this transaction as part of a group. See the [Connect documentation](https://docs.stripe.com/connect/separate-charges-and-transfers.md#transfer-options) for details.
