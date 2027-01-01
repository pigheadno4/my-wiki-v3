<!-- Source URL: https://docs.stripe.com/api/shipping_rates/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Shipping Rate object

### The Shipping Rate object

```json
{
  "id": "shr_1MrRx2LkdIwHu7ixikgEA6Wd",
  "object": "shipping_rate",
  "active": true,
  "created": 1680207604,
  "delivery_estimate": null,
  "display_name": "Ground shipping",
  "fixed_amount": {
    "amount": 500,
    "currency": "usd"
  },
  "livemode": false,
  "metadata": {},
  "tax_behavior": "unspecified",
  "tax_code": null,
  "type": "fixed_amount"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "shipping_rate")
  String representing the object’s type. Objects of the same type share the same value.

- `active` (boolean)
  Whether the shipping rate can be used for new purchases. Defaults to `true`.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- [`delivery_estimate`](https://docs.stripe.com/api/shipping_rates/object.md?query=delivery_estimate) (object, nullable)
  The estimated range for how long shipping will take, meant to be displayable to the customer. This will appear on CheckoutSessions.

- `display_name` (string, nullable)
  The name of the shipping rate, meant to be displayable to the customer. This will appear on CheckoutSessions.

- [`fixed_amount`](https://docs.stripe.com/api/shipping_rates/object.md?query=fixed_amount) (object, nullable)
  Describes a fixed amount to charge for shipping. Must be present if type is `fixed_amount`.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `metadata` (map)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `tax_behavior` (enum, nullable)
  Specifies whether the rate is considered inclusive of taxes or exclusive of taxes. One of `inclusive`, `exclusive`, or `unspecified`.
Possible enum values:
  - `exclusive`
  - `inclusive`
  - `unspecified`

- `tax_code` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  A [tax code](https://docs.stripe.com/tax/tax-categories.md) ID. The Shipping tax code is `txcd_92010001`.

- `type` (enum)
  The type of calculation to use on the shipping rate.
Possible enum values:
  - `fixed_amount`
    The shipping rate is a fixed amount.
