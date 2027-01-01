<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/submitted-for-settlement-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SubmittedForSettlementEvent

Object · GraphQL API

Accompanying information for a transaction that is submitted for settlement. This status indicates that the transaction is scheduled to be settled.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction was submitted for settlement.
- `amount` (`MonetaryAmount`): The amount that was submitted for settlement. This can differ from the authorized amount, but by default is the same.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `userName` (`String`): User name of the person who performed an action that triggered the status change of the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type SubmittedForSettlementEvent implements PaymentStatusEvent {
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
