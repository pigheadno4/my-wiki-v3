<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-search-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderSearchInput

Input · GraphQL API

Input fields for searching for in-store readers.

## Fields

- `locationId` (`SearchValueInput`) — deprecated since 2024-07-30: Find in-store readers with location ID or IDs.
- `softwareVersion` (`SearchSoftwareVersionInput`) — deprecated since 2024-07-30: Find in-store readers with software version.
- `readerStatus` (`ReaderStatus`) — deprecated since 2024-07-30: Find in-store readers with reader status.
- `conditionsIn` (`[InStoreReaderConditionInput!]`): Find in-store readers which meet any of the specified conditions.

## Used by

- [inStoreReaders](/braintree/graphql/reference/queries/in-store-readers) — Query; input
- [Search](/braintree/graphql/reference/types/search) — Object; inStoreReaders(input)

## GraphQL definition

```graphql
input InStoreReaderSearchInput {
  locationId: SearchValueInput @deprecated(reason: "Please use `conditionsIn` instead.")
  softwareVersion: SearchSoftwareVersionInput @deprecated(reason: "Please use `conditionsIn` instead.")
  readerStatus: ReaderStatus @deprecated(reason: "Please use `conditionsIn` instead.")
  conditionsIn: [InStoreReaderConditionInput!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
