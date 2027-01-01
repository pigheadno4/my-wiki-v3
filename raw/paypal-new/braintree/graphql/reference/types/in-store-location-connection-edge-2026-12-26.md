<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-connection-edge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationConnectionEdge

Object · GraphQL API

An in-store location within an InStoreLocationConnection.

## Fields

- `cursor` (`String`): The in-store locations's location within the InStoreLocationConnection. Used for requesting additional pages.
- `node` (`InStoreLocation`): The in-store location.

## Used by

- [InStoreLocationConnection](/braintree/graphql/reference/types/in-store-location-connection) — Object; edges
- [InStoreLocationSearchConnection](/braintree/graphql/reference/types/in-store-location-search-connection) — Object; edges

## GraphQL definition

```graphql
type InStoreLocationConnectionEdge {
  cursor: String
  node: InStoreLocation
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
