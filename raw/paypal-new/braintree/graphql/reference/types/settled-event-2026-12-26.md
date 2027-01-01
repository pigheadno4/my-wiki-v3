<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/settled-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SettledEvent

Object · GraphQL API

Accompanying information for a settled transaction.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction was settled.
- `amount` (`MonetaryAmount`): The amount the transaction was settled for, in the same currency as the original authorization (aka the "presentment" currency.) If you have elected to settle the transaction into a bank account with a different currency, this will not reflect that.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `processorResponse` (`TransactionSettlementProcessorResponse`): Fields describing the payment processor response.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `settlementBatchId` (`String`): The ID of the settlement batch in which the transaction was processed.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type SettledEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  processorResponse: TransactionSettlementProcessorResponse
  terminal: Boolean
  settlementBatchId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
