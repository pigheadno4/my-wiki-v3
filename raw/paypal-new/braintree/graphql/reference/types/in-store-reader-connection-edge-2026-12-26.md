<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderConnectionEdge

Object · GraphQL API

An in-store reader within an InStoreReaderConnection.

## Fields

- `cursor` (`String`): The in-store reader's location within the InStoreReaderConnection. Used for requesting additional pages.
- `node` (`InStoreReader`): The in-store reader.

## Used by

- [InStoreReaderConnection](/braintree/graphql/reference/types/in-store-reader-connection) — Object; edges

## GraphQL definition

```graphql
type InStoreReaderConnectionEdge {
  cursor: String
  node: InStoreReader
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
