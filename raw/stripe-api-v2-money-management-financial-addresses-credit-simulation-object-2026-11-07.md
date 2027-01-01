<!-- Source URL: https://docs.stripe.com/api/v2/money-management/financial-addresses/credit-simulation/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Financial Address Credit Simulation object

### The Financial Address Credit Simulation object

```json
{
  "object": "v2.money_management.financial_address_credit_simulation",
  "status": "accepted",
  "livemode": true
}
```

## Attributes

- `object` (string, value is "v2.money_management.financial_address_credit_simulation")
  String representing the object’s type. Objects of the same type share the same value of the object field.

- `livemode` (boolean)
  Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.

- `status` (string)
  The status of the request, signifying whether a simulated credit was initiated.
