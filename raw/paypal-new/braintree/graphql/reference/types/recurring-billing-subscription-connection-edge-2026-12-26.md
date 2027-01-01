<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionConnectionEdge

Object · GraphQL API

A recurring billing subscription within a RecurringBillingSubscriptionConnection.

## Fields

- `cursor` (`String`): This recurring billing subscription's location within the RecurringBillingSubscriptionConnection. Used for requesting additional pages.
- `node` (`RecurringBillingSubscription`): The recurring billing subscription.

## Used by

- [RecurringBillingSubscriptionConnection](/braintree/graphql/reference/types/recurring-billing-subscription-connection) — Object; edges

## GraphQL definition

```graphql
type RecurringBillingSubscriptionConnectionEdge {
  cursor: String
  node: RecurringBillingSubscription
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
