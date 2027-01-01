<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-transaction-package-tracking-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateTransactionPackageTrackingPayload

Object · GraphQL API

Top-level output field from creating a transaction package tracker.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `packageTracker` (`TransactionPackageTracker`): The package tracker created during the request.
- `transaction` (`Transaction`): The representing of the transaction for which the tracker was added.

## Used by

- [createTransactionPackageTracking](/braintree/graphql/reference/mutations/create-transaction-package-tracking) — Mutation

## GraphQL definition

```graphql
type CreateTransactionPackageTrackingPayload {
  clientMutationId: String
  packageTracker: TransactionPackageTracker
  transaction: Transaction
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
