<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-status-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentStatusEvent

Interface · GraphQL API

Status event in the [lifecycle of a payment](https://articles.braintreepayments.com/get-started/transaction-lifecycle).

## Fields

- `status` (`PaymentStatus`): New status of the payment.
- `timestamp` (`Timestamp`): Date and time when the status event occurred.
- `amount` (`MonetaryAmount`): The payment amount applicable to the status. For instance, the amount when a transaction is `SUBMITTED_FOR_SETTLEMENT` might be less than the amount for which it was `AUTHORIZED`.
- `source` (`PaymentSource`): Source that caused the status event to occur.
- `terminal` (`Boolean`): Whether this is the final state for the payment. If false, this transaction will pass into another subsequent state.
## Possible types

- `AuthorizationExpiredEvent`
- `AuthorizedEvent`
- `FailedEvent`
- `GatewayRejectedEvent`
- `ProcessorDeclinedEvent`
- `SettledEvent`
- `SettlementDeclinedEvent`
- `SettlementPendingEvent`
- `SettlingEvent`
- `SubmittedForSettlementEvent`
- `VoidedEvent`
- `SettlementConfirmedEvent`

## Used by

- [AuthorizationExpiredEvent](/braintree/graphql/reference/types/authorization-expired-event) — Object; Implements
- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; Implements
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; Implements
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; Implements
- [Payment](/braintree/graphql/reference/types/payment) — Interface; statusHistory
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; Implements
- [Refund](/braintree/graphql/reference/types/refund) — Object; statusHistory
- [SettledEvent](/braintree/graphql/reference/types/settled-event) — Object; Implements
- [SettlementConfirmedEvent](/braintree/graphql/reference/types/settlement-confirmed-event) — Object; Implements
- [SettlementDeclinedEvent](/braintree/graphql/reference/types/settlement-declined-event) — Object; Implements
- [SettlementPendingEvent](/braintree/graphql/reference/types/settlement-pending-event) — Object; Implements
- [SettlingEvent](/braintree/graphql/reference/types/settling-event) — Object; Implements
- [SubmittedForSettlementEvent](/braintree/graphql/reference/types/submitted-for-settlement-event) — Object; Implements
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; statusHistory
- [VoidedEvent](/braintree/graphql/reference/types/voided-event) — Object; Implements

## GraphQL definition

```graphql
interface PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  terminal: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
