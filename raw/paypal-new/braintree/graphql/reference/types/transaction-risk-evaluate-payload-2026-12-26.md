<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-risk-evaluate-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionRiskEvaluatePayload

Object · GraphQL API

Top-level output field from evaluating risk for a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `riskData` (`RiskData`): Risk data evaluated for this transaction.

## Used by

- [evaluateTransactionRisk](/braintree/graphql/reference/mutations/evaluate-transaction-risk) — Mutation

## GraphQL definition

```graphql
type TransactionRiskEvaluatePayload {
  clientMutationId: String
  riskData: RiskData
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
