<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-trial-duration-unit.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionTrialDurationUnit

Enum · GraphQL API

Units used to define the duration of a recurring billing subscription trial period.

## Values

- `DAY`
- `MONTH`

## Used by

- [RecurringBillingSubscriptionTrial](/braintree/graphql/reference/types/recurring-billing-subscription-trial) — Object; durationUnit
- [RecurringBillingSubscriptionTrialInput](/braintree/graphql/reference/types/recurring-billing-subscription-trial-input) — Input; durationUnit

## GraphQL definition

```graphql
enum RecurringBillingSubscriptionTrialDurationUnit {
  DAY
  MONTH
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
