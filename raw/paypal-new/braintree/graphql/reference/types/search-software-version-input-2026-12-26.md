<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-software-version-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchSoftwareVersionInput

Input · GraphQL API

Input fields for searching for a version number.

## Fields

- `is` (`String`): Field is exactly this value.
- `isNot` (`String`): Field is not this value.
- `startsWith` (`String`): Field starts with this value.
- `contains` (`String`): Field contains this value.

## Used by

- [InStoreReaderSearchInput](/braintree/graphql/reference/types/in-store-reader-search-input) — Input; softwareVersion

## GraphQL definition

```graphql
input SearchSoftwareVersionInput {
  is: String
  isNot: String
  startsWith: String
  contains: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
