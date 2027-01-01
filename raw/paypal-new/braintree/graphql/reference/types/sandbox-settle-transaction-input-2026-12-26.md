<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sandbox-settle-transaction-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SandboxSettleTransactionInput

Input · GraphQL API

Top-level input fields for settling a transaction in the sandbox environment.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `transactionId` (`ID!`) — required: Id of the transaction to force settlement in the sandbox environment.
- `settlementState` (`SandboxSettlementState`): The target settlement state for the transaction in the sandbox environment.

## Used by

- [sandboxSettleTransaction](/braintree/graphql/reference/mutations/sandbox-settle-transaction) — Mutation; input

## GraphQL definition

```graphql
input SandboxSettleTransactionInput {
  clientMutationId: String
  transactionId: ID!
  settlementState: SandboxSettlementState
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
