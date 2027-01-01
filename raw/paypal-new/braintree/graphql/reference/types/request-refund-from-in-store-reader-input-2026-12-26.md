<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-refund-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestRefundFromInStoreReaderInput

Input · GraphQL API

Input fields for beginning the in-store refund flow.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request a refund from.
- `refund` (`InStoreRefundInput!`) — required: Information about the requested in-store refund.

## Used by

- [requestRefundFromInStoreReader](/braintree/graphql/reference/mutations/request-refund-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestRefundFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  refund: InStoreRefundInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
