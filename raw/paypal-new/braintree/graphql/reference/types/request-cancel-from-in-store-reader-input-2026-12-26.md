<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-cancel-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestCancelFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting a cancel during an in-store charge flow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `inStoreContextId` (`ID!`) — required: Unique ID for the charge flow.

## Used by

- [requestCancelFromInStoreReader](/braintree/graphql/reference/mutations/request-cancel-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestCancelFromInStoreReaderInput {
  clientMutationId: String
  inStoreContextId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
