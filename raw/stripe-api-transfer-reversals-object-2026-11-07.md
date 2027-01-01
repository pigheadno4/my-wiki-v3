<!-- Source URL: https://docs.stripe.com/api/transfer_reversals/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Transfer Reversal object

### The Transfer Reversal object

```json
{
  "id": "trr_1Mio2eLkdIwHu7ixN5LPJS4a",
  "object": "transfer_reversal",
  "amount": 400,
  "balance_transaction": "txn_1Mio2eLkdIwHu7ixosfrbjhW",
  "created": 1678147568,
  "currency": "usd",
  "destination_payment_refund": "pyr_1Mio2eQ9PRzxEwkZYewpaIFB",
  "metadata": {},
  "source_refund": null,
  "transfer": "tr_1Mio2dLkdIwHu7ixsUuCxJpu"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "transfer_reversal")
  String representing the object’s type. Objects of the same type share the same value.

- `amount` (integer)
  Amount, in the smallest currency unit.

- `balance_transaction` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  Balance transaction that describes the impact on your account balance.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `currency` (enum)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `destination_payment_refund` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  Linked payment refund for the transfer reversal.

- `metadata` (map, nullable)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `source_refund` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the refund responsible for the transfer reversal.

- `transfer` (string, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the transfer that was reversed.
