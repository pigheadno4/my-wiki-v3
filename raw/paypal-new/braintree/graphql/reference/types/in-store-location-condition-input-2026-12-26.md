<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-condition-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationConditionInput

Input · GraphQL API

Input fields for searching an in-store location. If multiple fields are specified, locations will be returned which meet all of the specified criteria.

## Fields

- `id` (`SearchValueInput`): Find in-store locations with a given ID or IDs.
- `name` (`SearchTextValueInput`): Find in-store locations with a given name (case-insensitive).
- `internalName` (`SearchTextValueInput`): Find in-store locations with a given internal name (case-insensitive).
- `address` (`InStoreLocationAddressSearchInput`): Find in-store locations with a given address.

## Used by

- [InStoreLocationSearchInput](/braintree/graphql/reference/types/in-store-location-search-input) — Input; conditionsIn
- [InStoreReaderConditionInput](/braintree/graphql/reference/types/in-store-reader-condition-input) — Input; location

## GraphQL definition

```graphql
input InStoreLocationConditionInput {
  id: SearchValueInput
  name: SearchTextValueInput
  internalName: SearchTextValueInput
  address: InStoreLocationAddressSearchInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
