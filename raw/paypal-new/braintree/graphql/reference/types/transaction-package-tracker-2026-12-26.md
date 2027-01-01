<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-package-tracker.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionPackageTracker

Object · GraphQL API

Data for an individual package tracker on a PayPal transaction.

## Fields

- `id` (`ID`): Unique identifier for the tracker.
- `trackingNumber` (`String`): Tracking number for this package.
- `carrier` (`String`): Shipping carrier.
- `paypalTrackerId` (`String`): PayPal assigned identifier for this tracker. This field may not be immediately available, but will be available when querying the transaction at a later time. This field is only available for PayPal transactions.

## Used by

- [CreateTransactionPackageTrackingPayload](/braintree/graphql/reference/types/create-transaction-package-tracking-payload) — Object; packageTracker
- [TransactionShipping](/braintree/graphql/reference/types/transaction-shipping) — Object; packageTrackers

## GraphQL definition

```graphql
type TransactionPackageTracker {
  id: ID
  trackingNumber: String
  carrier: String
  paypalTrackerId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
