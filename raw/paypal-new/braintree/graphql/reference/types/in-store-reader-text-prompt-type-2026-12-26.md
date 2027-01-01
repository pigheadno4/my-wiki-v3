<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-reader-text-prompt-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreReaderTextPromptType

Enum · GraphQL API

The type of text prompt on the in-store reader. If any of the SENSITIVE values are selected, the input characters will be masked on the device display.

## Values

- `ALPHANUMERIC`
- `NUMERIC`
- `SENSITIVE_ALPHANUMERIC`
- `SENSITIVE_NUMERIC`

## Used by

- [RequestTextPromptFromInStoreReaderInput](/braintree/graphql/reference/types/request-text-prompt-from-in-store-reader-input) — Input; inputType
- [RequestTextPromptInStoreContext](/braintree/graphql/reference/types/request-text-prompt-in-store-context) — Object; inputType

## GraphQL definition

```graphql
enum InStoreReaderTextPromptType {
  ALPHANUMERIC
  NUMERIC
  SENSITIVE_ALPHANUMERIC
  SENSITIVE_NUMERIC
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
