<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/gateway-rejection-reason.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# GatewayRejectionReason

Enum · GraphQL API

Possible reasons why a transaction was rejected by the gateway.

## Values

- `APPLICATION_INCOMPLETE`
- `AVS`
- `AVS_AND_CVV`
- `CVV`
- `DUPLICATE`
- `EXCESSIVE_RETRY`
- `FRAUD`
- `MANUAL_TRANSACTIONS_DISABLED`
- `PAYMENT_METHOD_BLOCKED`
- `RISK_THRESHOLD`
- `THREE_D_SECURE`
- `TOKEN_ISSUANCE`
- `TOO_MANY_CONFIRMATION_ATTEMPTS`
- `UNION_PAY_ENROLLMENT_REQUIRED`

## Used by

- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; gatewayRejectionReason
- [Verification](/braintree/graphql/reference/types/verification) — Object; gatewayRejectionReason

## GraphQL definition

```graphql
enum GatewayRejectionReason {
  APPLICATION_INCOMPLETE
  AVS
  AVS_AND_CVV
  CVV
  DUPLICATE
  EXCESSIVE_RETRY
  FRAUD
  MANUAL_TRANSACTIONS_DISABLED
  PAYMENT_METHOD_BLOCKED
  RISK_THRESHOLD
  THREE_D_SECURE
  TOKEN_ISSUANCE
  TOO_MANY_CONFIRMATION_ATTEMPTS
  UNION_PAY_ENROLLMENT_REQUIRED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
