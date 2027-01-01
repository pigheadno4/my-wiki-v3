<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-authorize-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestAuthorizeFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting an authorization from an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request an authorization from.
- `transaction` (`InStoreAuthorizationInput!`) — required: Information about the requested in-store transaction.

## Used by

- [requestAuthorizeFromInStoreReader](/braintree/graphql/reference/mutations/request-authorize-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestAuthorizeFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  transaction: InStoreAuthorizationInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
