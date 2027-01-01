<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-offline-declined-transaction-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateOfflineDeclinedTransactionInput

Input · GraphQL API

Top-level input fields for creating a transaction in declined state if the transaction was already declined offline by an EMV chip card.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: ID of a payment method to be charged.
- `transaction` (`TransactionInput!`) — required: Input fields for the transaction, with details that will define the resulting declined transaction.

## Used by

- [createOfflineDeclinedTransaction](/braintree/graphql/reference/mutations/create-offline-declined-transaction) — Mutation; input

## GraphQL definition

```graphql
input CreateOfflineDeclinedTransactionInput {
  clientMutationId: String
  paymentMethodId: ID!
  transaction: TransactionInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
