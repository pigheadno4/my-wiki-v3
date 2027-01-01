<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-search-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationSearchConnection

Object · GraphQL API

A paginated list of searched in-store locations.

## Fields

- `edges` (`[InStoreLocationConnectionEdge]`): A list of in-store locations.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of in-store locations contained in `edges`.

## Used by

- [searchInStoreLocations](/braintree/graphql/reference/queries/search-in-store-locations) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; inStoreLocations

## GraphQL definition

```graphql
type InStoreLocationSearchConnection {
  edges: [InStoreLocationConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
