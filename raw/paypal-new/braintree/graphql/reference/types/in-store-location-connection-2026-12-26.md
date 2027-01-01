<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationConnection

Object · GraphQL API

A paginated list of in-store locations.

## Fields

- `edges` (`[InStoreLocationConnectionEdge]`): A list of in-store locations.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of in-store locations contained in `edges`.

## Used by

- [inStoreLocations](/braintree/graphql/reference/queries/in-store-locations) — Query

## GraphQL definition

```graphql
type InStoreLocationConnection {
  edges: [InStoreLocationConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
