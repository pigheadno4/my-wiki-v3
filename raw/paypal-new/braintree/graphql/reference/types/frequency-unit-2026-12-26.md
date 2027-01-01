<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/frequency-unit.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# FrequencyUnit

Enum · GraphQL API

The unit of time for the interval which the payment is charged in a recurring billing plan.

## Values

- `DAY`
- `MONTH`
- `WEEK`
- `YEAR`

## Used by

- [PayPalRecurringBillingFrequencyIntervalInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-frequency-interval-input) — Input; billingFrequencyUnit

## GraphQL definition

```graphql
enum FrequencyUnit {
  DAY
  MONTH
  WEEK
  YEAR
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
