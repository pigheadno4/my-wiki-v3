<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-signature-prompt-in-store-context.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestSignaturePromptInStoreContext

Object · GraphQL API

Reference object for an in-store reader signature prompt.

## Fields

- `id` (`ID!`) — non-null: A unique ID for this signature prompt request.
- `reader` (`InStoreReader`): The reader from which the signature prompt was requested.
- `status` (`InStoreContextStatus!`) — non-null: The status of the context created when the signature prompt was requested.
- `signatureData` (`String`): The signature data collected by the in-store reader. Base64 encoded PNG image.

## Used by

- [Node](/braintree/graphql/reference/types/node) — Interface; Possible type

## GraphQL definition

```graphql
type RequestSignaturePromptInStoreContext implements Node {
  id: ID!
  reader: InStoreReader
  status: InStoreContextStatus!
  signatureData: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
