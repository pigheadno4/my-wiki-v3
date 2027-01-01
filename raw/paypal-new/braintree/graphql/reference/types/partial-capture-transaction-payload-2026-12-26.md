<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/partial-capture-transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PartialCaptureTransactionPayload

Object · GraphQL API

Top-level output field from partially capturing a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `capture` (`Transaction`): The transaction representing the partial capture.

## Used by

- [partialCaptureTransaction](/braintree/graphql/reference/mutations/partial-capture-transaction) — Mutation

## GraphQL definition

```graphql
type PartialCaptureTransactionPayload {
  clientMutationId: String
  capture: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
