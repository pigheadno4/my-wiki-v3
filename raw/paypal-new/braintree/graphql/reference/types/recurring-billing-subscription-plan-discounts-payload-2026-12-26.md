<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plan-discounts-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlanDiscountsPayload

Object · GraphQL API

The response object returned when querying recurring billing subscription plan discounts.

## Fields

- `discounts` (`[RecurringBillingSubscriptionPlanDiscount!]`): A list of recurring billing subscription plan discounts.

## Used by

- [recurringBillingSubscriptionPlanDiscounts](/braintree/graphql/reference/queries/recurring-billing-subscription-plan-discounts) — Query

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlanDiscountsPayload {
  discounts: [RecurringBillingSubscriptionPlanDiscount!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
