<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-setup-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderSetupInput

Input · GraphQL API

Fields that are reader specific for pairing a reader.

## Fields

- `locationId` (`ID!`) — required: In-Store Location to attach Reader to.
- `name` (`String`): Name given to the Reader.

## Used by

- [PairInStoreReaderInput](/braintree/graphql/reference/types/pair-in-store-reader-input) — Input; reader

## GraphQL definition

```graphql
input InStoreReaderSetupInput {
  locationId: ID!
  name: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
