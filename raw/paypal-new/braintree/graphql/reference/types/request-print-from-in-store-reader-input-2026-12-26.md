<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-print-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestPrintFromInStoreReaderInput

Input · GraphQL API

Input fields for initiating a request to print content on an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request printing content from.
- `contents` (`[InStorePrintContentInput!]!`) — required: Contents to be printed on the in-store reader. The `contents` field must not exceed 122,880 bytes in size.

## Used by

- [requestPrintFromInStoreReader](/braintree/graphql/reference/mutations/request-print-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestPrintFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  contents: [InStorePrintContentInput!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
