<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/settling-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SettlingEvent

Object · GraphQL API

Accompanying information for a transaction that is settling. This is typically a transient state during which the transaction is being settled with the processor.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction began settling.
- `amount` (`MonetaryAmount`): The amount of the transaction for this status event. This should match the amount submitted for settlement.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type SettlingEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  terminal: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
