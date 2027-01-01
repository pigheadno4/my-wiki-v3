<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-location-address-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreLocationAddressSearchInput

Input · GraphQL API

Input fields for searching an in-store location address. If multiple fields are specified, location addresses will be returned which meet all of the specified criteria.

## Fields

- `streetAddress` (`SearchTextValueInput`): Find in-store locations with a given street address (case-insensitive).
- `extendedAddress` (`SearchTextValueInput`): Find in-store locations with a given extended address (case-insensitive).
- `locality` (`SearchTextValueInput`): Find in-store locations with a given locality (case-insensitive).
- `region` (`SearchTextValueInput`): Find in-store locations with a given region (case-insensitive).
- `postalCode` (`SearchTextValueInput`): Find in-store locations with a given postal code.

## Used by

- [InStoreLocationConditionInput](/braintree/graphql/reference/types/in-store-location-condition-input) — Input; address

## GraphQL definition

```graphql
input InStoreLocationAddressSearchInput {
  streetAddress: SearchTextValueInput
  extendedAddress: SearchTextValueInput
  locality: SearchTextValueInput
  region: SearchTextValueInput
  postalCode: SearchTextValueInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
