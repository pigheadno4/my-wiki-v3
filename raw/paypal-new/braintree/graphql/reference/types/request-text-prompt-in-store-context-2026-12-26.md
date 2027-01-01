<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-text-prompt-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestTextPromptInStoreContext

Object · GraphQL API

Reference object for an in-store reader text prompt.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this text prompt request.
- `reader` (`InStoreReader`): The reader from which the text prompt was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the text prompt was requested.
- `inputType` (`InStoreReaderTextPromptType`): The input types available for user input.
- `textPromptResult` (`String`): The text collected by the in-store reader.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestTextPromptInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  inputType: InStoreReaderTextPromptType
  textPromptResult: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
