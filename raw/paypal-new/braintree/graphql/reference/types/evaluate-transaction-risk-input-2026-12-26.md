<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/evaluate-transaction-risk-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# EvaluateTransactionRiskInput

Input · GraphQL API

Top-level input fields used for risk evaluation of a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: ID of a credit card payment method to be authorized.
- `transaction` (`TransactionRiskEvaluateInput!`) — required: Input fields used to define a transaction for risk evaluation.

## Used by

- [evaluateTransactionRisk](/braintree/graphql/reference/mutations/evaluate-transaction-risk) — Mutation; input

## GraphQL definition

```graphql
input EvaluateTransactionRiskInput {
  clientMutationId: String
  paymentMethodId: ID!
  transaction: TransactionRiskEvaluateInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
