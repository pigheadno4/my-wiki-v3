<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-choice-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreChoiceInput

Input · GraphQL API

Input fields for a choice on an in-store reader.

## Fields

- `primaryText` (`String!`) — required: The primary text of the choice to be displayed on the in-store reader, with a maximum of 35 characters.
- `secondaryText` (`String`): The secondary text of the choice to be displayed on the in-store reader, with a maximum of 35 characters.
- `style` (`InStoreBackgroundStyle`): The background style of the choice. Defaults to PRIMARY.

## Used by

- [RequestMultiChoiceSingleSelectPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-multi-choice-single-select-prompt-from-in-store-reader-input) — Input; choices

## GraphQL definition

```graphql
input InStoreChoiceInput {
  primaryText: String!
  secondaryText: String
  style: InStoreBackgroundStyle
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
