<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/confirm-micro-transfer-amounts-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ConfirmMicroTransferAmountsInput

Input · GraphQL API

Top-level input field for confirming micro-transfer values.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `verificationId` (`ID!`) — required: The ID of the verification from vaulting the bank account.
- `amountsInCents` (`[Int!]!`) — required: The amounts, in cents, of two deposits made into the customer's bank account after initiating a MICRO_TRANSFERS verification. These values should be collected from your customer.

## Used by

- [confirmMicroTransferAmounts](/braintree/graphql/reference/mutations/confirm-micro-transfer-amounts) — Mutation; input

## GraphQL definition

```graphql
input ConfirmMicroTransferAmountsInput {
  clientMutationId: String
  verificationId: ID!
  amountsInCents: [Int!]!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
