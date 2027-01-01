<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundTransactionPayload

Object · GraphQL API

Top-level output field from refunding a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `refund` (`Refund`): The information about the created refund.

## Used by

- [refundTransaction](/braintree/graphql/reference/mutations/refund-transaction) — Mutation
- [reverseRefund](/braintree/graphql/reference/mutations/reverse-refund) — Mutation

## GraphQL definition

```graphql
type RefundTransactionPayload {
  clientMutationId: String
  refund: Refund
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
