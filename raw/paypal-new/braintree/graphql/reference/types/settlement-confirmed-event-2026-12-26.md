<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/settlement-confirmed-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SettlementConfirmedEvent

Object · GraphQL API

Accompanying information for a settlement confirmed transaction.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction became settlement confirmed.
- `amount` (`MonetaryAmount`): The amount of the transaction for this status event.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `processorResponse` (`TransactionSettlementProcessorResponse`): Fields describing the payment processor response to the settlement request.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type SettlementConfirmedEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  processorResponse: TransactionSettlementProcessorResponse
  terminal: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
