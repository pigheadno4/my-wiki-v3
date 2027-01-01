<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-recurring-billing-subscription-plan-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteRecurringBillingSubscriptionPlanInput

Input · GraphQL API

Top-level input fields for deleting a recurring billing subscription plan.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `id` (`ID!`) — required: The plan's identifier. Accepts both global and legacy plan IDs.

## Used by

- [deleteRecurringBillingSubscriptionPlan](/braintree/graphql/reference/mutations/delete-recurring-billing-subscription-plan) — Mutation; input

## GraphQL definition

```graphql
input DeleteRecurringBillingSubscriptionPlanInput {
  clientMutationId: String
  id: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
