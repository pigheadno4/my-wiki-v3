<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundConnectionEdge

Object · GraphQL API

A transaction within a RefundConnection.

## Fields

- `cursor` (`String`): This refund's location within the RefundConnection. Used for requesting additional pages.
- `node` (`Refund`): The refund.

## Used by

- [RefundConnection](/braintree/graphql/reference/types/refund-connection) — Object; edges

## GraphQL definition

```graphql
type RefundConnectionEdge {
  cursor: String
  node: Refund
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
