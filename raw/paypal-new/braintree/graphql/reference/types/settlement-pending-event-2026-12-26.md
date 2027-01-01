<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/settlement-pending-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SettlementPendingEvent

Object · GraphQL API

Accompanying information for a settlement pending transaction. This typically only occurs for PayPal transactions.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction became settlement pending.
- `amount` (`MonetaryAmount`): The amount of the transaction for this status event.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `processorResponse` (`TransactionSettlementProcessorResponse`): Fields describing the payment processor response to the settlement request.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `userName` (`String`): User name of the person who performed an action that triggered the status change of the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type SettlementPendingEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  processorResponse: TransactionSettlementProcessorResponse
  terminal: Boolean
  userName: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
