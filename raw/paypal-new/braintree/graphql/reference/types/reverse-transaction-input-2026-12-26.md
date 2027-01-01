<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/reverse-transaction-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ReverseTransactionInput

Input · GraphQL API

Input fields for reversing a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `apiRequestKey` (`String`): An identifier to detect duplicate operations and prevent double-processing. This can be used to protect from submitting a duplicate request; for instance, after receiving an INTERNAL error where the ultimate state of the request is uncertain. If a request is made with a new `apiRequestKey`, it will be processed as normal. If subsequent requests are made with the same `apiRequestKey`, and the first request resulted in a transaction or refund being created (in any status), then the same transaction or refund in its current status will be returned. Subsequent requests with the same `apiRequestKey` must have the same input values as the original request. Subsequent requests with the same `apiRequestKey` must also be made after the initial request completes, and before 30 days has elapsed since the initial request finished. If a subsequent request is made while the first is in-flight or with different input values than the original request, it will result in a `VALIDATION` error on the subsequent request. If an `apiRequestKey` is reused after 30 days since its first use, it will be treated as if it has not been used before. If an initial request is made with an `apiRequestKey`, but the request receives a `AUTHENTICATION`, `AUTHORIZATION`, `NOT_FOUND`, `RESOURCE_LIMIT`, or `NOT_IMPLEMENTED` error, and no transaction or refund is created, then no duplication will be considered. Subsequent requests with the same `apiRequestKey` will be treated as non-duplicate requests, just as if they were the first request with that value.
- `transactionId` (`ID!`) — required: The ID of the transaction to reverse.

## Used by

- [reverseTransaction](/braintree/graphql/reference/mutations/reverse-transaction) — Mutation; input

## GraphQL definition

```graphql
input ReverseTransactionInput {
  clientMutationId: String
  apiRequestKey: String
  transactionId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
