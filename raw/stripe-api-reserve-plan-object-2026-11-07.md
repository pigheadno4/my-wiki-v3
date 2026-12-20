<!-- Source URL: https://docs.stripe.com/api/reserve/plan/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The ReservePlan object

### The ReservePlan object

```json
{
  "id": "resplan_61SxrVOzQu6XIJSCx41Q8rCFhzAUW",
  "object": "reserve.plan",
  "created": 1753380438,
  "created_by": "application",
  "currency": "usd",
  "disabled_at": null,
  "livemode": false,
  "metadata": {},
  "percent": 15,
  "rolling_release": {
    "days_after_charge": 30,
    "expires_on": 1755972438
  },
  "status": "active",
  "type": "rolling_release"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "reserve.plan")
  String representing the object’s type. Objects of the same type share the same value.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `created_by` (enum)
  Indicates which party created this ReservePlan.
Possible enum values:
  - `application`
    The object was created by an application.

  - `stripe`
    The object was created by Stripe.

- `currency` (enum, nullable)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md). An unset currency indicates that the plan applies to all currencies.

- `destination` (enum)
  The balance destination to which the reserved funds are sent.
Possible enum values:
  - `other`
    Funds are held in another reserve balance.

  - `risk_reserved`
    Funds are held in the risk reserved balance.

  - `settlement_reserved`
    Funds are held in the settlement reserved balance.

- `disabled_at` (timestamp, nullable)
  Time at which the ReservePlan was disabled.

- [`fixed_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=fixed_release) (object, nullable)
  When to release all funds for a fixed release plan.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. If the object exists in test mode, the value is `false`.

- `manual_release` (object, nullable)
  Indicates that reserved funds are released manually.

- `metadata` (map, nullable)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `percent` (integer)
  The percent of each Charge to reserve.

- [`rolling_release`](https://docs.stripe.com/api/reserve/plan/object.md?query=rolling_release) (object, nullable)
  How long to hold reserves for a rolling release plan.

- `status` (enum)
  The current status of the ReservePlan. The ReservePlan only affects charges if it is `active`.
Possible enum values:
  - `active`
    The ReservePlan is active and reserving funds.

  - `disabled`
    The ReservePlan has been manually disabled and is no longer reserving funds, and its associated funds have been released.

  - `expired`
    The ReservePlan has expired automatically and is no longer reserving funds, and its associated funds have been released.

  - `other`
    The ReservePlan has another status.

- `type` (enum)
  The type of the ReservePlan.
Possible enum values:
  - `fixed_release`
    The ReservePlan releases funds after a fixed duration.

  - `manual_release`
    The ReservePlan releases funds when the plan is manually disabled.

  - `other`
    The ReservePlan uses another release behavior.

  - `rolling_release`
    The ReservePlan releases funds on a rolling basis.
