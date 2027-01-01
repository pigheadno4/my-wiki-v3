<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionPayload

Object · GraphQL API

The response object returned after a subscription-related mutation.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `subscription` (`RecurringBillingSubscription`): The subscription that was created, updated, or modified.

## Used by

- [cancelRecurringBillingSubscription](/braintree/graphql/reference/mutations/cancel-recurring-billing-subscription) — Mutation
- [createRecurringBillingSubscription](/braintree/graphql/reference/mutations/create-recurring-billing-subscription) — Mutation
- [updateRecurringBillingSubscription](/braintree/graphql/reference/mutations/update-recurring-billing-subscription) — Mutation

## GraphQL definition

```graphql
type RecurringBillingSubscriptionPayload {
  clientMutationId: String
  subscription: RecurringBillingSubscription
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
