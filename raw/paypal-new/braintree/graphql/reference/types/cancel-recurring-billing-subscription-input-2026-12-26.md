<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/cancel-recurring-billing-subscription-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CancelRecurringBillingSubscriptionInput

Input · GraphQL API

Top-level input fields for canceling a subscription.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `subscriptionId` (`ID!`) — required: The ID of the subscription to cancel.

## Used by

- [cancelRecurringBillingSubscription](/braintree/graphql/reference/mutations/cancel-recurring-billing-subscription) — Mutation; input

## GraphQL definition

```graphql
input CancelRecurringBillingSubscriptionInput {
  clientMutationId: String
  subscriptionId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
