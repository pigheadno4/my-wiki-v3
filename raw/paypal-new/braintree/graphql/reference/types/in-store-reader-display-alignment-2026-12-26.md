<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-display-alignment.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderDisplayAlignment

Enum · GraphQL API

The alignment of the text when displayed on the in-store reader.

## Values

- `CENTER`
- `LEFT`

## Used by

- [RequestAmountPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-amount-prompt-from-in-store-reader-input) — Input; alignment
- [RequestConfirmationPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-confirmation-prompt-from-in-store-reader-input) — Input; alignment
- [RequestMultiChoiceSingleSelectPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-multi-choice-single-select-prompt-from-in-store-reader-input) — Input; alignment
- [RequestTextDisplayFromInStoreReaderInput](/braintree/graphql/reference/types/request-text-display-from-in-store-reader-input) — Input; alignment
- [RequestTextPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-text-prompt-from-in-store-reader-input) — Input; alignment

## GraphQL definition

```graphql
enum InStoreReaderDisplayAlignment {
  CENTER
  LEFT
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
