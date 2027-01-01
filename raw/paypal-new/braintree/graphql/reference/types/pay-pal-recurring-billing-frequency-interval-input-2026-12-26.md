<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-recurring-billing-frequency-interval-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRecurringBillingFrequencyIntervalInput

Input · GraphQL API

The frequency interval of payments in a recurring billing cycle.

## Fields

- `billingFrequencyUnit` (`FrequencyUnit`): The unit of time for the interval which the payment is charged.
- `billingFrequency` (`Int`): The amount of time of the interval which the next payment is charged.

## Used by

- [PayPalRecurringBillingCycleInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-cycle-input) — Input; frequencyInterval

## GraphQL definition

```graphql
input PayPalRecurringBillingFrequencyIntervalInput {
  billingFrequencyUnit: FrequencyUnit
  billingFrequency: Int
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
