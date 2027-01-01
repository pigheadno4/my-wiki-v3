<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/reader-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ReaderStatus

Enum · GraphQL API

Indicates the status of a Reader.

## Values

- `OFFLINE`
- `ONLINE`

## Used by

- [InStoreReader](/braintree/graphql/reference/types/in-store-reader) — Object; status
- [InStoreReaderConditionInput](/braintree/graphql/reference/types/in-store-reader-condition-input) — Input; status
- [InStoreReaderSearchInput](/braintree/graphql/reference/types/in-store-reader-search-input) — Input; readerStatus

## GraphQL definition

```graphql
enum ReaderStatus {
  OFFLINE
  ONLINE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
