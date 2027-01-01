<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/processor-declined-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ProcessorDeclinedEvent

Object · GraphQL API

Accompanying information for a processor declined transaction.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction was declined by the processor.
- `amount` (`MonetaryAmount`): The amount of the transaction for this status event.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `declineType` (`ProcessorDeclineType`): Whether or not the decline is the result of a temporary issue.
- `processorResponse` (`TransactionAuthorizationProcessorResponse`): Fields describing the payment processor response and why they declined the transaction.
- `networkResponse` (`PaymentNetworkResponse`): Fields describing the network response to the authorization request.
- `merchantAdviceCodeResponse` (`MerchantAdviceCodeResponse`): Fields describing the merchant advice code response to the authorization request.
- `riskDecision` (`RiskDecision`): Risk decision for this transaction.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `userName` (`String`): User name of the person who performed an action that triggered the status change of the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type ProcessorDeclinedEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  declineType: ProcessorDeclineType
  processorResponse: TransactionAuthorizationProcessorResponse
  networkResponse: PaymentNetworkResponse
  merchantAdviceCodeResponse: MerchantAdviceCodeResponse
  riskDecision: RiskDecision
  terminal: Boolean
  userName: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
