<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteRecurringBillingSubscriptionPlanPayload

Object · GraphQL API

The response object returned after deleting a recurring billing subscription plan.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteRecurringBillingSubscriptionPlan](/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan) — Mutation

## GraphQL definition

```graphql
type DeleteRecurringBillingSubscriptionPlanPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
