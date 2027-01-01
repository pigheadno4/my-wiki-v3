<!-- Source URL: https://docs.stripe.com/api/plans/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Plan object

### The Plan object

```json
{
  "id": "plan_NjpIbv3g3ZibnD",
  "object": "plan",
  "active": true,
  "amount": 1200,
  "amount_decimal": "1200",
  "billing_scheme": "per_unit",
  "created": 1681851647,
  "currency": "usd",
  "interval": "month",
  "interval_count": 1,
  "livemode": false,
  "metadata": {},
  "nickname": null,
  "product": "prod_NjpI7DbZx6AlWQ",
  "tiers_mode": null,
  "transform_usage": null,
  "trial_period_days": null,
  "usage_type": "licensed"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "plan")
  String representing the object’s type. Objects of the same type share the same value.

- `active` (boolean)
  Whether the plan can be used for new purchases.

- `amount` (integer, nullable)
  The unit amount in the smallest currency unit to be charged, represented as a whole integer if possible. Only set if `billing_scheme=per_unit`.

- `amount_decimal` (decimal string, nullable)
  The unit amount in the smallest currency unit to be charged, represented as a decimal string with at most 12 decimal places. Only set if `billing_scheme=per_unit`.

- `billing_scheme` (enum)
  Describes how to compute the price per period. Either `per_unit` or `tiered`. `per_unit` indicates that the fixed amount (specified in `amount`) will be charged per unit in `quantity` (for plans with `usage_type=licensed`), or per unit of total usage (for plans with `usage_type=metered`). `tiered` indicates that the unit pricing will be computed using a tiering strategy as defined using the `tiers` and `tiers_mode` attributes.
Possible enum values:
  - `per_unit`
  - `tiered`

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `currency` (enum)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `interval` (enum)
  The frequency at which a subscription is billed. One of `day`, `week`, `month` or `year`.
Possible enum values:
  - `day`
  - `month`
  - `week`
  - `year`

- `interval_count` (integer)
  The number of intervals (specified in the `interval` attribute) between subscription billings. For example, `interval=month` and `interval_count=3` bills every 3 months.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `metadata` (map, nullable)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `meter` (string, nullable)
  The meter tracking the usage of a metered price

- `nickname` (string, nullable)
  A brief description of the plan, hidden from customers.

- `product` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  The product whose pricing this plan determines.

- [`tiers`](https://docs.stripe.com/api/plans/object.md?query=tiers) (array of objects, nullable, includable (not returned by default; request it with the `expand` request parameter))
  Each element represents a pricing tier. This parameter requires `billing_scheme` to be set to `tiered`. See also the documentation for `billing_scheme`.

- `tiers_mode` (enum, nullable)
  Defines if the tiering price should be `graduated` or `volume` based. In `volume`-based tiering, the maximum quantity within a period determines the per unit price. In `graduated` tiering, pricing can change as the quantity grows.
Possible enum values:
  - `graduated`
  - `volume`

- [`transform_usage`](https://docs.stripe.com/api/plans/object.md?query=transform_usage) (object, nullable)
  Apply a transformation to the reported usage or set quantity before computing the amount billed. Cannot be combined with `tiers`.

- `trial_period_days` (integer, nullable)
  Default number of trial days when subscribing a customer to this plan using [`trial_from_plan=true`](https://docs.stripe.com/api/plans/object.md#create_subscription-trial_from_plan).

- `usage_type` (enum)
  Configures how the quantity per period should be determined. Can be either `metered` or `licensed`. `licensed` automatically bills the `quantity` set when adding it to a subscription. `metered` bills the total usage reported for the period, such as meter events sent to the [meter](https://docs.stripe.com/api/billing/meter.md) attached to the price. Defaults to `licensed`.
Possible enum values:
  - `licensed`
  - `metered`
