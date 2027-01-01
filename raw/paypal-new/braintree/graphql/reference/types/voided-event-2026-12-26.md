<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/voided-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VoidedEvent

Object · GraphQL API

Accompanying information for a transaction that has been voided.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction was voided.
- `amount` (`MonetaryAmount`): The amount of the voided transaction. This should match the authorization amount.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `userName` (`String`): User name of the person who performed an action that triggered the status change of the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type VoidedEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  terminal: Boolean
  userName: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
