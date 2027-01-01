<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationSearchInput

Input · GraphQL API

Input fields for searching in-store locations.

## Fields

- `conditionsIn` (`[InStoreLocationConditionInput!]`): Find in-store locations which meet any of the specified conditions.

## Used by

- [searchInStoreLocations](/braintree/graphql/reference/queries/search-in-store-locations) — Query; input
- [Search](/braintree/graphql/reference/types/search) — Object; inStoreLocations(input)

## GraphQL definition

```graphql
input InStoreLocationSearchInput {
  conditionsIn: [InStoreLocationConditionInput!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
