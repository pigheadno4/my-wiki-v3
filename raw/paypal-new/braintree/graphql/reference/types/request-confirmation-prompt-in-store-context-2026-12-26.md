<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-confirmation-prompt-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestConfirmationPromptInStoreContext

Object · GraphQL API

Reference object for an in-store reader confirmation prompt.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this confirmation prompt request.
- `reader` (`InStoreReader`): The reader from which the confirmation prompt was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the confirmation prompt was requested.
- `confirmed` (`Boolean`): The confirmation response collected by the in-store reader.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestConfirmationPromptInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  confirmed: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
