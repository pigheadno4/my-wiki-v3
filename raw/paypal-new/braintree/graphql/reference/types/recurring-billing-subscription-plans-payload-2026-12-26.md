<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plans-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlansPayload

Object · GraphQL API

The response object returned when querying recurring billing subscription plans.

## Fields

- `plans` (`[RecurringBillingSubscriptionPlan!]`): A list of recurring billing subscription plans.

## Used by

- [recurringBillingSubscriptionPlans](/braintree/graphql/reference/queries/recurring-billing-subscription-plans) — Query

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlansPayload {
  plans: [RecurringBillingSubscriptionPlan!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
