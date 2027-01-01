<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentConnectionEdge

Object · GraphQL API

A transaction or refund within a PaymentConnection.

## Fields

- `cursor` (`String`): This transaction or refund's location within the PaymentConnection. Used for requesting additional pages.
- `node` (`Payment`): The transaction or refund.

## Used by

- [PaymentConnection](/braintree/graphql/reference/types/payment-connection) — Object; edges

## GraphQL definition

```graphql
type PaymentConnectionEdge {
  cursor: String
  node: Payment
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
