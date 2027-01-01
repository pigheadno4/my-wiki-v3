<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/reverse-transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ReverseTransactionPayload

Object · GraphQL API

Top-level output field for reversing a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `reversal` (`TransactionReversal`): A transaction (if the original transaction was voided) or refund (if the original transaction was refunded). A reversal will attempt to void the original transaction if it has not yet settled. If the original transaction has settled, a reversal will create a refund for the full amount.

## Used by

- [reverseTransaction](/braintree/graphql/reference/mutations/reverse-transaction) — Mutation

## GraphQL definition

```graphql
type ReverseTransactionPayload {
  clientMutationId: String
  reversal: TransactionReversal
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
