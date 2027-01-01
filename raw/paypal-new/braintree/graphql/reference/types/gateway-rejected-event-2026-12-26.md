<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/gateway-rejected-event.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GatewayRejectedEvent

Object · GraphQL API

Accompanying information for a gateway rejected transaction.

## Fields

- `status` (`PaymentStatus`): The new status of the transaction.
- `timestamp` (`Timestamp`): Date and time when the transaction was rejected by the gateway.
- `amount` (`MonetaryAmount`): The amount of the transaction for this status event.
- `source` (`PaymentSource`): The source for the transaction change to the new status.
- `gatewayRejectionReason` (`GatewayRejectionReason`): The reason the transaction was rejected, based on your gateway settings.
- `processorResponse` (`TransactionAuthorizationProcessorResponse`): Fields describing the payment processor response. Depending on your gateway settings, the AVS and CVV responses may be the reason for the rejection.
- `networkResponse` (`PaymentNetworkResponse`): Fields describing the network response to the authorization request.
- `merchantAdviceCodeResponse` (`MerchantAdviceCodeResponse`): Fields describing the merchant advice code response to the authorization request.
- `riskDecision` (`RiskDecision`): Risk decision for this transaction. If the gatewayRejectionReason is fraud, this may be the reason for the rejection.
- `terminal` (`Boolean`): Whether or not this is the final state for the transaction.
- `duplicateOf` (`Transaction`): The original transaction if the gateway rejection reason was `DUPLICATE`.
- `userName` (`String`): User name of the person who performed an action that triggered the status change of the transaction.

## Used by

- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; Possible type

## GraphQL definition

```graphql
type GatewayRejectedEvent implements PaymentStatusEvent {
  status: PaymentStatus
  timestamp: Timestamp
  amount: MonetaryAmount
  source: PaymentSource
  gatewayRejectionReason: GatewayRejectionReason
  processorResponse: TransactionAuthorizationProcessorResponse
  networkResponse: PaymentNetworkResponse
  merchantAdviceCodeResponse: MerchantAdviceCodeResponse
  riskDecision: RiskDecision
  terminal: Boolean
  duplicateOf: Transaction
  userName: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
