<!-- Source URL: https://docs.stripe.com/api/billing/credit-grant/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Credit Grant object

### The Credit Grant object

```json
{
  "id": "credgr_test_61R9a6NUWsRmOW3RM41L6nFOS1ekDGHo",
  "object": "billing.credit_grant",
  "amount": {
    "monetary": {
      "currency": "usd",
      "value": 1000
    },
    "type": "monetary"
  },
  "applicability_config": {
    "scope": {
      "price_type": "metered"
    }
  },
  "category": "paid",
  "created": 1726620803,
  "customer": "cus_QrvQguzkIK8zTj",
  "effective_at": 1729297860,
  "expires_at": null,
  "livemode": false,
  "metadata": {},
  "name": "Purchased Credits",
  "priority": 50,
  "test_clock": null,
  "updated": 1726620803,
  "voided_at": null
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "billing.credit_grant")
  String representing the object’s type. Objects of the same type share the same value.

- [`amount`](https://docs.stripe.com/api/billing/credit-grant/object.md?query=amount) (object)
  Amount of this credit grant.

- [`applicability_config`](https://docs.stripe.com/api/billing/credit-grant/object.md?query=applicability_config) (object)
  Configuration specifying what this credit grant applies to. We currently only support `metered` prices that have a [Billing Meter](https://docs.stripe.com/api/billing/meter.md) attached to them.

- `category` (enum)
  The category of this credit grant. This is for tracking purposes and isn’t displayed to the customer.
Possible enum values:
  - `paid`
    The credit grant was purchased by the customer for some amount.

  - `promotional`
    The credit grant was given to the customer for free.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `customer` (string, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the customer receiving the billing credits.

- `customer_account` (string, nullable)
  ID of the account representing the customer receiving the billing credits

- `effective_at` (timestamp, nullable)
  The time when the billing credits become effective-when they’re eligible for use.

- `expires_at` (timestamp, nullable)
  The time when the billing credits expire. If not present, the billing credits don’t expire.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `metadata` (map)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `name` (string, nullable)
  A descriptive name shown in dashboard.

- `priority` (integer, nullable)
  The priority for applying this credit grant. The highest priority is 0 and the lowest is 100.

- `test_clock` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the test clock this credit grant belongs to.

- `updated` (timestamp)
  Time at which the object was last updated. Measured in seconds since the Unix epoch.

- `voided_at` (timestamp, nullable)
  The time when this credit grant was voided. If not present, the credit grant hasn’t been voided.
