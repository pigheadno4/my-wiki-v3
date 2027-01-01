<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-connection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderConnection

Object · GraphQL API

A paginated list of in-store readers.

## Fields

- `edges` (`[InStoreReaderConnectionEdge]`): A list of in-store readers.
- `pageInfo` (`PageInfo!`) — non-null: Information about the page of in-store readers contained in `edges`.

## Used by

- [inStoreReaders](/braintree/graphql/reference/queries/in-store-readers) — Query
- [Search](/braintree/graphql/reference/types/search) — Object; inStoreReaders

## GraphQL definition

```graphql
type InStoreReaderConnection {
  edges: [InStoreReaderConnectionEdge]
  pageInfo: PageInfo!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
