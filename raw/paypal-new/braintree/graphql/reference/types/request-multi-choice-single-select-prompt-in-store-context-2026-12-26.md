<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-multi-choice-single-select-prompt-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestMultiChoiceSingleSelectPromptInStoreContext

Object · GraphQL API

Reference object for an in-store reader multi-choice single-select prompt.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this multi-choice single-select prompt request.
- `reader` (`InStoreReader`): The reader from which the multi-choice single-select prompt was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the multi-choice single-select prompt was requested.
- `selections` (`[Int!]`): A list of choices where '1' signifies selected choices and '0' indicates unselected choices. The original ordering is maintained from the input.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestMultiChoiceSingleSelectPromptInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  selections: [Int!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
