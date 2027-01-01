<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-print-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestPrintInStoreContext

Object · GraphQL API

Reference object for an in-store reader print content.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this print content request.
- `reader` (`InStoreReader`): The reader to which the print request was sent.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the print content was requested.
- `errors` (`[InStoreContextError!]`): The list of errors for the failed context.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestPrintInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  errors: [InStoreContextError!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
