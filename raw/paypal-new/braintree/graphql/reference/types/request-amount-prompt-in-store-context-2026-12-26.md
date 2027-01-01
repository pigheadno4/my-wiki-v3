<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-amount-prompt-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestAmountPromptInStoreContext

Object · GraphQL API

Reference object for an in-store reader amount prompt.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this amount prompt request.
- `reader` (`InStoreReader`): The reader from which the amount prompt was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the amount prompt was requested.
- `amountPromptResult` (`Amount`): The amount collected by the in-store reader.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestAmountPromptInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  amountPromptResult: Amount
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
