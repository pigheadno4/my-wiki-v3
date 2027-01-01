<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionConnectionEdge

Object · GraphQL API

A transaction within a TransactionConnection.

## Fields

- `cursor` (`String`): This transaction's location within the TransactionConnection. Used for requesting additional pages.
- `node` (`Transaction`): The transaction.

## Used by

- [TransactionConnection](/braintree/graphql/reference/types/transaction-connection) — Object; edges

## GraphQL definition

```graphql
type TransactionConnectionEdge {
  cursor: String
  node: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
