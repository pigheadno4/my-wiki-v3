<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-recurring-billing-plan.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalRecurringBillingPlan

Enum · GraphQL API

The type of recurring billing plan associated with the billing agreement.

## Values

- `INSTALLMENT`
- `RECURRING`
- `SUBSCRIPTION`
- `UNSCHEDULED`

## Used by

- [PayPalRecurringBillingPlanInput](/braintree/graphql/reference/types/pay-pal-recurring-billing-plan-input) — Input; planType

## GraphQL definition

```graphql
enum PayPalRecurringBillingPlan {
  INSTALLMENT
  RECURRING
  SUBSCRIPTION
  UNSCHEDULED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
