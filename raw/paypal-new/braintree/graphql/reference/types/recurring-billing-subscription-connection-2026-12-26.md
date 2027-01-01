<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-billing-subscription-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringBillingSubscriptionConnection

Object · GraphQL API

A paginated list of recurring billing subscriptions.

## Fields

- `edges` (`[RecurringBillingSubscriptionConnectionEdge]`): A list of recurring billing subscriptions.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of recurring billing subscriptions contained in `edges`.

## Used by

- [recurringBillingSubscriptions](/braintree/graphql/reference/queries/recurring-billing-subscriptions) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; recurringBillingSubscriptions

## GraphQL definition

```graphql
type RecurringBillingSubscriptionConnection {
  edges: [RecurringBillingSubscriptionConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
