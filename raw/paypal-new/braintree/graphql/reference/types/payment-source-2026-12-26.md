<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/payment-source.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PaymentSource

Enum · GraphQL API

The origin of a request that created or changed a transaction or refund.

## Values

- `API`
- `CONTROL_PANEL`
- `PAYMENT_READER`
- `RECURRING`
- `UNKNOWN`

## Used by

- [AuthorizationExpiredEvent](/braintree/graphql/reference/types/authorization-expired-event) — Object; source
- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; source
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; source
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; source
- [Payment](/braintree/graphql/reference/types/payment) — Interface; source
- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; source
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; source
- [Refund](/braintree/graphql/reference/types/refund) — Object; source
- [SearchPaymentSourceInput](/braintree/graphql/reference/types/search-payment-source-input) — Input; in
- [SearchTransactionSourceInput](/braintree/graphql/reference/types/search-transaction-source-input) — Input; in
- [SettledEvent](/braintree/graphql/reference/types/settled-event) — Object; source
- [SettlementConfirmedEvent](/braintree/graphql/reference/types/settlement-confirmed-event) — Object; source
- [SettlementDeclinedEvent](/braintree/graphql/reference/types/settlement-declined-event) — Object; source
- [SettlementPendingEvent](/braintree/graphql/reference/types/settlement-pending-event) — Object; source
- [SettlingEvent](/braintree/graphql/reference/types/settling-event) — Object; source
- [SubmittedForSettlementEvent](/braintree/graphql/reference/types/submitted-for-settlement-event) — Object; source
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; source
- [VoidedEvent](/braintree/graphql/reference/types/voided-event) — Object; source

## GraphQL definition

```graphql
enum PaymentSource {
  API
  CONTROL_PANEL
  PAYMENT_READER
  RECURRING
  UNKNOWN
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
