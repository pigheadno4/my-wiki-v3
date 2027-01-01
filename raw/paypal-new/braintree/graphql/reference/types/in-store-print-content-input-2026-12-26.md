<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-print-content-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStorePrintContentInput

Input · GraphQL API

Input fields for content to be printed on the in-store reader.

## Fields

- `text` (`InStorePrintTextInput`): The text content to be printed.
- `image` (`InStorePrintImageInput`): The image content to be printed.

## Used by

- [RequestPrintFromInStoreReaderInput](/braintree/graphql/reference/types/request-print-from-in-store-reader-input) — Input; contents

## GraphQL definition

```graphql
input InStorePrintContentInput {
  text: InStorePrintTextInput
  image: InStorePrintImageInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
