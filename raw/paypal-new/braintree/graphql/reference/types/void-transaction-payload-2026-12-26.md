<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/void-transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VoidTransactionPayload

Object · GraphQL API

Top-level output field from voiding a transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `transaction` (`Transaction`): The transaction representing the charge on the payment method.

## Used by

- [voidTransaction](/braintree/graphql/reference/mutations/void-transaction) — Mutation

## GraphQL definition

```graphql
type VoidTransactionPayload {
  clientMutationId: String
  transaction: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
