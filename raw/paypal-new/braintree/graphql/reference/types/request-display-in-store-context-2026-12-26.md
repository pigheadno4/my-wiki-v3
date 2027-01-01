<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-display-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestDisplayInStoreContext

Object · GraphQL API

Reference object for an in-store display request.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this display request.
- `reader` (`InStoreReader`): The reader from which the display was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the display was requested.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestDisplayInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
