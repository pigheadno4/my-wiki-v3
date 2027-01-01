<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/dispute-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DisputeConnectionEdge

Object · GraphQL API

A dispute within a DisputeConnection.

## Fields

- `cursor` (`String`): This dispute's location within the DisputeConnection. Used for requesting additional pages.
- `node` (`Dispute`): The dispute.

## Used by

- [DisputeConnection](/braintree/graphql/reference/types/dispute-connection) — Object; edges

## GraphQL definition

```graphql
type DisputeConnectionEdge {
  cursor: String
  node: Dispute
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
