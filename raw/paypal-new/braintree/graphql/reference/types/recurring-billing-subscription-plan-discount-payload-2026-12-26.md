<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-plan-discount-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPlanDiscountPayload

Object · GraphQL API

The response object returned after a recurring billing subscription plan discount template mutation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `discount` (`RecurringBillingSubscriptionPlanDiscount`): The discount that was created or updated.

## Used by

- [createRecurringBillingSubscriptionPlanDiscountTemplate](/braintree/graphql/reference/mutations/create-recurring-billing-subscription-plan-discount-template) — Mutation
- [updateRecurringBillingSubscriptionPlanDiscountTemplate](/braintree/graphql/reference/mutations/update-recurring-billing-subscription-plan-discount-template) — Mutation

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPlanDiscountPayload {
  clientMutationId: String
  discount: RecurringBillingSubscriptionPlanDiscount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
